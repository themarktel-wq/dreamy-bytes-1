# LoadCheck: Per-Load Profit with Deadhead and Break-Even Rate

A single-file load checker for independent dispatchers, owner-operators and small carriers. Enter your truck's costs once, then for any offered load enter the miles and the rate: LoadCheck counts the empty (deadhead) miles, tolls, fuel surcharge, the dispatch fee and detention, and tells you in seconds whether the offered rate is above or below break-even on TOTAL miles, with a counter-offer for your target margin. Open `index.html` in any browser. No install, no account, no subscription, works offline.

## What you get
- **Truck profile (saved):** weekly fixed costs (truck payment, insurance, permits, other), planned weekly miles (loaded plus empty), variable cost per mile entered directly or built from miles per gallon, fuel price, maintenance and tires; driver pay (none, per mile driven, or percent of gross); dispatch fee percent; target margin; an editable reference cost per mile.
- **Load check:** loaded miles, deadhead miles to pickup, optional deadhead after delivery, a flat line-haul or a rate per loaded mile, fuel surcharge, tolls, lumper/other costs, detention hours and rate.
- **Result:** total miles, deadhead percent, gross, cost of the load, dispatch fee, net, rate per loaded mile, rate per total mile against your break-even rate per total mile, a green / amber / red verdict (meets your target margin / profit but thin / loss), the break-even line-haul and a counter-offer line-haul with the per-loaded-mile equivalent.
- **Formulas shown on screen:** break-even rate per total mile = weekly fixed costs / planned weekly miles + variable cost per mile; net = gross - (total miles x break-even rate + tolls + other + percent driver pay) - dispatch fee.
- Load history with recalculation, CSV export, JSON backup and restore. Data stays in your browser.
- Five fictional sample loads, including one that looks fine on loaded miles but loses money, so you can see how it works; remove them with one click.

## Who it is for
Independent dispatchers and owner-operators or small carriers who decide whether to accept loads and want deadhead and fees counted before saying yes.

## Good to know
- The starting costs are examples only. The reference cost per mile starts at an industry average from a published trucking-cost study (2025 data, $2.336 per mile): check the source and replace it with your own number. It is only a comparison.
- The tool is only as good as your cost numbers. It does not know broker credit, time value, taxes or what you can legally charge, and it gives no regulatory advice.
- Tested in Chromium at desktop and 375 px phone width; not tested in Safari or Firefox.

Price: Rs 9,800 (USD 35)
