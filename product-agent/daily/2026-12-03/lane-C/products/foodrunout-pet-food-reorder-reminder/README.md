# FoodRunOut: Pet Food Reorder Reminder n8n Flow

A daily n8n workflow that reads a Google Sheet of customers (bag size, daily feed rate, last purchase), predicts the day each customer runs out of food and sends a store-branded reminder by email, so repeat sales do not drift to chain autoship programs. Includes a sample sheet and a setup guide.

**What you get**
- Schedule trigger every day at 08:00 -> Google Sheets read -> run-out prediction (bag kg / kg per day) -> reminder within your window (default 5 days before run-out)
- No repeat nagging: writes last_reminded back to the sheet; cooldown and a lapse limit (defaults 10 and 21 days) are editable
- Email by default; WhatsApp Cloud API node ready for you to configure (channel switch in Config)
- Skips inactive customers, bad dates or numbers and rows without the needed contact detail
- Sample customers sheet (csv and xlsx) and a step-by-step SETUP guide

**Who it is for:** Independent pet shops that want a reminder system of their own without a subscription fee.

**Notes:** the sample data is made up, not real results or market benchmarks. This is a record-keeping and planning tool; it is not legal, tax or veterinary advice.

Price: Rs 8,120 PKR (about $29 USD)
