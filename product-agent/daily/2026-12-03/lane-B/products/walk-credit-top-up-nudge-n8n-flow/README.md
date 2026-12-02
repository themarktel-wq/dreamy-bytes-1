# Walk Credit Top-Up Nudge n8n Flow

Two importable n8n workflows plus a sample sheet for dog walkers who sell 5, 10 or 20-walk packs. After each walk the flow subtracts one credit; when a client is down to your threshold (default 2 walks) it emails them a payment link, at most once a week. At zero it sends a final note and alerts you. It aims to get payment before the next walk instead of chasing it afterwards.

**What you get**
- `workflows/walk-credit-01-walk-completed.json`: webhook you call after each walk (`{"client_id":"C001"}` or `{"email":"..."}`); counts the walk, nudges, sends the final note, flags unpaid walks and unknown clients
- `workflows/walk-credit-02-daily-nudge.json`: runs daily at 8:00; nudges low packs, sends final notes, resets flags when you add credits
- `Credits-sample.xlsx`: the sheet layout with sample (fictional) rows and a Start Here tab
- Editable message templates in the Config node; optional SMS step (Twilio, disabled by default)

**Setup (about 15 minutes)**
1. Upload `Credits-sample.xlsx` to Google Sheets (tab name `Credits`). Put the sheet ID in the Config node.
2. n8n > Import from file for both workflows. Fill the Config node: your name, business, your email, threshold and repeat days, templates.
3. Attach credentials: Google Sheets OAuth2 and SMTP. Enable and configure the SMS node only if clients agreed to texts.
4. Copy the webhook Production URL from workflow 1 into whatever marks a walk complete (a button, a Zap, an app webhook, or a bookmark for yourself). Test with your own email as a client, then activate both.

**Who it is for:** Solo walkers and small walking businesses selling prepaid packs.

**Notes**
- Needs your own n8n (self-hosted or cloud) and a Google account. No secrets are included; credentials are attached inside n8n.
- Tested only in a local simulator with mocked services. Not yet run against live n8n, Google Sheets, SMTP or Twilio. A node may ask you to re-select a field on import.
- Dates are written as YYYY-MM-DD in UTC. Messaging consent rules vary by region.

Price: Rs 10,920 PKR (about $39 USD)
