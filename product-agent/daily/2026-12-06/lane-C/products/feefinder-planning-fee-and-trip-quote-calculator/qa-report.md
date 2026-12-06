# QA: FeeFinder: Planning Fee and Trip Quote Calculator

**Tested**
- Playwright (Chromium) suite tools/tests/d20261206_feefinder.test.js: 27 checks pass (no-fee, flat, percent, hourly and recommended results computed by hand, credit toggle maths, non-commissionable part, commission-alone case, unreachable target, validation, client wording variants, currency, copy button, persistence, a property test that a reachable recommended fee gives exactly the target rate, no console errors, no overflow at 390 px).

**NOT tested**
- Chromium only: not tested in Safari, Firefox or on a phone
- The fee survey figures shown as context are secondary citations and were not verified; they are not used in any calculation
- Supplier payment timing, host agency splits, refunds and taxes are not modelled
- Assumption: a fee credited toward the trip reduces the commissionable amount by the fee (shown on screen) which may not match every supplier
- Not tested with real advisors

State: pass
