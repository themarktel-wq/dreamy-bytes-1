# QA report: Flock Age and Replacement Planner

Result: PASS (delivered)

## What was tested
- 39 automated checks (Playwright + Chromium): two cohorts with hand-computed values (cohort A month 0 = 4.375 doz/wk, month 6 = 4.083; cohort B month 6 = 3.500), curve interpolation and clamping, 50% yearly mortality halves hens in 12 months, point-of-lay switch at month 3 for a 70-day-old cohort, net per hen per month ($5.58), review flag, current-lay-rate scaling, order date (today minus 23 weeks) and pullet count, no-shortfall case, CSV rows and header
- Chart canvas renders (orange line pixels found); settings save; reload persistence
- No horizontal overflow at 390px on all 4 tabs; no console errors; no undefined/NaN text

## What was NOT tested
- Safari, Firefox, real phones, printing
- Biology: default lay rates are labelled examples only and were not validated against any flock data
- Mixed breeds with very different curves (one shared curve is used, scaled per cohort by current rate)
- JSON backup restore through the file picker (backup download only)

Test command: `node tools/tests/d20261203_flock_planner.test.js <html>`
