# QA: Seasonal Range and Margin Planner for Farm Shops

**Tested**
- Built with openpyxl (tools/sheets/d20261203/lanec3.py). Recalculated with LibreOffice headless: 578 formulas, zero errors, 40 value checks computed independently in Python (item margin, months available, items per category per month, gap months per category, items short, monthly item counts, monthly margin, suppliers active per month, value-added ideas: gap months filled and margin %).

**NOT tested**
- Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)
- It counts items, not volumes or sales: a month at the minimum can still have thin stock
- Sample items, costs, prices and months are made up, not real supplier data
- Margin excludes labor, rent and shrink

State: pass
