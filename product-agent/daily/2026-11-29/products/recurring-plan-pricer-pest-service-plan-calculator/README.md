# Recurring Plan Pricer: Pest Service Plan Calculator

A single-file calculator that prices a recurring pest-control service plan from your own per-visit cost, a callback allowance that you set, and a target margin. Compare quarterly, bi-monthly and monthly plans side by side, see the price per visit and per year, the profit and margin per year, and print a customer price sheet. Open `index.html` in any browser. No install, no account, works offline; your inputs stay in this browser.

## What you get
- Cost settings: technician labor, vehicle and overhead per hour, service and drive minutes per visit, materials per visit; initial-service minutes and materials, and the initial service fee you charge
- Callback allowance % (entirely your own estimate), target margin %, and an option to round the per-visit price up to a step you choose
- Plan comparison table (names and visits per year are editable, four rows): annual cost, price per visit, annual price, profit and margin per year, first-year profit including the initial fee
- Optional "price you charge today" for each plan: margin at today's price and the callback % that would make the plan break even
- Callback allowance test: profit and margin at 0, 5, 10, 15, 20 and 30% extra callback cost
- Printable customer price sheet with prices only (no costs or margins); saves in your browser; works offline; phone friendly

## How it works
Visit cost = (service + drive minutes) / 60 x (labor + vehicle + overhead per hour) + materials. Annual cost = visits x visit cost x (1 + callback allowance). Price = annual cost / (1 - target margin). Callbacks are return visits that you do not charge for; the allowance spreads their cost across the plan.

## Good to know
The starting numbers are examples. This tool does not claim any typical callback rate, retention rate or margin for pest control: the callback allowance is whatever you enter, so check it against your own records. It prices service plans only; it does not cover chemical regulations, licensing or record-keeping.

## Who it is for
Small pest control company owners who price recurring plans by gut and want to know the yearly margin of each plan.

Price: Rs 8,100 (about USD 29), one-time. PKR is an approximate conversion at about Rs 280 per USD.
