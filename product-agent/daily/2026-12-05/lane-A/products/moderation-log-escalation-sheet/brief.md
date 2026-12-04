# Brief: Moderation Log and Escalation Sheet (d20261205-A09)
- Lane A, niche: community managers. Type: xlsx (not software). Price USD 19 / PKR 5,320.
- Unique concept: incident log for community moderators with rule triggered, action, member history, repeat-offender count, time spent and escalation, with a monthly summary of the rules most often hit and moderation hours. Evidence (research-community-managers.md): M2, community-professional surveys on workload visibility, value accountability and burnout (vendor-reported figures; confidence low). No survey figure is used as a target or default.
- Persona: community manager or moderator team of 1-5.
- Build: tools/sheets (openpyxl) with expected-value checks recalculated by LibreOffice (`qa/build_xlsx.py`, `qa/verify.py`).
- Spec followed: Rules (with user-defined ladder), Incidents, Members (COUNTIF and thresholds), Summary (per month, top rules via helper rank, minutes per moderator, escalation rate, repeat offenders), data validation lists, 25 sample incidents.
- Deviations: added a suggested-action and consistency column based on the user's own ladder and the member's earlier incidents (the log must be in date order).
