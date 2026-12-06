# Payment Due Reminder setup (about 20 minutes)

1. In n8n choose Workflows > Import from file and pick `payment-due-reminder.json`.
2. Create a Google Sheet with a tab named **Payments**. Import `sample/payments-sample.xlsx` (or paste the header row from the csv). Format the date columns as plain text (YYYY-MM-DD). Type `yes` in the paid column when a payment is received.
3. Open the **Config** node: sheetId (from the sheet URL), businessName, agentName, agentEmail (where the overdue list goes), emailFrom, reminderDays (default `7,3,0`), currency and paymentInstructions (the text your clients see).
4. Attach credentials on nodes that show a warning icon: Google Sheets OAuth2 and your SMTP account.
5. While testing set `sendToClients` to `no`: you then receive only the overdue digest. Click **Execute workflow**, check the emails, then set it to `yes` and activate the workflow (it runs every day at 08:00).

## Sheet columns
payment_id (unique), client, email, phone, trip, amount, due_date (YYYY-MM-DD), paid (yes when received), reminders_sent and last_reminded (filled in by the workflow; leave empty for new rows).

## How it behaves
- Client reminder: sent when a payment is due in 7, 3 or 0 days (your reminderDays). A stage is never sent twice. If a day was missed, the earliest missed stage is sent once and the earlier-in-time stages still follow.
- Overdue: unpaid rows past their due date are NOT emailed to the client. You get one list each day, most overdue first, with the total. Contact those clients yourself.
- Rows that are paid, have a bad date, a zero amount or no payment_id are ignored. Upcoming payments with an invalid email get no reminder.

## Please note
Only remind clients who agreed to receive payment reminders: rules vary by country. A reminder is not a legal demand for payment. Tested in a simulator only, never in a live n8n.
