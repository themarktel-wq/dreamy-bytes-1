# QA: Enquiry to First Session Tracker

Tested (Playwright, Chromium, 27 checks pass):
- Funnel counts, conversion by source, median reply time (2 hours) and the under-24-hours versus later split against hand calculation on the example data
- Comparison hidden when fewer than 10 replied enquiries; waitlist order; add, edit, delete; a reply before the enquiry is rejected
- No notes or clinical field; privacy warning visible; CSV export and import roundtrip; bad file rejected; persistence; print view

NOT tested:
- Safari/Firefox, real phones
- Large data sets (hundreds of rows)
- Real business data; all starting data is a made-up example

State: pass
