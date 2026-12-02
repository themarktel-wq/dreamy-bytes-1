# QA: Holiday Rate Card Builder for Walkers and Sitters

Tested:
- Playwright (Chromium): card renders, 3 booking calculator cases checked by hand (flat surcharge, percent surcharge, normal day)
- Revenue impact checked by hand ($710.00 for the example data)
- Edit rules/prices updates card and impact, add custom date, persistence, JSON roundtrip, text version
- Print CSS hides controls and keeps the card; no page-level horizontal overflow at 390 px width

NOT tested:
- Safari/Firefox, real phones
- Copy button in a real browser (headless clipboard is limited; a text fallback box is provided)
- Printing to PDF with real printers

Test script: tests/test_holiday.js (kept outside the product folder)

Deviation from spec: none

State: pass
