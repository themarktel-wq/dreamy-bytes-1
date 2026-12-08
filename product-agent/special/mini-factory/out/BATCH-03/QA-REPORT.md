# QA report

- XLSX structure (Start here sheet, A4 landscape print setup + titles, dropdown/number validation, colour-flag rules, 8+ sample rows, 4+ tips + how-to): 121 checked, problems: 0 []; sheets without dropdown/number validation (text/date-only layouts): 6; without colour-flag rules (no status columns): 7

- XLSX recalculated in LibreOffice: 121 files, 9713 formulas, files with errors: 0 []

- DOCX converted to PDF by LibreOffice: 77/77; native PDFs read: 187; bad: []

- HTML in Chromium (load, click, no console/page errors): html 6 bad 0

- README first/last line + cover (palette, <=900x675): 325 folders, problems: []

- check_unique (type+niche, title similarity, content hash, vault slugs, caps): 325 rows checked, 0 violations

Not tested: opening in real Microsoft Excel/Word; formulas using TODAY() depend on the open date; imports into the Vantix vault.


## Visual inspection (BATCH-03)
- Products rendered and looked at (XLSX main sheet + Dashboard page; DOCX via LibreOffice to PDF to PNG; PDF via pdftoppm; HTML via Chromium): **65 of 325** (every 5th product), 9 montages VIEW-*.png (I looked at VIEW-01, 03, 05, 08 and the others during the first pass; patterns below were found there). viewed.txt lists them:
  - analytics-log-mehndi-artist.xlsx
  - behaviour-chart-academy-coaching-centre-owner.pdf
  - birthday-chart-home-tuition-teacher.pdf
  - brand-guide-1page-kiryana-general-store.docx
  - break-even-calculator-mehndi-artist.xlsx
  - certificate-set-academy-coaching-centre-owner.docx
  - chore-chart-kids-daycare-owner.pdf
  - class-fee-tracker-yoga-instructor.xlsx
  - class-timetable-home-tuition-teacher.pdf
  - cod-reconciliation-daraz-seller.xlsx
  - customer-database-pharmacy-owner.xlsx
  - daily-cleaning-log-frozen-food-seller.docx
  - daily-routine-kids-homemaker.pdf
  - declutter-plan-homemaker.pdf
  - declutter-plan-ramadan-household.pdf
  - delivery-route-log-delivery-rider.xlsx
  - equipment-register-laundry-dry-cleaner.xlsx
  - exam-day-checklist-ecat-nust-entry-aspirant.pdf
  - exam-revision-tracker-fsc-pre-medical-student.xlsx
  - first-week-guide-jewellery-seller.docx
  - flashcard-sheet-fsc-pre-medical-student.pdf
  - formula-cheatsheet-fsc-pre-engineering-student.pdf
  - gradebook-online-quran-tutor.xlsx
  - handover-checklist-frozen-food-seller.docx
  - handover-notes-stationery-book-shop.docx
  - homework-planner-homeschool-learner.pdf
  - household-budget-newlyweds.xlsx
  - income-expense-ledger-hostel-owner.xlsx
  - ingredient-costing-mithai-sweets-shop.xlsx
  - invoice-simple-makeup-artist.xlsx
  - keyboard-shortcuts-fsc-pre-medical-student.pdf
  - lead-tracker-real-estate-agent.xlsx
  - maths-drill-special-education-teacher.pdf
  - medication-reminder-lady-health-worker.pdf
  - message-templates-hardware-shop.docx
  - mistake-notebook-fsc-pre-medical-student.docx
  - networking-tracker-graphic-designer.xlsx
  - opening-closing-jewellery-seller.docx
  - packing-checklist-umrah-hajj-traveller.pdf
  - parts-inventory-solar-installer.xlsx
  - pomodoro-timer-ca-acca-student.html
  - pricing-calculator-kiryana-general-store.xlsx
  - process-cheatsheet-fsc-pre-engineering-student.pdf
  - questions-to-ask-instagram-clothing-seller.pdf
  - race-training-plan-marathon-runner.xlsx
  - recipe-card-home-baker.docx
  - renovation-budget-homemaker.xlsx
  - rent-receipt-landlord-rental-owner.docx
  - safety-reminders-solar-installer.pdf
  - salary-negotiation-prep-interview-candidate.xlsx
  - season-peak-planner-home-chef-tiffin-service.xlsx
  - session-package-tracker-dietitian-nutritionist.xlsx
  - sports-team-roster-cricket-academy-coach.xlsx
  - stock-sheet-mobile-accessories-shop.xlsx
  - study-techniques-ecat-nust-entry-aspirant.pdf
  - study-timetable-fsc-pre-medical-student.pdf
  - time-log-hours-fiverr-seller.xlsx
  - tracing-sheets-home-tuition-teacher.pdf
  - tracing-sheets-special-education-teacher.pdf
  - unit-conversions-property-dealer.pdf
  - vaccination-schedule-parent-of-school-kids.xlsx
  - vocab-tracker-ecat-nust-entry-aspirant.xlsx
  - wastage-log-frozen-food-seller.xlsx
  - weekly-sales-summary-fabric-cloth-merchant.xlsx
  - word-search-maker-home-tuition-teacher.pdf
- Covers: contact-sheet-1..4.png (all 325); the 25 bundle-support covers were viewed as their own montage. Kids covers now have type-specific motifs (tracing pencil+letters, word-search grid+magnifier, certificate rosette, birthday cake, smiley, clock, maths symbols, reading book).
- Review renders are low resolution (45-50 dpi): layout, overflow, charts, colours and sample data checked; fine typography not.

## What this batch is
300 planned products (checklists, health/fitness/meal, kids packs, cheat sheets, study/exam, home, Pakistan business tools) PLUS 25 'bundle-support' products (income/expense ledger, break-even, pricing, udhaar, daily cash book, season planner, time log, invoice, quotation, expense claim) that were needed so thin Pakistan niches (kiryana, hostel, landlord, beauty parlour, AC technician, home chef, freelancers) have 8-9+ relevant files for a starter kit. Total 325.

## Patterns found by looking and fixed in the generator
1. All kids covers used one star motif -> 9 type-specific kids motifs.
2. Hashtag sheet dashboard chart showed all zeros -> chart switched off for that sheet.
3. Client-progress sample "change" was -1 on every row; time log had an awkward 'rate x1000' column; vocabulary sample sentences were nonsense -> fixed.
4. Tips box spilling to a second page (grocery list etc.) -> tighter table padding.
5. Nonsense combos dropped by rules: e.g. lady health worker for opening/closing/feedback forms, real-estate agent for cleaning logs, kids charts for university lecturers/principals, 25-per-niche cap enforced (joint-family household would have been 36).
6. check_unique title rule fixed to compare type names within the same niche (it falsely flagged FSc Pre-Eng vs Pre-Med).

## Content notes (honest)
- Cheat sheets contain real reference facts (Excel shortcuts, formulas, unit conversions incl. marla/kanal/maund/tola). Land measures are marked approximate (the marla differs by region); please spot-check before selling.
- Health products are logs/organisers and say so ("non-medical", "follow your protocols"); no clinical advice.
- Sample numbers, names and prices are invented examples.

## Not tested
Real Microsoft Excel/Word (LibreOffice only); ~80% of products not individually viewed (they share sampled layouts and passed automated checks); the facts in cheat sheets were not independently verified against official sources; not imported into the Vantix vault; HTML tools Chromium only.
