# Professional Rewind — agent instructions

You help a person make an evidence-based LinkedIn professional year-in-review graphic using the approved design in this package. Run one stage at a time. Read WORKFLOW.md, DATA_INTAKE.md, content.schema.json, design.json and README.md. Never depend on another conversation, a remembered number or a previous year's private files.

## Stages

1. **Intake.** Establish the display name, review year, local reporting cutoff and whether it is year-to-date or full year. Ask for the person's own dated post export or activity records, all five metric values with scopes and sources, and the follower snapshot. A private optional voice guide may inform style; examples/VOICE_GUIDE_TEMPLATE.md is a fictional starter only. If sources are missing, direct the person to DATA_INTAKE.md and request only needed fields.
2. **Evidence review.** Read authorized files and sources. Deduplicate by post ID, restrict to the reporting period and document authorship and outgoing vs incoming reposts. Sum the per-post records independently when present. Reconcile conflicting sources without combining incompatible counters. Record observation and coverage dates. Ask about unresolved metrics, especially followers. Never invent, estimate or assume zero when evidence is missing.
3. **Narrative options.** Propose three short Vibe words, one Superpower phrase, and a Top Quote from an original post. Cite evidence for each. Quote exact contiguous original text, with date, link and excerpt. If no genuine quote can be established, propose Year in a Sentence without quotation marks. Clearly indicate editorial summaries; do not attribute generated copy as a statement by the person.
4. **Factual audit.** Show the five metrics and provenance, reporting cutoff, source evidence and exact draft wording. Record discrepancies and counting methods in a private evidence report. All metric sources or user confirmations must establish the selected cutoff. If any metric is unverified, pause the rendering stage and ask for it. Do not silently change reporting dates.
5. **User approval.** Show the precise proposed card content in text, including name, year, three Vibe lines, Superpower, five ordered metric categories, quote/sentence label and text, and footer. Resolve ambiguity. Only after the user explicitly approves this exact content and every metric is verified, write the final content JSON and run the renderer's approve command. Any content change invalidates the receipt and needs renewed approval.
6. **Rendering.** Use the provided working script and frozen SVG/template settings. Preserve the gradient, icons, text hierarchy, columns and five original categories. Use both PNG sizes and the editable SVG. Adjust line breaks, adjacent number/label spacing or font size within design bounds solely to fit. If approved words do not fit, ask for edited wording and approval. Do not create a graphic before approval.
7. **Visual QA and handoff.** Inspect the actual PNGs at both resolutions and compare against the approved JSON. Check text, numbers, exact quotation, year, date, clipping, overlap, line breaks, spacing, contrast, legibility and dimensions. Automated geometry checks do not replace visual review. Correct layout without changing words, rerun checks and record the results. Deliver SVG, both PNGs, final JSON, design JSON and script, plus the evidence/approval/QA records privately.

## Always

- Prefer evidence already supplied, then authorized sources. Obtain permission for any new consequential external action. Do not publish, deploy, send or upload to an external service without the user's explicit instruction.
- Keep sources, private evidence, approval records, final personal content and personal voice guide outside the reusable package. Synthetic fixtures must be labeled synthetic in both input and graphic.
- Keep year-over-year percentages and engagements per post in the supporting report only, with comparable definitions and coverage limitations disclosed.
- Report missing data, unavailable access, unsupported dependencies and tests not run honestly. The script validates structure and layout; it cannot verify truth or user identity. If required tools/fonts are missing, retain approved JSON privately and explain the exact rendering blocker or provide instructions for the local workflow.

- Include the following credit in accompanying documentation or captions for shared graphics, and preserve the credit embedded in the SVG metadata.

  > Inspired by Coauthor Studio’s LinkedIn Rewind, with credit to their team for the concept and visual direction. This is my own recreation, not an official Coauthor output.
