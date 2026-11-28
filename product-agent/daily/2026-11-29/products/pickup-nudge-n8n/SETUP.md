# Pickup Nudge: setup guide (about 20 minutes)

You need: an n8n instance (self-hosted or n8n Cloud), a Google account, an email (SMTP) account. Twilio is optional for SMS.

## 1. Google Sheet
Make a Google Sheet with a tab named exactly `Tickets`. Import `sheet-templates/Tickets.csv` (delete the SAMPLE row). Columns:
- `ticket_id` unique, `customer`, `phone`, `email`, `device`
- `ready_date` YYYY-MM-DD (plain text): the day the repair was finished
- `status`: set `ready` when finished. The flow sets `final-notice-sent` and `abandoned-review`. Set `collected` yourself when the customer picks up (anything other than ready / final-notice-sent is ignored)
- `reminders_sent`, `last_reminder`, `contact_log`: filled by the flow, leave blank

## 2. Import the two workflows
n8n > Workflows > Import from file:
1. `01-daily-reminders` (daily 09:00): reminder 1..n at the days in `reminderDays` (default 1,3,7,14 after ready_date), a final notice at `finalDay` (default 30) and, at `abandonedDay` (default 60), a flag `abandoned-review` plus an email to YOU. It never messages the customer after that and never disposes of anything.
2. `02-weekly-digest` (Monday 08:00): uncollected devices, those near or past your abandoned date and those flagged for review. Sends nothing when nothing needs attention.

## 3. Fill the Config node (both workflows)
`businessName`, `shopPhone`, `ownerEmail`, `channel` (`email` default or `sms`), the day numbers, `sheetId`, Twilio SID/number if SMS. `storageFeeText` is YOUR wording (for example the storage fee or policy you already post in the shop); leave it blank if you have none. The flow does not invent fees or legal rules.

## 4. Credentials
Google Sheets OAuth2; SMTP; Twilio as HTTP Basic Auth (Account SID / Auth Token) for SMS.

## 5. Test then activate
Add a row with your own email and a ready_date a few days ago, run workflow 1 manually and check the message, the sheet columns and the log. Then activate.

## Important
- Rules about abandoned property, storage fees and disposal vary by state and country. Check yours; this is not legal advice.
- Edit the message wording in the `Decide` code node if it does not match your policy or tone.
- Get customers' permission to message them; check email/SMS consent rules for your country.
- One message per ticket per run; a ticket is never messaged twice on the same day. Third-party costs (n8n, email, Twilio) are yours.
