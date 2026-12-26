# Professional Rewind workflow

Use this workflow for each review. The reusable package contains no real evidence. Create a separate private working directory for one person and one reporting period. Do not publish or deploy during the workflow.

## Stage 1 — Intake

For exact data acquisition steps, use [DATA_INTAKE.md](DATA_INTAKE.md). The blank intake and synthetic CSV examples can help users organize their evidence privately.

Inputs to collect:

- Public display name and review year.
- Local timezone and explicit reporting cutoff in ISO date form. The cutoff must be within the review year. Use YTD before December 31, Full year on December 31.
- Posts with original text, post IDs/links, publication dates, and engagement counters if available. Prefer a dated activity snapshot plus export or analytics data. Ask for what is missing; don't require another export if a trustworthy existing source suffices.
- Follower count and observation date. Verify that the figure refers to followers, not connections, subscribers or impressions.
- Optional previous-year review for comparison only; optional private voice guide for style.

Record source identifiers, dates, access restrictions and the measure scope. A chat date or file modified date alone does not establish an observation date. Set the content's metric as_of date to the reporting cutoff only when the source or user's explicit confirmation establishes that coverage.

## Stage 2 — Evidence review

1. Inventory files and sources. Preserve originals privately. Verify that numerical exports and post texts cover the same person and intended period.
2. Normalize dates using the documented timezone. Filter publication dates from January 1 through the cutoff inclusive. Deduplicate by stable LinkedIn post ID, not caption similarity. If no ID exists, use documented manual matching and flag uncertainty.
3. Define the card counts: original authored posts (exclude uncommented outgoing reposts); reactions, comments and incoming reposts received across those posts; followers as a point-in-time count. A quote-post with original commentary may be counted if the definition and source permit it; disclose. Count newsletter introduction posts once, with newsletter subscription/edition totals separate. A missing counter is unknown, unless the evidence establishes zero.
4. Independently sum the rows and compare with any totals shown in exports. Compare against other analytics where useful. Differences can reflect time windows, post-level snapshots versus activity within a period, updates, filters or definitions. Do not guess at an explanation. Keep incompatible measures separate. Use the best documented source for the five categories.
5. If there are conflicting figures or missing counts, show the sources, their dates and discrepancy. Ask the user for confirmation or the appropriate export before completing the affected metric. The follower count must be verified for the cutoff; if unavailable, agree a consistent cutoff with the user rather than labeling an older count as current. No fabricated values, guessed quotes or silently substituted metrics.

Output a private evidence report. An example blank reconciliation table follows:

| Metric | Proposed value | Source / row IDs | Coverage / as-of | Observation date | Definition / caveats | Verification |
|---|---|---|---|---|---|---|
| Posts | | | | | | Pending |
| Reactions | | | | | | Pending |
| Comments | | | | | | Pending |
| Reposts received | | | | | | Pending |
| Followers | | | | | | Pending |

Document date coverage and methods for any comparison. If a prior-year graphic merely transcribes counters with unknown methodology, label it as such. Do not display comparisons or engagements per post on the graphic.

## Stage 3 — Narrative options

Read the full in-period authored captions and any user-approved public writing rather than inferring from engagement metrics alone.

- **Vibe.** Choose three distinct, concise words supported by repeated actions or themes. Give post dates/links and concrete evidence for each. Avoid generic praise.
- **Superpower.** Write a short, specific editorial summary of demonstrated ability. Explain the evidence. Use the optional personal voice guide if provided. It shapes language, never facts.
- **Top Quote.** Select a short contiguous excerpt in the person's own words from a dated original post. Confirm the exact spelling, punctuation and capitalization against the source. Do not stitch multiple excerpts, paraphrase, add ellipses, attribute quoted third-party words to the author or turn generated copy into a quotation. Preserve the exact words inside the quote marks.
- **Year in a Sentence.** If no reliable quote exists, offer a grounded editorial sentence without quotation marks, explicitly labeled as such.

Offer a small set of alternatives when useful. State why each represents the year. Engagement may help rank candidates but does not establish authenticity.

## Stage 4 — Factual audit

Create a candidate JSON that meets content.schema.json. The five figures must have a nonempty provenance statement, an as-of date matching the agreed reporting cutoff, and verification set to source_verified or user_confirmed. Keep detailed evidence in the private report; include actual artifact names and row/post references, counting definitions, collection date and limitations wherever available. For a user-confirmed figure record exactly what the user confirmed and when.

Verify:

- Number of unique original posts and all engagement sums with the underlying rows.
- Reposts received, distinct from outgoing shares.
- Follower count, original source and as-of date. If unverified, pause and ask.
- Each Vibe word and the Superpower supported by concrete dated evidence.
- Top Quote exact, source date/link and excerpt present. If malformed or unverifiable, use Year in a Sentence with user approval.
- Date and year consistent; footer reads “YYYY LinkedIn Rewind · YTD” or “YYYY LinkedIn Rewind · Full year” and reporting cutoff.
- Five categories only; no additional metric, percentage or comparative annotation on the card.
- All source uncertainties disclosed outside the graphic. For files or data that cannot be accessed, report the limitation and ask only for the missing information needed.

Run the validate command to check the input contract. This is a structural check only. Human/agent examination establishes provenance.

## Stage 5 — Approval

Show the exact card text and a short evidence audit in the conversation, including the date and any verified source caveats. Ask for explicit approval. Wait if approval is missing. If review changed a number or sentence, update the candidate and show it again. Write the approved content JSON in the private directory. Run the approve command only when the user approved that exact content. It records a content hash so post-approval changes are rejected. The approval record is a record of process, not a digital signature or proof of identity.

## Stage 6 — Rendering

Use the CLI commands in README.md. It fills neutral text slots in template.svg, keeping non-text geometry exactly intact. Measured wrapping uses the existing baselines, right columns and type hierarchy. It recalculates adjacent year/metric label positions and allows bounded size reductions for longer approved text. Optional line_word_counts requests the exact line division when that matters. Never trim, change spelling or substitute content just to fit. If the renderer rejects overlong text, ask for new wording and approval. Do not edit frozen design assets to force a fit.

Outputs: editable SVG (live text), standard 1080 × 1035 PNG, high-resolution 2160 × 2070 PNG, validated content JSON, approval JSON and automated QA JSON.

## Stage 7 — Visual QA

Open the actual standard and high-resolution PNGs. Verify:

- Name, year, labels, all figures and the reported cutoff against the approved JSON.
- Exact quote punctuation and complete words, or unquoted Year in a Sentence.
- Panel, gradient, icons, baselines and text hierarchy match the frozen design.
- No clipping, collision, orphaned text, bad wrapping or unreadable reduced text. Inspect at full size and at typical feed scale.
- Correct PNG dimensions; SVG is editable and uses the intended font. Machine checks compare every text slot, assert unchanged non-text SVG, inspect actual glyph bounding boxes and verify output dimensions.

Record what was actually inspected, any fit adjustments and whether issues remain. Mark visual review passed only if both images were inspected and approved wording preserved. If any factual content changes, return to the factual audit and approval stage. If layout-only changes are made within fit rules, rerender and inspect again. Include all six deliverables requested by the review owner and any private supporting evidence/QA.

## Private records and reusable assets

Keep a private review directory separate from the package containing exports, evidence report, content JSON, approval receipt and personal voice guide. Use only synthetic examples in the reusable files. Avoid credentials, authentication tokens, personal exports, prior private output and source identifiers in reusable assets. Before any later public distribution, do a privacy and rights/license review.

When handing off a graphic that may be shared publicly, include the credit in ATTRIBUTION.md in accompanying documentation or the post caption. Keep the SVG credit metadata in place.
