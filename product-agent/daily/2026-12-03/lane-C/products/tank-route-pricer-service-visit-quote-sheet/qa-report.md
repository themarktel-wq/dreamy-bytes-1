# QA: Tank Route Pricer: Aquarium Service Visit Quote and Route-Hour Sheet

**Tested**
- Built with openpyxl (tools/sheets/d20261203/lanec1.py). Recalculated with LibreOffice headless: 618 formulas, zero errors, 13 value checks (quote minutes, hours, cost, price and monthly price, route-row revenue per hour, monthly recurring revenue and below-floor count computed independently in Python and matched).

**NOT tested**
- Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)
- The default rates and the $60 floor are placeholders, not market benchmarks: public examples of visit prices vary widely and were not verified for any region
- Capacity: 60 route rows
- Not tested with real client data

State: pass
