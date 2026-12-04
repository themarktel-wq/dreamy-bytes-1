# Change Request Triage setup (about 25 minutes)

1. In n8n choose Workflows > Import from file and pick `change-request-triage.json`.
2. Create a Google Sheet with tabs **Projects** and **Requests** (import `sample/change-request-sheets-sample.xlsx`). In Projects, `warranty_end` (YYYY-MM-DD, plain text) is the last day of free bug fixes for that project.
3. Open the **Config** node: sheetId, businessName, builderName, ownerEmail, emailFrom. Edit bugKeywords, featureKeywords, estimateTable (keyword:hours pairs, matches are added together), defaultHours, hourlyRate and highFactor (the high estimate is hours x highFactor, rounded up).
4. Leave `autoReply` as `draft` while you test: every reply is emailed to you as a draft. Set it to `yes` only when you trust the rules.
5. Attach credentials on nodes that show a warning icon: Google Sheets OAuth2 and your SMTP account.
6. Copy the Production URL of the Webhook node into your request form tool (POST, JSON). The fields are client_name, client_email, project_id, subject and message: see `sample/request-sample.json`. Click Execute workflow and send the sample first.

## How a request is handled
- Keywords are matched as whole words or phrases. More bug keywords than feature keywords = bug; otherwise feature (the default).
- A bug on a project whose warranty_end is today or later gets a "fixed at no charge" acknowledgement. Everything else gets an hours and price estimate. Unknown project ids and projects without a warranty date count as outside warranty and the draft says so.
- A request with an empty message only alerts you. Every handled request is appended to Requests.

## Please note
Keyword rules are crude and will sometimes misclassify: review the drafts before trusting auto-reply. Estimates come from your table, they are not scoping. Tested in a simulator only, never in a live n8n.
