# QUALITY-NOTES (Pakistan set: 1,829 products + 87 bundles)

Short, honest list of what is strong and what is weak. Roman Urdu summary at the end.

## What was tested
- Every XLSX recalculated in LibreOffice: 0 error cells (#REF!, #NAME?, etc.). Every DOCX converted to PDF; every PDF opens.
- README feature claims checked by script against the files (value_check). Unique (type, niche), title-similarity, content-hash and vault-slug checks: 0 violations.
- Visual QA: 1 in 3 to 1 in 5 products rendered at 110 dpi and looked at on contact sheets. NOT every product was viewed.

## NOT tested
- Real Microsoft Excel and real Google Sheets (only LibreOffice + openpyxl). Formulas are plain (SUM, IF, VLOOKUP, EDATE, PMT, FV, COUNTIF) so they should work, but it is unproven.
- No native-speaker edit of English/Urdu wording. Urdu second-line headings cover only about 16 common words, only in v3 products.
- Prices (Rs 79 to 399, bundles Rs 799 to 2,499) are assumptions at Rs 280/USD, not market-tested.

## Versions (which file set a buyer gets)
- 771 older products (batches 1-3) were rebuilt with the full value layer in UPGRADE-PACK-2, 115 in UPGRADE-PACK and 22 in BATCH-01-v2: same slugs, +Rs 50/100 where an XLSX/doc gained a worked example, help sheet, usage guide, low-ink PDF. These replace the originals.
- About 17 older products failed the value check in the upgrade and stay at v1 (habit-30day, tool-checkout and similar): they have no worked example or usage guide.
- BUNDLES-01 (69) contains the old (v1/v2) member files as of build time, not the upgraded ones. Rebuild bundles from upgraded files before selling them as "premium".
- BATCH-04, 05, 06 (904 products) are v3 from the start.

## Known weak spots
- Same type across many niches shares structure; niches differ in vocabulary, categories, sample data and tips (by design, capped at 12 per type). A buyer who buys several niches of one type will see the similarity.
- Sample dates are fixed (Nov-Dec 2026). TODAY()-based flags (days left, overdue) will look old after those dates; v3 products have an as-of date cell on the Start sheet, older v1 ones do not.
- 6 older complaint-log sheets show a "closed before opened" sample row (negative days). Fixed in the generator, not in those 6 old files (they were rebuilt in UPGRADE-PACK-2 if the check passed).
- Some dashboards chart a list column that is not very informative (e.g. "first entries" bars). Fine as a visual, weak as analysis.
- VIEW-05.png of BATCH-05 still shows one product that was later dropped.
- Tax, zakat, loan, net-metering and medical sheets are templates / calculators only, not advice; zakat nisab and loan rates are placeholders the buyer must type.
- 4 kids' printables were removed from niches where they made no sense; similar odd pairings may still exist in older batches (visual review was sampled).

## Roman Urdu khulasa
Sab files LibreOffice mein test hui, Excel/Google Sheets mein asal test nahi hua. Purane 771 products ab upgrade pack mein hain (worked example + usage guide). Bundles-01 mein purani files hain, bechne se pehle dobara banana behtar hai. Prices andaze hain.
