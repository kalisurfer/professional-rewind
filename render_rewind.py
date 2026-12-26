#!/usr/bin/env python3
"""Render approved Professional Rewind content with the frozen SVG design.

The original renderer's ordered text substitution, exact-content check, and
Inkscape PNG exports are retained. This version generalizes file paths, text
fitting, provenance validation, and the approval gate.
"""
import argparse
import csv
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from datetime import date, datetime, timezone
from functools import lru_cache
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import Image, ImageFont
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parent
PATTERN = re.compile(r"(<text\b[^>]*>)(.*?)(</text>)", re.DOTALL)
NS = "{http://www.w3.org/2000/svg}"
LABELS = ["posts", "reactions", "comments", "reposts", "followers"]
MONTHS = "January February March April May June July August September October November December".split()


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_json(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def sha256(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def fingerprint(value):
    return sha256(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")))


def lines_at_frozen_baselines(text, counts):
    words = text.split(" ")
    if sum(counts) != len(words) or not all(counts):
        raise ValueError("Text does not match the specified line breaks")
    start, lines = 0, []
    for count in counts:
        lines.append(" ".join(words[start:start + count]))
        start += count
    assert " ".join(lines) == text
    return lines


def validate(content, schema):
    Draft202012Validator(schema, format_checker=FormatChecker()).validate(content)
    cutoff = date.fromisoformat(content["reporting_cutoff"])
    if str(cutoff.year) != content["year"]:
        raise ValueError("The reporting cutoff must be in the review year")
    if content["period"] == "Full year" and (cutoff.month, cutoff.day) != (12, 31):
        raise ValueError("A full-year card requires a December 31 cutoff")
    if content["period"] == "YTD" and (cutoff.month, cutoff.day) == (12, 31):
        raise ValueError("Choose Full year for a December 31 cutoff")
    if [m["label"] for m in content["metrics"]] != LABELS:
        raise ValueError("The five approved metric slots must be retained")
    for metric in content["metrics"]:
        if metric["as_of"] != content["reporting_cutoff"]:
            raise ValueError(f"{metric['label']} reporting date differs from the card cutoff. Resolve or align the date with the user before rendering.")
        expected = {"synthetic"} if content["data_kind"] == "synthetic" else {"source_verified", "user_confirmed"}
        if metric["verification"] not in expected:
            raise ValueError(f"Unverified {metric['label']} cannot be rendered")
    quote = content["quote"]
    q = content["quote_provenance"]
    if content["quote_label"] == "Top Quote":
        matching_quotes = (quote.startswith("“") and quote.endswith("”")) or (quote.startswith('"') and quote.endswith('"'))
        if not matching_quotes or quote[1:-1] not in q["excerpt"]:
            raise ValueError("Top Quote must use quotation marks and an exact contiguous excerpt")
        posted = date.fromisoformat(q["post_date"])
        if posted.year != cutoff.year or posted > cutoff:
            raise ValueError("The quoted post must be inside the reporting period")
    elif quote.startswith(("“", '"', "‘", "'")) or quote.endswith(("”", '"', "’", "'")):
        raise ValueError("Year in a Sentence must not be wrapped in quotation marks")
    for text in [content["name"], *content["vibe"], content["superpower"], quote]:
        if "  " in text:
            raise ValueError("Use single spaces in visible text; preserve approved wording")
    if any("{{" in s or "}}" in s for s in [content["name"], *content["vibe"], content["superpower"], quote]):
        raise ValueError("Placeholder text cannot appear in final content")
    return content


def load_design(root):
    design = read_json(root / "design.json")
    template = (root / design["template_file"]).read_text(encoding="utf-8")
    if sha256(template) != design["template_sha256"]:
        raise ValueError("Frozen template hash mismatch")
    slots = [m[1] for m in PATTERN.findall(template)]
    if slots != ["{{" + key + "}}" for key in design["text_slots"]]:
        raise ValueError("Frozen template slots do not match design")
    return design, template


def resolve_font(explicit, style):
    if explicit:
        path = Path(explicit)
    else:
        if not shutil.which("fc-match"):
            raise RuntimeError("Provide --font-bold and --font-regular paths to installed Liberation Sans fonts")
        result = subprocess.run(["fc-match", f"Liberation Sans:style={style}", "-f", "%{file}"],
                                check=True, capture_output=True, text=True)
        path = Path(result.stdout)
    if not path.is_file():
        raise RuntimeError(f"Font file unavailable: {path}")
    font = ImageFont.truetype(str(path), 36)
    family, actual_style = font.getname()
    if family != "Liberation Sans" or actual_style.lower() != style.lower():
        raise RuntimeError(f"Expected Liberation Sans {style}, found {family} {actual_style}")
    return str(path)


def executable(explicit):
    if explicit:
        p = shutil.which(explicit) or (explicit if Path(explicit).is_file() else None)
    else:
        p = shutil.which("inkscape")
    if not p:
        raise RuntimeError("Inkscape CLI is required; use --inkscape PATH or install it on PATH")
    return str(p)


def adjust_attr(opening, key, value):
    # The attributes in the frozen template are double-quoted.
    if not re.search(rf'\b{re.escape(key)}="[^"]*"', opening):
        raise ValueError(f"Missing frozen SVG attribute {key}")
    return re.sub(rf'\b{re.escape(key)}="[^"]*"', f'{key}="{value}"', opening, count=1)


def fmt_float(number):
    return f"{number:.6f}".rstrip("0").rstrip(".")


def wrap_words(text, width, measure, limit):
    result, line = [], ""
    for word in text.split(" "):
        trial = f"{line} {word}" if line else word
        if measure(trial) <= width:
            line = trial
        elif not line:
            return None
        else:
            result.append(line)
            line = word
            if measure(word) > width:
                return None
    if line:
        result.append(line)
    return result if len(result) <= limit else None


def compose(content, design, template, bold_path, regular_path):
    matches = list(PATTERN.finditer(template))
    slots = dict(zip(design["text_slots"], matches))
    fit = design["fit"]
    min_size = fit["minimum_font_sizes"]
    values, attributes, adjustments = {}, {}, []

    @lru_cache(maxsize=128)
    def font(size, weight=700):
        return ImageFont.truetype(bold_path if weight == 700 else regular_path, size)

    def measure(s, size, weight=700):
        return font(size, weight).getlength(s)

    def put(key, text, size=None, x=None):
        values[key] = text
        original = slots[key].group(1)
        opening = original
        if size is not None:
            old = int(re.search(r'font-size="(\d+)"', opening).group(1))
            if size != old:
                opening = adjust_attr(opening, "font-size", size)
                adjustments.append(f"{key}: font size {old} to {size}")
        if x is not None:
            old = float(re.search(r'\bx="([^"]+)"', opening).group(1))
            if abs(x - old) > 0.00001:
                opening = adjust_attr(opening, "x", fmt_float(x))
        attributes[key] = opening

    def single(key, text, width, preferred, minimum, weight=700):
        for sz in range(preferred, minimum-1, -1):
            if measure(text, sz, weight) <= width:
                put(key, text, sz)
                return
        raise ValueError(f"{key} is too long for the frozen slot. Approve shorter wording.")

    def multiline(prefix, text, capacity):
        counts = content.get("line_word_counts", {}).get(prefix.lower())
        prescribed = lines_at_frozen_baselines(text, counts) if counts else None
        if prescribed and len(prescribed) > capacity:
            raise ValueError(f"{prefix} has too many lines")
        width = fit["panel_text_right"] - 584
        for size in range(36, min_size["body"]-1, -1):
            lines = prescribed or wrap_words(text, width, lambda s: measure(s, size), capacity)
            if lines and all(measure(line, size) <= width for line in lines):
                for i in range(capacity):
                    put(f"{prefix}_{i+1}", lines[i] if i < len(lines) else "", size)
                assert " ".join(lines) == text
                return
        raise ValueError(f"{prefix} cannot fit without changing the approved words")

    # Preserve the two-part title, including original visual gap.
    name, year_text = content["name"], "in " + content["year"]
    for sz in range(60, min_size["title"]-1, -1):
        year_x = 84 + measure(name, sz) + fit["header_gap"]
        if year_x + measure(year_text, sz) <= fit["panel_text_right"]:
            put("NAME", name, sz)
            put("YEAR_SUFFIX", year_text, sz, year_x)
            break
    else:
        raise ValueError("Name and year cannot fit the frozen header")
    single("VIBE_LABEL", content["year"] + " Vibe", fit["left_column_right"] - 84, 36, 36)
    for i, text in enumerate(content["vibe"], 1):
        single(f"VIBE_{i}", text, fit["left_column_right"] - 84, 58, min_size["vibe"])
    put("SUPERPOWER_LABEL", "Superpower")
    multiline("SUPERPOWER", content["superpower"], 3)
    single("QUOTE_LABEL", content["quote_label"], fit["panel_text_right"] - 584, 36, 36)
    multiline("QUOTE", content["quote"], 4)
    for metric in content["metrics"]:
        key, number, label = metric["label"].upper(), metric["display"], metric["label"]
        for sz in range(36, min_size["metric"]-1, -1):
            x = 128 + measure(number, sz) + fit["metric_gap"]
            if x + measure(label, sz) <= fit["left_column_right"]:
                put(key + "_VALUE", number, sz)
                put(key + "_LABEL", label, sz, x)
                break
        else:
            raise ValueError(f"{label} is too long for the metric column")
    cutoff = date.fromisoformat(content["reporting_cutoff"])
    date_text = f"{MONTHS[cutoff.month-1]} {cutoff.day}, {cutoff.year}"
    footer_left = content["year"] + " LinkedIn Rewind · " + content["period"]
    footer_right = ("Synthetic demo · " if content["data_kind"] == "synthetic" else "Reporting cutoff · ") + date_text
    single("FOOTER_LEFT", footer_left, fit["footer_left_right"] - 84, 27, min_size["footer"])
    single("FOOTER_RIGHT", footer_right, fit["panel_text_right"] - 570, 23, min_size["footer"], 400)

    # Same substitution method as the approved renderer. Replace text attributes
    # only for the measured position/font changes above.
    it = iter(design["text_slots"])
    def substitute(m):
        key = next(it)
        return attributes[key] + escape(values[key]) + m[3]
    svg = PATTERN.sub(substitute, template)
    actual = [n.text or "" for n in ET.fromstring(svg).findall(".//" + NS + "text")]
    expected = [values[key] for key in design["text_slots"]]
    assert actual == expected
    assert PATTERN.sub("<text/>", svg) == PATTERN.sub("<text/>", template)
    return svg, adjustments


def geometry_audit(svg, design, inkscape):
    """Use Inkscape's own glyph bounding boxes on an otherwise identical SVG."""
    it = iter(range(len(design["text_slots"])))
    with tempfile.TemporaryDirectory(prefix="rewind-audit-") as tmp:
        path = Path(tmp) / "audit.svg"
        path.write_text(PATTERN.sub(lambda m: m[1][:-1] + f' id="slot{next(it)}">' + m[2] + m[3], svg), encoding="utf-8")
        proc = subprocess.run([inkscape, str(path), "--query-all"], check=True, capture_output=True, text=True)
        boxes = {}
        for row in csv.reader(proc.stdout.splitlines()):
            if len(row) == 5 and row[0].startswith("slot"):
                idx = int(row[0][4:])
                boxes[idx] = tuple(float(n) for n in row[1:])
    nodes = ET.fromstring(svg).findall(".//" + NS + "text")
    visible = [(i, nodes[i].text) for i in range(len(nodes)) if nodes[i].text]
    for i, value in visible:
        if i not in boxes:
            raise ValueError(f"Inkscape could not measure {design['text_slots'][i]}")
        x, y, w, h = boxes[i]
        if x < 65 or y < 65 or x + w > 1018 or y + h > 962 or w <= 0 or h <= 0:
            raise ValueError(f"Text outside safe panel bounds: {design['text_slots'][i]} ({x:.1f},{y:.1f},{w:.1f},{h:.1f})")
    for p, (i, _) in enumerate(visible):
        x,y,w,h = boxes[i]
        for j, _ in visible[p+1:]:
            X,Y,W,H = boxes[j]
            if min(x+w,X+W)-max(x,X) > 0.5 and min(y+h,Y+H)-max(y,Y) > 0.5:
                raise ValueError(f"Text overlap: {design['text_slots'][i]} and {design['text_slots'][j]}")
    return {"text_elements_measured": len(visible), "bounds": "pass", "overlap": "pass"}


def approval_record(content, approver):
    if not approver.strip():
        raise ValueError("Approver name is required")
    return {"content_sha256": fingerprint(content), "approved_by": approver,
            "approved_at_utc": datetime.now(timezone.utc).isoformat(),
            "note": "Recorded explicit approval; this receipt is not an identity signature."}


def render(directory, content, design, template, bold_path, regular_path, inkscape, receipt):
    if not receipt.get("approved_by") or receipt.get("content_sha256") != fingerprint(content):
        raise ValueError("Approval missing or content changed. Review and approve this exact input again.")
    svg, adjustments = compose(content, design, template, bold_path, regular_path)
    audit = geometry_audit(svg, design, inkscape)
    directory.mkdir(parents=True, exist_ok=True)
    # Build and verify in a temporary directory before delivering any final files.
    with tempfile.TemporaryDirectory(prefix="rewind-render-") as temp:
        work = Path(temp)
        svg_path = work / "rewind.svg"
        svg_path.write_text(svg, encoding="utf-8")
        for key, filename in (("standard", "rewind.png"), ("high_resolution", "rewind-2x.png")):
            width, height = design["output"][key]
            subprocess.run([inkscape, str(svg_path), "--export-type=png",
                            f"--export-width={width}", f"--export-height={height}",
                            f"--export-filename={work / filename}"], check=True)
            with Image.open(work / filename) as img:
                assert img.size == (width, height)
                img.verify()
        write_json(work / "content.json", content)
        write_json(work / "approval.json", receipt)
        write_json(work / "qa.json", {
            "content_sha256": fingerprint(content), "svg_text_matches": True,
            "non_text_geometry_unchanged": True, "geometry_check": audit,
            "dimensions": design["output"], "font_fit_adjustments": adjustments,
            "visual_inspection": "pending: inspect both PNGs before delivery"})
        for file in work.iterdir():
            shutil.copyfile(file, directory / file.name)
    print(f"Rendered and checked {directory}. Human/agent visual QA still required.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["validate", "approve", "render"])
    parser.add_argument("--content", required=True, type=Path)
    parser.add_argument("--approval", type=Path)
    parser.add_argument("--approved-by")
    parser.add_argument("--output", type=Path, default=Path("output"))
    parser.add_argument("--font-bold")
    parser.add_argument("--font-regular")
    parser.add_argument("--inkscape")
    args = parser.parse_args()
    content = validate(read_json(args.content), read_json(ROOT / "content.schema.json"))
    design, template = load_design(ROOT)
    if args.action == "validate":
        print("Content schema and consistency checks passed. Evidence authenticity still requires review.")
        print("Content SHA-256:", fingerprint(content))
        return
    if args.action == "approve":
        if not args.approval or not args.approved_by:
            parser.error("approve requires --approval and --approved-by after the user approves the exact content")
        args.approval.parent.mkdir(parents=True, exist_ok=True)
        write_json(args.approval, approval_record(content, args.approved_by))
        print("Recorded approval:", args.approval)
        return
    if not args.approval:
        parser.error("render requires --approval")
    receipt = read_json(args.approval)
    render(args.output.resolve(), content, design, template,
           resolve_font(args.font_bold, "Bold"), resolve_font(args.font_regular, "Regular"),
           executable(args.inkscape), receipt)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
