# QA: Enquiry to First Session Tracker

Tested:
- Playwright (Chromium): funnel counts, attended rate and conversion by source for the 32 sample rows matched an independent count
- Hand dataset: median reply time 18.5 h, under-24-hour rate 50.0% vs 16.7%, comparison hidden below 10 replied enquiries, benchmark text only at 30+ enquiries
- Privacy checks (no textarea, 12-character reference limit, warning shown), add/edit/delete, live reply hours, waitlist order, CSV/JSON export, reload persistence, print, no horizontal overflow at 390 px

NOT tested:
- Safari/Firefox, real phones
- Real practice data
- Data protection rules that apply in your country: check yours

Test script: tests/test_enquiry.js (kept outside the product folder)

Deviation from spec: none

State: pass
