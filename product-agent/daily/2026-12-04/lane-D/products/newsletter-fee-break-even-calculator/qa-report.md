# QA report: Newsletter Platform Fee Break-Even Calculator

Result: PASS (delivered)

## What was tested
- 32 automated checks (Playwright + Chromium): hand-computed scenarios (500 paid at $8 with 5,000 total subscribers: Substack keeps $3,334, beehiiv $3,595; 1,000 paid at $10 with 10,000 total: $8,410 and $9,271), plan tier boundaries (1,000 vs 1,001; 10,000 inclusive; above the largest tier flagged), annual plan mix with refunds, crossover detected at 74 paid subscribers ($592 revenue) for free = 500 and $8, winner across a tier jump, tier string parsing, what-if doubling, zero paid subscribers, no platform priced, scenarios CSV
- Tab key keeps focus order; chart canvas draws; no horizontal overflow at 390px on all 4 tabs; reload persistence including edited fee table; no console errors
- A syntax error in a CSV helper (page failed to load) was caught by the first test run and fixed

## What was NOT tested
- Not compared against any platform's live pricing page: fee values are examples from search summaries that disagree between sources, and platforms change prices often
- Safari, Firefox, real phones; chart rendering on high-DPI screens beyond the default canvas size
- Annual plan card-fee timing is simplified (fixed fee once per year); refunds are assumed not to return card fees
- Not financial or tax advice

Test command: `node tools/tests/d20261204_feecalc.test.js <html>`
