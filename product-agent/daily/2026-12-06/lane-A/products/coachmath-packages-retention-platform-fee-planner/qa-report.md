# QA report: CoachMath (d20261206-A11)
Date: 2026-12-06. Everything under Tested was actually run.

## Tested
- Unit tests (`qa/test.js`, Node): 35 assertions, 0 failed. Hand-calculated: 20 clients x 120 on a platform of 69 + 2.9% gives platform cost 138.60 and profit 2,261.40, 20 coaching hours a month (4.62 a week); tool costs; zero clients; LTV 120 x 6 x (1 - 2.9%) = 699.12, no months gives 0, transaction % capped; months from churn (10% = 10 months, 25% = 4); no guess when neither is entered; a 12-week program of 600 as a monthly figure; crossover of a 5-per-client plan and a 69 flat plan at 13.8 clients (cheaper side checked at 13 and 14); same-slope and two-flat plans never cross; crossover beyond the range not reported; cheapest plan; capacity (10 h/week = 43 clients at 4 x 15 minutes); table and CSV; blank inputs without NaN.
- Browser run (`qa/ui.js`, Playwright Chromium, 390 px): 14 checks, no page errors: empty state without NaN or a guessed LTV; the package example gives 2,400 / 138.60 / 2,261.40; LTV 699.12; capacity 43; cheapest table and crossover list; maximum 4 options; churn 20% gives 5 months; program of 600 over 12 weeks gives 216.67 a month; persistence after reload; no page-level horizontal scroll (wide tables scroll inside their card).

## Not tested
- Safari/Firefox, real phones, printing (print CSS only), the CSV download click.
- Whether any platform price is current: the examples are placeholders from research pages and must be verified. Tiered or annual-discount pricing and seat limits are not modelled.
- No market testing; evidence confidence is low to medium.

Result: PASS (shippable, evidence low-medium).
