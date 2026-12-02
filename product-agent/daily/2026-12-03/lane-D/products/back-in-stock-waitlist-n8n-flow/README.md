# Back-In-Stock Waitlist n8n Flow

An importable n8n workflow for plant shops that get "tell me when you have it" requests. It checks your Stock and Waitlist Google Sheets every hour and emails only the people waiting for a plant that is back in stock, one note per customer, so rare plants stop sitting in a notebook.

**Features**
- Hourly check of a Stock tab and a Waitlist tab (qty at or above your minimum counts as in stock)
- One email per customer: several plants they wait for go in one note
- Opt-out column honoured (any row of that email); daily cap on customers emailed; longest-waiting customers first
- Marks requests notified with a date and adds a Log row, so nobody is emailed twice
- Setup guide, sheet template (xlsx and CSV) and a list of the 20 simulator test cases

**Who it is for:** Plant shops and small nurseries using Google Sheets and email (SMTP or Gmail via the SMTP node).

**Needs:** n8n (cloud or self-hosted), a Google account for Google Sheets, an SMTP account.

Price: PKR 9,800 / $35
