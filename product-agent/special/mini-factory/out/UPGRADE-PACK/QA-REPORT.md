# QA report: UPGRADE-PACK (115 products, SAME slugs as batches 1-3)

## What changed (value-adds, verified by script)
- XLSX (101): new **Worked example** sheet (same table filled in + reading guide + live totals), new **Help** sheet (start-fresh steps, common mistakes, 6-question FAQ, related files for the same audience, Google Sheets note), Dashboard made printable on one page with 'Prepared by / For / Date' lines, Start-here now lists the sheets and the exact reset steps, **Urdu second-line headings** on key columns (only 16 high-confidence words: Date, Name, Phone, Notes, Customer, Amount, Total, Price, Qty, Description, Paid, Receipt, Payment, Credit given (udhaar), Address, Item), dashboard breakdown/chart choices improved (money columns first, no day/month columns).
- DOCX/PDF (14): 1-page quick-start at the front, blank printable pages, **filled-in example page**, **low-ink black-and-white PDF**, editable Word file, A4.
- Every product: 1-page **USAGE-GUIDE.pdf**; README 'What you get' lists 5-9 concrete features.
- Wedding/event products built for family niches (joint family, newlyweds, couples) had household categories by mistake (e.g. groceries in a wedding budget): fixed and rebuilt; 15 extra products added for that reason.
- Prices: +Rs 100 for spreadsheets, +Rs 50 for documents (total +Rs 10800 across the pack); old/new in UPGRADED.csv.

## Verification
- value_check.py: 115 products, every feature claimed in README checked against the files (sheet exists, chart count, sample rows, Urdu headers, print setup, file exists, PDF page count): see VALUE-CHECK.txt, problems 0.
- LibreOffice recalculation of all XLSX: 0 error cells; structure check 0 problems; PDFs/DOCX open; README/cover checks and check_unique pass.
- Visual: 29 of 115 products rendered at 110 dpi (every 4th), in 10 montages; I looked at about 6 of the 10 montages in detail plus a separate doc test (quick-start, example, low-ink, USAGE-GUIDE); all 115 covers on contact sheets (covers unchanged from batches 1-3). Files: assignment-tracker-bba-mba-student.xlsx, attendance-register-cricket-academy-coach.xlsx, break-even-calculator-courier-agent.xlsx, class-fee-tracker-cricket-academy-coach.xlsx, cod-reconciliation-frozen-food-seller.xlsx, customer-database-chai-juice-stall.xlsx ...
- Patterns found by looking and fixed: attendance dashboard charted day column '1'; ingredient chart used quantities instead of cost; Start-here date cell printed on its own page; dashboard split over two pages (now 1 page); month columns used as dashboard breakdown; dangling 'Tips' heading on example page.

## Not tested / limits
- Real Microsoft Excel and a real Google Sheets upload were NOT tested (LibreOffice only); charts may look slightly different. Urdu headings are shown correctly in LibreOffice rendering but not checked in Excel; only 16 words used on purpose.
- Low-ink PDFs checked on a few examples only. The 'filled example' for documents is generated from the form (sample names/amounts by field type), good for most forms but not hand-written per product.
- Only 29 of 115 products looked at; the rest rely on the script checks.
- Not imported into the Vantix vault.
