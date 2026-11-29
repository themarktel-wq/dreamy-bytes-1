# Daycare Tuition Ledger: Weekly Tuition and Late Fees

A payment-neutral weekly tuition ledger for home daycare providers. Enter your families and weekly rates, log pick-up times, and the ledger applies YOUR written rules: a per-minute late pick-up fee after a grace period, a late-payment fee, and credits for excused absences. Payments can be logged by any method, and each family gets a printable monthly statement. Open `index.html` in any browser. No install, no account, no subscription, works offline.

## What you get
- Families with children, weekly tuition, the weekday tuition is due and the first week of care. Tuition is charged every week (weeks start on Monday) up to the current week.
- Attendance log with pick-up time against your closing time. Late pick-up fee = max(0, minutes after closing - grace) x fee per minute, with an optional daily cap. A live preview shows the fee before you save.
- Late-payment fee: if by the due date plus your grace days a family has paid less than all tuition due to that week (after absence credits), that week gets your fee. A family that stays behind is charged for each week it is still behind; set the fee to 0 if you do not charge it.
- Absence credits: a flat credit for each excused absence day (unexcused days get none).
- Payments by cash, check, Zelle, Venmo, bank transfer, card or other: no processing fee is built in because the tool never touches the money.
- Balance per family = tuition + late pick-up fees + late-payment fees - credits - payments.
- Printable statement per family and month (opening balance, lines, closing balance, how-to-pay text); copy as text; ledger CSV export; JSON backup and restore. Data stays in your browser.
- Three fictional sample families so you can see it working; remove them with one click.

## Who it is for
Home daycare providers (about 3-8 children) who chase tuition and argue about late pick-ups.

## Good to know
- **No legal text is built in.** Fees must match your signed enrollment contract and your licensing rules: check both before charging anything. The starting numbers (5 minute grace, $1 per minute, $15 late fee, $10 credit) are examples, not recommendations.
- Child names and pick-up times are personal data stored in your browser: protect your device and back up with Backup JSON.
- Tested in Chromium at desktop and 375 px phone width; not tested in Safari or Firefox.

Price: Rs 7,000 (USD 25)
