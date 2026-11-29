# Invoice Chaser: Late Payment Reminder Flow (n8n)

Stop chasing invoices by hand. Two importable n8n workflows read a simple Google Sheet of invoices and send (or draft) a reminder that gets firmer as the invoice ages: a friendly heads-up before the due date, a note on the due day, an overdue reminder and a final reminder, at offsets you set. The moment you mark an invoice paid, the reminders stop. Every reminder is logged in the sheet and a Monday summary shows your total outstanding, overdue by age and your largest overdue invoices. Gmail drafts by default so nothing goes out without you reading it; switch to send once you trust it.

**What you get**
- 2 n8n workflow files (daily reminder ladder, weekly outstanding summary)
- Invoices sheet template (CSV) and step-by-step SETUP.md
- Editable wording, reminder offsets and optional late-fee sentence (only if your contract allows it)

**Features**
- Four-step tone ladder at your offsets (default 3 days before, due day, 7 and 14 days after)
- Catch-up safe: if the flow was off, it sends only the latest fitting reminder, never a pile of old ones; one message per invoice per day
- Paid, disputed or paused invoices are never chased
- Draft mode (Gmail) or send mode (SMTP)
- Weekly summary: outstanding total, ageing buckets, largest overdue

**Who it is for:** solo freelancers and tiny agencies who track invoices in a sheet and dislike chasing payment.

**Needs:** an n8n instance, a Google account; Gmail for drafts or an SMTP account for sending. Tested in a local simulator only, not against live n8n, Gmail, SMTP or Google. Late fees and interest only apply if your contract says so. Check email rules for your country. No claim is made about how fast reminders get you paid.

Price: Rs 12,600 PKR (about $45 USD)
