# RepairTicket: Intake, Approval and Pickup Tracker

A single-file counter app for phone and laptop repair shops. Record the device and any damage that was already there, keep a record of how and when the customer approved the price, move each ticket through your status board, and run a pickup countdown with storage fees and an abandoned-device list based on YOUR rules. Open `index.html` in any browser. No install, no account, no subscription, works offline.

## What you get
- Ticket form: customer, phone, device, serial / IMEI, passcode flag (provided / customer will unlock / none: the passcode itself is never stored), reported issue, accessories.
- Editable pre-existing damage checklist with notes, printed on the intake slip.
- Estimate and approval record: who approved, when, how (phone, text, in person, email) and the approved amount. If the final price later exceeds the approved amount, the ticket shows a warning so you ask again.
- Status board (diagnosing, waiting approval, waiting parts, ready, collected) with search and flags.
- Pickup countdown from the ready date: days waiting, free days left, storage fee = max(0, days waiting - free days) x daily fee (optional cap), days until your abandoned-after limit, contact attempts logged.
- Abandoned list: devices that have waited your set number of days AND have at least your minimum number of logged contact attempts.
- Printable intake slip with your own shop terms text box and, if you choose, your storage numbers.
- CSV export, JSON backup and restore. Data stays in your browser.
- Three fictional sample tickets so you can see it working; remove them with one click.

## Who it is for
Phone and laptop repair counter owners who have disputes about damage and approvals and devices that are never collected.

## Good to know
- **No legal text is built in.** The terms box starts with a placeholder you must replace. Terms, storage fees and abandoned-device rules depend on where you operate: have your wording reviewed locally. Example numbers (3 free days, $10 per day, 30 days) are illustrations of publicly described shop policies, not legal rules.
- Tested in Chromium at desktop and 375 px phone width; not tested in Safari or Firefox. Use Backup JSON or Export CSV regularly.
- It does not send messages to customers: you contact them yourself and log the attempt.

Price: Rs 9,800 (USD 35)
