# QA report: Pickup Nudge (2026-11-29)
## Tested
- `tools/n8n/d20261129/build.py` generates 2 workflow JSON files; the local simulator (`sim.js`, modified copy of the repo's) ran 18 scenarios with mocked Google Sheets / SMTP / Twilio: all PASSED. It follows real connections, evaluates every expression and Code node, rejects undefined/NaN in messages and asserts message and sheet-update content.
- Scenarios: reminder 1 at day 1, nothing at day 0, waiting for the next threshold, second and fourth reminders, quiet period until the final notice, final notice at day 31 with the collect-by date, jump to final notice when the workflow had been off, nothing between final notice and abandoned date, abandoned-date review (owner email only, no customer message, log appended), ignored statuses (collected, abandoned-review, blank), no duplicate on the same day, bad dates and no contact details, SMS fallback, two tickets, empty sheet, weekly digest content and the nothing-to-report case.
- Ad-hoc run confirmed the owner's storageFeeText appears in the final notice. Mutation check: breaking the reminder threshold made 6 tests FAIL.
## NOT tested
- Not imported into a real n8n instance; node settings may need re-selecting on import.
- No live Google Sheets, SMTP or Twilio calls. `$('Decide').item` pairing is relied on in real n8n; the simulator approximates it by ticket_id.
- Dates use UTC. No legal review: nothing here states or verifies any abandoned-property or storage-fee rule.
