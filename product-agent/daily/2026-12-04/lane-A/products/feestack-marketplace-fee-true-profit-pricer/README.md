# FeeStack: Per-Order Marketplace Fee and True Profit Pricer

A single-file pricing tool for part-time makers who sell on Etsy-style marketplaces and price by feel. Enter a product and FeeStack stacks the listing fee, transaction fee, payment processing, the optional offsite-ads fee, shipping label, packaging, materials, labour, ad spend and a refund reserve, then shows the net profit per order, the price you need for your target margin and how much a small order is squeezed by the fixed fees. Open `index.html` in any browser. No install, no account, no subscription, works offline.

## What you get
- **Fee profile (editable):** listing fee and sales per listing renewal, transaction %, payment processing % plus a fixed fee, offsite-ads % with a per-order cap and a "applies to X% of orders" setting, your hourly wage target, target margin, currency symbol. The starting numbers are examples for a US Etsy-style marketplace taken from third-party guides: **verify them on the marketplace's own fee page** and edit every one.
- **Product entry:** item price, shipping charged to the buyer, shipping label cost, packaging, materials, labour minutes, ad spend per sale, expected refunds (% of the order).
- **Result:** every fee and cost line, net per order, margin, the net if Offsite Ads applied to that order, and a green / amber / red verdict against your target margin.
- **Price for target margin:** a closed-form solution (shown in the Help tab) that includes the offsite-ads cap; plugging the price back in gives your target margin exactly.
- **Fixed-fee squeeze table:** the same product at item prices of 10, 20, 40 and 60, showing fees as a share of the order, net and margin.
- **All products:** up to 50 products sorted by margin, CSV export, JSON backup and restore. Data stays in your browser.
- Three fictional sample products so you can see it working; remove them with one click.

## Who it is for
Part-time makers and small craft sellers on Etsy-style marketplaces who want to see what an order really earns and where small orders lose money.

## Good to know
- Marketplace fees and rules (including how offsite ads apply) change and sources disagree: the numbers are yours to edit and verify. The tool does arithmetic only.
- No sales tax, currency conversion or income tax is modelled, and no tax advice is given.
- Sample products and costs are fictional examples.
- Tested in Chromium at desktop and 375 px phone width; not tested in Safari or Firefox.

Price: Rs 8,120 (USD 29)
