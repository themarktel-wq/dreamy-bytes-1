# QA: VaccineGate

Tested (Playwright, Chromium, mocked date 2026-12-03, 28 checks pass):
- All five statuses on sample data; expiry on the departure day counts as OK, expiry the day before departure is flagged
- Edge case: shot given exactly 14 days before arrival is OK, 13 days is TOO RECENT; editing the lead-days rule flips the result
- Record deadline hours (72 vs 24) flips RECORDS LATE vs MISSING RECORD; making an optional vaccine required adds missing records
- Status filters, chase message names the dog and vaccine, add dog and reservation, CSV content, JSON export and import, bad file rejected, persistence after reload, print view, no horizontal overflow at 390 px

NOT tested:
- Safari/Firefox, real phones, hundreds of reservations
- Any real kennel's rules, insurer or state requirement; the default rules are examples

Test script: tests/test_vaccinegate.js (outside the product folder)

State: pass
