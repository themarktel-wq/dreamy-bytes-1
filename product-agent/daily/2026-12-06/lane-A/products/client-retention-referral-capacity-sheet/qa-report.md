# QA report: Client Retention and Referral Capacity Sheet (admin only) (d20261206-A09)
Date: 2026-12-06. Everything under Tested was actually run.

## Tested
- LibreOffice headless recalculation compared with an independent Python model (`qa/v09.py`): 1,421 formulas, 0 formula errors, 88 checks, 0 failed: active flags, tenure, ended-in-period and active-at-start/end for every client; turnover (6 ended / 16 average = 37.5%), average tenure; referral counts, declines, declined-for-staffing count and hours; declines by reason; sources ranked by accepted hours; and every capacity week (hours sold, gap, utilisation, status).
- Edge files (`qa/edge09.py`): an empty workbook gives zeros and blanks, no errors; boundary dates (ended on the period start, ended on the period end, started on the period start, started after the period, a referral on the first day and one the day before) were checked by hand: turnover 2 / 1.5 = 133%, tenure 9.1 months, 1 referral in period.
- Functions used (SUMIFS, COUNTIFS, INDEX/MATCH, RANK, EDATE-free date math) exist in Excel and Google Sheets; no dynamic arrays.

## Not tested
- Opening in real Excel or Google Sheets; phone spreadsheet apps.
- More than 200 clients or referrals, 8 sources, or 16 capacity weeks. Part-time or changing weekly hours per client (one hours figure per client row).
- Whether the sample turnover resembles any agency (it is made-up). No market testing; evidence is low.

Result: PASS (shippable, evidence low).
