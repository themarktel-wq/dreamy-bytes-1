# QA report: Dispatch Fee Compare (d20261203-A07)
Date: 2026-12-03. Everything under Tested was actually run.

## Tested
- Unit tests (`qa/test.js`, Node): 34 assertions, 0 failed. Hand-calculated: 8% of 6,000 = 480 vs flat 350 + tech 50 = 400; crossover (350+50)/0.08 = 5,000 and equal cost there; cheapest plan above and below it; 7% + 50 tech at 5,000 = 400 = a real 8%; setup fee counted once over the horizon (and spread weekly for crossover: 4% + 600 setup over 12 weeks crosses 5% at 5,000); a plan that is never cheaper gives no crossover; identical plans; crossover beyond the checked range not reported; minimum fee behaviour (applies, tech added on top, removes a naive crossover, crossover with a non-binding minimum 3,333.33); blank, negative and zero inputs without NaN or divide by zero; the three-plan comparison table; all three pairs crossing at 5,000; best plan per scenario; dispatcher needs (5 trucks x 6,000 gross, 3,000 target = about 2.31%, flat per truck per week, costs added); summary text; CSV guard and quoting.
- Browser run (`qa/ui.js`, Playwright Chromium, 390 px): 17 checks, no page errors: empty state; weekly 480 and 400 at 6,000; crossover 5,000; scenarios; cheapest row highlighted; the example loads 4 plans and the add button stops at 4; hidden fees flagged red; at 5,000 both plans cost 400; dispatcher percent 2.31%; zero trucks handled; remove plan; persistence after reload; HTML escaped; no horizontal overflow; printable summary text.

## Not tested
- Safari/Firefox, real phones, actual printing (print CSS only), the CSV download click.
- Whether the example figures match any real dispatcher's terms (they are low-confidence public-page illustrations). Percent plans with tiered rates are not modelled.
- No market testing; evidence confidence is low.

Result: PASS (shippable, evidence low).
