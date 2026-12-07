# QA: GuardRate: Margin-Correct Guard Contract Pricing Sheet

Tested:
- Built with openpyxl, recalculated in LibreOffice headless: 228 formulas, zero formula errors
- Independent Python recalculation: wage per hour 192.31, three posts (cost 247,345 / 151,672 / 101,558; bill rate 424.70 / 520.85 / 732.39), totals, the 29 and 15% worked example, overtime effect (margin 20.00% to 13.91% at 120 hours), reference flags
- Data validation on inputs

NOT tested:
- Microsoft Excel itself, Google Sheets import, mobile apps
- Real wages, contracts or any legal wage requirement

Test script: tools/sheets/d20261207/laneb_s2.py and verify_s2.py (kept outside the product folder)

Deviation from spec: none

State: pass
