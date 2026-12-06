# QA: Rx Completeness Gate and Remake Log

Tested (Playwright, Chromium, 33 checks pass):
- Reports on the example data against hand calculation: 10 cases, 3 remakes, 30 per 100 overall, 20.0 / 66.7 / 0 by dentist, $300 extra cost, average completeness 95% for one account
- Intake gate: 100% when all ticked, 83.3% with two of 12 missing, optional items excluded, 76.9% when an item is made required; message goes to the right contact and lists the missing items
- Bug found and fixed in QA: saved intake cases stored empty missing items and completeness was recalculated against later rule changes; it is now saved at intake time
- Save case, add account, add required item, add remake and cause, delete, CSV exports, persistence, reset, print view

NOT tested:
- Safari/Firefox, real phones
- Large data sets (hundreds of rows)
- Real business data; all starting data is a made-up example

State: pass
