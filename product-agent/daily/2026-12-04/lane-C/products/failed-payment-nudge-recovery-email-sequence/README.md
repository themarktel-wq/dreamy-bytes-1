# Failed Payment Nudge: Recovery Email Sequence n8n Flow

An n8n workflow that receives a failed-payment event, logs it to a Google Sheet, then waits and sends up to three friendly reminder emails with the update-payment link (default day 1, 3 and 7). Before each email it checks the sheet and stops if the customer has paid. The last email says the subscription will be paused on a date you set.

**What you get**
- Webhook trigger (POST JSON) -> validation -> log to a Recoveries sheet
- Three Wait steps with editable days (Config: step1Days, step2Days, step3Days, pauseAfterDays) and a check that the day numbers are in order
- Before each email: reads the sheet and stops if paid = yes or status = paid for that event
- Friendly copy for reminder 1, reminder 2 and a final notice with a pause date; includes the update link and amount
- Invalid events (bad email, non-https link, no subscription id, zero amount) are ignored; names are stripped of line breaks
- Sample payload, sample sheet and a setup guide

**Who it is for:** Subscription box and small subscription businesses that want to recover failed payments without a paid dunning tool.

**Notes:** sample data is made up, not real results or market benchmarks. This is a planning and record-keeping tool; it is not legal, tax or financial advice.

Price: Rs 8,120 PKR (about $29 USD)
