# RideNet: Delivery Shift Profit per Hour and per Mile Tracker

A single-file shift log for solo couriers and food or parcel delivery riders. Enter each shift (gross pay with tips, app fees, distance, deliveries, start and end time) and RideNet nets out fuel and a vehicle cost per distance unit that YOU choose, then shows the true profit per hour, per kilometre or mile, and per delivery for each app, weekday and week. Open `index.html` in any browser. No install, no account, no subscription, works offline. Works with any currency symbol (USD, GBP, PKR) and kilometres or miles.

## What you get
- Shift entry with a live preview (hours, fuel, vehicle cost, net, net per hour). An end time earlier than the start counts as a shift past midnight.
- Calculations: fuel cost = distance / fuel economy x fuel price; vehicle cost = distance x your other cost per distance unit (wear, tyres, insurance share; blank means 0); **net = gross - fees - fuel - vehicle cost**; net per hour, per distance unit and per delivery. Totals use sums, not averages of averages.
- Summary by app or client, by weekday and by week (starting Monday), the five lowest-paying shifts by net per hour, and the break-even fuel price: the fuel price at which your recorded shifts would net exactly zero.
- Settings: currency symbol, kilometres (litre, km per litre) or miles (gallon, miles per gallon), fuel price, fuel economy, other cost per distance unit, and an optional reference-rate box you fill in yourself (for example a published mileage rate: look it up at the official source).
- CSV export, JSON backup and restore. Data stays in your browser.
- Twelve fictional sample shifts across three made-up apps and example settings so you can see it working; remove the sample shifts with one click.

## Who it is for
Solo couriers and delivery riders (car, motorbike or bicycle with a running cost) who work one or more apps or direct clients and want to know which shifts are not worth riding when fuel prices move.

## Good to know
- The starting settings (fuel price 3.50 per litre, 15 km per litre, 0.10 per km) are examples, not market figures: enter your own.
- Time spent waiting between shifts, taxes and your own income needs are not counted. **This tool gives no tax advice**: what you may deduct depends on where you live and how you are registered.
- It does not track GPS or connect to any app: you type the numbers in.
- Tested in Chromium at desktop and 375 px phone width; not tested in Safari or Firefox.

Price: Rs 8,120 (USD 29)
