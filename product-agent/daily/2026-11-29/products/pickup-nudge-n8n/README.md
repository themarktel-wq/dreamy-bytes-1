# Pickup Nudge: Uncollected Device Reminder Flow (n8n)

Stop finished repairs piling up on your shelf. Two importable n8n workflows read a simple Google Sheet of repair tickets and send customers a friendly reminder at the days you choose, then a final notice that includes your own storage-fee wording, and flag any ticket that reaches your abandoned-device date for YOUR review. Every message is logged back to the sheet, and a Monday digest tells you what is still waiting. Email-first, with optional SMS through your own Twilio account.

**What you get**
- 2 n8n workflow files (daily reminders, weekly digest)
- Tickets sheet template (CSV) and step-by-step SETUP.md
- Editable message wording, reminder days, final-notice day and abandoned day

**Features**
- Reminders at the days you set (default 1, 3, 7, 14 after the ready date), at most one message per ticket per day
- Final notice at your chosen day with your own storage wording and a collect-by date
- At your abandoned day the ticket is flagged for review and you are emailed; the flow never disposes of anything and never invents fees or legal rules
- Contact attempts logged in the sheet (count, last date, text log)
- Monday owner digest of devices near or past your date

**Who it is for:** small phone, laptop and electronics repair shops that keep tickets in a Google Sheet and chase pickups by hand.

**Important:** abandoned-property, storage-fee and disposal rules vary by state and country; check yours. Not legal advice. Needs an n8n instance, Google account and email account; Twilio is optional. Tested in a local simulator only, not against live n8n, email, SMS or Google. Get customers' permission to message them.

Price: Rs 12,600 PKR (about $45 USD)
