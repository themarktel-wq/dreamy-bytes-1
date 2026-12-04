# QA report: Component Stock and Piece Cost Sheet

Result: PASS (delivered)

## What was tested
- Recalculated in LibreOffice headless and compared against an independent Python calculation built from the input cells: 5,286 checks, 0 failed, across three scenarios
  - sample data (40 components, 8 pieces, 31 BOM lines, 3-piece make plan): piece cost, margin %, BOM line counts, needed quantity, shortage, order quantity (reorder point + needed - on hand, floor 0), order cost, LOW status for every component; Summary totals (stock value, counts, order total 635.90, 10 components short); order cost, lines and longest lead per supplier; supplier-total check cell reads "ok"
  - edited data: no plan, zero stock, unknown SKU in the BOM (flagged "? SKU not found", cost 0)
  - fully blank workbook: no error cells, stock value 0
- Hand check of Piece 1 cost from its three BOM lines
- No #error cells on any sheet; live formulas, two validation lists and conditional formatting present

## What was NOT tested
- Excel and Google Sheets directly (LibreOffice recalculation only; functions used are standard)
- Print layout of the Stock take sheet on a real printer
- More than 100 components, 20 pieces or 200 BOM lines (fixed capacity)
- Pieces that use the same component twice on separate lines (works by SUMIF, not specifically tested)

Test command: `python3 tools/sheets/d20261204_component_stock_test.py <xlsx>` (needs soffice)
