# QA report: Site Grid and No-Show Release Board

Result: PASS (delivered)

## What was tested
- 42 automated checks (Playwright + Chromium): 6 sites and 10 bookings with grid lookups, overlap rejection (including against a guest who has not left), same-day turnover allowed, missing-field and zero-night rejection, arrivals, departures, overstay days, release rule boundaries (1 day after arrival is not yet due, 2 days is), hold of 0 and 3 days, occupied and free tonight, fee tiers at 7, 4, 3, 2 and 0 days, cancel and rebook the freed site, release, check-in, CSV import with an unknown site and an overlap rejected, forms and buttons in the UI
- Tab moves between fields without losing focus; no horizontal overflow at 390px on all 6 tabs; reload persistence; no console errors
- A real gap found by the tests and fixed: a guest overstaying now keeps the site occupied and blocks a new booking that would start on it

## What was NOT tested
- Safari, Firefox, real phones, printing arrivals on a real printer
- Check-in times (the tool works with dates only)
- Restore-from-JSON and CSV import through the file picker UI (import logic is tested)
- Not a payment or booking engine: it records, it does not take money

Test command: `node tools/tests/d20261206_site_grid.test.js <html>`
