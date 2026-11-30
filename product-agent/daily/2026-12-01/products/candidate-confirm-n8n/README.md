# Candidate Confirm: Interview Confirmation Flow (n8n)

Cut the silent no-shows. Three importable n8n workflows read a simple Google Sheet of interviews and message candidates at the right times: a confirmation request with one-click Confirm / Cannot attend links about 48 hours before, a short reminder with your prep note about 4 hours before, and a check-in 24 hours after the interview. If a candidate has not answered inside your window, you get an alert so you can pick up the phone; if they say they cannot attend, the interview is marked declined and you are emailed to reschedule. Candidates can also reply YES or NO by text through your own Twilio number. Email-first, SMS optional.

**What you get**
- 3 n8n workflow files (timed messages, confirm/decline links, SMS replies)
- Interviews sheet template (CSV) and step-by-step SETUP.md
- Editable wording, timing windows and prep note

**Features**
- Confirmation at about 48 hours, reminder with prep at about 4 hours, check-in 24 hours after (each sent once)
- No-reply alert to you (once) for candidates still unconfirmed inside your window
- Confirm / Cannot attend links that update your sheet and show the candidate a thank-you page
- YES / NO reply handling by SMS; other replies forwarded to you
- Declined, cancelled and done interviews are never messaged

**Who it is for:** solo recruiters and small recruiting desks who keep interviews in a Google Sheet and lose time to candidates who vanish.

**Needs:** an n8n instance, Google account, email account; Twilio optional. Tested in a local simulator only, not against live n8n, email, SMS or Google. Candidates must agree to be contacted: messaging and consent rules vary by region. No claim is made about reducing no-shows.

Price: Rs 12,600 PKR (about $45 USD)
