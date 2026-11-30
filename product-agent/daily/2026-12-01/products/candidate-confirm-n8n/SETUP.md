# Candidate Confirm: setup guide (about 25 minutes)

You need: an n8n instance (self-hosted or n8n Cloud), a Google account, an email (SMTP) account. Twilio is optional for SMS.

## 1. Google Sheet
Make a Google Sheet with a tab named exactly `Interviews`. Import `sheet-templates/Interviews.csv` (delete the SAMPLE row). Columns: `interview_id` (unique), `candidate`, `phone`, `email`, `role`, `company`, `date` (YYYY-MM-DD, plain text), `time` (24-hour HH:MM, plain text), `status`, and the columns the flow fills: `confirm48_sent`, `confirm4_sent`, `checkin_sent`, `noreply_flag`, `reply`.
`status` starts as `scheduled`. The flow sets `confirmed` or `declined`. Set `cancelled` or `done` yourself when needed: those rows are ignored.

## 2. Import the three workflows
n8n > Workflows > Import from file:
1. `01-timed-messages` (hourly): confirmation request about 48 hours before the interview, a reminder with prep about 4 hours before (a short reminder if already confirmed), a no-reply alert to you when a scheduled candidate has not answered within `noReplyHours` (default 24) of the interview, and a check-in `checkinAfterHours` (default 24) after it.
2. `02-reply-link` (webhook, GET): the Confirm / Cannot attend links in the messages. Confirming updates the sheet; "cannot attend" marks the interview declined and emails you.
3. `03-sms-reply` (webhook for Twilio): YES confirms the candidate's next interview, NO declines it and emails you, anything else is forwarded to you.

## 3. Fill the Config node (each workflow)
`businessName`, `recruiterName`, `ownerEmail` (your alerts), `tzOffset` (UTC offset of the interview times, for example `-05:00`), `channel` (`email` default or `sms`), `noReplyHours`, `checkinAfterHours`, `prepNote` (your own prep sentence), `sheetId`, Twilio SID/number if SMS, and `replyUrl` = Production URL of workflow 2.

## 4. Credentials
Google Sheets OAuth2; SMTP; Twilio as HTTP Basic Auth (Account SID / Auth Token) for SMS. In Twilio set your number's incoming-message webhook (POST) to the Production URL of workflow 3.

## 5. Test then activate
Add a row for yourself with an interview about 40 hours ahead, run workflow 1 manually, click the confirm link, check the sheet, then activate all three.

## Notes
- Candidates must have agreed to be contacted by email or text: messaging and consent rules vary by region. Add an opt-out line if your rules require it.
- Edit the wording in the `Decide` code node to match your voice. Times use the `tzOffset` you set (no daylight-saving logic).
- This flow does not schedule interviews or contact clients. Third-party costs (n8n, email, Twilio) are yours.
