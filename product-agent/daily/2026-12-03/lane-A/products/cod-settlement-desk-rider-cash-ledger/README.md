# COD Settlement Desk: Rider Cash Collection and Shortage Ledger

A single-file desk for cash-on-delivery courier teams. For each rider and each day you log the orders out, mark each one delivered, failed, returned or part-paid, and record the cash the rider hands in (cash, bank or a Raast reference). The tool shows cash due, cash handed in, the shortage or excess for the day and the balance carried forward from earlier days, then prints a settlement slip with signature lines for the rider and the dispatcher. Open `index.html` in any browser. No install, no account, works offline; data stays in this browser.

## What you get
- Riders with base pay per day or per delivery, plus an optional bonus per delivery
- Orders per rider per day: ref, COD amount, merchant, customer ref, status (out, delivered, failed, returned, partial with the amount collected)
- Paste many orders at once, one per line as `ref,amount`; lines it cannot read are listed, not dropped
- Several cash entries per day with a method or reference note
- Shortage or excess per day, balance carried forward across days (a payment on a day with no orders still counts)
- Rider pay for the day (base + bonus - deductions you and the rider agreed)
- Warning when orders are still marked "out"
- Merchant totals per day (orders, delivered, failed, returned, cash collected) for remittance
- Printable settlement slip with two signature lines
- CSV export (formula-injection guarded), currency label editable (default PKR), phone friendly

## Important
This is a bookkeeping aid. It is not payroll, tax or legal advice. No deduction or penalty is preset: enter only what you and the rider agreed, and check local employment rules.

## Who it is for
Owners and dispatchers of small COD and e-commerce delivery teams who now tally riders' cash in WhatsApp messages and notebooks.

Price: Rs 9,800 (about USD 35), one-time. PKR is an approximate conversion at about Rs 280 per USD.
