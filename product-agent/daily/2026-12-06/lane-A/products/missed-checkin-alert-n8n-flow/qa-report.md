# QA report: Missed Check-In Alert Flow (d20261206-A14)
Date: 2026-12-06. Everything under Tested was actually run. This is a simulator-only test: nothing ran in a real n8n, Gmail or Google Sheets.

## Tested
- Local simulator (`qa/sim.js` with `qa/tests.json`): the workflow follows the real connections, evaluates every expression and Code node with mocked sheets, and checks the expected nodes ran (Gmail draft, last-nudge update, nudge log, digest email) and that no text contains undefined, NaN or [object Object]. 1 of 1 pass, 13 nodes ran.
- Unit tests of the Classify Code node (`qa/unit.js`, 46 assertions, 0 failed), with hand-calculated dates: the 7-day window (6 days ago counts, 7 days ago does not, today counts, future ignored); consecutive-miss counting (2, 3, 1 weeks, streak stops at the first response, 8-week lookback cap with a plus sign, configurable lookback); ISO, ISO-T and US date formats; case- and space-insensitive email matching and alternate column names; inactive clients; clients whose start date is in the future or inside the lookback; cooldown boundaries (4 days blocked, 5 days allowed, configurable, 0 disables); invalid or blank email goes to the digest only; draft wording for first, second and third+ misses, form link, coach name; digest counts and ordering; update and log rows; blank rows from empty sheets; 60 quiet clients give 60 drafts and one digest; no health, nutrition or diet words in any draft.
- Real-n8n semantics considered: the second sheet read and the row-building nodes run once (executeOnce); reads use Always Output Data so an empty tab does not stop the run; the row nodes read from the Classify node instead of the Gmail node output.

## Not tested
- A real n8n instance, Gmail drafts, Google Sheets update/append, SMTP digest, the Schedule trigger firing. Import may ask you to re-select credentials or sheet fields; the Google Sheets update node matches rows on the email column.
- Google Form timestamp formats in non-US locales beyond ISO and M/D/YYYY.
- Consent and messaging law for client reminders (varies by country). No market testing; evidence is low.

Result: PASS in simulator (shippable with the caveats above, evidence low).
