# Professional Rewind

A reusable evidence-first workflow for a LinkedIn professional year-in-review graphic. The template and working renderer come from an approved design. Dynamic names, years, reporting dates, narratives and metric values are inputs. This public package is released under the [MIT License](LICENSE) and includes synthetic examples only. Nothing has been deployed.

## Design credit

> Inspired by Coauthor Studio’s LinkedIn Rewind, with credit to their team for the concept and visual direction. This is my own recreation, not an official Coauthor output.

See [ATTRIBUTION.md](ATTRIBUTION.md) for the credit to retain alongside shared graphics.

![Fictional demo from the renderer](examples/demo-preview.png)

All values and the summary in the demo are synthetic. The demonstration card does not describe a real person.

## Package contents

| File | Role |
|---|---|
| AGENT_INSTRUCTIONS.md | Copy into the instructions for a dedicated ChatGPT project or assistant. |
| WORKFLOW.md | Detailed staged process, metric definitions, evidence review, approval and visual QA. |
| DATA_INTAKE.md | Step-by-step LinkedIn evidence acquisition and instructions for supplying private data. |
| PUBLISHING.md | Step-by-step GitHub publishing instructions. |
| ATTRIBUTION.md | Design inspiration and independent-recreation credit. |
| design.json | Frozen design metadata, placeholder mapping, approved fit limits, SVG integrity hash and resolutions. |
| template.svg | Reusable SVG with neutral text placeholders. The original gradient, panel, icons, baselines and styles are preserved. |
| content.schema.json | JSON Schema governing metrics, dates, narrative and quote provenance. |
| render_rewind.py | Working Python/Inkscape renderer adapted from the approved implementation. |
| requirements.txt and DEPENDENCIES.md | Python packages and external tools, versions and installation constraints. |
| examples/demo.json | Fictional input, clearly marked synthetic. |
| examples/intake-template.md and examples/posts-input-example.csv | Blank private intake checklist and fictional per-post rows for evidence collection. |
| examples/VOICE_GUIDE_TEMPLATE.md | Optional voice guide with fictional writing samples; personalize only in a private copy. |
| examples/demo-preview.png | Actual synthetic standard-resolution render. |
| examples/reference.svg | Editable synthetic reference graphic using the approved visual direction. |
| tests/test_renderer.py and TEST_RESULTS.md | Repeatable synthetic tests and the actual test results from this package. |
| .gitignore | Common private and generated file exclusions. Review before using Git. |

A user can optionally supply their own private voice guide. Private exports, evidence files, real content, personal voice guides, prior personal graphics, approval receipts, credentials and personal writing are intentionally excluded.

## Use in ChatGPT first

1. Create a dedicated project or assistant with file-reading and code-execution capabilities. Copy AGENT_INSTRUCTIONS.md into its instructions. Upload this package's source files and WORKFLOW.md. If working with a ZIP, have the environment extract it with the directory structure intact.
2. Follow [DATA_INTAKE.md](DATA_INTAKE.md) to request your LinkedIn data, capture post metrics and the dated follower snapshot, and provide the relevant evidence privately. Optionally personalize [examples/VOICE_GUIDE_TEMPLATE.md](examples/VOICE_GUIDE_TEMPLATE.md) outside the repository and upload your private copy. Keep a separate review directory for each year and person.
3. Ask the assistant to follow the stages in WORKFLOW.md and produce a factual audit and proposed card copy. Check any missing values, especially followers and quote authenticity. Explicitly approve the final wording and metrics.
4. Have the assistant save content JSON in the private directory, validate it, record your approval and execute the renderer, using the existing files. Inspect the delivered SVG and two PNGs. No previous chat is required.
5. If that ChatGPT environment lacks Python packages, Inkscape or fonts, ask for the validated approved JSON and use the same local CLI instead. Do not ask the assistant to approximate an approved rendering with generated image text.

## Run a local demo

From this package's directory, use Python 3.11 or later (tested with 3.12) and install external dependencies as described in DEPENDENCIES.md. For a new environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows, activate with `.venv\Scripts\Activate.ps1` in PowerShell or invoke that environment's Python directly. Confirm Inkscape and the installed Liberation Sans fonts are available.

Inspect examples/demo.json. To run this fictional example, explicitly approve the demonstration content by executing the approve command.

```bash
python render_rewind.py validate --content examples/demo.json
python render_rewind.py approve --content examples/demo.json --approval output/demo-approval.json --approved-by "Demo operator"
python render_rewind.py render --content examples/demo.json --approval output/demo-approval.json --output output/demo
```

The input is always visibly labeled synthetic on the graphic. Expected files inside output/demo are:

- rewind.png (1080 × 1035)
- rewind-2x.png (2160 × 2070)
- rewind.svg (editable text and vector shapes)
- content.json (the exact approved input)
- approval.json (approval receipt)
- qa.json (automated verification record)

The final QA status intentionally says visual inspection is pending until someone inspects both exported images.

A render with explicit external dependencies, if needed:

```bash
python render_rewind.py render --content examples/demo.json --approval output/demo-approval.json --output output/demo --inkscape /path/to/inkscape --font-bold /path/to/LiberationSans-Bold.ttf --font-regular /path/to/LiberationSans-Regular.ttf
```

If paths contain spaces, surround them with quotes. The script will error when required tooling or fonts are unavailable.

## Run a real review

Follow [DATA_INTAKE.md](DATA_INTAKE.md) to gather and normalize your evidence. Copy the input structure into a private directory outside the reusable assets. Change data_kind to real. Populate the actual evidence, dates, metrics and narrative conclusions. The five metric labels must remain posts, reactions, comments, reposts, followers in that order. All values must be nonnegative comma-formatted integers. Each metric must be source_verified or user_confirmed with a provenance statement and reporting date matching the cutoff. Evidence is established through the review workflow, not by simply setting a verification field.

Top Quote requires a quoted exact contiguous excerpt, original post date, link and recorded source text. The renderer checks the copied excerpt; the user/assistant must verify the post itself. Year in a Sentence is an editorial alternative without outer quotation marks. Vibe comprises three editorial words, supported separately by evidence; Superpower is a supported editorial phrase.

```bash
python render_rewind.py validate --content ../private-review/content.json
# After the actual user has approved the exact JSON's displayed content:
python render_rewind.py approve --content ../private-review/content.json --approval ../private-review/approval.json --approved-by "Approver name"
python render_rewind.py render --content ../private-review/content.json --approval ../private-review/approval.json --output ../private-review/rendered
```

Approval is bound to the canonical SHA-256 of the complete input JSON. Changing content requires renewed approval. Never run approve on behalf of a user who has not given explicit approval. This receipt is intentionally a local confirmation record rather than a signed identity credential. No external action is performed by the renderer.

The standard title and labels are generated from the approved year, name and quote label. The period and cutoff generate the footer. When longer text requires wrapping, the renderer measures the approved font, keeps the approved baselines and adjusts adjacent text positions and sizes within the frozen fit limits. The optional line_word_counts object can set exact line breaks for Superpower (up to three lines) and quote/sentence (up to four). Each array contains the count of whitespace-separated words per line, summing to the number of words in the exact text. For example, three words split into two lines could use [2, 1]. If a text field is too large even at its minimum allowed size, the script fails rather than recasting the text.

Run the full visual review in WORKFLOW.md after rendering. Preserve the private evidence and approval records with the output. Then return both PNGs, editable SVG, approved content JSON, design JSON and renderer to the review owner.

## Tests

```bash
python -m unittest discover -s tests -v
```

The tests cover structure, missing or misdated followers, fabricated quote mismatch, editorial quotes, missing approval, changed content, synthetic labeling, variable layout, overlong text, full-year cutoff and both PNG dimensions. See TEST_RESULTS.md for results actually obtained during package creation.

## Public distribution

See [PUBLISHING.md](PUBLISHING.md) for step-by-step instructions to publish a copy on GitHub.

This is a portable, sanitized package, published on GitHub under the [MIT License](LICENSE). No deployment or account integration was created. Attribution does not grant redistribution rights to the design. Before republishing, verify your rights to redistribute the design and the license terms for the code and assets, inspect all files and history for private information, and test on your intended operating systems. Keep review data and personal voice guidance outside the reusable asset tree. Retain ATTRIBUTION.md, the README credit and the SVG credit metadata. Include the credit in captions or accompanying documentation when sharing a rendered PNG.
