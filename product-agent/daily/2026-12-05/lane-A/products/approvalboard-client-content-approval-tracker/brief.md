# Brief: ApprovalBoard (d20261205-A11)
- Lane A, niche: social media managers. Type: html tool (software). Price USD 29 / PKR 8,120.
- Unique concept: board where every post for every client has a status and due date, showing which clients are blocking the calendar and for how long, with chase-message templates. Evidence (research-social-media-managers.md): S2, a marketer poll listing internal approvals as a workflow bottleneck (22%, Low-Med; the figure is not used in the product) and workload / burnout context. Per-client averages come only from the user's own data.
- Persona: freelance social media manager with 3-10 clients.
- Build: single-file index.html, vanilla JS, localStorage, no network, CSV import and export, JSON backup.
- Spec followed: clients with approval limits, post fields, kanban by status, waiting-on-client list with days vs limit, publish-risk list, per-client averages, editable templates (send, reminder 1, reminder 2, final); a 20-post fixture test covers the overdue list, risk list and averages.
- Deviations: the final reminder template is an editable example ("published as drafted"), flagged in the Help tab and README as wording to match the user's own agreement.
