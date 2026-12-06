# QA: BedMetrics: Occupancy, ADR, RevPAR and Channel Cost Sheet

**Tested**
- Built with openpyxl (tools/sheets/d20261206c3/lanec3.py). Recalculated with LibreOffice headless: 1,922 formulas, zero errors, 56 value checks computed independently in Python from the same sample rows (days, beds and rooms available and sold, revenue, occupancy, ADR, RevPAR per type, total revenue, channel cost, net, effective cost %, and revenue, cost, net and ADR per channel, over-capacity flags, blank row after the data).

**NOT tested**
- Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)
- Only the default period (the full sample) was value-checked; other date periods use the same formulas but were not separately verified
- Sample sales, rates and channel names are made up, not benchmarks
- Real channel contracts differ (commission base, taxes, fees): use your own rates; not tax or accounting advice

State: pass
