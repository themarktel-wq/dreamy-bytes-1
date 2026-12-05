# RecallBoard: Overdue Service Recall and Reminder List (admin only)

A single-file administrative recall list for a small independent veterinary clinic. The clinic enters its own service types and intervals; RecallBoard shows who is due, overdue, contacted, booked, declined or unreachable, builds a weekly outreach list sized to the front desk's capacity, and gives reminder message templates. **Administrative tool only: it contains no clinical content or guidance.** Open `index.html` in any browser. No install, no account, no subscription, works offline.

## What you get
- **Clients, pets and service types (all yours):** client name, phone, email and preferred channel; pet name and a free-text species; service types with an interval in days. The one starting service row is an EXAMPLE ("Annual visit"): rename, change or delete it.
- **Recall items:** pet, service type, last done date, next due = last done + interval, status (open, contacted, booked, declined, unreachable) and a contact log (date, channel, outcome).
- **Overdue and due soon:** overdue items sorted by days overdue, items due within your window, and a separate list of booked, declined and unreachable items. One-click Contacted / Booked / Declined / Unreachable buttons log a contact for today. Marking a visit done today starts a new cycle.
- **Weekly outreach list:** overdue first (longest first), then due soon, leaving out booked, declined and unreachable items and anyone contacted within your "do not re-contact" days, stopping at your weekly capacity, so the list rotates as people are contacted.
- **Stats:** contacted %, booked %, declined % and unreachable % of the worked list (items that are overdue or have been contacted).
- **Messages:** friendly reminder, second reminder and "can we help with cost?" templates that you can edit (placeholders for client, pet, service, due date and clinic). The starting wording makes no pricing or clinical claims.
- CSV import and export (clients, pets and service types are created when missing), JSON backup and restore. Data stays in your browser.
- Twelve fictional sample clients and pets so you can see it working; remove them with one click.

## Who it is for
Practice managers and front-desk teams of small independent vet clinics who want a simple overdue-recall routine alongside their practice system.

## Good to know
- Client names, phone numbers and emails are personal data stored in your browser: protect your device and back up regularly. Check your local rules for contacting clients.
- It does not connect to any practice management system and does not send messages: it prepares them for you to copy.
- Tested in Chromium at desktop and 375 px phone width; not tested in Safari or Firefox.

Price: Rs 8,120 (USD 29)
