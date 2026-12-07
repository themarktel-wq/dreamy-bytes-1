# Brief: Handover (d20261207-A02)
- Lane A, niche: car-hire desks. Type: html tool (software). Price USD 35 / PKR 9,800.
- Unique concept: counter tool recording each vehicle's condition before and after a rental (odometer, fuel, damage marks on a body diagram, accessories, signatures), comparing out against in, computing fuel and mileage charges from the desk's own policy and printing a signed report.
- Evidence: K4 (research-car-hire-desks.md): damage, fuel and mileage disputes. No rate, allowance or legal figure is built in.
- Build: single-file index.html, vanilla JS, localStorage, no network, canvas signatures, CSV export, JSON backup and restore, print layout.
- Spec followed: vehicle list, rental record, check-out and check-in forms, SVG views with numbered marks, photo references, canvas signatures, distance, mileage overage, fuel charge (same level or full-to-full), new damage diff, print layout, tests of fuel/mileage and the damage diff.
- Deviations: five views (front, back, left, right, top) instead of top/side/front/back; the damage diff uses an explicit link from a check-in mark to a check-out mark (auto-suggested by same view and type within a distance) rather than matching by number alone; rental days are the days between the two dates (at least 1); damage is not priced.
