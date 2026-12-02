# QA report: Honey Label and Lot Record Pack

Result: PASS (delivered)

## What was tested
- Built with python-docx and rendered to PDF with LibreOffice: 8 pages, no overflow onto extra pages (one overflow on the worksheet page was found and fixed)
- Viewed rendered pages as images: label grids, conversion table and lot log fit on the page
- Conversion check: all 10 sizes in the table (4, 6, 8, 12, 16, 20, 24, 32, 48, 80 oz) recomputed independently with Decimal arithmetic (1 oz = 28.3495 g, rounded to whole grams after conversion): all match; the 8, 12 and 16 oz label lines match the table (227 g, 340 g, 454 g)

## What was NOT tested
- Not printed on paper or on real label stock; the grids are generic and not matched to any label brand
- Not opened in Microsoft Word or Google Docs (only LibreOffice render)
- No regulation text is quoted. Where the net weight must sit on the label, type size and rounding rules differ by state (plan evidence B7, confidence medium); the pack only asks the user to check with their state
- Evidence for the niche is medium; no buyer feedback exists
Test: `tools/docs/d20261203_honey_label_pack.py`
