# QA: Launch Runway Planner: 12-Week Pre-Launch Schedule

**Tested**
- Built with openpyxl (tools/sheets/d20261205/lanec2.py). A twin build with a fixed as-of date (2027-01-25) was recalculated with LibreOffice headless: 554 formulas, zero errors, 20 value checks (due dates, days to launch, counts of done, overdue and due-this-week tasks, per-week counts, current-week marker and phase, press statuses and follow-up date) computed independently in Python and matched. The shipped file differs only in the as-of cell (=TODAY()) and was also recalculated: 555 formulas, zero errors.

**NOT tested**
- Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)
- The shipped file uses =TODAY(): the sample (launch 2027-04-15, as of 2027-01-25) drifts as time passes; type 2027-01-25 in Settings to see it as designed
- The task list and timing are a general starting point from public guides, not a guarantee of results or platform requirements: check current store rules
- Capacity: 80 tasks and 80 press contacts; not tested with a real project

State: pass
