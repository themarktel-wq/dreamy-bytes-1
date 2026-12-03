# StaleStock Alert: Aging Listing Markdown n8n Flow

A weekly n8n workflow that reads your Listings sheet, finds listings that have been up too long, suggests a markdown by age tier (never below cost plus your minimum profit), drafts a price-drop message and emails you one digest.

**What you get**
- Schedule trigger every Monday 08:00 -> Google Sheets read -> age and tier calculation -> sheet update (last_flagged, suggested_price) -> one email digest
- Editable tiers (default 30 days 10%, 60 days 20%, 90 days 30%), minimum profit and cooldown days
- Handles missing cost, items with no room to mark down and rows with bad dates
- Telegram digest node included but disabled until you add your bot
- Sample listings sheet (csv and xlsx) and a SETUP guide. The workflow never changes prices on a platform

**Who it is for:** Resellers with 100 or more active listings who forget to review old stock.

**Notes:** the sample data is made up, not real results or market benchmarks. This is a record-keeping and planning tool; it is not legal, tax or financial advice.

Price: Rs 7,000 PKR (about $25 USD)
