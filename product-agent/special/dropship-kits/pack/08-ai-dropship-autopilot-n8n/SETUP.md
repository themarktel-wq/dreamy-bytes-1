# Setup guide

Import each JSON in n8n (Workflows > Import from file), add credentials, edit the Config node, then activate.

## 01-order-to-supplier.json
## Order to supplier: log, brief the supplier, confirm to the customer
When a Shopify order arrives, logs it in your Orders sheet, emails your supplier a clean fulfilment brief (items and address), and sends the customer an honest confirmation with the delivery window you set. Stops with an error instead of sending a half-filled order.

**Setup**
1. Shopify admin > Settings > Notifications > Webhooks > Create webhook: event Order creation, format JSON, URL = the Production URL of the Webhook node.
2. Google Sheet: add a tab called Orders with header row: order, email, first, items, address, phone, total, date, tracking, status, ship_date, review_asked, delay_noticed. Put the sheet ID in Config (sheetId).
3. Set supplierEmail, emailFrom and deliveryDays (be honest about real delivery times) in Config.
4. Attach credentials: Google Sheets OAuth2 and your SMTP account. Send a test order first.

## 02-tracking-updater.json
## Tracking updater: email customers when you add a tracking number
Every hour checks the Orders sheet. When you (or your supplier) paste a tracking number next to an order marked NEW, the customer gets a tracking email and the row becomes SHIPPED with today as ship_date.

**Setup**
1. Uses the same Orders tab as workflow 01. Fill the tracking column when the supplier sends you a number.
2. Set trackingUrl in Config to your preferred tracking page (the number is added to the end).
3. Attach Google Sheets and SMTP credentials. Run once with Execute workflow, then activate.

## 03-abandoned-cart-ai.json
## Abandoned cart: AI writes a short friendly reminder
When a checkout is abandoned, an AI model drafts a short, honest reminder (no fake urgency, no invented discounts) listing what was left in the cart, then emails it and logs it. Uses your own AI key.

**Setup**
1. Shopify webhook: event Checkout creation or an abandoned-checkout app that can POST JSON, pointing at the Production URL.
2. Create an HTTP Header Auth credential named exactly as shown on the AI node (Authorization: Bearer YOUR_KEY). Works with OpenAI or any OpenAI-compatible service: set aiBaseUrl and aiModel in Config.
3. Add a Reminders tab to the sheet (any header). Always read the first few AI emails before enabling this for real customers.
4. Check local rules on marketing emails and consent before sending.

## 04-ai-product-description.json
## AI product description writer: title, benefits, SEO and honest claims
Send a product name and a few facts. An AI model writes a clean description, 5 benefit bullets, an SEO title and meta description, and a short FAQ, with a rule against medical, safety and made-up claims. The result is emailed to you and saved to a Descriptions tab.

**Setup**
1. POST JSON {title, facts, audience, price} to the Production URL (a simple form, Zapier-style tool, or curl).
2. Add the AI credential (see workflow 03) and a Descriptions tab in the sheet.
3. Always read AI copy before publishing. It can be wrong. Add real facts: it can only use what you give it.

## 05-review-request.json
## Review request: ask after delivery, once
Every day finds orders shipped a set number of days ago that have not been asked yet, emails a polite review request with your review link, and marks them so nobody is asked twice.

**Setup**
1. Uses the Orders tab (ship_date is filled by workflow 02).
2. Set reviewLink and reviewAfterDays in Config. Only ask for honest reviews: never offer money or gifts for positive ones.
3. Attach Google Sheets and SMTP credentials.

## 06-late-delivery-watch.json
## Late delivery watch: warn the customer before they ask
Every morning finds shipped orders that are past your promised delivery days and emails each customer an honest update with a refund option, then emails you the list. Fewer angry tickets and fewer disputes.

**Setup**
1. Set promisedDays in Config to the delivery window you advertise.
2. Uses the Orders tab. Chase the carrier or supplier for every order in your daily list.
3. Attach Google Sheets and SMTP credentials.

## 07-daily-sales-digest.json
## Daily sales digest: yesterday at a glance
Every morning emails you yesterday's orders, revenue, items sold and orders waiting for tracking, plus how many orders are late. One look, no dashboard.

**Setup**
1. Uses the Orders tab (date column is the order date, total like "USD 44.80").
2. Set ownerEmail and promisedDays in Config. Attach Google Sheets and SMTP credentials.

## 08-cod-confirmation.json
## COD order confirmation: text the buyer before you ship
For cash-on-delivery orders, sends the buyer an SMS asking them to confirm the order and address (reply YES), and pings you in Slack. Orders that are not confirmed can be held, which cuts refused parcels and wasted shipping.

**Setup**
1. Create a Twilio account (or swap this node for your local SMS or WhatsApp provider). Add Basic Auth credentials named as shown on the node and set twilioSid and twilioFrom in Config.
2. In Shopify, create an Order creation webhook that only fires for COD (use a flow or payment-gateway filter) pointing at the Production URL.
3. Reading replies is up to you: when a buyer answers YES, change the order status in your Orders sheet. Follow local SMS rules and get consent.


Shared Google Sheet: tab Orders with header row order, email, first, items, address, phone, total, date, tracking, status, ship_date, review_asked, delay_noticed. Extra tabs: Reminders, Descriptions.
