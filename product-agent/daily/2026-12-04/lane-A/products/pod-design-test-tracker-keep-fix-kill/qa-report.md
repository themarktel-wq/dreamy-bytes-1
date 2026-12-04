# QA report: POD Design Test Tracker (d20261204-A08)
Generator: `tools/sheets/d20261204a/pod_tracker.py`.

**Recalculation:** opened and recalculated headless in LibreOffice: 1,464 formulas, 0 error values. Every Listings row (profit, profit per view, conversion, age, verdict), all Themes rows, the Weekly top 10 and bottom 10 (including a deliberate tie on 24.30 profit) and the verdict counts (Keep 6, Fix 2, Kill 10, Wait 7) matched an independent Python model with 0 mismatches. Edge workbooks (3 listings with different thresholds, empty sheet, zero-view listing) also passed with 0 errors and 0 mismatches.

**Visual:** PDF rendering of Listings and Weekly viewed; an unreadable "###" helper column was found and hidden.

**Not tested:** opening in real Microsoft Excel or Google Sheets (only LibreOffice); data validation and conditional-format appearance in those apps; real seller data. The thresholds are examples, not benchmarks. Plan confidence for this product was low.
