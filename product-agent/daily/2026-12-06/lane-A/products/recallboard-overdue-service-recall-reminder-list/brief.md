# Brief: RecallBoard (d20261206-A01)
- Lane A, niche: veterinary clinic admin. Type: html tool (software). Price USD 29 / PKR 8,120.
- Unique concept: recall list for a clinic's own service types (names and intervals entered by the clinic; no clinical content) showing who is due, overdue and unreachable, with reminder templates and a weekly outreach list sized to the front desk's capacity. Evidence (research-veterinary-clinic-admin.md): V2, a vendor citing AVMA data that many practices have practice-management software but fewer use integrated client-communication tools (vendor-sourced, Low-Med); V4, AAHA compliance research on why owners decline or delay care (qualitative). No figure is used in the product.
- Persona: practice manager of a small independent vet clinic.
- Build: single-file index.html, vanilla JS, localStorage, no network, CSV import and export, JSON backup.
- Spec followed: clients, pets, service types, recall items with next due = last + interval, statuses and a contact log; overdue / due-soon / outreach (capacity K) / stats; templates; tests for next-due, overdue, capacity picking and status transitions.
- Deviations: outreach also applies a "do not re-contact within N days" rule so the weekly list rotates; stats use a "worked list" definition documented in Help.
