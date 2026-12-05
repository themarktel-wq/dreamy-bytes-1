# Missed Check-In Alert Flow

An n8n workflow for online and in-person coaches who collect weekly check-ins in a Google Form and Sheet. Once a week, at the cut-off you choose, it reads your Clients and Responses tabs, finds active clients with no check-in in the last 7 days, counts how many weeks in a row each has been quiet, and creates one friendly Gmail DRAFT per quiet client. It never sends anything: you review and send the drafts yourself. A cooldown stops repeat nudges, each nudge is written to a Nudge Log tab, the Clients tab gets an updated last-nudge date, and you receive a digest email listing who is quiet.

## What you get
- `workflows/Missed-Checkin-Alert.n8n.json`: the importable n8n workflow (Schedule, Config, Google Sheets, Code, Gmail drafts, Sheets update and append, digest email)
- `sheet-templates/`: Clients, Responses and Nudge Log tab headers with a few SAMPLE rows
- Tone changes with the streak: a light first nudge, a gentle second, and a "do you have what you need" note from the third week on. No health, nutrition or diet content in any message
- Settings in the Config node: cooldown days, how many weeks to look back, your form link, your name and email

## Setup (about 15 minutes)
1. In n8n, import the workflow file. Create a Google Sheet with three tabs named Clients, Responses and Nudge Log using the templates (columns: name, email, active Y/N, last_nudge_date, start_date optional; timestamp and client_email; logged_at, client, email, consecutive_misses, note).
2. Link your check-in Google Form to the Responses tab (the form writes the timestamp and you add the email field, or paste the client email in the form).
3. Open the Config node and set the Sheet ID, your name and email, and optionally the form link. Connect Google Sheets, Gmail and SMTP credentials on the nodes that show a warning.
4. Set the cut-off day and time on the Schedule node (default Monday 09:00). Execute once manually, check the drafts in Gmail, then activate.

## Important
- Tested only in a local simulator and unit tests: it has not been run on a live n8n, Gmail or Google Sheets account. Node settings may ask you to re-select a field on import.
- Nudges are drafts. Messaging rules (consent, opt-outs, marketing law) vary by country; make sure clients agreed to receive check-in reminders. Not legal advice.
- Dates in the Responses tab should be ISO (2026-12-01) or US style (12/1/2026).

## Who it is for
Online coaches using Google Forms and Sheets for weekly check-ins who spend time chasing quiet clients by hand.

Price: Rs 10,920 (about USD 39), one-time. PKR is an approximate conversion at about Rs 280 per USD.
