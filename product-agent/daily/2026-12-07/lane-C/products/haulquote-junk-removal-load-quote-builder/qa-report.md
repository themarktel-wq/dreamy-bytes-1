# QA: HaulQuote: Junk Removal Load Quote Builder

**Tested**
- Playwright (Chromium) suite tools/tests/d20261207_haulquote.test.js: 30 checks pass (labor, fuel and dump cost by hand, price = cost / (1 - margin), surcharges and their effect on margin, per-ton and per-load dump fees, truck fractions, minimum-load pricing, cubic-yard mode, oversize and empty-load warnings, margin limits, editing and removing surcharges, currency, persistence, HTML escaping, customer print page without costs, print CSS, JSON export/import, bad file, reset, no console errors, no overflow at 390 px).
- A test arithmetic slip of mine was corrected and a redundant expression in the dump-fee code was simplified.

**NOT tested**
- Chromium only: not tested in Safari, Firefox or on a phone
- All defaults (labor rate, fuel, dump fee, tons per cubic yard, 40% margin) are examples: dump fees and weight per cubic yard vary a lot with the material
- Multiple trips, recycling credits, permits and taxes are not modelled
- No real printing on paper
- Not tested on real jobs

State: pass
