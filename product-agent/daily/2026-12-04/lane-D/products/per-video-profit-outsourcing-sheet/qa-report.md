# QA report: Per-Video Profit and Outsourcing Sheet

Result: PASS (delivered)

## What was tested
- Recalculated in LibreOffice headless and compared with an independent Python calculation from the input cells: 2,552 checks, 0 failed, across three scenarios
  - sample data (8 videos): income, cash cost, cash profit, profit per hour, value of time, profit after time, ROI for every row; 12 monthly rows (videos, income, cost, profit, hours, profit per hour); averages by format; Hire or not (average profit 148.75, income 231.25, hours 12.62; time value saved, net per video, verdict text, monthly cost, hours freed, extra videos possible, break-even videos, income uplift)
  - edited settings (different hourly value, quote, hours saved) and a video with blank hours (excluded from the average hours, like a spreadsheet average); one of my test expectations was wrong here and was corrected, the sheet was right
  - fully blank Videos sheet: no error cells, break-even shows "n/a"
- Hand check of video 1 (income 60, cost 15, profit 45)
- No #error cells; chart and live formulas present

## What was NOT tested
- Excel and Google Sheets directly (LibreOffice recalculation only)
- Chart appearance in print or in other apps
- More than 100 videos or more than 6 formats (fixed capacity)
- Whether the break-even logic fits a channel with very uneven income; it is a simple average-based estimate

Test command: `python3 tools/sheets/d20261204_video_profit_test.py <xlsx>` (needs soffice)
