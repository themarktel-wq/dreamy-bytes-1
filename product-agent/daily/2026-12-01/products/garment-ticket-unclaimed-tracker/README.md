# Garment Ticket and Unclaimed Tracker

A counter-top ticket log for small dry cleaners and wash-and-fold shops. Write a ticket when garments come in, move it through received, in process, ready and picked up, and see at a glance which tickets are past due and how many days each ready order has been waiting on the rack, measured against the holding period YOU set. Open `index.html` in any browser. No install, no account, no subscription, works offline.

## What you get
- Tickets with an automatic ticket number, customer, phone, drop-off and due dates, tag numbers, one item per line (start a line with a number for quantity), special notes, a stain/damage flag and an optional total.
- Status menu: Received, In process, Ready, Picked up. Setting Ready records today as the ready date (editable); setting Picked up records the pick-up date.
- Unclaimed countdown: days waiting = today - ready date. With your holding period you get days left, a "near the limit" flag once the days left are at or below your warning number, and an "at or past the limit" flag when the days waiting reach your holding period. The Unclaimed tab lists ready orders longest-waiting first, with a one-click "Picked up".
- Past-due flag for open tickets whose due date has passed.
- Printable claim slip with a terms box that you write yourself.
- Search by ticket number, name, phone or tag; CSV export; JSON backup and restore. Data stays in your browser.
- Six fictional sample tickets so you can see it working; remove them with one click.

## Who it is for
Small dry cleaners and wash-and-fold owners who still use paper tickets, argue about lost items and have garments sitting on the rack.

## Good to know
- **Holding periods, notice requirements and disposal rules for unclaimed garments vary by state and country. This tool only counts days using the number you enter, and it is not legal advice.** Check your local rules and have your slip wording reviewed. The starting numbers (30 days held, warning at 7 days left) are examples, not recommendations.
- No legal text is built in: the terms box is blank-style placeholder text for you to replace.
- Customer names and phone numbers are personal data stored in your browser: protect your device and back up with Backup JSON.
- It does not take payments, send reminders or print tag labels.
- Tested in Chromium at desktop and 375 px phone width; not tested in Safari or Firefox.

Price: Rs 8,120 (USD 29)
