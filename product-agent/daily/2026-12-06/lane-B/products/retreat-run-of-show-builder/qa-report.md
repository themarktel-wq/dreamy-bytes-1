# QA: Retreat Run-of-Show Builder

Tested (Playwright, Chromium, 24 checks pass):
- Example retreat: 3 days, 20 blocks, 6 warnings (0, 1 and 5 by day) with the right kinds; exactly 5 hours of sessions is not flagged but 4.5 limit flags it
- Changing the gap rule, session-hours limit and dinner window changes the warnings; adding a free block and a clashing session are caught
- Staff view counts per owner, itinerary hides owners and uses large type, message merge and edited packing list, copy button, itinerary print view, JSON export and import roundtrip, bad file rejected, persistence

NOT tested:
- Safari/Firefox, real phones
- Large data sets (hundreds of rows)
- Real business data; all starting data is a made-up example

State: pass
