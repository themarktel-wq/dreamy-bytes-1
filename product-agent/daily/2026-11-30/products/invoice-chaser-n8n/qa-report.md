# QA report: Invoice Chaser (2026-11-30)
## Tested
- `tools/n8n/d20261130/build.py` generates 2 workflow JSON files; the local simulator (`sim.js`, a modified copy of the repo's, with the Gmail node added to its known types) ran 15 scenarios with mocked Google Sheets / Gmail / SMTP: all PASSED. It follows real connections, evaluates every expression and Code node, rejects undefined/NaN in messages and asserts message and sheet-update content.
- Scenarios: heads-up 3 days before due (draft mode), too early at 4 days, due-day note, overdue note at +7, final reminder at +14, nothing after all four stages, catch-up (20 days overdue sends one final-tone message), waiting between stages, paid / disputed / unknown statuses ignored, no duplicate on the same day, bad dates and missing emails skipped, two invoices with currency formatting, empty sheet, and the weekly summary (totals, ageing buckets, largest overdue, paid excluded, nothing-outstanding case).
- Ad-hoc runs confirmed send mode (SMTP node, no Gmail draft) and that the optional late-fee sentence appears only in overdue-stage messages. Mutation check: breaking the stage-selection logic made 7 tests FAIL.
## NOT tested
- Not imported into a real n8n instance; node settings may need re-selecting on import (Gmail 2.1 draft create, Email Send 2.1, Google Sheets 4.5).
- No live Google Sheets, Gmail or SMTP calls. `$('Decide').item` pairing is relied on in real n8n; the simulator approximates it by invoice_id.
- Dates use UTC. No claim is made about payment speed; no legal review of late-fee wording (it is the user's contract text).
