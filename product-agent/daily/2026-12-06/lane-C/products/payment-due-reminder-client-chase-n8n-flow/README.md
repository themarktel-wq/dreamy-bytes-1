# Payment Due Reminder: Client Chase n8n Flow

A daily n8n workflow that reads your Payments sheet, emails each client a reminder before a payment is due (7, 3 and 0 days by default) and emails you one list of overdue payments, most overdue first. It records which reminders were sent so nobody is reminded twice.

**What you get**
- Schedule trigger daily at 08:00 -> Google Sheets read -> due-date logic -> client reminder email + sheet update, or overdue digest to the agent
- Editable reminder days, payment instructions text and a sendToClients switch for safe testing
- Catches up when a day was missed (sends the earliest missed stage once, never repeats a stage)
- Skips paid rows, bad dates, zero amounts and invalid emails (invalid emails still show in the overdue list with a note)
- Sample payments sheet (xlsx and csv) and a SETUP guide

**Who it is for:** Advisors tracking many staged client payments.

**Notes:** the sample data is made up, not real results or market benchmarks. This is a planning and record-keeping tool; it is not legal, tax or financial advice.

Price: Rs 8,120 PKR (about $29 USD)
