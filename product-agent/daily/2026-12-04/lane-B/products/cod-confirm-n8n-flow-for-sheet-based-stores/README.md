# COD Confirm n8n Flow for Sheet-Based Stores

Three importable n8n workflows plus a sample sheet for cash-on-delivery sellers who collect orders in a Google Sheet (from Facebook or Instagram forms, a website form or manual entry) and do not use Shopify. New orders get a confirmation message (English or Roman Urdu), customers reply YES or NO, and orders nobody confirms are flagged "call before dispatch" or auto-cancelled, with the reason logged in the sheet.

**What you get**
- `workflows/cod-confirm-01-send-confirmations.json`: every 15 minutes, finds new rows, normalises the phone number to +92 format, sends the confirmation, marks the order awaiting; invalid phone numbers are marked bad-phone and you are emailed
- `workflows/cod-confirm-02-customer-reply.json`: webhook for customer replies (YES / haan / ji / ok confirms, NO / nahi / cancel cancels with the reason logged, anything else is forwarded to you). Accepts WhatsApp Cloud API webhook payloads, Twilio-style fields, or simple JSON
- `workflows/cod-confirm-03-no-reply-check.json`: hourly; flags orders with no reply after your wait time and emails you; optional auto-cancel
- `Orders-sample.xlsx`: sheet layout with fictional sample rows and a Start Here tab
- English and Roman Urdu message templates (editable in the Config node)

**Setup (about 20 minutes)**
1. Upload `Orders-sample.xlsx` to Google Sheets (tab `Orders`); paste the sheet ID into the Config node of each workflow.
2. Import the 3 workflows into your n8n. Fill the Config node: store name, your email, language, wait hours, auto-cancel yes or no.
3. Attach credentials: Google Sheets OAuth2 and SMTP. The WhatsApp Cloud API and SMS nodes are DISABLED until you add credentials and enable the one you use (placeholders only, no secrets included).
4. Point your WhatsApp or SMS provider incoming-message webhook at the Production URL of workflow 2.
5. Test with your own phone number, then activate all three.

**Who it is for:** Cash-on-delivery sellers who want to confirm before dispatch without a monthly app.

**Notes**
- Needs your own n8n (self-hosted or cloud), a Google account and a WhatsApp Business or SMS provider account. WhatsApp business-initiated messages usually need an approved template: check your provider's rules. Customers must have agreed to be contacted.
- Tested only in a local simulator with mocked services. Not run against live n8n, Google Sheets, WhatsApp or SMS. A node may ask you to re-select a field on import.
- Instead of an n8n Wait node, the flow polls the sheet (15 minutes and hourly), which survives n8n restarts.

Price: Rs 10,920 PKR (about $39 USD)
