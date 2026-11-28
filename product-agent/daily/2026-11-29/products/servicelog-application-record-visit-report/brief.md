# Brief: ServiceLog (d20261129-01)
- Niche: pest control. Type: html tool (software). Price USD 35 / PKR 9,800 (1 USD = 280 PKR).
- Unique concept: fill-in form capturing each visit (areas treated, products, EPA registration numbers, quantities, technician) and printing a customer-ready report; record fields are editable because state rules differ. Evidence P4 (research-pest-control.md): vendor/trade sources describe federal floor application records (product name, EPA registration number, total quantity) with state additions, and paper records getting lost (Low-Med); P3: pest software from ~$39 to ~$350/month (Low-Med).
- Persona: solo / 2-tech pest control operator. Pain: paper tickets get lost; records asked for later.
- Build: single-file index.html, pure JS, localStorage, CSV/JSON export, logo upload (shrunk).
- No legal claims are built in; required fields are user-configurable and the README says "not compliance advice". Sample EPA numbers are deliberately fake.
