# Travel Advisor Client Pack (C05): 5 Word templates. usage: python3 d20261206c_advisorpack.py <outdir>
import sys, os
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
ACC = RGBColor(0xc2, 0x41, 0x0c)
FOOT = 'Template only, not legal advice. Check local law and supplier terms. Replace everything in [brackets].'
def shade(cell, f):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement('w:shd'); sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), f); tcPr.append(sh)
def new(title, sub, notice=None):
    d = Document(); s = d.sections[0]; s.left_margin = s.right_margin = Inches(0.9); s.top_margin = s.bottom_margin = Inches(0.8)
    st = d.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(11)
    t = d.add_table(rows=1, cols=1); t.style = 'Table Grid'; c = t.rows[0].cells[0]; shade(c, 'FFF4C2')
    c.text = notice or 'TEMPLATE ONLY, NOT LEGAL ADVICE. Agreements, refund rules, seller-of-travel registration, consumer protection and supplier terms differ by country and state. Replace every [bracketed] item with your own details, check local law and each supplier\'s terms, and have a lawyer review the agreement before you use it.'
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
        t.rows[0].cells[i].text = h; shade(t.rows[0].cells[i], 'FBE9DE')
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
        c = t.add_row().cells; c[0].text = a; c[1].text = b; c[0].width = Inches(2.3); c[1].width = Inches(4.4); shade(c[0], 'FBE9DE')
        for r in c[0].paragraphs[0].runs: r.bold = True
    d.add_paragraph()

# 1 ---------------- service agreement
d = new('Travel Advisor Service Agreement', 'A plain-language starting point for the agreement between an independent travel advisor and a client.')
H(d, 'How to use')
B(d, ['Replace every [bracket], delete options you do not use, and delete these instructions.', 'Align the fee, payment and cancellation sections with your host agency or agency terms and with the suppliers you book. Supplier rules always apply on top of this agreement.', 'Have a lawyer in your country or state review the final text. Some places require seller-of-travel registration or specific disclosures: check yours.'])
H(d, 'Agreement')
F(d, [('Advisor / agency', '[Name, business name, address, email, phone]'), ('Client(s)', '[Full names as on passports, address, email, phone]'), ('Agreement date', '[YYYY-MM-DD]')])
P(d, '1. Services. [Advisor] will research, plan and book travel for [Client] as described in the trip brief dated [date], and will act as the Client\'s travel advisor up to departure [and provide reasonable help during the trip]. [Advisor] acts as an intermediary: travel is provided by independent suppliers (airlines, hotels, tour operators, cruise lines and others) whose own terms apply.')
P(d, '2. Planning fee. [Option A: A planning fee of [$____] is due on signing and covers research, itinerary design and booking management. / Option B: No planning fee applies; [Advisor] is paid by supplier commission. / Option C: Fee of [__]% of the trip value.] The fee is [non-refundable once planning begins / credited toward the trip cost / refundable until [date]]. [Add fees for changes, cancellations or rebooking: [$____] per change.]')
P(d, '3. Payments. The Client pays the trip price to [the supplier / the Advisor\'s agency on behalf of the supplier] according to the payment schedule attached: deposit of [__]% at booking, further instalments on the dates shown, and the final payment no later than [__] days before departure. Late payment may lead to loss of the booking and supplier penalties for which the Client is responsible.')
P(d, '4. Commissions and disclosure. [Advisor] may receive commission from suppliers. [State how you disclose this.]')
P(d, '5. Cancellations and changes. Cancellation and change rules are set by each supplier and may mean part or all of the money paid is not refundable. [Describe how the Advisor\'s fee is treated on cancellation.] The Client should [consider travel insurance and will be given the chance to buy it; record the decision here: accepted / declined, initials ____].')
P(d, '6. Travel documents and health. The Client is responsible for valid passports, visas, entry requirements, vaccinations and health documents. [Advisor] will point out requirements known to the Advisor but is not responsible for the Client\'s compliance.')
P(d, '7. Responsibility. [Advisor] is not the provider of the travel services and is not responsible for the acts or omissions of suppliers, to the extent the law allows. [Replace with wording approved by your lawyer.]')
P(d, '8. Changes to this agreement, governing law and disputes. [Governing law / jurisdiction / dispute resolution: lawyer to complete.]')
H(d, 'Signatures')
F(d, [('Client', 'Name: [ ]   Signature: [ ]   Date: [ ]'), ('Advisor', 'Name: [ ]   Signature: [ ]   Date: [ ]')])
d.save(os.path.join(OUT, '1-Travel-Advisor-Service-Agreement.docx'))
# 2 ---------------- trip brief questionnaire
d = new('Trip Brief Questionnaire', 'Send this before quoting: it captures what the client wants, who is travelling and what could go wrong.', 'Use this form to collect only the personal information you need and handle it according to the privacy rules where you and the client live. Passport numbers and payment details do not belong in this questionnaire.')
H(d, '1. Who is travelling')
T(d, ['Traveller', 'Age (if under 18)', 'Special needs (mobility, diet, medical, accessibility)'], [['[Name]', '[ ]', '[ ]'], ['[Name]', '[ ]', '[ ]'], ['[Name]', '[ ]', '[ ]'], ['[Name]', '[ ]', '[ ]']], [2.2, 1.3, 3.2])
H(d, '2. The trip')
F(d, [('Destination(s) or ideas', '[ ]'), ('Preferred dates / flexibility', '[ ]'), ('Trip length', '[ ]'), ('Departing from', '[ ]'), ('Occasion (honeymoon, family, milestone, ...)', '[ ]'), ('Budget for the whole trip (and what it includes)', '[ ]'), ('Budget flexibility', '[Fixed / some room / flexible]')])
H(d, '3. Style and priorities')
B(d, ['Pace: [relaxed / balanced / full days]', 'Must-haves (3 things that would make this trip a success): [ ]', 'Deal-breakers (what would ruin it): [ ]', 'Accommodation style and minimum standard: [ ]', 'Activities and interests: [ ]', 'Food preferences and restrictions: [ ]', 'Past trips you loved or hated, and why: [ ]'])
H(d, '4. Practical')
F(d, [('Passports valid for at least 6 months after return?', '[Yes / No / Not sure]'), ('Visa or entry requirements checked?', '[ ]'), ('Travel insurance wanted?', '[Yes / No / Discuss]'), ('Loyalty programmes to attach', '[ ]'), ('Who decides and approves payments?', '[ ]'), ('How should we communicate (email, phone, messaging) and when?', '[ ]')])
H(d, '5. For the advisor')
F(d, [('Estimated planning hours', '[ ]'), ('Planning fee quoted', '[ ]'), ('Quote deadline given to client', '[ ]'), ('Notes', '[ ]')])
d.save(os.path.join(OUT, '2-Trip-Brief-Questionnaire.docx'))
# 3 ---------------- itinerary
d = new('Day-by-Day Itinerary', 'Copy the day block as many times as needed. Keep one master version and send the client a clean copy.', 'Times, prices and availability can change. Confirm every booking with the supplier and keep the supplier confirmation numbers in the table below.')
F(d, [('Client', '[Name(s)]'), ('Trip', '[Destination, dates]'), ('Prepared by', '[Advisor name, contact, emergency / after-hours number]'), ('Version / date', '[v1, YYYY-MM-DD]')])
H(d, 'Trip at a glance')
T(d, ['Date', 'From / to', 'Transport', 'Where you stay', 'Confirmation'], [['[ ]', '[ ]', '[Flight / train / transfer]', '[Hotel]', '[Supplier ref]'], ['[ ]', '[ ]', '[ ]', '[ ]', '[ ]'], ['[ ]', '[ ]', '[ ]', '[ ]', '[ ]'], ['[ ]', '[ ]', '[ ]', '[ ]', '[ ]']], [0.9, 1.4, 1.4, 1.6, 1.4])
for day in (1, 2, 3):
    H(d, 'Day %d: [date] [title]' % day)
    T(d, ['Time', 'What', 'Details and tips', 'Booked? (ref)'], [['[Morning]', '[ ]', '[Address, how to get there, what to bring]', '[ ]'], ['[Afternoon]', '[ ]', '[ ]', '[ ]'], ['[Evening]', '[ ]', '[Reservation time, dress code]', '[ ]']], [0.9, 1.8, 2.8, 1.2])
H(d, 'Before you go')
B(d, ['Passports, visas and entry forms: [ ]', 'Travel insurance: [policy number, claims phone]', 'Money and cards: [local currency, card notice]', 'Emergency contacts and local embassy: [ ]', 'Local transport and arrival instructions: [ ]'])
d.save(os.path.join(OUT, '3-Day-by-Day-Itinerary.docx'))
# 4 ---------------- payment schedule
d = new('Payment Schedule and Terms', 'Attach to the service agreement. The percentages and day counts are examples to replace with your own and your suppliers\' terms.')
F(d, [('Client', '[Name]'), ('Trip', '[Destination, dates]'), ('Total trip price', '[$______]'), ('Planning fee (if any)', '[$______]  [due on signing / credited toward the trip]')])
T(d, ['Payment', 'Due date', 'Amount', 'Paid to', 'Received (date, method)'], [['Deposit ([50]% example)', '[at booking]', '[$____]', '[Supplier / agency]', '[ ]'], ['Instalment 1', '[YYYY-MM-DD]', '[$____]', '[ ]', '[ ]'], ['Instalment 2', '[YYYY-MM-DD]', '[$____]', '[ ]', '[ ]'], ['Final payment ([30] days before travel, example)', '[YYYY-MM-DD]', '[$____]', '[ ]', '[ ]'], ['Total', '', '[$____]', '', '']], [2.0, 1.1, 0.9, 1.3, 1.5])
H(d, 'Supplier deadlines (internal)')
T(d, ['Supplier', 'Booking ref', 'Deposit deadline', 'Final payment deadline', 'Cancellation penalty starts', 'Checked on'], [['[ ]'] * 6, ['[ ]'] * 6, ['[ ]'] * 6], [1.3, 1.0, 1.0, 1.2, 1.3, 0.9])
P(d, 'Rule of thumb: your client\'s final payment date must be on or before your earliest supplier deadline, so you are never paying a supplier with money you have not received.')
H(d, 'Terms')
B(d, ['Payment methods accepted: [bank transfer / card (fees: __%) / other]', 'Late payment: [reminder after __ days; supplier may cancel; fee of __ if allowed]', 'Changes to the schedule must be agreed in writing', 'Refunds follow the supplier\'s terms and the service agreement'])
d.save(os.path.join(OUT, '4-Payment-Schedule-and-Terms.docx'))
# 5 ---------------- documents checklist
d = new('Travel Documents Checklist', 'Give this to the client at booking and again 30 days before departure. Tick items together.', 'Entry rules, visa requirements and health requirements change and differ by nationality. Always check the official government sources for the destinations and transit points before travel.')
T(d, ['Document or task', 'Who', 'Due', 'Done'], [['Passports valid for the period required by every destination (often 6 months beyond return)', '[Client]', '[ ]', '[ ]'], ['Names on bookings match passports exactly', '[Advisor + client]', '[at booking]', '[ ]'], ['Visas / eTA / entry forms applied for', '[Client]', '[ ]', '[ ]'], ['Health requirements (vaccinations, certificates)', '[Client]', '[ ]', '[ ]'], ['Travel insurance bought and policy number recorded', '[Client]', '[ ]', '[ ]'], ['Driving licence / international permit (if driving)', '[Client]', '[ ]', '[ ]'], ['Flight, hotel and transfer confirmations received', '[Advisor]', '[ ]', '[ ]'], ['Final payments made and confirmed', '[Client]', '[ ]', '[ ]'], ['Online check-in and seat selection', '[Client]', '[24h before]', '[ ]'], ['Cards, cash and bank travel notice', '[Client]', '[ ]', '[ ]'], ['Emergency contacts and advisor after-hours number saved', '[Client]', '[ ]', '[ ]'], ['Copies of documents stored separately (cloud and paper)', '[Client]', '[ ]', '[ ]']], [3.6, 1.2, 1.0, 0.7])
H(d, 'Notes')
P(d, '[Add destination-specific items: tickets, permits, ferry or rail reservations, special assistance requests.]')
d.save(os.path.join(OUT, '5-Travel-Documents-Checklist.docx'))
print('built 5 docx')
