# Brief: LoadCheck (d20261203-A06)
- Lane A, niche: logistics dispatchers. Type: html tool (software). Price USD 35 / PKR 9,800.
- Unique concept: load check that counts deadhead miles, tolls, fuel and the dispatch fee, says whether an offered rate is above break-even on total miles, and gives a counter-offer. Evidence (research-logistics-dispatchers.md): L2 industry average cost $2.336 per mile (2025 data, trade press; shown only as an editable reference, small carriers' costs differ); L3 break-even method (fixed costs over total miles plus variable cost per mile; deadhead raises the needed loaded-mile rate); L4 dispatch fees cited as roughly 5-10% of gross (varied sources: the product uses a user-entered percent, with 8% only as a labelled example).
- Persona: independent dispatcher or owner-operator / small carrier.
- Build: single-file index.html, vanilla JS, localStorage, no network, CSV/JSON export.
- Spec followed: the plan's formulas and example (loaded 800, deadhead 100, flat 2000, fixed 1500 over 3000 miles, variable 1.2, 8% dispatch -> cost 1530, dispatch 160, net 310, 2.22 per total mile vs 1.70 break-even) are in the core tests, plus a losing example at 16.7% deadhead.
- Deviations: counter-offer uses a target margin on gross (net / gross) rather than a flat addition; detention is revenue only; driver pay options added (none / per mile / percent).
