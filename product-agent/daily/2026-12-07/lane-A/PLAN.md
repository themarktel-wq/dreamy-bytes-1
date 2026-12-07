# PLAN 2026-12-07 lane A

Niches (pool rule, day_index 13, lane A, pool[156..158]): car-hire desks, boat and kayak rentals, ski and surf schools.

14 products planned, 8 software (57%). Stages: build1 5, build2 5, build3 4. Evidence is vendor/aggregator listings, operator policy pages and job postings (Low-Med). Scores are self-assessed /40. Prices: USD with PKR at 280 per USD.

| id | stage | type | name | USD | PKR | score | conf |
|---|---|---|---|---|---|---|---|
| d20261207-A01 | build1 | xlsx | Fleet Utilization and Cost-per-Vehicle Sheet | 24 | 6,720 | 26 | medium |
| d20261207-A02 | build1 | html | Handover: Vehicle Check-Out and Check-In Condition Report | 35 | 9,800 | 27 | medium |
| d20261207-A03 | build2 | html | RentQuote: Daily Rate, Mileage, Fuel and Extras Quote Builder | 29 | 8,120 | 26 | medium |
| d20261207-A04 | build3 | html | FleetBoard: Vehicle Status, Cleaning Turnaround and Service Due List | 29 | 8,120 | 25 | low |
| d20261207-A05 | build2 | xlsx | Vehicle Buy, Hold or Sell Sheet (rental-fleet break-even per car) | 24 | 6,720 | 25 | medium |
| d20261207-A06 | build1 | html | SeasonSim: Rental Season Utilization, Weather Days and Price Planner | 35 | 9,800 | 26 | medium |
| d20261207-A07 | build2 | html | RainCheck: Cancellation, Weather and Refund Policy Builder and Calculator | 29 | 8,120 | 26 | medium |
| d20261207-A08 | build3 | xlsx | Craft and Equipment Maintenance Log (engine hours, repairs, safety gear counts) | 19 | 5,320 | 24 | low |
| d20261207-A09 | build1 | xlsx | Fuel Burn and Surcharge Sheet for Motorised Rentals | 19 | 5,320 | 24 | medium |
| d20261207-A10 | build3 | html | DockBoard: Today's Rentals, Late Returns and Handover Checklist | 29 | 8,120 | 25 | low |
| d20261207-A11 | build1 | html | LessonGrid: Instructor, Group Size and Session Scheduler for Ski and Surf Schools | 35 | 9,800 | 26 | medium |
| d20261207-A12 | build2 | html | LessonProfit: Lesson Price, Instructor Cost and Booking Fee Calculator | 29 | 8,120 | 26 | medium |
| d20261207-A13 | build2 | xlsx | Weather Cancellation Credit and Rebooking Tracker | 19 | 5,320 | 24 | medium |
| d20261207-A14 | build3 | xlsx | Instructor Pay and Incentive Calculator (hourly, private-request, per-student) | 24 | 6,720 | 24 | medium |

## Notes
- Low-confidence plans (build last or drop first): A04 FleetBoard, A08 Maintenance Log, A10 DockBoard.
- Overlap checks vs memory: no car-hire/rental products exist; detailing, courier, dispatch, mover and farm/stable products differ. A07 (boat policy builder + refund calculator) and A13 (ski/surf credit register) are distinct tools (policy text and calculator vs liability tracker).
- Safety/legal scope: no waiver text, safety ratios, insurance or marine/driving regulation content in any product; operators enter their own rules; README notes laws vary.
- Prices/fees/benchmarks in tools are editable examples labelled 'verify'; utilization and margin ranges from vendor sources are shown only as unverified context.
- Not found/blocked: Reddit/Facebook threads, Meta Ad Library, WebFetch tool (search summaries only); no damage-claim or deposit data, no weather-cancellation rates, no lesson price or margin benchmarks, no outfitter or surf school counts, no waiver enforceability research.
- Run note: NSAA 2025-26 skier visits fell ~14% on weak snowfall (weather dependence).
