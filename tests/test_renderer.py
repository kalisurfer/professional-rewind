"""Synthetic-only tests. Run: python -m unittest discover -s tests -v"""
import copy
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from PIL import Image
from jsonschema import ValidationError

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import render_rewind as r


class RewindTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.demo = r.read_json(ROOT / "examples/demo.json")
        cls.schema = r.read_json(ROOT / "content.schema.json")
        cls.design, cls.template = r.load_design(ROOT)
        cls.bold = r.resolve_font(None, "Bold")
        cls.regular = r.resolve_font(None, "Regular")
        cls.inkscape = r.executable(None)

    def validate(self, data):
        return r.validate(data, self.schema)

    def compose(self, data):
        self.validate(data)
        return r.compose(data, self.design, self.template, self.bold, self.regular)

    def test_demo_schema(self):
        self.assertEqual(self.validate(self.demo)["data_kind"], "synthetic")

    def test_missing_follower_rejected(self):
        content = copy.deepcopy(self.demo)
        content["metrics"].pop()
        with self.assertRaises(ValidationError):
            self.validate(content)

    def test_follower_date_mismatch_rejected(self):
        content = copy.deepcopy(self.demo)
        content["metrics"][-1]["as_of"] = "2030-12-18"
        with self.assertRaisesRegex(ValueError, "followers reporting date"):
            self.validate(content)

    def test_synthetic_cannot_claim_real_verification(self):
        content = copy.deepcopy(self.demo)
        content["metrics"][0]["verification"] = "source_verified"
        with self.assertRaises((ValidationError, ValueError)):
            self.validate(content)

    def verified_example(self):
        # Synthetic fixture for exercising the real-input code path. No person's
        # actual data or quotation is included in this test.
        content = copy.deepcopy(self.demo)
        content["data_kind"] = "real"
        for m in content["metrics"]:
            m["verification"] = "source_verified"
            m["provenance"] = "Fictional test record."
        content["quote_label"] = "Top Quote"
        content["quote"] = "“Testing a small idea can reveal a larger opportunity.”"
        content["quote_provenance"] = {
            "kind": "verbatim", "source": "Fictional test record.", "post_date": "2030-03-20",
            "post_url": "https://example.invalid/test-post",
            "excerpt": "Testing a small idea can reveal a larger opportunity."}
        return content

    def test_quote_exact_match(self):
        content = self.verified_example()
        self.validate(content)
        content["quote"] = "“Testing a small idea can reveal a bigger opportunity.”"
        with self.assertRaisesRegex(ValueError, "exact contiguous excerpt"):
            self.validate(content)

    def test_editorial_summary_no_quotes(self):
        content = copy.deepcopy(self.demo)
        content["quote"] = "“" + content["quote"] + "”"
        with self.assertRaisesRegex(ValueError, "must not be wrapped"):
            self.validate(content)

    def test_missing_approval_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "out"
            result = subprocess.run([sys.executable, str(ROOT/"render_rewind.py"), "render", "--content",
                                     str(ROOT/"examples/demo.json"), "--output", str(output)],
                                    capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(output.exists())

    def test_changed_content_invalidates_approval(self):
        receipt = r.approval_record(self.demo, "Synthetic test")
        content = copy.deepcopy(self.demo)
        content["vibe"][0] = "Researcher"
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "out"
            with self.assertRaisesRegex(ValueError, "content changed"):
                r.render(output, content, self.design, self.template, self.bold, self.regular, self.inkscape, receipt)
            self.assertFalse(output.exists())

    def test_text_layout_and_escaping(self):
        content = copy.deepcopy(self.demo)
        content["name"] = "Alex & Taylor Example"
        content["vibe"][1] = "Collaborator"
        content["metrics"][0]["display"] = "123"
        content["superpower"] = "Build useful tools"
        content["quote"] = "Ideas grow through practice."
        svg, changes = self.compose(content)
        self.assertIn("Alex &amp; Taylor Example", svg)
        self.assertIn("Synthetic demo", svg)
        audit = r.geometry_audit(svg, self.design, self.inkscape)
        self.assertEqual(audit["overlap"], "pass")
        self.assertEqual(audit["bounds"], "pass")

    def test_overlong_content_rejected(self):
        content = copy.deepcopy(self.demo)
        content["name"] = "UnreasonablyLong" * 40
        with self.assertRaisesRegex(ValueError, "cannot fit"):
            self.compose(content)

    def test_full_year_cutoff(self):
        content = copy.deepcopy(self.demo)
        content["period"] = "Full year"
        with self.assertRaisesRegex(ValueError, "December 31"):
            self.validate(content)
        content["reporting_cutoff"] = "2030-12-31"
        for m in content["metrics"]:
            m["as_of"] = content["reporting_cutoff"]
        svg, _ = self.compose(content)
        self.assertIn("Full year", svg)

    def test_both_png_dimensions_and_svg(self):
        receipt = r.approval_record(self.demo, "Synthetic test")
        with tempfile.TemporaryDirectory() as directory:
            p = Path(directory)
            r.render(p, self.demo, self.design, self.template, self.bold, self.regular, self.inkscape, receipt)
            for name, shape in [("rewind.png", (1080, 1035)), ("rewind-2x.png", (2160, 2070))]:
                with Image.open(p/name) as im:
                    self.assertEqual(im.size, shape)
                    im.verify()
            self.assertIn("Synthetic demo", (p/"rewind.svg").read_text())
            self.assertEqual(r.read_json(p/"qa.json")["visual_inspection"], "pending: inspect both PNGs before delivery")

if __name__ == "__main__":
    unittest.main(verbosity=2)
