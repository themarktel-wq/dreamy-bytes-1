# Weight Ticket Chase: Landfill Ticket and Overage Invoice n8n Flow

Two n8n workflows for dumpster operators with delayed billing. Workflow 1 emails the office a daily list of rentals picked up but still without a landfill weight ticket. Workflow 2 receives the ticket (rental id and tons), works out overdue days and overage from the rental terms in your sheet, updates the row and emails a DRAFT invoice to the office.

**What you get**
- Workflow 1: schedule daily 08:00 -> Rentals sheet -> rentals awaiting a ticket for N days (default 2) -> one email list (oldest first) -> last_reminded written back (cooldown)
- Workflow 2: webhook (rental_id, tons, ticket_no) -> contract terms from the sheet -> overdue days x fee + overage tons x rate -> sheet update -> DRAFT invoice email to the office only
- Problem alerts instead of silent failures: unknown rental, missing or invalid tons, missing dates
- Sample Rentals sheet (xlsx and csv), sample ticket payload and a SETUP guide

**Who it is for:** Small dumpster rental operators.

**Notes:** the sample data is made up, not real results or market benchmarks. This is a planning and record-keeping tool; it is not legal, tax or financial advice.

Price: Rs 8,120 PKR (about $29 USD)
