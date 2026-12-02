# QA: LiveGuarantee Desk: Livestock Guarantee Claim Calculator and Policy Builder

**Tested**
- Playwright (Chromium) suite tools/tests/d20261203_liveguarantee.test.js: 36 checks pass (eligible, boundary day 7 and day 8, same-day, missing proof, exclusion, small-animal and coral remedies, date errors, log, monthly and supplier tables, CSV export and formula-injection guard, policy edits changing decisions, proof toggle, duplicate category names, sign preview, receipt line, Letter page size, print CSS, persistence, JSON backup and restore, bad file rejected, HTML escaping, no console errors, no overflow at 390 px).

**NOT tested**
- Chromium only: not tested in Safari, Firefox or on a phone
- Not legal advice: the default policy values are placeholders, and consumer-protection rules differ by country
- No real printing on paper tested
- Not tested by real shop staff

State: pass
