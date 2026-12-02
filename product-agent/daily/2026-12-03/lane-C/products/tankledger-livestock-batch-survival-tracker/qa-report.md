# QA: TankLedger: Livestock Batch Survival and True-Cost Tracker

**Tested**
- Built with openpyxl (tools/sheets/d20261203/lanec1.py). Recalculated with LibreOffice headless: 3,577 formulas, zero errors, 19 value checks (batch cost, deaths, survivors, true cost per survivor, claimable deaths and open claim value computed independently in Python and matched).
- Checked the dashboard scorecard and claim list output by reading the recalculated values (3 suppliers, 4 open-claim batches in the sample).

**NOT tested**
- Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)
- No real shop data
- Sheet protection is not applied (grey formula cells can be overwritten)
- Capacity: 200 batches and 500 events before the formulas must be copied down

State: pass
