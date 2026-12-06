# QA: DirectVsOTA: Channel Rate and Net Revenue Calculator

**Tested**
- Playwright (Chromium) suite tools/tests/d20261206_directvsota.test.js: 33 checks pass (list rate = net / (1 - fees) with rounding to 0.01, 0.50, 1 and 5 incl. exact multiples; fees, net, stay totals and direct headroom; invalid net, direct cost and fees of 100% or more; non-numeric and blank rows; blank nights; zero-fee channel; sample table and summary; edits, add and delete channels; currency; escaping; CSV with formula-injection protection; print media; persistence; reset; no overflow at 390 px; no console errors).

**NOT tested**
- Chromium only: not tested in Safari, Firefox or on a real phone
- Actual paper printing was not tested (print media emulation only)
- It is arithmetic only: it does not know demand, competitors, taxes or rate-parity clauses in your contracts
- Sample channels and rates are made up

State: pass
