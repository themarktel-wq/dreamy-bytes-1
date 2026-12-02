# FoodRunOut setup (about 20 minutes)

1. In n8n choose Workflows > Import from file and pick `foodrunout-reminder.json`.
2. Create a Google Sheet with a tab named **Customers**. Import `sample/customers-sample.xlsx` (or paste the header row from the csv). Format the date columns as plain text (YYYY-MM-DD).
3. Open the **Config** node and set: sheetId (from the sheet URL), businessName, shopPhone, shopUrl, emailFrom, remindDaysBefore (default 5), lapseDays (default 21: stop reminding this long after run-out), cooldownDays (default 10).
4. Attach credentials on nodes that show a warning icon: Google Sheets OAuth2 and your SMTP account.
5. Click **Execute workflow** once and check the reminder that is produced (use your own email in a test row). Then activate the workflow.

## Sheet columns
customer_id (unique), customer, email, phone, pet, product, bag_kg (size of the bag in kg), kg_per_day (how much the pet eats a day), last_purchase (YYYY-MM-DD), last_reminded (leave empty; the workflow fills it), status (active / paused).

Run-out date = last_purchase + floor(bag_kg / kg_per_day) days. Update last_purchase when the customer buys again; the next reminder is then scheduled automatically.

## WhatsApp (optional)
Email is the default. To use WhatsApp, set `channel` to `whatsapp` in Config, set up the WhatsApp Business Cloud API, add its token to the WhatsApp node and replace YOUR_PHONE_NUMBER_ID. Do not switch the channel before the node is configured: the run stops with an error and nothing is marked as reminded. Business-initiated WhatsApp messages usually need an approved template: check Meta's current rules.

## Please note
Only contact customers who agreed to receive reminders. Consent and messaging rules differ by country. This workflow was tested in a simulator only, never in a live n8n.
