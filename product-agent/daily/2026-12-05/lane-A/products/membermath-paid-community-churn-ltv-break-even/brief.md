# Brief: MemberMath (d20261205-A06)
- Lane A, niche: community managers. Type: html tool (software). Price USD 29 / PKR 8,120.
- Unique concept: calculator for paid-community owners that turns monthly joins, churn and price into lifetime value, expected members after 12 months, what better retention is worth, and a cohort table for early cancellations, using the owner's own numbers. Evidence (research-community-managers.md): M3, vendor-sourced paid-community churn ranges (monthly 3-9% by model, Low-Med, one annual figure not comparable) shown only in an editable, unverified reference box; M4, onboarding guidance (qualitative). No churn benchmark is used as a default or target.
- Persona: owner or manager of a paid membership community.
- Build: single-file index.html, vanilla JS, localStorage, no network, CSV/JSON export.
- Spec followed: LTV = ARPU x (1 - fee) / churn, lifetime = 1 / churn, the projection m_{t+1} = m_t (1 - churn) + joins, break-even members, retention uplift of 1 and 2 points, cohort table; the plan's example (price 49, churn 5% -> 20 months; LTV 49 x 0.95 / 0.05) is in the core tests.
- Deviations: the plan text quotes LTV as 930.9; the exact value is 931.00 and is what the tool shows. Early cancellations are percentages of the original cohort.
