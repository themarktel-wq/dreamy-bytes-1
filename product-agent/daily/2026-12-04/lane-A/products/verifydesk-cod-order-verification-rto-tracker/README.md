# VerifyDesk: COD Order Verification and RTO Tracker

A single HTML desk for cash-on-delivery stores (Pakistan and similar markets) that want to know their own RTO (return to origin) numbers. Log each order with date, customer, phone, city, product, price, ad source, courier and shipping cost, then record the verification (none, call, WhatsApp or OTP), the number of attempts, the result (confirmed, no answer, refused) and the outcome (pending, delivered, RTO, cancelled) with an RTO reason. VerifyDesk shows the RTO rate (RTO divided by dispatched, where dispatched means delivered plus RTO) for any date range, broken down by city, courier, product, verification method and ad source, with a direct comparison of verified and not-verified orders from your own data. The money lost on each RTO is worked out as shipping out + return shipping + packaging + a damaged-goods share of the price, using costs you set, and totalled per week. A high-risk rule builder lets you choose conditions (city list, order value, new customer, not verified; any or all) and back-tests them on your past orders: how many would have been flagged and what their RTO rate was. Print a weekly report, import and export CSV, back up as JSON. Optional Urdu labels for tabs and totals. Data stays in your browser; nothing is uploaded.

**Features**
- Order log with verification, attempts, result, outcome and RTO reason
- RTO rate overall and by city, courier, product, method and source; date range filter
- Verified vs not verified RTO comparison
- Cost per RTO and total loss, with return shipping, packaging and damage % you set
- High-risk rule builder with back-test on your own orders
- Printable weekly report; CSV import and export; JSON backup and restore
- Works on phone and desktop

**Who it is for:** COD dropshippers and online store owners in Pakistan or similar markets with high RTO and no record of which verification works.

**Notes:** the 20 starting orders are examples. Every rate and loss comes only from the orders you enter; no outside RTO rates are assumed, and any RTO figures quoted in vendor or market material are claims, not measured by this tool. The back-test describes past orders and does not predict future ones. Not financial advice.

Price: Rs 9,800 PKR (about $35 USD)
