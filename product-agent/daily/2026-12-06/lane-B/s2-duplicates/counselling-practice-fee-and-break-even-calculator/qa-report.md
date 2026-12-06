# QA: Counselling Practice Fee and Break-Even Calculator

Tested:
- Built with openpyxl, recalculated in LibreOffice headless: 73 formulas, zero formula errors
- Independent Python recalculation: minimum average fee 96.25, standard fee 100.78, late-cancel policy effect, sliding scale cost, and all 4 caseloads (20 sessions per week returns exactly the 48,000 target)
- Data validation on inputs

NOT tested:
- Microsoft Excel itself, Google Sheets import, mobile apps
- Any local regulation, insurer rule or professional guidance on fees

Test script: tools/sheets/d20261206/laneb_s2.py and verify_s2.py (kept outside the product folder)

Deviation from spec: Added an optional insurance-paid share and a session-length / admin-time factor to the spec inputs; the base minimum-fee formula is exactly the spec formula.

State: pass
