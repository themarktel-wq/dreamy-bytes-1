# Invoice Chaser: setup guide (about 20 minutes)

You need: an n8n instance (self-hosted or n8n Cloud), a Google account (Sheets, and Gmail if you want drafts), and an email (SMTP) account only if you want the flow to send by itself.

## 1. Google Sheet
Make a Google Sheet with a tab named exactly `Invoices`. Import `sheet-templates/Invoices.csv` (delete the SAMPLE row). Columns:
- `invoice_id` unique, `invoice_ref` (the number on your invoice), `client`, `email`, `amount`
- `due_date` YYYY-MM-DD (format the column as plain text)
- `status`: `unpaid` while you wait. Change it to `paid` the moment you are paid: any other value (paid, disputed, paused...) stops reminders at once
- `reminder_stage`, `last_reminder`, `reminder_log`: filled by the flow, leave blank

## 2. Import the two workflows
n8n > Workflows > Import from file:
1. `01-daily-reminders` (daily 08:30): for each unpaid invoice it picks the right tone from the offsets in Config (default -3, 0, 7, 14 days relative to the due date): a friendly heads-up, a due-day note, an overdue note and a final reminder. If the flow was off for a while it sends only the latest fitting tone, never a pile of old ones. One message per invoice per day.
2. `02-weekly-summary` (Monday 08:00): total outstanding, overdue by age and your five largest overdue invoices. Sends nothing when nothing is outstanding.

## 3. Fill the Config node (both workflows)
`businessName`, `senderName`, `ownerEmail`, `currency`, `payInstructions` (for example "Pay by bank transfer, details on the invoice"), `offsets`, `sheetId`, and `mode`:
- `draft` (default): creates a Gmail draft for each reminder so you read it and press Send
- `send`: emails the client directly through SMTP
`lateFeeText` is optional and must match your contract. Leave it blank unless your agreement allows a late fee; it is only added to the overdue and final reminders.

## 4. Credentials
Google Sheets OAuth2; Gmail OAuth2 (draft mode) or SMTP (send mode).

## 5. Test then activate
Add a row with your own email and a due date 7 days ago, run workflow 1 manually, check the draft or email and the sheet columns. Then activate.

## Notes
- Edit the wording in the `Decide` code node to fit your voice.
- Late-payment fees and interest only apply if your contract says so; check the rules where you work. This is not legal advice.
- Check email consent and anti-spam rules for your country when emailing clients. Third-party costs (n8n, email) are yours.
