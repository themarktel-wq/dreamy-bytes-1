# QA report: Dropship Supplier Scorecard Sheet (d20261204-A13)
Generator: `tools/sheets/d20261204a/supplier_scorecard.py`.

**Recalculation:** headless LibreOffice recalc: 1,443 formulas, 0 error values. Every Orders row (processing days, delivery days, late flag), every Scorecard row (averages, late %, refund %, chargebacks, problem cost, six scores, composite) and the Dashboard ranking and costliest-supplier cell matched an independent Python model with 0 mismatches. Edge workbooks passed too: different weights and chargeback fee, no orders at all, a supplier with no orders, orders not yet delivered, zero-value order.

**Visual:** PDF render of Scorecard and Dashboard viewed (ranking, flag and chart appear).

**Not tested:** real Microsoft Excel or Google Sheets (LibreOffice only); dropdown and conditional-format look in those apps; real order data. The 0-100 scoring scheme is simple and documented in Start Here; users should adjust weights. Sample dates are fixed, so "late" depends on typed dates, not today's date.
