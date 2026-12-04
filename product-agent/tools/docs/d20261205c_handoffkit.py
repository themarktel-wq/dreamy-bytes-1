# HandoffKit (C02): 5 Word templates for the end of a no-code build. usage: python3 d20261205c_handoffkit.py <outdir>
import sys, os
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
ACC = RGBColor(0x0c, 0x85, 0x99)
FOOT = 'Template only, not legal advice. Replace everything in [brackets]. Have a lawyer review contract wording before you rely on it.'
def shade(cell, f):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement('w:shd'); sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), f); tcPr.append(sh)
def new(title, sub, notice=None):
    d = Document(); s = d.sections[0]; s.left_margin = s.right_margin = Inches(0.9); s.top_margin = s.bottom_margin = Inches(0.8)
    st = d.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(11)
    t = d.add_table(rows=1, cols=1); t.style = 'Table Grid'; c = t.rows[0].cells[0]; shade(c, 'FFF4C2')
    c.text = notice or 'TEMPLATE ONLY, NOT LEGAL ADVICE. Contract terms, warranty rules and liability limits differ by country and state. Replace every [bracketed] item with your own details and have a lawyer review any clause before you use it in a contract.'
    for r in c.paragraphs[0].runs: r.font.size = Pt(9); r.bold = True
    d.add_paragraph(); h = d.add_paragraph(); r = h.add_run(title); r.bold = True; r.font.size = Pt(21); r.font.color.rgb = ACC
    q = d.add_paragraph(); r = q.add_run(sub); r.italic = True; r.font.color.rgb = RGBColor(0x55, 0x55, 0x55)
    fp = s.footer.paragraphs[0]; fp.text = FOOT; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for r in fp.runs: r.font.size = Pt(8); r.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
    return d
def H(d, t): p = d.add_paragraph(); r = p.add_run(t); r.bold = True; r.font.size = Pt(13); r.font.color.rgb = ACC; p.paragraph_format.space_before = Pt(10)
def P(d, t): return d.add_paragraph(t)
def B(d, items):
    for i in items: d.add_paragraph(i, style='List Bullet')
def N(d, items):
    for i in items: d.add_paragraph(i, style='List Number')
def T(d, header, rows, widths=None):
    t = d.add_table(rows=1, cols=len(header)); t.style = 'Table Grid'
    for i, h in enumerate(header):
        t.rows[0].cells[i].text = h; shade(t.rows[0].cells[i], 'E3F4F7')
        for r in t.rows[0].cells[i].paragraphs[0].runs: r.bold = True; r.font.size = Pt(10)
    for row in rows:
        c = t.add_row().cells
        for i, v in enumerate(row):
            c[i].text = v
            for r in c[i].paragraphs[0].runs: r.font.size = Pt(10)
    if widths:
        t.autofit = False
        for i, w in enumerate(widths): t.columns[i].width = Inches(w)
        for row in t.rows:
            for i, w in enumerate(widths): row.cells[i].width = Inches(w)
    d.add_paragraph(); return t
def F(d, rows):
    t = d.add_table(rows=0, cols=2); t.style = 'Table Grid'
    for a, b in rows:
        c = t.add_row().cells; c[0].text = a; c[1].text = b; c[0].width = Inches(2.3); c[1].width = Inches(4.4); shade(c[0], 'E3F4F7')
        for r in c[0].paragraphs[0].runs: r.bold = True
    d.add_paragraph()
# 1 ---------------- handoff document
d = new('Project Handoff Document', 'Give this to the client when the build is finished. Fill it in as you go, not at the end.')
H(d, '1. Project summary')
F(d, [('Client', '[Client name]'), ('Project', '[Project name]'), ('Platform(s)', '[Bubble / Webflow / Airtable / Zapier / Make / other]'), ('Go-live date', '[YYYY-MM-DD]'), ('Builder', '[Your name, email, phone]'), ('Client owner after handoff', '[Name, role, email]')])
P(d, 'What this system does, in two or three sentences a new employee could understand: [plain-language summary].')
H(d, '2. Access list')
P(d, 'List where each account lives and who owns it. Never paste passwords into this document: share them through a password manager and record only where they are.')
T(d, ['System / account', 'What it is for', 'Owner (name)', 'Login stored in', '2FA on?', 'Ownership transferred (date)'], [['[Platform workspace]', '[Hosts the app]', '[Client]', '[Password manager name]', '[Yes/No]', '[date]'], ['[Domain registrar]', '[Domain name]', '[Client]', '[ ]', '[ ]', '[ ]'], ['[Email / SMTP service]', '[Sends app emails]', '[Client]', '[ ]', '[ ]', '[ ]'], ['[Payment account]', '[Takes payments]', '[Client]', '[ ]', '[ ]', '[ ]'], ['[Analytics]', '[ ]', '[ ]', '[ ]', '[ ]', '[ ]']], [1.4, 1.3, 0.9, 1.2, 0.6, 1.0])
H(d, '3. Data model summary')
T(d, ['Table / data type', 'Main fields', 'Related to', 'Notes (who can see or edit it)'], [['[e.g. Customer]', '[name, email, status]', '[Orders]', '[ ]'], ['[e.g. Order]', '[date, total, customer]', '[Customer]', '[ ]'], ['[ ]', '[ ]', '[ ]', '[ ]'], ['[ ]', '[ ]', '[ ]', '[ ]']], [1.5, 2.0, 1.3, 1.6])
H(d, '4. Automations and integrations')
T(d, ['Automation name', 'Trigger', 'What it does', 'Runs', 'Who is told if it fails', 'Monthly cost / plan'], [['[e.g. New order to invoice]', '[New row]', '[Creates invoice, emails client]', '[Real time]', '[Email to ...]', '[$ / plan]'], ['[ ]', '[ ]', '[ ]', '[ ]', '[ ]', '[ ]'], ['[ ]', '[ ]', '[ ]', '[ ]', '[ ]', '[ ]']], [1.4, 1.0, 1.6, 0.7, 1.2, 0.9])
H(d, '5. How to do the common tasks')
P(d, 'Write each task as numbered steps with a screenshot or short video link. Suggested tasks:')
B(d, ['[Add or remove a user]', '[Edit a price, text or setting]', '[Export data]', '[Restore a deleted record]', '[What to check when something looks wrong first]'])
H(d, '6. Known limits and things to watch')
B(d, ['[Platform limits, e.g. record caps or workflow run limits and what happens when they are reached]', '[Features that were not built: list them so they are not assumed]', '[Third-party changes that can break an integration]'])
H(d, '7. Backups and recovery')
F(d, [('What is backed up', '[ ]'), ('How often / where', '[ ]'), ('How to restore', '[ ]'), ('Last tested', '[date]')])
H(d, '8. Support after handoff')
P(d, 'The warranty window, what it covers and the optional retainer are described in the separate Warranty Clause and Retainer Tier documents. Summary: [warranty ends on YYYY-MM-DD; after that, support is [by retainer / hourly at $__]].')
H(d, '9. Sign-off')
F(d, [('Client confirms access to all systems above', '[Name, date]'), ('Builder confirms handover complete', '[Name, date]')])
d.save(os.path.join(OUT, '1-Project-Handoff-Document.docx'))
# 2 ---------------- warranty clause
d = new('Warranty and Support Window Clause', 'Template wording for a proposal or contract. The numbers in brackets are examples, not recommendations.')
H(d, 'How to use')
B(d, ['Paste the clause into your contract or statement of work, replace the brackets and delete these instructions.', 'Pair it with the Bug vs Feature Checklist so both sides agree what counts as a defect.', 'A lawyer should check it for your jurisdiction, in particular liability limits and consumer rules.'])
H(d, 'Clause')
P(d, '1. Warranty period. For [30] days after the go-live date of [YYYY-MM-DD] (the "Warranty Period"), [Builder] will correct Defects in the delivered system at no extra charge.')
P(d, '2. Defect. A "Defect" is a failure of the delivered system to work as described in the agreed scope document dated [date]. A Defect is something that was in the agreed scope and does not work as agreed.')
P(d, '3. Not covered. The following are not Defects and are quoted or billed separately: (a) new features or changes to the agreed scope; (b) changes in a third-party platform, API, price or policy after go-live; (c) problems caused by edits made by [Client] or others to the system; (d) data entered by users; (e) training and ordinary questions beyond [1] hour; (f) issues in content or integrations that were not part of the agreed scope.')
P(d, '4. Reporting. [Client] reports a suspected Defect by [email address / form / ticket tool] with a description, the steps to reproduce it and screenshots where possible.')
P(d, '5. Response. [Builder] will acknowledge a report within [2] business days and aim to correct a confirmed Defect within [5] business days. Urgent issues that stop the system working entirely: acknowledged within [1] business day.')
P(d, '6. Remedy. Correction of the Defect or, if that is not reasonably possible, [a partial refund of the fee for the affected part / other remedy]. [Builder] is not responsible for loss of business or indirect losses [check enforceability with a lawyer].')
P(d, '7. After the Warranty Period. Support after [YYYY-MM-DD] is available by monthly retainer (see the Retainer Tier Sheet) or at the hourly rate of [$__] with a minimum of [1] hour.')
H(d, 'Optional add-ons (choose, edit or delete)')
B(d, ['Extended warranty of [60 / 90] days for [$__].', 'Annual maintenance plan at [__]% of the build price per year (a common rule of thumb quoted by consultancies is about 10 to 20%: set your own figure).', 'Emergency support outside business hours at [$__] per hour.'])
d.save(os.path.join(OUT, '2-Warranty-and-Support-Window-Clause.docx'))
# 3 ---------------- retainer tiers
d = new('Retainer Tier Sheet', 'Offer three clear options after the warranty ends. All prices and hours are blanks for you to set.')
T(d, ['', 'Care', 'Growth', 'Partner'], [['Monthly price', '[$____]', '[$____]', '[$____]'], ['Included hours per month', '[__] h', '[__] h', '[__] h'], ['Response time (business hours)', '[__] h', '[__] h', '[__] h'], ['Bug fixes', 'Included', 'Included', 'Included'], ['Small changes / tweaks', '[ ]', '[Up to __ per month]', '[Included in hours]'], ['New features', 'Quoted separately', '[Discounted hourly rate $__]', '[Planned in a monthly roadmap]'], ['Monitoring of automations', '[ ]', '[Weekly check]', '[Daily check and alerts]'], ['Monthly check-in call', '[No]', '[__ min every month]', '[__ min every month]'], ['Reporting', '[ ]', '[Short monthly summary]', '[Monthly summary and recommendations]']], [2.0, 1.6, 1.6, 1.6])
H(d, 'Terms to settle (fill in)')
F(d, [('Unused hours', '[Do not roll over / roll over for 1 month / roll over up to __ h]'), ('Extra hours beyond the plan', '[$__ per hour, quoted before starting]'), ('Billing', '[Monthly in advance on the __ of the month]'), ('Minimum term', '[3 / 6 / 12] months'), ('Cancellation notice', '[30] days in writing'), ('What is outside any tier', '[Rebuilds, new products, data cleanup before import, training of new staff beyond __ h]'), ('Price review', '[Yearly on the anniversary; __ days notice]')])
H(d, 'How to present it')
B(d, ['Send the sheet with the handoff document, during the warranty window rather than after it.', 'Recommend one tier and say why in one sentence.', 'Put the renewal date in the Renewal Calendar so the follow-up does not depend on memory.'])
d.save(os.path.join(OUT, '3-Retainer-Tier-Sheet.docx'))
# 4 ---------------- bug vs feature
d = new('Bug vs Feature Checklist', 'Classify every client request in two minutes so support, billing and expectations stay consistent.')
H(d, 'Step 1: ask these questions in order')
T(d, ['#', 'Question', 'Yes means', 'No means'], [['1', 'Is it in the agreed scope document or accepted quote?', 'Go to 2', 'FEATURE / CHANGE REQUEST'], ['2', 'Did it work as described at handoff (or in the test notes)?', 'Go to 3', 'Go to 4'], ['3', 'Did it stop working without anyone changing the system, the data or a third-party service?', 'BUG', 'Go to 4'], ['4', 'Did the client, a user or another contractor edit the system, or did a platform / API change?', 'OUT OF WARRANTY: quote the fix', 'Go to 5'], ['5', 'Is the request a wish for different behaviour ("it should also...")?', 'FEATURE / CHANGE REQUEST', 'QUESTION / TRAINING']], [0.3, 3.0, 1.9, 1.5])
H(d, 'Step 2: decide what happens next')
T(d, ['Classification', 'Inside the warranty window', 'After the warranty window'], [['BUG', 'Fix free of charge (see the Warranty clause)', '[Retainer hours or hourly rate]'], ['FEATURE / CHANGE REQUEST', 'Estimate and quote; start after approval', 'Estimate and quote; start after approval'], ['OUT OF WARRANTY', 'Quote the fix', 'Quote the fix'], ['QUESTION / TRAINING', '[First hour free] then hourly', '[Retainer hours or hourly rate]']], [2.0, 2.3, 2.4])
H(d, 'Examples (replace with your own)')
T(d, ['Request', 'Classification', 'Why'], [['"The signup button no longer sends the confirmation email"', '[BUG if nothing changed]', '[It worked at handoff]'], ['"Can the confirmation email also include a PDF?"', '[FEATURE]', '[Not in the scope document]'], ['"The sync stopped after we upgraded our plan"', '[OUT OF WARRANTY]', '[Third-party change]'], ['"How do I add a new user?"', '[QUESTION]', '[Covered in the handoff document]']], [3.0, 1.5, 2.2])
H(d, 'Step 3: log it')
T(d, ['Date', 'Request (one line)', 'Classification', 'Estimate (hours)', 'Approved? (date)', 'Done (date)'], [['[ ]'] * 6, ['[ ]'] * 6, ['[ ]'] * 6, ['[ ]'] * 6], [0.8, 2.2, 1.2, 0.9, 0.9, 0.8])
d.save(os.path.join(OUT, '4-Bug-vs-Feature-Checklist.docx'))
# 5 ---------------- renewal calendar
d = new('Renewal and Follow-Up Calendar', 'Turn the handoff date into dated follow-ups so warranty expiry becomes a retainer conversation, not a surprise.')
H(d, 'Project dates')
F(d, [('Go-live (handoff) date', '[YYYY-MM-DD]'), ('Warranty ends', '[go-live + __ days]'), ('Retainer proposal sent by', '[warranty end - __ days]'), ('Annual review date', '[go-live + 12 months]')])
T(d, ['When', 'Action', 'Owner', 'Date', 'Done'], [['Go-live day', 'Send handoff document; confirm client has all access', '[Builder]', '[ ]', '[ ]'], ['Go-live + 7 days', 'Check-in email: anything unclear? Any bug to report?', '[Builder]', '[ ]', '[ ]'], ['Go-live + 14 days', 'Review automations for failures; fix any Defects', '[Builder]', '[ ]', '[ ]'], ['Warranty end - 14 days', 'Send Retainer Tier Sheet with a recommended tier', '[Builder]', '[ ]', '[ ]'], ['Warranty end - 7 days', 'Follow-up message or call about the retainer', '[Builder]', '[ ]', '[ ]'], ['Warranty end', 'Confirm tier chosen or record the decision to use hourly support', '[Builder / Client]', '[ ]', '[ ]'], ['Each month', 'Send summary; log hours used against the plan', '[Builder]', '[ ]', '[ ]'], ['Month 11', 'Propose renewal or price review', '[Builder]', '[ ]', '[ ]'], ['Month 12', 'Annual review: what changed, what to build next', '[Builder / Client]', '[ ]', '[ ]']], [1.4, 3.2, 1.1, 0.7, 0.5])
H(d, 'Notes')
B(d, ['Copy these rows into your calendar or task tool with real dates.', 'Keep the Bug vs Feature log next to this calendar so renewal talks start from facts.'])
d.save(os.path.join(OUT, '5-Renewal-and-Follow-Up-Calendar.docx'))
print('built 5 docx')
