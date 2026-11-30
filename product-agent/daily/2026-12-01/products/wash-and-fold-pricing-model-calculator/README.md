# Wash-and-Fold Pricing Model Calculator

A single-file calculator for wash-and-fold shops and laundry delivery startups. Enter your typical orders and your costs, set your prices under three models (per pound, per bag, per item) and see the weekly revenue, cost and profit of each, the profit per order and per machine hour, and the effect of your minimum order and delivery fee. Print a customer price sheet for the model you choose. Open `index.html` in any browser. No install, no account, works offline; your inputs stay in this browser.

## What you get
- Order mix table (up to as many order types as you add): orders per week, pounds, bags, garments, bulky items and the share delivered
- Prices for each model: per pound (rate, minimum, delivery fee, bulky fee); per bag (price, what a bag holds, overweight charge, minimum, delivery, bulky); per item (price per garment, minimum, delivery, bulky)
- Costs: labor per hour, labor minutes per pound and per order, utilities and detergent per pound, supplies per order, extra cost per bulky item, delivery cost, card fee %, and how many pounds a machine-hour handles
- Result by model: weekly revenue, cost, profit, margin, profit per order and profit per machine hour, with the highest weekly profit highlighted; profit and margin per order type for each model
- Printable customer price sheet (prices only, no costs); saves in your browser; works offline; phone friendly

## How it works
Revenue per order = the larger of the base price and the minimum order, plus bulky fees, plus the delivery fee for the share of orders delivered. Cost per order = labor (minutes per pound x pounds + minutes per order) / 60 x wage + utilities per pound x pounds + supplies + bulky extra cost + delivery cost for the share delivered + card fee on revenue. Weekly figures weight each order type by orders per week. Machine hours = pounds / pounds per machine-hour.

## Good to know
The starting numbers are examples. The reference prices at the bottom of the tool come from public web pages, are indicative only and are not used in any calculation. The result is arithmetic on your inputs: customers react to price models differently, so a model that earns more on paper may lose orders. It does not include rent, tax or equipment costs beyond what you enter.

## Who it is for
Wash-and-fold shops, laundromat drop-off services and laundry delivery startups deciding how to price.

Price: Rs 7,000 (about USD 25), one-time. PKR is an approximate conversion at about Rs 280 per USD.
