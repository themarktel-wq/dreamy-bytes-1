# QA report: Sell-Through and Markdown Planner

Result: PASS (delivered)

## What was tested
- 50 automated checks (Playwright + Chromium): 5 hand-computed lots (sell-through 50% and 10%, weekly rate 2.3333, sell-out date 2027-01-01, ladder 10% and 20% steps, floor clamp 9.60 on cost 8 with 20% floor, zero-sales lot, sold-out lot), totals (cash tied up 242.00, recovery 411.60, 2 stuck, 3 markdowns due), ladder by day (0/29/30/44/45/60/90), "already marked down" and "at floor and stuck" actions, day-0 lot, CSV export and quoted-comma import
- UI: sample data, +1 sold, Apply price, markdown list, settings save, reload persistence
- No horizontal overflow at 390px on all 3 tabs; no console errors; no undefined/NaN text

## What was NOT tested
- Safari, Firefox, real phones, printing on a real printer
- Hundreds of lots; CSV import through the file picker UI (import logic is tested)
- Whether the default ladder suits any shop: the steps are examples to edit
- Sales rate assumes constant sales since delivery (seasonality is not modelled)

Test command: `node tools/tests/d20261203_markdown_planner.test.js <html>`
