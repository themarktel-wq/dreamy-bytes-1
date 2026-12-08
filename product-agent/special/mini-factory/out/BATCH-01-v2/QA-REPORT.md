# QA report

- XLSX structure (Start here sheet, A4 landscape print setup + titles, dropdown/number validation, colour-flag rules, 8+ sample rows, 4+ tips + how-to): 22 checked, problems: 0 []; sheets without dropdown/number validation (text/date-only layouts): 0; without colour-flag rules (no status columns): 0

- XLSX recalculated in LibreOffice: 22 files, 1781 formulas, files with errors: 0 []

- DOCX converted to PDF by LibreOffice: 8/8; native PDFs read: 6; bad: []

- README first/last line + cover (palette, <=900x675): 30 folders, problems: []

- check_unique (type+niche, title similarity, content hash, vault slugs, caps): 30 rows checked, 0 violations

Not tested: opening in real Microsoft Excel/Word; formulas using TODAY() depend on the open date; imports into the Vantix vault.


## Visual inspection (BATCH-01-v2)
- Products rendered and looked at (XLSX/DOCX via LibreOffice to PDF to PNG, PDF via pdftoppm, HTML via Chromium): **10 of 30** (every 5th product for BATCH-02, every 3rd for the v2 upgrades). Montages: VIEW-*.png. Files viewed are listed in viewed.txt:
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
- Every cover was looked at on the 1 contact sheets (contact-sheet-*.png).
- Resolution of the review renders is low (45 dpi): layout, overflow, wrapping, colours and sample data were checked; fine typography was not.

## Patterns found by looking, and fixed in the generator (not only single files)
1. Cover icons were far too small and unreadable at thumbnail size -> redrawn at 5x size, per-category motif (calendar, clipboard, house, rings+bunting, star+crayons for kids, funnel, boxes, etc.).
2. Underscore "lines" in DOCX/PDF wrapped and left a stray dash line -> shorter lines.
3. Invoice/quotation labels truncated in a narrow column -> label column moved.
4. Stock sheet sample data produced negative stock; utility-bill sample showed +677% changes -> realistic sample values.
5. Nonsense combinations seen on covers/titles (wedding budget for DJs, kids sheets for Hajj travellers, study timetable for scholarship applicants, content planners for rickshaw drivers, maintenance sheets for makeup artists) -> excluded by niche rules.
6. Hashtag tags were cut mid-word -> generated from the full niche name.
7. Catering sheet how-to pointed to the wrong cell -> fixed.

## Quality bar in this version (checked automatically for every XLSX)
Start-here sheet with how-to + 5 tips; an explicit as-of date cell (formulas never read TODAY() directly: they read that cell, which defaults to =TODAY() and can be overwritten); 8+ sample rows; dropdown + number validation; colour flags (red/amber/green) on status columns; A4 landscape fit-to-width print setup with repeating header and page footer; DOCX = A4 with footer, PDF = A4 with footer and page number.

## Not tested
Opening in real Microsoft Excel/Word (only LibreOffice); mobile Excel; about 80 percent of the products were not looked at individually (they share the 48 sampled layouts and passed automated checks); not imported into the Vantix vault; HTML tools tested only in Chromium.
