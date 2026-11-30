# QA report: Candidate Confirm (2026-12-01)
## Tested
- `tools/n8n/d20261201/build.py` generates 3 workflow JSON files; the local simulator (`sim.js`, modified copy of the repo's) ran 24 scenarios with mocked Google Sheets / SMTP / Twilio: all PASSED. It follows real connections, evaluates every expression and Code node, rejects undefined/NaN in messages and asserts message and sheet-update content.
- Scenarios: 48h confirmation with links and prep, too early, not repeated, no-reply alert (once, not for confirmed candidates, no message to the candidate), 4h reminder (confirm request vs short reminder for confirmed), post-interview check-in (after 25 h, not at 10 h, once), ignored statuses, bad dates and missing contacts, SMS fallback, empty sheet; confirm / decline links (success pages, declined row rejected, unknown id, bad answer); SMS YES / NO / other / unknown number.
- Mutation check: changing the 48-hour window made tests FAIL, so the checks are not vacuous.
## NOT tested
- Not imported into a real n8n instance; node settings may need re-selecting on import (webhook GET with Respond to Webhook, Google Sheets 4.5, Email Send 2.1).
- No live Google Sheets, SMTP or Twilio calls. `$('Decide').item` pairing is relied on in real n8n; the simulator approximates it by interview_id.
- Times use a fixed UTC offset (no daylight-saving logic). No claim is made about reducing no-shows.
