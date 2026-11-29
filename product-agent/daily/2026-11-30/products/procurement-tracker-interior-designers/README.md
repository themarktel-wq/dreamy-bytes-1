# Procurement Tracker for Interior Designers

A single-file order board for solo interior designers who answer "where is the sofa?" from memory and email. Add each project and its order lines (item, vendor, PO number, ordered date, lead time in weeks, tracking, status), and the tracker works out the ETA, flags what is overdue, and writes the follow-up message for the vendor and the status update for the client. Open `index.html` in any browser. No install, no account, no subscription, works offline.

## What you get
- Projects with a client name; order lines per project: item, vendor, PO number, status (planned, ordered, shipped, received, cancelled), ordered date, lead time, tracking number.
- ETA = ordered date + lead time in weeks. If a vendor gives you a specific date, type it as the promised ETA and it replaces the calculated one.
- Overdue = today is after the ETA and the order is still ordered or shipped. Each card shows "OVERDUE n days" or "On track, n days left", and the project header counts not ordered, on order, received, overdue, next ETA.
- Overdue tab across all projects, longest first, with a one-click follow-up message for the vendor (PO, item, ordered date, the date you had, days late, request for a ship date and tracking). Copy it into your email.
- Deposit and balance: enter the order total and the deposit amount, then mark deposit paid and balance paid. The outstanding figure is a reminder of what you have not marked paid. It is not accounting.
- Client update tab: a plain message grouping arrived, on the way, running late, ordered with date to confirm and not ordered yet. It lists status and dates only, no prices, and says "expected" for estimates. Add your name for the sign-off, edit the text, copy it.
- All-orders CSV export, JSON backup and restore. Data stays in your browser.
- A fictional sample project so you can see it working; remove it with one click.

## Who it is for
Solo interior designers and small studios who order furniture, lighting, rugs and fabric for client projects and track it in email threads.

## Good to know
- Dates are what you type or what a vendor told you. The tool does not check carriers or vendors, so a "shipped" status is only as good as the information you entered.
- Money fields are plain numbers with a $ label. No taxes, shipping, currency conversion or accounting are modelled.
- The tool never promises a date to your client: the message says "expected". Review it before sending.
- Data is stored in this browser only: use Backup JSON or Export CSV regularly.
- Tested in Chromium at desktop and 375 px phone width; not tested in Safari or Firefox.

Price: Rs 9,800 (USD 35)
