# QA report: CareRate (d20261206-A10)
Date: 2026-12-06. Everything under Tested was actually run.

## Tested
- Unit tests (`qa/test.js`, Node): 30 assertions, 0 failed. Hand-calculated: wage 18 with 20% burden = 3.60; mileage 4 per 4-hour shift = 1.00 per hour; overhead 6,000 / 1,200 hours = 5.00; loaded cost 18 + 3.6 + 0.5 + 1 + 0.4 + 5 = 28.50; rate at 30% margin = 28.50 / 0.7 = 40.71; margin at a 38 rate = 25%; at cost = 0%; below cost negative; 100% and negative target margins rejected; 2-hour shift with 4-hour minimum at 38: revenue 152, cost 69, margin 54.61%, 76 per hour worked; paying the caregiver the minimum: cost 114, margin 25%; a 6-hour shift bills actual hours (margin 25.88%); weekend with 25% pay premium and 20% uplift: loaded 33.90, rate 45.60, margin 25.66%; wage table rows; blank, negative and zero-divisor inputs (warnings, no NaN); rate sheet text; CSV guard.
- Browser run (`qa/ui.js`, Playwright Chromium, 390 px): 18 checks, no page errors: empty state without NaN; example numbers give 28.50, 40.71, 25.0% margin and 9.50 profit per hour; "current rate below target" message; shift minimum results; paying the minimum changes margin to 25.0%; weekend margin; invalid margin and zero shift hours warned; persistence after reload; no horizontal overflow; clear.

## Not tested
- Safari/Firefox, real phones, actual printing (print CSS only), the CSV download click.
- Whether payroll burden, insurance or overhead assumptions fit any agency or state: all are user inputs. Overtime and multi-caregiver shifts are not modelled.
- No market testing; evidence confidence is low.

Result: PASS (shippable, evidence low).
