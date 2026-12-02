# Setup guide: Back-In-Stock Waitlist

## What it does
Every hour the flow reads your **Stock** and **Waitlist** tabs. If a plant someone is waiting for has stock again (qty at or above `notifyMinQty`), it emails that person once. If one customer waits for several plants, they get one email listing them. It skips people marked `opt_out`, stops at a daily cap, writes `notified` and `notified_date` back to the Waitlist, and adds a row to the Log tab.

The `notified` column is the flow's memory, so nothing is sent twice. A request for a plant that is already in stock is notified on the next run.

## 1. Make the sheet
Import `sample/waitlist-sheet-template.xlsx` into Google Sheets (File > Import) or create three tabs yourself with the header rows in the `sample/` CSV files:
- **Stock**: `plant, qty, price, link` (price and link optional). Update `qty` when stock arrives or sells.
- **Waitlist**: `request_id, customer, email, plant, requested_date, notified, notified_date, opt_out`. `request_id` must be unique per row. Spell `plant` like the Stock tab (case and extra spaces are ignored). Dates as YYYY-MM-DD (plain text).
- **Log**: `date, request_id, email, plant`.

## 2. Import and configure
1. n8n > Workflows > Import from file > `back-in-stock-waitlist.json`.
2. Open the **Config** node: set `sheetId`, `businessName`, `contactLine`, `optOutText`, `emailFrom`, `dailyCap` (max customers emailed per day), `notifyMinQty`, `currency`.
3. Attach credentials where a warning icon shows: Google Sheets OAuth2 (all sheet nodes) and your SMTP account (Send email).
4. Put one test row in Waitlist with **your own email** and a plant that has qty above 0. Click Execute workflow. Check the email, the filled `notified` / `notified_date`, and the Log row.
5. Clear the test row and activate.

## Good practice
- Only add people who asked to be told. Email and consent rules differ by country: this is your responsibility.
- Put `yes` in `opt_out` for anyone who asks to stop (any row of that email stops all their notes). Keep the opt-out line in the email.
- Keep the daily cap low at first (the default is 25).

## Limits
- Not tested in a real n8n instance or with live Google Sheets or email: see qa-report. A node may ask you to re-select a field on import.
- The Sheets update matches rows by `request_id`. If you sort or edit ids, keep them unique.
- It does not read orders or reserve stock; it only tells people a plant is back.
