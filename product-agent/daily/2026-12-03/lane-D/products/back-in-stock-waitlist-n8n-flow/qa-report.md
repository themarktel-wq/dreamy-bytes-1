# QA report: Back-In-Stock Waitlist n8n Flow

Result: PASS in simulator only (delivered with that limit stated)

## What was tested
- 20 test cases in a local simulator (tools/n8n/d20261203d/sim.js) with mocked Google Sheets and email: it follows the real node connections, evaluates every expression and the Code nodes, and checks node output: restock detected, not-in-stock skipped, already-notified skipped, opt-out variants (yes, STOP, Y) and opt-out on any row of an email, one email for several plants, e-mail case and spacing grouped, only customers of the restocked plant emailed, daily cap (2 of 3, counting customers already emailed today, cap already used, notified yesterday does not count), first-come-first-served order, invalid email / blank plant / unknown plant skipped, minimum qty setting, blank, text and negative qty ignored, empty sheets, no price or link, no "undefined" or NaN in the email text, JSON bodies valid
- Mutation check: deliberately breaking the cap and opt-out logic made 7 of the 20 cases fail, so the tests do detect those faults

## What was NOT tested
- Not run in a real n8n instance; no live Google Sheets read/update/append and no real email were sent. Node parameter formats follow current node versions but n8n may ask you to re-select a field on import
- Whether the Google Sheets Update node matches rows by request_id exactly as simulated, and what the Update node returns to the Log node, are untested
- The flow uses the sheet's notified flag as memory instead of watching a qty change from 0 to above 0; a request for a plant already in stock is notified at the next run
- Email deliverability, spam filtering and consent rules for each country were not tested
- Evidence for the niche is low-medium (plan evidence N3): owners cite "tell me when you have X" requests; no source covers waitlist tools
