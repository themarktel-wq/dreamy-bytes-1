# StaleStock Alert setup (about 20 minutes)

1. In n8n choose Workflows > Import from file and pick `stalestock-weekly-digest.json`.
2. Create a Google Sheet with a tab named **Listings**. Import `sample/listings-sample.xlsx` (or paste the header row from the csv). Format the date columns as plain text (YYYY-MM-DD).
3. Open the **Config** node and set: sheetId (from the sheet URL), businessName, ownerEmail (where the digest goes), emailFrom, markdownTiers, minProfit, cooldownDays and currency.
4. Attach credentials on nodes that show a warning icon: Google Sheets OAuth2 and your SMTP account.
5. Click **Execute workflow** once and read the email. Then activate the workflow (it runs every Monday at 08:00).

## Sheet columns
item_id (unique), item, platform, list_price, list_date (YYYY-MM-DD), cost (what you paid; leave blank if unknown), status (only rows marked `listed` are checked), last_flagged and suggested_price (filled in by the workflow).

## How the suggestion is worked out
Age = days since list_date. The highest tier you have reached sets the markdown: with the default `30:10,60:20,90:30`, 30 days or more = 10%, 60 days or more = 20%, 90 days or more = 30%. The suggested price is never below cost + minProfit. If even the current price is at or below that floor, the digest says there is no room and suggests a bundle, relist or donation. An item is not flagged again for cooldownDays after it was last flagged.

## Please note
The workflow only suggests: it never changes a price on any selling platform. The Telegram node is disabled; to use it, add your bot token and chat id and enable it. Tested in a simulator only, never in a live n8n.
