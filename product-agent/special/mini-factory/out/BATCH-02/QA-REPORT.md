# QA report

- XLSX structure (Start here sheet, A4 landscape print setup + titles, dropdown/number validation, colour-flag rules, 8+ sample rows, 4+ tips + how-to): 143 checked, problems: 0 []; sheets without dropdown/number validation (text/date-only layouts): 4; without colour-flag rules (no status columns): 3

- XLSX recalculated in LibreOffice: 143 files, 9114 formulas, files with errors: 0 []

- DOCX converted to PDF by LibreOffice: 71/71; native PDFs read: 75; bad: []

- HTML in Chromium (load, click, no console/page errors): html 6 bad 0

- README first/last line + cover (palette, <=900x675): 237 folders, problems: []

- check_unique (type+niche, title similarity, content hash, vault slugs, caps): 237 rows checked, 0 violations

Not tested: opening in real Microsoft Excel/Word; formulas using TODAY() depend on the open date; imports into the Vantix vault.


## Visual inspection (BATCH-02)
- Products rendered and looked at (XLSX/DOCX via LibreOffice to PDF to PNG, PDF via pdftoppm, HTML via Chromium): **48 of 237** (every 5th product for BATCH-02, every 3rd for the v2 upgrades). Montages: VIEW-*.png. Files viewed are listed in viewed.txt:
  - analytics-log-jewellery-seller.xlsx
  - assignment-tracker-nursing-student.xlsx
  - brand-guide-1page-chai-juice-stall.docx
  - bridal-appointment-sheet-makeup-artist.docx
  - catering-quantity-couple-planning-wedding.xlsx
  - class-fee-tracker-football-coach.xlsx
  - cod-reconciliation-fabric-cloth-merchant.xlsx
  - committee-tracker-hostel-student.xlsx
  - content-calendar-30-construction-contractor.xlsx
  - customer-database-chai-juice-stall.xlsx
  - daily-cash-book-truck-transport-owner.xlsx
  - eid-planner-working-mother.xlsx
  - emergency-contacts-parent-of-school-kids.docx
  - event-run-sheet-dj-sound-hire.docx
  - family-calendar-working-mother.pdf
  - flashcard-sheet-mdcat-aspirant.pdf
  - gift-register-joint-family-household.xlsx
  - govt-job-prep-government-job-aspirant.xlsx
  - handover-checklist-mithai-sweets-shop.docx
  - home-maintenance-landlord-rental-owner.xlsx
  - household-budget-ramadan-household.xlsx
  - invoice-simple-courier-agent.xlsx
  - job-card-auto-workshop.docx
  - launch-content-plan-frozen-food-seller.xlsx
  - maintenance-schedule-car-rental-owner.xlsx
  - membership-tracker-cricket-academy-coach.xlsx
  - mistake-notebook-css-aspirant.docx
  - networking-tracker-fresh-graduate.xlsx
  - occupancy-sheet-landlord-rental-owner.xlsx
  - party-planner-event-decorator.docx
  - past-paper-log-school-student-matric.xlsx
  - post-idea-bank-packers-and-movers.docx
  - quotation-estimate-auto-workshop.xlsx
  - reels-script-planner-blogger.docx
  - rent-receipt-property-dealer.docx
  - returns-log-jewellery-seller.xlsx
  - salary-negotiation-prep-gulf-job-applicant.xlsx
  - scholarship-tracker-computer-science-student.xlsx
  - seating-plan-corporate-event-organiser.xlsx
  - service-menu-mehndi-artist.docx
  - sop-template-car-rental-owner.docx
  - stock-sheet-mobile-accessories-shop.xlsx
  - study-timetable-law-student.pdf
  - tenant-record-property-dealer.xlsx
  - tool-checkout-landlord-rental-owner.xlsx
  - utility-bill-tracker-hostel-owner.xlsx
  - weekly-planner-gulf-expat-sending-money-home.docx
  - weekly-timetable-kids-parent-of-school-kids.pdf
- Every cover was looked at on the 3 contact sheets (contact-sheet-*.png).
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
