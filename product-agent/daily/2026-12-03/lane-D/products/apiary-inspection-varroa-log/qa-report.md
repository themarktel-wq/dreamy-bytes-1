# QA report: Apiary Inspection and Varroa Log

Result: PASS (delivered)

## What was tested
- 29 automated checks (Playwright + Chromium): 3 hives with hand-computed results 3/300 = 1.0, 5/250 = 2.0, 2/300 = 0.6667 mites per 100 bees, zero or negative samples rejected, seasonal thresholds, boundary at-or-above flags, treatment efficacy (3.0 to 0.5 = 83.33%), missing after-count gives no efficacy, timeline order, CSV rows, inspection saved through the chips UI, varroa saved through the form
- No horizontal overflow at 390px on all 6 tabs; offline reload with persisted data; no console errors

## What was NOT tested
- Safari, Firefox, real phones in the field (glare, gloves), photo attachments (not offered)
- Alcohol-wash and sugar-roll technique is the user's responsibility; the tool only does arithmetic and applies thresholds the user can change
- Not veterinary or treatment advice
- JSON restore through the file picker

Test command: `node tools/tests/d20261203_apiary_log.test.js <html>`
