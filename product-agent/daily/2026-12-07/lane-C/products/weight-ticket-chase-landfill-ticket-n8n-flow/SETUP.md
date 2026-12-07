# Weight Ticket Chase setup (about 30 minutes)

Two workflows share one Google Sheet.

1. In n8n choose Workflows > Import from file and import both `weight-ticket-chase-01-ticket-reminder.json` and `weight-ticket-chase-02-ticket-invoice.json`.
2. Create a Google Sheet with a tab named **Rentals** (import `sample/rentals-sample.xlsx`). Dates are YYYY-MM-DD, formatted as plain text. For each rental fill the contract terms: base_price, included_days, daily_fee, included_tons and overage_rate.
3. In each workflow open the **Config** node: sheetId, businessName, officeEmail (the only address ever emailed), emailFrom, and for workflow 1 staleDays (default 2) and cooldownDays (default 2).
4. Attach credentials on nodes that show a warning icon: Google Sheets OAuth2 and your SMTP account.

## Workflow 1: daily reminder
Set status to `awaiting ticket` when a dumpster is picked up and you are waiting for the landfill ticket. Every day at 08:00 the office gets one list of rentals waiting at least staleDays, oldest first. last_reminded is written back so the same rental is not listed again inside the cooldown.

## Workflow 2: ticket in, invoice draft out
POST JSON to the Production URL of the Webhook node when a ticket arrives: `{"rental_id":"R001","tons":2.9,"ticket_no":"T-1234"}` (see `sample/weight-ticket-sample.json`). The workflow:
- looks up the rental and its contract terms;
- days on site = pickup_date - delivery_date; overdue days = days on site - included_days (never below 0); overdue fee = overdue days x daily_fee;
- overage tons = tons - included_tons (never below 0); overage charge = overage tons x overage_rate;
- writes tons, charges, total, ticket_no and status `ticket received` back to the row and emails a DRAFT invoice to officeEmail.
If the rental is unknown, tons are missing or invalid, or the dates are bad, the office gets a problem alert and the sheet is not changed. Customers are never emailed by these workflows.

## Please note
Test with a copy of your sheet first. Invoice figures are drafts: check them against the ticket and invoice from your accounting tool. Tested in a simulator only, never in a live n8n.
