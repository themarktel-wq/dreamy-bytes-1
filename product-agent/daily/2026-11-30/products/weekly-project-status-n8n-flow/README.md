# Weekly Project Status n8n Flow

An importable n8n workflow for solo and small-studio interior designers who send clients order updates by hand. Every Monday it reads your order sheet, groups the orders by project and creates one **Gmail draft** per project: what has arrived, what is on the way (with tracking numbers), what is running late and what is still waiting for a date from the vendor. It never sends anything: you read each draft and send it yourself. It is the companion to the Procurement Tracker (it reads the same columns as that tracker's CSV export) but works with any sheet that has those columns. No per-seat fee: you run it in your own n8n (self-hosted or n8n Cloud).

## What it does
- Reads the **Orders** tab (columns as in the Procurement Tracker CSV: project, client, item, vendor, po, status, ordered, lead_weeks, eta, state, days_late, tracking, total, deposit, deposit_paid, balance_paid, outstanding). Status words: planned, ordered, shipped, received, cancelled
- Works out each item's state itself from status, eta (or ordered date plus lead weeks) and today's date, ignoring the exported state and days_late columns so a stale export cannot mislead it
- One draft per project with sections: Arrived, On the way, Running late (with days late and "I am following up with the vendor for a new date"), Ordered but date to be confirmed, Not ordered yet; cancelled items are left out
- When every item of a project has arrived, one final "All items have arrived" draft, then nothing more for that project
- Addresses each draft from the **Projects** tab (project, client, client_email, contact_name); drafts for projects without a valid email are still created, with the To field empty, and listed in your summary
- **Status Log** tab: each draft is logged with a signature of the item states. Set `skipUnchanged` to yes in Config to skip a project when nothing changed since the last update (default is no: a weekly draft for every project with open items)
- Summary email to you: drafts created, drafts that need an address, late items to chase with vendors (project, item, vendor, days past the date), projects skipped as unchanged, rows skipped

## Set up (about 30 minutes)
1. Import `workflows/Weekly-Project-Status.n8n.json` into n8n. Create a Google Sheet with tabs named `Orders`, `Projects` and `Status Log` using the header rows in `sheet-templates/`.
2. Paste your Procurement Tracker CSV export into the Orders tab (dates as YYYY-MM-DD text), and list each project with its client email in the Projects tab (the project name must match, ignoring capitals).
3. Open the **Config** node: set `sheetId`, `ownerEmail`, `yourName`, `skipUnchanged` and `emailFrom`. Leave `testToday` blank (enter a date such as 2026-12-07 to preview what would be drafted).
4. Attach credentials: Google Sheets OAuth2, Gmail OAuth2 (for drafts) and SMTP (for the summary email). Re-select the To field of the **Create Gmail draft** node if n8n asks after import.
5. Run it once with `testToday` set, read the summary and the drafts, then clear `testToday` and activate. Set your n8n timezone (GENERIC_TIMEZONE).

## Good to know
- Nothing is ever sent automatically. Check each draft, especially dates, before sending.
- When a vendor gives a new date, update the eta column: the item then shows under "On the way" with the new date. The flow does not remember earlier dates, so it cannot say "date moved from X to Y".
- It does not read vendor replies or update the sheet. Re-export from the Procurement Tracker (or edit the sheet) when statuses change.
- Dates are vendors' estimates; the draft says so.

## Who it is for
Solo and small-studio interior designers who send weekly or biweekly order updates to clients.

Price: Rs 12,600 (about USD 45), one-time. PKR is an approximate conversion at about Rs 280 per USD.
