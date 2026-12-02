# QA: BoardBill: Boarder Ledger, Statements and Late-Fee Tracker

**Tested**
- Playwright (Chromium) suite tools/tests/d20261203_boardbill.test.js: 50 checks pass (sample barn, balances and fees, grace boundary day 5 vs 6, tier step at day 15 and 30, partial payment re-computes the fee on the remainder, posting fees once, monthly run and no duplicates on a second run, January charges, aged balances table, boarder validation, HTML escaping of names, statement content and from-date balance, print media shows only the statement, CSV export with header and formula-injection guard, settings validation, tier add/remove, JSON export then import identical, bad import rejected, reload persistence, delete boarder with ledger, no horizontal overflow at 390 px on all five tabs, no console errors).
- Dates are controlled in tests with a ?today=YYYY-MM-DD URL parameter that also works for you if you want to see the report as of another day.

**NOT tested**
- Chromium only: not tested in Safari or Firefox or on a real phone
- No real printing or print preview on paper (print CSS checked by emulating print media)
- Browser storage can be cleared by the browser: use Export JSON regularly
- Late-fee rules are yours to set; check local law on what late fees and notice are allowed. Not legal or accounting advice
- Not tested with a real barn's data or workflow; no multi-user or cloud sync

State: pass
