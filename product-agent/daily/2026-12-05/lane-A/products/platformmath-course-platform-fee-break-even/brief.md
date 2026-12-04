# Brief: PlatformMath (d20261205-A01)
- Lane A, niche: course creators. Type: html tool (software). Price USD 29 / PKR 8,120.
- Unique concept: compares course platforms on the creator's own expected sales: monthly fee, transaction fee %, processing, annual billing and tier jumps, with the sales level where each plan wins. Evidence (research-course-creators.md): C2, affiliate/competitor blog figures for Teachable, Podia, Thinkific and Kajabi that conflict (Low-Med): they appear only as labelled, editable EXAMPLE rows ("verify on the official page"); no platform's current price is asserted.
- Persona: solo course creator or coach choosing or leaving a platform.
- Build: single-file index.html, vanilla JS, localStorage, no network, CSV/JSON export, print CSS.
- Spec followed: the plan's test (39 + 7.5% vs 119 + 0% crosses at 80 / 0.075 = 1,066.67), effective fee percents, and best-plan-per-revenue-range (checked against a brute-force scan) are in the core tests.
- Deviations: the example Mover plan fee is 42 (example) so the sample shows three winning ranges; the "bands" are the intervals between crossover points rather than fixed 5k bands (a levels table with user-set revenue levels is also shown).
