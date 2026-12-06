# QA: TripPay Scheduler: Client Deposit, Instalment and Final Payment Schedule

**Tested**
- Playwright (Chromium) suite tools/tests/d20261206_trippay.test.js: 28 checks pass (deposit, instalment and final dates by hand, cent rounding 330.00 / 223.33 / 223.33 / 223.35, a property test of 5,000+ combinations always summing to the total, 0% and 100% deposit, final date before booking, supplier deadline warnings, validation, overdue and paid status, totals, persistence, HTML escaping, print page and CSS, JSON save/load, bad file, no console errors, no overflow at 390 px).

**NOT tested**
- Chromium only: not tested in Safari, Firefox or on a phone
- Instalment dates are evenly spaced: no weekends or holiday adjustment
- Currency conversion, card fees and supplier-specific payment rules are not modelled
- No real printing on paper
- Not used with real clients

State: pass
