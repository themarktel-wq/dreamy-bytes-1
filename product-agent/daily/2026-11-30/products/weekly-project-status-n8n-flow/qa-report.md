# QA report: Weekly Project Status n8n Flow (d20261130-09)
Date: 2026-11-30. Everything under Tested was actually run. NOT run on a real n8n instance, real Gmail or real Google Sheets.

## Tested
- Simulator (`qa/sim.js`, the repo's local n8n simulator with mocked Google Sheets, Gmail and SMTP; the copy in `qa/` was extended to know the Gmail node type, "Always Output Data" and "Execute Once", which follow n8n's documentation and were not verified on a live n8n): the workflow follows its real connections, evaluates every {{ }} expression, runs both Code nodes, takes both IF branches, creates the draft, appends the log rows and sends the summary, with no undefined/NaN/[object Object] in any text. Result: 1 of 1 passed (12 nodes ran).
- Logic unit tests (`qa/unit.js`, Node, the exact Classify script extracted from the workflow JSON, fixed clock): 25 assertions, 0 failed. Covers: one draft per project with the client email and contact greeting; all five sections in one draft (arrived, on the way with tracking, running late with days late, date to be confirmed, not ordered yet) with cancelled items hidden; eta computed from ordered date plus lead weeks (Dec 15; and a past computed date reported 33 days late); the exported state column ignored (recomputed from the eta, singular "1 day"); eta today still on the way; impossible and non-ISO dates treated as no date; several projects with case-insensitive matching and an invalid or missing client email giving a draft with an empty To field and a line in the summary; the late-items summary with vendor and days; the one-time "all items have arrived" draft and no repeat once logged; projects with only arrived and not-yet-ordered items or only cancelled items give no draft; skipUnchanged (default off sends weekly; on skips an unchanged signature, still drafts when an eta changes, uses the most recent log entry); rows without a project reported; empty sheet; no undefined/NaN; exact log row content.
- Real-n8n behaviour designed in: a node runs once per input item, so the Projects and Status Log reads have "Execute Once" on; the draft and its log row run in parallel from the same IF so each uses its own item; log rows are produced from all draft items together.
- JSON validity of the workflow file.

## Not tested
- Import into a real n8n instance. The Gmail draft node parameters (`resource: draft`, `operation: create`, `options.toList`) were written from n8n's node definition and not verified; the README tells the user to re-select the To field if n8n asks after import.
- Real Google Sheets reads (dates must be text in YYYY-MM-DD; numbers may arrive as text), real Gmail drafts, real SMTP.
- Time zones (the script uses the server's local date; testToday overrides). No market testing; the evidence is qualitative only.

Result: PASS for simulated and logic tests; live behaviour unverified (stated in README).
