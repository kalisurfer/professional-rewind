# Get your LinkedIn data into Professional Rewind

Start with **your own data**. This workflow does not connect to LinkedIn automatically, scrape accounts, or need your password or an API key. You can use the assistant to inspect files you provide privately, or prepare the same records locally.

## 1. Choose the scope

Pick your display name, calendar year, reporting cutoff and timezone. For a YTD review, the cutoff is the snapshot date within the year; for a full-year review, use December 31. Define the in-period original authored posts and whether original commentary on reshared content is included. Keep outgoing reposts without commentary out of the post count. Count incoming reposts received as a separate engagement metric. Use the same post population for the reactions, comments and reposts totals.

Copy [examples/intake-template.md](examples/intake-template.md) to a private directory outside this repository and fill what you know. Unknown values can remain blank until verified.

## 2. Request your LinkedIn post archive

1. Sign into your own LinkedIn account in your browser.
2. Open **Me → Settings & Privacy → Data privacy → How LinkedIn uses your data → Download your data** (sometimes called Get a copy of your data).
3. Select relevant post/share/activity data if offered, or request the larger archive if necessary. Follow LinkedIn's email instructions to save the archive. Download it promptly.
4. Extract the archive into a **private directory outside the Git repository**. Find files containing the authored post dates, captions and post URLs/IDs; exact filenames and fields vary. Keep originals locally. The archive may omit historical engagement counters.
5. Keep only the fields required for this review. Do not upload your entire data archive to GitHub or send private messages, contact lists, IDs, cookies, authentication tokens or passwords to the assistant.

Official instructions: [LinkedIn — Download your data](https://www.linkedin.com/help/linkedin/answer/a1339364/downloading-your-account-data?lang=en).

## 3. Get engagement and follower evidence

### Combined analytics

Open your profile, go to **Analytics → Show all analytics**, then open the content/post performance view. Select a date range that covers your review period and export the spreadsheet if offered. LinkedIn's help notes that custom ranges may be available only in its mobile app; the interface varies by account and device. Record the date filter, export date, and what the counters actually measure.

- Use the export to reconcile the total and identify notable posts.
- An aggregate analytics view can count activity within a time range across different posts. That is not necessarily equal to lifetime counters on original posts published within the year. Do not merge the two scopes or treat impressions as reactions.
- If combined analytics contains only top posts, collect the rest through the activity history below.

[Creator analytics instructions](https://www.linkedin.com/help/linkedin/answer/a703268).

### Per-post evidence

Go to **Me → Posts & Activity**, view your original posts for the period and open each relevant post or its analytics. Copy the original caption, permalink, date, reactions, comments and incoming shares/reposts displayed for that post. Record the cutoff and the actual date observed. Select the right account and content type. If a metric is hidden or unavailable, leave it unknown; a visible zero or equivalent explicit record establishes a zero.

An exported table can be used directly if it documents all those fields. Otherwise copy the rows manually into a spreadsheet or CSV modeled on [examples/posts-input-example.csv](examples/posts-input-example.csv). Screenshot evidence can supplement the table. Preserve exact post wording for quote verification, including punctuation.

[Individual post analytics instructions](https://www.linkedin.com/help/linkedin/answer/a1466099).

### Followers

In your own profile analytics, open **Total followers** (audience metrics). Record the total and the observation date. Capture a dated screenshot or export if available. Confirm the total refers to followers, not connections, newsletter subscribers or new followers in a selected period.

The follower snapshot must refer to the reporting cutoff. If you have only a later observation, do not backdate it. Choose a supported cutoff with the person or wait for clarification.

## 4. Prepare the evidence

You can supply original CSV/XLSX files and dated screenshots, or use the normalized CSV example. The example is a small synthetic intake exercise, separate from the full rendering demo in examples/demo.json. It does not reproduce the demo's totals.

Suggested columns:

| Column | Meaning |
|---|---|
| post_id | Stable post ID; if unavailable, record the original permalink |
| post_url | Original post permalink |
| published_at | Date or timestamp of original publication; document timezone |
| authorship | original, outgoing_repost, or original_commentary_repost (use agreed definition) |
| post_text | Exact caption as published |
| reactions | Incoming reaction count at documented cutoff |
| comments | Incoming comment count at documented cutoff |
| reposts_received | Incoming repost count at documented cutoff |
| as_of | Reporting cutoff supported by the source |
| observed_at | Date when you gathered the source (may differ from as_of only if evidence supports historical coverage) |
| source | Export filename/row, dated screenshot, or original analytics link |
| notes | Any exclusions, missing fields or differing scope |

Use one row per unique post. Keep blank cells for unavailable numbers. Use a separate audience evidence file or the intake notes for follower count and source. A post date alone does not establish engagement snapshot timing.

## 5. Use the ChatGPT workflow

Create a dedicated project or assistant with file reading and code execution. Set the instructions from AGENT_INSTRUCTIONS.md; upload WORKFLOW.md, DATA_INTAKE.md, content.schema.json, design.json, template.svg, render_rewind.py, requirements.txt and DEPENDENCIES.md. Preserve directory names if extracting the ZIP. Optionally copy examples/VOICE_GUIDE_TEMPLATE.md, edit it privately with your own writing preferences or short examples, and upload that private copy if desired.

Upload only the relevant private evidence files from steps 1–4 to the private project. A shared/public assistant's knowledge files and any Git repository must not contain real users' evidence.

Start with this prompt:

> Create my Professional Rewind for [year], with reporting cutoff [YYYY-MM-DD] in [timezone]. Use the attached post and analytics records, plus the follower snapshot. Follow AGENT_INSTRUCTIONS.md and WORKFLOW.md. Deduplicate and reconcile the five metrics, identify evidence for my Vibe and Superpower, and propose an exact quote with its original date/link (or an unquoted Year in a Sentence). Show the source audit and proposed card copy. Ask for missing evidence and wait for my approval. Do not render, publish or upload externally until I have explicitly approved the final content.

The assistant should map your evidence to the schema, show the reconciliation and narrative suggestions, and record your approval. A CSV, archive or screenshot is evidence, not the render input. The final content.json follows content.schema.json, with exact approved strings, dated provenance per metric and original quote excerpt where applicable. The renderer does not automatically import LinkedIn exports.

## 6. Run locally without ChatGPT (optional)

Manually review the evidence using WORKFLOW.md. Copy examples/demo.json into a private folder outside the repository, replace the synthetic fields, set data_kind to real, and populate source and cutoff fields. Never mark unverified numbers as source_verified or user_confirmed. Use the same validation, approval and rendering commands shown in README.md. Save the outputs, audit and approval files in the private folder. Inspect the graphics before sharing.

If you use AI for narrative help, provide only relevant excerpts and counts that you are comfortable placing in that service. Never give the renderer or a public repository your account archive or credentials.
