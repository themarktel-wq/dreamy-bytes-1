# Commission Chaser n8n Flow

An importable n8n workflow for home-based travel advisors and small agencies who lose hours chasing unpaid or short-paid supplier commissions. Every morning it scans your commission sheet, finds the items that are overdue or paid short, groups them by supplier and creates one **Gmail draft** per supplier listing the bookings and amounts. It never sends anything: you read each draft and send it yourself. Each attempt is logged, so follow-ups are spaced out and the wording gets firmer on repeat requests. It is the companion to the CommissionTrail tracker (it reads the same columns as that tracker's CSV export) but works with any sheet that has those columns.

## What it does
- Reads the **Commissions** tab (columns as in the CommissionTrail CSV: client, supplier, confirmation, travel_start, travel_end, booking_value, commission_pct, expected_commission, status, expected_pay_date, received, received_date, outstanding, days_overdue, shortfall, notes)
- Recalculates what is still owed itself (expected_commission minus received), ignoring the exported days_overdue so a stale export cannot mislead it; paid, cancelled and void rows are skipped, "paid less than quoted" rows are not
- Chases an item when it is overdue (expected_pay_date plus your grace days has passed; if the date is blank it uses travel_end plus a default lag that you set) or short-paid (received but short by more than your tolerance)
- One Gmail draft per supplier, addressed from the **Suppliers** tab (supplier, email, contact), listing confirmation, client, travel dates, expected, received, shortfall, days overdue and request number; first, second and escalated wording
- Logs each draft in the **Chase Log** tab and does not chase the same booking again until your follow-up interval (default 7 days) has passed
- Summary email to you after each run that creates drafts, and every Monday: drafts created, items waiting for their next follow-up date, suppliers missing a valid email, skipped rows, and the total overdue

## Set up (about 30 minutes)
1. Import `workflows/Commission-Chaser.n8n.json` into n8n. Create a Google Sheet with tabs named `Commissions`, `Suppliers` and `Chase Log` using the header rows in `sheet-templates/`.
2. Paste your CommissionTrail CSV export (or your own data) into the Commissions tab, and add your suppliers and their accounts-team emails to the Suppliers tab (the supplier name must match exactly apart from capitals and spaces).
3. Open the **Config** node: set `sheetId`, `ownerEmail`, `yourName`, `businessName`, `currencySymbol`, `graceDays`, `followUpDays`, `shortTolerance`, `defaultLagDays` (a placeholder you should set from your own supplier terms), `digestWeekday` (1 = Monday) and `emailFrom`. Leave `testToday` blank (enter a date such as 2026-12-07 to preview what would be drafted that day).
4. Attach credentials: Google Sheets OAuth2, Gmail OAuth2 (for drafts) and SMTP (for the summary email). Re-select the To field of the **Create Gmail draft** node if n8n asks after import.
5. Run it once with `testToday` set, read the summary and the drafts, then clear `testToday` and activate. Set your n8n timezone (GENERIC_TIMEZONE).

## Good to know
- Nothing is ever sent automatically. Drafts are created in your Gmail Drafts folder; check each one before sending, especially amounts.
- It does not read replies or update the Commissions tab: when a commission arrives, update the sheet (for example re-export from CommissionTrail). Until then it keeps chasing at your interval.
- No commission rate, supplier term or payment time is assumed: every number comes from your sheet. The default lag is a placeholder you should change.

## Who it is for
Home-based independent travel advisors and small travel agencies.

Price: Rs 12,600 (about USD 45), one-time. PKR is an approximate conversion at about Rs 280 per USD.
