# Brief: RepairTicket (d20261129-04)
- Niche: repair shops. Type: html tool (software). Price USD 35 / PKR 9,800 (1 USD = 280 PKR).
- Unique concept: counter app recording device, pre-existing damage checklist, quoted price and the time/method the customer approved it, then a pickup countdown using the shop's own abandoned-device rule. Evidence R3 (research-repair-shops.md): real shop policies describe abandonment after 30 days unresponsive or 60 days unpaid, 3 free days then $10/day storage, warranties 30-90 days, data-loss disclaimers, messy phone/text approvals; enforceability varies (Med). R2: shop software $29-$199/month (Med-Low).
- Persona: phone/laptop repair counter owner. Pain: disputes about damage and approvals; uncollected devices.
- Build: single-file index.html, pure JS, localStorage, CSV/JSON export.
- No legal text is built in; example policy numbers are editable. Passcodes are never stored (flag only).
- Deviations from plan: added a "waiting approval" status, contact-attempt log (abandoned requires a user-set minimum), optional storage-fee cap and a re-approval warning when the final price exceeds the approved amount.
