# QA report: Tech Pay and Productivity Calculator (2026-12-01)
Result: PASS (tested items below).

## Tested (automated, run on this build)
- `qa/verify.py` recalculates the workbook in LibreOffice headless and checks 177 cells against values computed independently in plain Python (`qa/build_xlsx.py`): the four plans' pay, pay per clocked and billed hour, shop cost, margin $ and %, pay share, annual figures; the three crossover efficiencies; the scenario block; and all eight rows of the efficiency table (pay, margin $, margin %). 205 formulas scanned: no error values. 0 value failures. Sample hand check at 95% efficiency: 38 billed hours, $5,700 revenue; pay $1,120 / $950 / $800 / $988.
- 12 scenarios edit the workbook, recalculate and check the result: efficiency 100% and 120% (hybrid bonus), efficiency 60% (the guarantee binds), flat rate equal to hourly at the breakeven efficiency, hybrid equal to hourly at its crossover, zero clocked hours, zero bonus, hybrid base above the hourly wage, burden 0, scenario at 0%/0%, a blank efficiency row, a 10% higher labor rate, labor rate 0. No errors in any.
- The sheets were rendered to PDF through LibreOffice and the Compare and Efficiency pages viewed; a truncated label found there was shortened.

## Not tested
- Microsoft Excel (any version), Excel for Mac, Excel Online and Google Sheets: not opened in this build.
- Real shop numbers or real technicians: no shop has used it; all sample figures are fictional and no market wage data is used.
- Overtime, minimum-wage and guarantee rules, taxes, parts margin and multi-technician shops are not modelled.
