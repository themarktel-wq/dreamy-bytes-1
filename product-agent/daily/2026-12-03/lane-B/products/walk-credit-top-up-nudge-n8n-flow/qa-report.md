# QA: Walk Credit Top-Up Nudge n8n Flow

Tested (local simulator tools/n8n/d20261203_b07/sim.js, mocked Google Sheets, email and Twilio; 26 scenarios, all pass):
- Walk counting: decrement, threshold nudge at 2 credits, no repeat within 7 days, repeat at exactly 7 days, final note at 0, unpaid walk alert at 0 credits, lookup by id and by email (case-insensitive), unknown client, empty body, non-numeric credits, text "3" credits
- Daily run: nudge, no spam when nudged recently or final already sent, flags reset after a top-up, several clients in one run each handled by its own rule, no-email client alerts the owner, missing payment link flagged, blank and bad rows skipped, empty sheet
- Every expression and Code node is executed; no undefined/NaN in email text; sheet updates carry the right client_id and values
- Mutation check: changing the threshold in a copy of the workflow made a test fail, so the tests do detect changes
- Both JSON files import-shaped (valid node types, all connections resolve)

NOT tested:
- A real n8n instance (import), real Google Sheets, SMTP or Twilio calls
- Time zones: dates use UTC
- Webhook authentication (the webhook URL is the secret; keep it private)

Generator: tools/n8n/d20261203_b07/build.py; tests: gen_tests.py + sim.js (kept outside the product folder)
Deviation from spec: split into two workflow files (webhook and schedule), because n8n workflows here have one trigger each; sample sheet is xlsx for upload to Google Sheets.

State: pass (simulator only)
