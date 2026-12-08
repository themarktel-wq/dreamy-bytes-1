# QA report

- XLSX structure (Start here sheet, A4 landscape print setup + titles, dropdown/number validation, colour-flag rules, 8+ sample rows, 4+ tips + how-to): 177 checked, problems: 0 []; sheets without dropdown/number validation (text/date-only layouts): 5; without colour-flag rules (no status columns): 3

- XLSX recalculated in LibreOffice: 177 files, 15197 formulas, files with errors: 0 []

- DOCX converted to PDF by LibreOffice: 93/93; native PDFs read: 100; bad: []

- HTML in Chromium (load, click, no console/page errors): html 7 bad 0

- README first/last line + cover (palette, <=900x675): 300 folders, problems: []

- check_unique (type+niche, title similarity, content hash, vault slugs, caps): 300 rows checked, 0 violations

Not tested: opening in real Microsoft Excel/Word; formulas using TODAY() depend on the open date; imports into the Vantix vault.


## Visual inspection (BATCH-02)
- Products rendered and looked at (XLSX: main sheet + Dashboard page; DOCX via LibreOffice to PDF to PNG; PDF via pdftoppm; HTML via Chromium): **60 of 300** (every 5th product). Montages: VIEW-*.png; files in viewed.txt:
  - analytics-log-chai-juice-stall.xlsx
  - assignment-tracker-nursing-student.xlsx
  - booking-form-event-dj-sound-hire.docx
  - bridal-appointment-sheet-event-decorator.docx
  - caption-templates-packers-and-movers.docx
  - catering-quantity-home-chef-tiffin-service.xlsx
  - class-fee-tracker-dietitian-nutritionist.xlsx
  - client-progress-sheet-dietitian-nutritionist.xlsx
  - cod-reconciliation-jewellery-seller.xlsx
  - committee-tracker-beauty-parlour.xlsx
  - complaint-log-courier-agent.xlsx
  - cover-letter-frame-fresh-graduate.docx
  - customer-database-makeup-artist.xlsx
  - daily-cash-book-school-van-driver.xlsx
  - eid-planner-homemaker.xlsx
  - emergency-contacts-landlord-rental-owner.docx
  - emergency-contacts-ramadan-household.docx
  - exam-revision-tracker-ielts-candidate.xlsx
  - feedback-form-construction-contractor.docx
  - flashcard-sheet-mdcat-aspirant.pdf
  - gift-register-eid-planner.xlsx
  - goal-90day-truck-transport-owner.docx
  - gulf-job-docs-carpenter.xlsx
  - handover-checklist-property-dealer.docx
  - home-maintenance-landlord-rental-owner.xlsx
  - household-budget-joint-family-household.xlsx
  - interview-prep-career-changer.docx
  - invoice-simple-solar-installer.xlsx
  - job-card-auto-workshop.docx
  - launch-content-plan-hardware-shop.xlsx
  - lead-tracker-solar-installer.xlsx
  - maths-drill-parent-of-school-kids.pdf
  - membership-tracker-laundry-dry-cleaner.xlsx
  - mistake-notebook-css-aspirant.docx
  - monthly-budget-truck-transport-owner.xlsx
  - occupancy-sheet-guest-house-hotel.xlsx
  - order-tracker-fabric-cloth-merchant.xlsx
  - party-planner-event-decorator.docx
  - past-paper-log-ielts-candidate.xlsx
  - pomodoro-timer-hostel-student.html
  - pricing-factors-daraz-seller.pdf
  - quotation-estimate-construction-contractor.xlsx
  - reels-script-planner-blogger.docx
  - rent-receipt-hostel-owner.docx
  - resume-sections-intern.docx
  - reward-chart-homemaker.pdf
  - salary-negotiation-prep-gulf-job-applicant.xlsx
  - sales-log-commission-travel-agent.xlsx
  - season-peak-planner-rickshaw-driver.xlsx
  - seating-plan-marquee-banquet-owner.xlsx
  - service-menu-solar-installer.docx
  - sop-template-car-rental-owner.docx
  - staff-leave-tracker-laundry-dry-cleaner.xlsx
  - stock-sheet-jewellery-seller.xlsx
  - syllabus-tracker-ca-acca-student.xlsx
  - tenant-record-property-dealer.xlsx
  - tool-checkout-home-cleaning-service.xlsx
  - udhaar-ledger-hardware-shop.xlsx
  - utility-bill-tracker-parent-of-school-kids.xlsx
  - weekly-sales-summary-makeup-artist.xlsx
- Every cover looked at on the 3 contact sheets (contact-sheet-*.png), twice for BATCH-02 (before and after the icon-overlap fix).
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
