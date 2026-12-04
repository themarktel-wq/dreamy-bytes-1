# Change Request Triage: Bug vs Feature n8n Flow

An n8n workflow for freelancers on retainers: client requests arrive by webhook, keyword rules label each one bug or feature (default feature), an hours estimate is looked up, the project warranty window is checked, and the right reply is drafted: a free-fix acknowledgement for a bug inside warranty, otherwise an estimate. Every request is logged to a sheet.

**What you get**
- Webhook trigger (POST JSON from any form tool) -> project warranty lookup in Google Sheets -> classification -> reply email -> log row
- Editable keyword lists (bug and feature), estimate table (keyword:hours) and hourly rate
- Safe default: every reply is emailed to you as a DRAFT; set autoReply to yes to send straight to clients
- Handles unknown project ids, missing warranty dates, invalid client emails and empty messages
- Sample projects and requests sheets (xlsx and csv), sample request payload and a SETUP guide

**Who it is for:** Freelancers and small studios who support clients after launch and want consistent, quick answers.

**Notes:** the sample data is made up, not real results or market benchmarks. This is a planning and record-keeping tool; it is not legal, tax or financial advice.

Price: Rs 7,000 PKR (about $25 USD)
