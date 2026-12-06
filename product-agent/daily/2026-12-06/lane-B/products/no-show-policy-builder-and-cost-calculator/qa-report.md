# QA: No-Show Policy Builder and Cost Calculator

Tested (Playwright, Chromium, 27 checks pass):
- Cost maths against hand calculations: 20 sessions x 46 weeks x 8% = 73.6 missed; loss, fee per missed session and recovered amount for percent, full and flat fee types; flat fee capped at the session fee; 0% rate gives zero
- Policy text variants: notice hours, each exception, none chosen, only first-waived, card on file, zero notice, telehealth and insurance toggles
- Acknowledgement and reminder text names the practice and notice; copy button; settings persist after reload; Reset; print view hides inputs; disclaimer visible
- Bug found and fixed: a denied clipboard permission caused an uncaught error; the fallback copy path now handles it quietly

NOT tested:
- Safari/Firefox, real phones
- Whether any wording meets a given professional body's or country's requirements (it does not claim to)

State: pass
