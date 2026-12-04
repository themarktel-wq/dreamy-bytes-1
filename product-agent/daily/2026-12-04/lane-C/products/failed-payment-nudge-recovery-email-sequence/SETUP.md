# Failed Payment Nudge setup (about 20 minutes)

1. In n8n choose Workflows > Import from file and pick `failed-payment-nudge.json`.
2. Create a Google Sheet with a tab named **Recoveries**. Import `sample/recoveries-header.xlsx` (or paste the header from the csv). Copy the sheet ID from the URL into the **Config** node (sheetId).
3. In Config set businessName, supportEmail, emailFrom, step1Days (1), step2Days (3), step3Days (7) and pauseAfterDays (10, at least step3Days). Days are counted from the failed payment.
4. Attach credentials on nodes with a warning icon: Google Sheets OAuth2 and your SMTP account.
5. Copy the Production URL of the Webhook node into your billing tool, Zapier, Make or another n8n flow and POST JSON like `sample/failed-payment-event.json` whenever a payment fails. Required: subscription_id, customer_email, an https update_url and an amount above 0.
6. IMPORTANT, the stop rule: before each email the workflow reads the Recoveries sheet and stops if the row for that event_id has `paid` = yes (or `status` = paid). Make sure something sets that cell when the customer pays (by hand, or with a second flow from your billing tool). Otherwise the sequence keeps sending until it ends.
7. Test with your own email first, then activate the workflow.

## What you should know
- Events with an invalid email, a non-https link, no subscription_id or an amount of 0 are ignored: nothing is sent or stored.
- The workflow only keeps running while n8n is running and the Wait nodes can resume (self-hosted n8n needs persistent storage).
- Only email customers you have a billing relationship with, and edit the wording to match your terms. Consent and messaging rules differ by country.
- Tested in a simulator only, never in a live n8n. The Sheet-poll alternative mentioned in the plan was not built.
