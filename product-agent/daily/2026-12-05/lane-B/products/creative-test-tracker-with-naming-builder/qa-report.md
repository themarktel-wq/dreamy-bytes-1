# QA: Creative Test Tracker with Naming Builder

Tested (Playwright, Chromium, 30 checks, all pass), with sample values computed by hand first:
- Test 1: CPA 120/8 = 15.00, ROAS 560/120 = 4.67, hook rate 28.0%, CTR 1.50%, verdict win, green
- Test 2: CPA 30.00 is red (limit 24.00), verdict lose; Test 3: spend 25 below minimum 40 gives inconclusive with a below-minimum flag; Test 4: ROAS 3.50 against target 3 is a win
- Running and planned tests show no verdict; closing a running test (spend 150, ROAS 0.87) gives lose
- Naming builder output, no start date gives "tbd", editable template
- Locking: target, metric and hypothesis are disabled once started, the code also refuses a locked change, results stay editable; starting needs a hypothesis, target, start date and minimum spend; the minimum-spend suggestion is 2 x target
- Winners library, learnings by variable, per-client totals; CSV header and computed columns; JSON export and import; copy name; add test; persistence; no horizontal overflow at 390px wide
- Test expectations were corrected twice during testing (my hand arithmetic); the product code did not change for those

NOT tested:
- Real campaign data, platform exports, significance testing
- Firefox, Safari, mobile browsers; real clipboard

Test script: daily/2026-12-05/lane-B/tests/test_creativetest.js (kept outside the product folder)
Deviation from spec: verdicts are decided when you close a test; there is no manual verdict override

State: pass
