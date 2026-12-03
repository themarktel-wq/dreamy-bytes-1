# QA: Reseller Year-End Records Pack: Platform Payout Reconciler

**Tested**
- Built with openpyxl (tools/sheets/d20261204c/lanec1.py). Recalculated with LibreOffice headless: 1,749 formulas, zero errors, 23 value checks (year totals, platform vs recorded sales, flagged variances and payout gap computed independently in Python and matched; the sample deliberately contains one platform variance, one tax-form variance and one payout gap).

**NOT tested**
- Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)
- NOT TAX ADVICE and no tax rules are modelled: thresholds, forms and treatment differ by country and year, and nothing was checked with an accountant
- Mileage rate is left blank on purpose: the user must look up the rate that applies
- Capacity: 500 sales, 300 monthly rows

State: pass
