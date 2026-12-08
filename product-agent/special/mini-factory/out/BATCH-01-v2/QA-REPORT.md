# QA report

- XLSX structure (Start here sheet, A4 landscape print setup + titles, dropdown/number validation, colour-flag rules, 8+ sample rows, 4+ tips + how-to): 22 checked, problems: 0 []; sheets without dropdown/number validation (text/date-only layouts): 0; without colour-flag rules (no status columns): 0

- XLSX recalculated in LibreOffice: 22 files, 2231 formulas, files with errors: 0 []

- DOCX converted to PDF by LibreOffice: 8/8; native PDFs read: 6; bad: []

- README first/last line + cover (palette, <=900x675): 30 folders, problems: []

- check_unique (type+niche, title similarity, content hash, vault slugs, caps): 30 rows checked, 0 violations

Not tested: opening in real Microsoft Excel/Word; formulas using TODAY() depend on the open date; imports into the Vantix vault.


## Visual inspection (BATCH-01-v2)
- Products rendered and looked at (XLSX: main sheet + Dashboard page; DOCX via LibreOffice to PDF to PNG; PDF via pdftoppm; HTML via Chromium): **10 of 30** (every 3th product). Montages: VIEW-*.png; files in viewed.txt:
  - assignment-tracker-hostel-student.xlsx
  - class-fee-tracker-hostel-owner.xlsx
  - content-calendar-30-marquee-banquet-owner.xlsx
  - eid-planner-newlyweds.xlsx
  - function-timeline-corporate-event-organiser.docx
  - job-application-tracker-fresh-graduate.xlsx
  - membership-tracker-beauty-parlour.xlsx
  - past-paper-log-css-aspirant.xlsx
  - service-menu-marquee-banquet-owner.docx
  - utility-bill-tracker-joint-family-household.xlsx
- Every cover looked at on the 1 contact sheets (contact-sheet-*.png), twice for BATCH-02 (before and after the icon-overlap fix).
- Review renders are low resolution (45-50 dpi): layout, overflow, wrapping, charts, colours and sample data checked; fine typography not.

## Patterns found by looking and fixed in the generator
1. Icons unreadable, then overlapping the audience pill on 3-line titles -> icon size now scales to the free space under the title.
2. DOCX/PDF tips box pushed a few lines onto a second page -> tighter spacing, single page now for the sampled docs.
3. Stray wrapped underscore lines; truncated invoice labels; negative sample stock; +677% sample bill changes; hashtags cut mid-word; wrong how-to cell (all fixed earlier).
4. Meaningless charts (salary Rs mixed with 1-5 scores, interval days) -> value chart switched off for those sheets (KPI cards only).
5. Nonsense combinations removed by rules (and 12 weaker ones dropped by hand: e.g. opening checklist for property dealers, complaint log for rickshaw drivers, habit tracker for school-van drivers).

## What 'premium' means here (checked automatically for every XLSX)
Four sheets minimum: Start here (how-to, 5 tips, as-of date cell), main sheet (8+ sample rows, dropdown + number validation, red/amber/green flags, totals, A4 landscape print setup), Dashboard (KPI cards + pie/bar charts, all formulas), plus Summary sheets where relevant. DOCX/PDF: A4, coloured title banner, how-to, tick boxes/tables, tips box, footer.

## Not tested
Opening in real Microsoft Excel/Word (only LibreOffice; charts render in LibreOffice, Excel may style them slightly differently); about 80 percent of products not individually looked at (they share the sampled layouts and passed automated checks); not imported into the Vantix vault; HTML tools tested in Chromium only.
