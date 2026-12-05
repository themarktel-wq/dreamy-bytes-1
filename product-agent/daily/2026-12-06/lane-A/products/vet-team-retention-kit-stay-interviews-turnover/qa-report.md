# QA report: Vet Team Retention Kit (d20261206-A05)
Date: 2026-12-06. Everything under Tested was actually run.

## Tested
- Unit tests (`qa/test.js`, Node): 37 assertions, 0 failed. Month arithmetic with end-of-month clamping (31 Aug + 6 months = 28 Feb, leap year, year boundaries, backwards); latest interview wins; next due from last interview or start date; no due date for people who left; due statuses (overdue, due soon, ok, due today, configurable window); a 10-person fixture: headcount a year ago 7 and now 6, 3 separations (one person who left just before the window is excluded) over an average of 6.5 = 46.15% turnover; leave dates on the window edges; no staff gives no rate; cost per departure 4,000 + 20 x 18 + 4 x 800 = 7,560 and annual 22,680; blank and negative costs; trend dates and retention (53.85%); open actions sorted with overdue and undated handled; onboarding dates from the start date; CSV guard and quoting.
- Browser run (`qa/ui.js`, Playwright Chromium, 390 px): 17 checks, no page errors: empty state without NaN; sample data shows 46.15% and average headcount 6.5, cost 7,560 and 22,680, the trend table; schedule sorted by due date with overdue and due-soon flags; recording an interview updates the schedule and creates an action; overdue sample action flagged; onboarding dates for a new starter; editable checklist; marking someone as left updates turnover; persistence after reload; no horizontal overflow.

## Not tested
- Safari/Firefox, real phones, printing (print CSS only), the CSV download click.
- Large teams (hundreds of people) and multi-user use (data is per browser).
- Whether the turnover method matches any specific benchmark: it is the simple separations / average headcount calculation. No market testing; evidence confidence is low.

Result: PASS (shippable, evidence low).
