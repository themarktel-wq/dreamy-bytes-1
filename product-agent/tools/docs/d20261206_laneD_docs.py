# Lane D 2026-12-06 build3 docx packs: D04 Guest Message Timeline Pack, D10 Seasonal Staff Onboarding and Shift Pack, D14 Client Intake, Scope and No-Guarantee Terms Pack.
# usage: python3 d20261206_laneD_docs.py <outdir>   (writes three .docx files)
import sys, os
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ROW_HEIGHT_RULE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
GREY = RGBColor(0x6B, 0x72, 0x80)
ST = {'d': None, 'acc': None, 'hex': None, 'np': False}
def begin(accent_hex):
    d = Document(); sec = d.sections[0]
    sec.page_width = Inches(8.5); sec.page_height = Inches(11)
    for a in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'): setattr(sec, a, Inches(0.6))
    s = d.styles['Normal']; s.font.name = 'Arial'; s.font.size = Pt(10.5); s.element.rPr.rFonts.set(qn('w:eastAsia'), 'Arial')
    s.paragraph_format.space_after = Pt(4); s.paragraph_format.space_before = Pt(0)
    ST.update(d=d, hex=accent_hex, acc=RGBColor(int(accent_hex[0:2], 16), int(accent_hex[2:4], 16), int(accent_hex[4:6], 16)), np=False)
def newpage(): ST['np'] = True
def shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement('w:shd'); sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), hexcol); tcPr.append(sh)
def para(text='', size=None, bold=False, color=None, after=None, italic=False, align=None):
    p = ST['d'].add_paragraph(); r = p.add_run(text); r.bold = bold; r.italic = italic
    if ST['np']: p.paragraph_format.page_break_before = True; ST['np'] = False
    if size: r.font.size = Pt(size)
    if color: r.font.color.rgb = color
    if align: p.alignment = align
    if after is not None: p.paragraph_format.space_after = Pt(after)
    return p
def h1(t): return para(t, 18, True, ST['acc'], after=6)
def h2(t): p = para(t, 12, True, after=3); p.paragraph_format.space_before = Pt(8); return p
def bullet(t): p = ST['d'].add_paragraph(style='List Bullet'); p.add_run(t); p.paragraph_format.space_after = Pt(2); return p
def msg(t):  # message body: keep line breaks, boxed look via shaded one-cell table
    tb = ST['d'].add_table(rows=1, cols=1); tb.style = 'Table Grid'; tb.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = tb.rows[0].cells[0]; shade(c, 'F8FAFC'); c.text = ''
    for k, line in enumerate(t.split('\n')):
        p = c.paragraphs[0] if k == 0 else c.add_paragraph(); p.paragraph_format.space_after = Pt(0); r = p.add_run(line); r.font.size = Pt(10)
    ST['d'].add_paragraph().paragraph_format.space_after = Pt(2)
def table(rows, widths, header=None, rowh=None, font=9.5, texts=None):
    t = ST['d'].add_table(rows=rows, cols=len(widths)); t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.autofit = False
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); t._tbl.tblPr.append(lay)
    for i, col in enumerate(t.columns): col.width = Inches(widths[i])
    for ri, r in enumerate(t.rows):
        trPr = r._tr.get_or_add_trPr(); trPr.append(OxmlElement('w:cantSplit'))
        for i, c in enumerate(r.cells): c.width = Inches(widths[i])
        if rowh and ri > 0 or (rowh and not header): r.height = Inches(rowh); r.height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
    if header:
        for i, h in enumerate(header):
            c = t.rows[0].cells[i]; c.text = ''; rr = c.paragraphs[0].add_run(h); rr.bold = True; rr.font.size = Pt(font); rr.font.color.rgb = RGBColor(255, 255, 255); shade(c, ST['hex']); c.paragraphs[0].paragraph_format.space_after = Pt(0)
    if texts:
        for ri, row in enumerate(texts):
            for ci, tx in enumerate(row):
                if tx is None: continue
                c = t.rows[ri + (1 if header else 0)].cells[ci]; c.text = ''; rr = c.paragraphs[0].add_run(tx); rr.font.size = Pt(font); c.paragraphs[0].paragraph_format.space_after = Pt(0)
    ST['d'].add_paragraph().paragraph_format.space_after = Pt(2)
    return t
def disclaimer(extra):
    h1('Disclaimer: please read')
    for t_ in extra: para(t_, 10.5, after=6)
# ============================ D04 GUEST MESSAGE TIMELINE PACK ============================
def d04():
    begin('9A3412')
    para('Guest Message Timeline Pack', 22, True, ST['acc'], after=2)
    para('Fill-in messages, a send-by timing sheet, a guest FAQ, a check-in card and house rules for B&B owners with direct bookings', 11, color=GREY, after=10)
    h2('What is in this pack')
    for t in ['Timing sheet: when each message goes out, relative to arrival, with your own send-by dates (page 2)', 'Six message templates with blanks, plus tone options for the opening and closing lines (pages 3 to 6)',
              'Guest FAQ page to fill in: bags, early check-in, parking, breakfast times (page 7)', 'Printable check-in card, two to a page (page 8)', 'House rules page to complete (page 9)', 'Message record log and notes on keeping records (page 10)', 'Disclaimer (page 11)']: bullet(t)
    h2('How to use it')
    for t in ['Copy a message into your email or messaging tool and replace every [bracketed] blank. Delete lines that do not apply to your house.',
              'The timings are examples only. Sources differ on the best moment to send, so set the timing sheet to what suits your guests and your booking channel.',
              'Send access details only to the guest who booked, using the channel you normally use with them.',
              'Write your own tone. Pick one opening and closing line from the tone options (page 6) or write yours.']: bullet(t)
    para('')
    para('These are templates and checklists. They are not legal, tax or payment-dispute advice and they do not guarantee any outcome.', 10, True)
    newpage(); h1('Timing sheet')
    para('Example timings. Change the middle column to what you want, then write each guest\'s send-by date in the next column using their arrival date.', 10, color=GREY, after=6)
    rows = [('1. Booking confirmation', 'Within minutes of the booking'), ('2. Planning message', 'About 1 week before arrival'), ('3. Access and check-in instructions', '2 to 3 days before arrival'), ('4. Day-before reminder', '1 day before arrival'), ('5. Post-stay thank-you', '1 day after departure'), ('6. Changes and late-arrival reply', 'Whenever the guest asks')]
    table(len(rows) + 1, [2.3, 1.9, 1.3, 0.9, 0.9], ['Message', 'Example timing (edit)', 'Send by (date)', 'Sent? (date)', 'Channel'], rowh=0.45, texts=[(a, b, None, None, None) for a, b in rows])
    h2('Arrival date calculator (write dates by hand)')
    table(5, [1.6, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0], ['Guest / arrival date', 'Message 1', 'Message 2', 'Message 3', 'Message 4', 'Message 5', 'Replied?'], rowh=0.42)
    # templates
    MS = [
     ('1. Booking confirmation', 'Send straight after a booking.', 'Subject: Your stay at [House name], [Arrival date] to [Departure date]',
      'Hi [Guest first name],\n\nThank you for booking [Room name] at [House name] for [Number of nights] nights, [Arrival date] to [Departure date], for [Number of guests] guests.\n\nBooking summary\n- Total: [Total price], of which paid: [Amount paid]; balance [Balance] due on [Due date]\n- Check-in: from [Check-in time]. Check-out: by [Check-out time]\n- Breakfast: [Breakfast times / included or not]\n- Cancellation terms: [Your cancellation policy in one or two lines, or link]\n\nAbout a week before you arrive I will send a short planning message, and your access instructions will follow 2 to 3 days before.\n\nIf anything changes or you have a question, just reply to this message.\n\nBest wishes,\n[Your name]\n[House name] | [Phone] | [Address]'),
     ('2. Planning message (about 1 week before)', 'Ask for what you need to prepare the stay.', 'Subject: A few quick questions before your stay at [House name]',
      'Hi [Guest first name],\n\nYou arrive in about a week, on [Arrival date]. A few quick questions so I can prepare:\n\n1. What time do you expect to arrive? ([Check-in time] onwards; tell me if it will be after [Late arrival time])\n2. Any dietary needs or allergies for breakfast? [Describe what you can and cannot offer]\n3. Is this a special occasion? [Optional]\n4. Do you need parking? [Parking details]\n\nSome useful things for the trip: [Local tip 1], [Local tip 2], [Distance from station or airport].\n\nJust reply to this message with your answers.\n\n[Your name]'),
     ('3. Access and check-in instructions (2 to 3 days before)', 'Send only to the booked guest. Do not post access codes on public pages.', 'Subject: How to get in: your stay at [House name] on [Arrival date]',
      'Hi [Guest first name],\n\nHere is everything for your arrival on [Arrival date].\n\nAddress: [Full address]\nFinding us: [Landmarks / what the front door looks like]\nParking: [Where to park]\nGetting in: [Key safe / front desk / in person at ...]. Access code or key details: [Details]\nYour room: [Room name], [Floor / location]\nWi-Fi: [Network name], [Password]\nCheck-in: from [Check-in time]. If you will arrive after [Late arrival time], call [Phone] first.\nBreakfast: [Times and place]\nCheck-out: by [Check-out time]. [What to do with keys]\n\nIf you have trouble finding us, call [Phone].\n\nSee you soon,\n[Your name]'),
     ('4. Day-before reminder', 'Short and practical.', 'Subject: See you tomorrow at [House name]',
      'Hi [Guest first name],\n\nJust a reminder that you arrive tomorrow, [Arrival date], from [Check-in time]. Your access details were in my earlier message ([date sent]); I can resend them if you cannot find them.\n\nWeather and roads: [Optional note]. Dinner suggestions nearby: [Place 1], [Place 2] (book ahead if you can).\n\nSafe travels,\n[Your name] | [Phone]'),
     ('5. Post-stay thank-you', 'The day after departure.', 'Subject: Thank you for staying at [House name]',
      'Hi [Guest first name],\n\nThank you for staying with us. I hope you had a lovely time in [Town / area].\n\nIf you have a minute, I would be grateful for honest feedback: [Link or reply to this message]. If anything was not right, please tell me and I will do my best to put it right.\n\nIf you left anything behind, tell me what it is and where you think you left it: [Lost property note].\n\nYou are welcome back any time. Booking direct: [Your direct booking link or contact] [Optional: any returning-guest offer you really offer].\n\nWarm wishes,\n[Your name]'),
     ('6. Changes and late-arrival reply', 'When a guest asks to change dates, arrive late or leave early.', 'Subject: Re: your stay at [House name]',
      'Hi [Guest first name],\n\nThank you for letting me know. [Confirm what you have understood: new arrival time / new dates / early departure].\n\n[If a late arrival:] Please call [Phone] when you are about [Minutes] away so someone can meet you. After [Latest time] [what happens, e.g. self check-in with key safe].\n[If a change of dates:] I can offer [Option] at [Price or difference]. If that suits you, please reply "yes" and I will confirm in writing. Under the terms of your booking, [state your policy for changes in your own words].\n\n[Your name]')]
    for k, (nm, when, subj, body) in enumerate(MS):
        if k % 2 == 0: newpage()
        h2(nm); para(when, 9.5, italic=True, color=GREY, after=3); para(subj, 10, True, after=3); msg(body)
    newpage(); h1('Tone options: opening and closing lines')
    para('Pick one opening and one closing for each message, or write your own. Keep to your real voice.', 10, color=GREY, after=6)
    TONES = [('Warm', 'Hi [Name], we are so looking forward to having you!', 'Can\'t wait to welcome you. [Your name]'), ('Concise', 'Hi [Name], your booking details:', 'Any questions, reply here. [Your name]'), ('Formal', 'Dear [Name], thank you for choosing [House name].', 'Yours sincerely, [Your name]'), ('Playful', 'Hello [Name]! The kettle is nearly on.', 'See you soon! [Your name]')]
    table(len(TONES) + 1, [1.1, 3.3, 2.8], ['Tone', 'Opening line', 'Closing line'], rowh=0.55, texts=[t for t in TONES])
    h2('Your own tone')
    table(3, [1.1, 3.3, 2.8], ['', 'Opening line', 'Closing line'], rowh=0.55)
    newpage(); h1('Guest FAQ (fill in and attach to message 3)')
    para('Guests ask the same questions again and again. Answer them once, here. Delete anything that does not apply.', 10, color=GREY, after=6)
    FAQ = [('Can I leave my bags before check-in or after check-out?', ''), ('Is early check-in or late check-out possible? What does it cost?', ''), ('Where do I park? Is there a charge?', ''), ('What time is breakfast and what is on offer? Dietary needs?', ''), ('How do I get in if I arrive late?', ''), ('What is the Wi-Fi network and password?', ''), ('Is there a lift, or are there stairs? (Access information)', ''), ('How far is the station / airport / centre? Taxi numbers?', ''), ('Do you allow pets, children, smoking? Your rules in one line', ''), ('Who do I call if there is a problem?', '')]
    table(len(FAQ) + 1, [3.2, 4.0], ['Question', 'Your answer'], rowh=0.55, texts=[(q, None) for q, _ in FAQ])
    newpage(); h1('Check-in card (print two per page, cut in half)')
    for _ in range(2):
        t = table(1, [7.2], rowh=3.9)
        c = t.rows[0].cells[0]; c.text = ''
        for tx, sz, b in [('Welcome to [House name]', 16, True), ('[Guest name]   Room: [Room name]', 12, True), ('Arrival: [Date]    Departure: [Date]    Guests: [Number]', 10.5, False), ('', 6, False), ('Wi-Fi: [Network] / [Password]', 11, False), ('Breakfast: [Times and place]', 11, False), ('Check-out: by [Time]. Keys: [Where to leave]', 11, False), ('Parking: [Where]', 11, False), ('In case of a problem call: [Phone]', 11, True), ('Fire exit and assembly point: [Where]', 11, False), ('', 6, False), ('Local tip: [Your favourite place nearby]', 10, False)]:
            p = c.add_paragraph() if c.text else c.paragraphs[0]; r = p.add_run(tx); r.font.size = Pt(sz); r.bold = b; p.paragraph_format.space_after = Pt(2)
    newpage(); h1('House rules (complete with your own rules)')
    para('Keep rules short, friendly and specific. Say what you do offer, not only what is not allowed.', 10, color=GREY, after=6)
    table(11, [2.0, 5.2], ['Topic', 'Our house rule'], rowh=0.5, texts=[(x, None) for x in ['Quiet hours', 'Smoking and vaping', 'Pets', 'Children', 'Extra guests / visitors', 'Candles and heaters', 'Breakfast and food in rooms', 'Linen and towels', 'Waste and recycling', 'Damage and breakages']])
    newpage(); h1('Message record log')
    para('Write down what you sent and when. Some payment providers and booking channels may ask what a guest was told before arrival. A simple record helps you answer. This pack cannot promise how any provider or authority will decide.', 10, color=GREY, after=6)
    table(15, [1.2, 1.3, 1.4, 1.0, 1.1, 1.2], ['Guest', 'Arrival', 'Message no.', 'Date sent', 'Channel', 'Reply received?'], rowh=0.42)
    para('Keep copies for as long as your own records policy and local rules require. Do not store passwords or access codes in this log.', 9, italic=True, color=GREY)
    newpage(); disclaimer(['This pack is a set of templates and checklists for communicating with your own guests. It is not legal, tax, privacy or payment-dispute advice.',
        'Timings, wording and tips are examples only. Different booking channels have their own rules for messages and cancellations: read them.',
        'Check the rules where you operate for guest data, marketing messages and cancellation terms. You are responsible for what you send.',
        'Nothing here guarantees bookings, reviews or the outcome of any dispute.'])
    ST['d'].save(os.path.join(OUT, 'guest-message-timeline-pack.docx'))
# ============================ D10 SEASONAL STAFF ONBOARDING AND SHIFT PACK ============================
def d10():
    begin('15803D')
    para('Seasonal Staff Onboarding and Shift Pack', 22, True, ST['acc'], after=2)
    para('Day-one checklist, cross-training matrix, shift handover and opening / closing duty cards for campground owners hiring seasonal help', 11, color=GREY, after=10)
    h2('What is in this pack')
    for t in ['Day-one checklist and safety walk-through, blank for you to fill with your own local rules (pages 2 to 3)', 'Cross-training matrix: front desk, grounds, store, housekeeping (page 4)', 'Shift handover and incident note sheet (page 5)', 'Opening and closing duty cards (pages 6 to 7)', 'Returning staff list with notes and dates (page 8)', 'Disclaimer (page 9)']: bullet(t)
    h2('How to use it')
    for t in ['Print one day-one checklist per new hire and keep the signed copy with your own staff records.', 'Fill the safety walk-through before the season, with your local rules, your emergency plan and your contacts. This pack does not supply safety rules: it gives you a place to write yours.',
              'Use the matrix to see who can cover which job when someone is away. Re-score at mid-season.', 'Keep a handover sheet at the front desk and write on it at the end of every shift.']: bullet(t)
    para('')
    para('Templates and checklists only. Not HR, employment-law, safety or insurance advice. Check the rules for employers where you operate.', 10, True)
    newpage(); h1('Day-one checklist')
    para('Employee: ____________________   Role: ____________________   Start date: ____ / ____ / ______   Trainer: ____________________', 9.5, after=6)
    DAY = ['Welcome, meet the team, who to ask for what', 'Tour of the park: office, store, restrooms, shower houses, playground, dump station, maintenance shed, loop and site numbering', 'Staff expectations: hours, breaks, uniform, phones, how to call in sick (your policy)', 'Paperwork completed and filed (your own checklist: forms, ID, pay details, emergency contact)',
           'Shadow shift completed with: ____________', 'Reservation system / paper chart walkthrough: check-in, check-out, site changes, no-shows', 'Point of sale and cash handling walkthrough: opening float, refunds, end-of-day count', 'Radio / phone and key procedures: who holds which keys, where spares are', 'Quiet hours, park rules and how to handle a complaint calmly; when to call the owner', 'Safety walk-through done (next page) and signed', 'Where the first aid kit, fire extinguishers and emergency contacts are', 'Questions answered and schedule for week one given']
    table(len(DAY) + 1, [0.4, 5.1, 0.9, 0.8], ['', 'Item', 'Done (initials)', 'Date'], rowh=0.42, texts=[('☐', t, None, None) for t in DAY])
    para('Trainer signature: ____________________   Employee signature: ____________________', 10)
    newpage(); h1('Safety walk-through (fill in with your own local rules)')
    para('Walk each station with the new hire and write down what applies in your park. Leave a line blank if it does not apply. This sheet does not state what the rules are.', 10, color=GREY, after=6)
    SAF = [('Emergency contacts (owner, manager, fire, police, ambulance, utility)', ''), ('Emergency meeting point and evacuation route', ''), ('Fire: extinguisher locations, fire rules, fire pit and firewood rules', ''), ('Severe weather plan: who decides, where to shelter, how to alert guests', ''), ('Water, power and gas shut-offs: where, who may operate them', ''), ('Wildlife and local hazards guests need to be told about', ''), ('Chemicals, tools and equipment: where stored, who may use them', ''), ('Incidents and injuries: who to call, what to write down (use the incident note sheet)', ''), ('Lone working and late shifts: your rules', ''), ('Anything your insurer or authority requires staff to know (ask them)', '')]
    table(len(SAF) + 1, [3.4, 3.8], ['Station / topic', 'Our rule or location (write here)'], rowh=0.55, texts=[(a, None) for a, _ in SAF])
    newpage(); h1('Cross-training matrix')
    para('Score each person for each job: 0 = not trained, 1 = shadowing, 2 = can do alone, 3 = can train others. Update monthly. Aim for at least two people at level 2 or 3 for every job.', 10, color=GREY, after=6)
    JOBS = ['Check-in / check-out', 'Reservations and site changes', 'Store and cash', 'Restroom cleaning', 'Grounds and sites', 'Firewood / ice / propane', 'Cabin or rental turnover', 'Laundry', 'Maintenance basics', 'Event or activity help']
    table(len(JOBS) + 1, [2.1, 0.85, 0.85, 0.85, 0.85, 0.85, 0.85], ['Job', 'Name:', 'Name:', 'Name:', 'Name:', 'Name:', 'Name:'], rowh=0.42, texts=[(j,) + (None,) * 6 for j in JOBS])
    para('Coverage check: any job with fewer than two people at level 2 or 3 gets training this month. Jobs to train: ______________________________', 9.5)
    newpage(); h1('Shift handover and incident note')
    para('Date: ____ / ____ / ______   Outgoing: ____________   Incoming: ____________   Shift: ☐ morning  ☐ afternoon  ☐ evening', 10, after=4)
    HO = ['Arrivals expected / departures today', 'Sites and cabins ready / not ready', 'No-shows to release or follow up', 'Guest requests or complaints still open', 'Maintenance issues reported or fixed', 'Store: low stock, ice, firewood, propane', 'Cash count and float (opening / closing)', 'Weather or events to watch', 'Keys, radios and equipment: location and condition', 'Messages for the owner']
    table(len(HO) + 1, [2.6, 4.6], ['Topic', 'Notes'], rowh=0.45, texts=[(h, None) for h in HO])
    h2('Incident or injury note')
    table(1, [7.2], rowh=2.3)
    c = ST['d'].tables[-1].rows[0].cells[0]; c.text = ''
    for ln in ['Date / time: ______________   Location: ______________   Person involved: ______________', 'What happened (facts only, no blame):', '', '', 'What was done and by whom:', '', 'Who was told (owner / emergency services / guest family):', 'Follow-up needed:   Reported by: ______________']:
        p = c.add_paragraph() if c.text else c.paragraphs[0]; r = p.add_run(ln); r.font.size = Pt(9.5); p.paragraph_format.space_after = Pt(3)
    newpage(); h1('Opening duty cards')
    para('Cut into cards, laminate and keep at each post. Add your own steps and delete what does not apply.', 10, color=GREY, after=6)
    OPEN = {'Front desk': ['Unlock office, turn on lights, computer and radio', 'Count the cash float and write it down', 'Check reservation list: arrivals, departures, notes', 'Check overnight messages and voicemail', 'Put out signs, maps and flags', 'Radio check with grounds'], 'Grounds': ['Walk the loops and check for hazards or damage', 'Check fire pits and water spigots', 'Empty bins and pick up litter', 'Check site posts and numbers', 'Report anything unsafe to the office', 'Radio check with the office'], 'Store': ['Open and count the till', 'Stock ice, firewood and propane; check expiry dates', 'Wipe shelves, restock key items', 'Switch on freezers and check temperatures', 'Put out the specials sign', 'Note low stock for ordering'], 'Housekeeping': ['Collect cleaning kit and keys', 'Check restroom and shower supplies', 'Clean in the agreed order', 'Check cabin turnovers for the day', 'Log missing items or damage', 'Report to the office when done']}
    for nm, steps in OPEN.items():
        h2(nm + ' : opening'); table(len(steps) + 1, [0.4, 5.6, 1.2], ['', 'Step', 'Done'], rowh=0.2, font=9, texts=[('☐', s, None) for s in steps])
    newpage(); h1('Closing duty cards')
    CLOSE = {'Front desk': ['Count the till and write the total down', 'Reconcile with the day\'s sales (note differences)', 'Secure cash and receipts as per your procedure', 'Review tomorrow\'s arrivals and no-shows', 'Fill in the handover sheet', 'Lock office; set alarm if you have one'], 'Grounds': ['Final walk of loops, restrooms and common areas', 'Check fire pits are out and fire rules followed', 'Secure gates, shed and equipment', 'Note guest or maintenance issues', 'Return keys and radio', 'Report to the office'], 'Store': ['Count the till and note card sales', 'Restock for tomorrow', 'Secure cash, lock displays and doors', 'Clean counters and floors', 'Check freezers are closed and cold', 'Note stock to reorder'], 'Housekeeping': ['Restock restroom supplies for the night', 'Final clean and check lights and locks', 'Stow cleaning equipment and chemicals safely', 'Log faults and damage', 'Return keys', 'Report to the office']}
    for nm, steps in CLOSE.items():
        h2(nm + ' : closing'); table(len(steps) + 1, [0.4, 5.6, 1.2], ['', 'Step', 'Done'], rowh=0.2, font=9, texts=[('☐', s, None) for s in steps])
    newpage(); h1('Returning staff list')
    para('Keep notes on people you would like back. Record only what you need for planning, and keep this page private.', 10, color=GREY, after=6)
    table(13, [1.6, 1.2, 1.2, 1.2, 2.0], ['Name', 'Years worked', 'Strong jobs', 'Last day', 'Notes / contacted for next season (date)'], rowh=0.45)
    newpage(); disclaimer(['This pack is a set of templates and checklists. It is not HR, employment-law, safety, insurance or medical advice.',
        'The safety walk-through is blank on purpose: you fill it with your own local rules, your emergency plan and the requirements your authority and insurer give you.',
        'Employment rules for seasonal staff (hours, pay, training, records, minimum age) differ by place. Check them where you operate.',
        'Nothing here guarantees safety or compliance.'])
    ST['d'].save(os.path.join(OUT, 'seasonal-staff-onboarding-shift-pack.docx'))
# ============================ D14 CLIENT INTAKE, SCOPE AND NO-GUARANTEE TERMS PACK ============================
def d14():
    begin('1E3A8A')
    para('Client Intake, Scope and No-Guarantee Terms Pack', 22, True, ST['acc'], after=2)
    para('Plain-language templates for a visa-help desk or travel agent that wants clear, honest terms with clients', 11, color=GREY, after=10)
    h2('What is in this pack')
    for t in ['Client intake sheet, administrative fields only (page 2)', 'Scope of services: what we do, what we do not do, and when we refer you to a licensed attorney or accredited adviser (page 3)', 'Fee disclosure and receipt policy (page 4)', 'No-guarantee statement (page 5)', 'Refund and complaint policy with blanks (page 6)', 'Client acknowledgement page (page 7)', 'Disclaimer (page 8)']: bullet(t)
    h2('How to use it')
    for t in ['Edit every page so it is true for your desk. Tick or delete items. Fill every [blank] with your own details.', 'Show the scope, fee disclosure, no-guarantee statement and refund policy to the client before taking any payment, and keep the signed acknowledgement.',
              'This pack is for administrative help only. It deliberately avoids legal advice, eligibility opinions and promises about approval or processing time.', 'Some places require people who help with visas or immigration to register, hold a licence or post a bond. Check the requirements where you operate before offering services.']: bullet(t)
    para('')
    para('Templates only. Not legal advice. Have the wording checked for your location by a qualified professional.', 10, True)
    newpage(); h1('Client intake sheet')
    para('Administrative details only. Do not ask for more than you need, and store this form securely.', 10, color=GREY, after=6)
    FLD = [('Client full name (as in passport)', ''), ('Phone / WhatsApp', ''), ('Email', ''), ('Preferred contact method and time', ''), ('Service requested (tick below)', ''), ('Destination / authority the application goes to', ''), ('Planned travel dates (if known)', ''), ('Application centre or appointment date (if booked)', ''), ('Documents received from client (list, with date)', ''), ('Documents returned to client (list, with date)', ''), ('How did you hear about us?', ''), ('Special notes (language, accessibility)', '')]
    table(len(FLD) + 1, [3.0, 4.2], ['Field', 'Client details'], rowh=0.42, texts=[(a, None) for a, _ in FLD])
    para('Service requested:  ☐ filling in forms from information I provide   ☐ document checklist review   ☐ appointment booking   ☐ courier or submission support   ☐ translation arrangement   ☐ other: ____________', 9.5, after=4)
    para('Data note: I agree that [Desk name] may store my details and documents for [purpose] for [period]. They will be shared only with [who] as needed to carry out the service.   Client signature: ______________   Date: ________', 9.5)
    newpage(); h1('Scope of services')
    para('Tick what you actually do and delete the rest. Add your own lines. Be specific: unclear promises cause most disputes.', 10, color=GREY, after=6)
    h2('What we do')
    for t in ['☐ Help you fill in forms using the information and documents you give us', '☐ Give you the official document checklist published by the authority and check that your pack matches it', '☐ Book or help book appointments where the authority allows agents to do so', '☐ Arrange photos, printing, translation or courier at the costs shown on the fee page', '☐ Submit or deliver your application where we are allowed to, and tell you what we submitted', '☐ Keep you updated by [phone / WhatsApp / email] at [frequency]', '☐ [Your own service]', '☐ [Your own service]']: para(t, 10.5, after=2)
    h2('What we do not do')
    for t in ['☒ We do not give legal advice or tell you whether you are eligible, or which category you should choose', '☒ We do not guarantee that any application will be approved, or when a decision will be made', '☒ We do not influence officials, speed up processing or claim any inside contact or special access', '☒ We do not tell you to answer a question in a particular way, to leave information out, or to provide anything that is not true', '☒ We do not represent you before a court or tribunal', '☐ [Your own exclusion]', '☐ [Your own exclusion]']: para(t, 10.5, after=2)
    h2('When we refer you')
    para('If your question is about your legal rights, your eligibility, a past refusal, a deportation or removal issue, or anything we are not allowed or qualified to advise on, we will tell you so and suggest you speak to a licensed attorney or an accredited adviser. We can give you the name of: [Referral contact name, organisation, phone]. You are free to choose your own adviser.', 10.5)
    para('Our registration or licence (if your location requires one): [Number / authority / expiry, or "not required in my location (checked on [date])"]', 10, italic=True)
    newpage(); h1('Fee disclosure and receipt policy')
    para('List every fee before the client pays. Official fees go to the authority; your own fee is separate. Fill the table with real figures.', 10, color=GREY, after=6)
    table(9, [3.2, 1.2, 1.4, 1.4], ['Item', 'Paid to', 'Amount', 'Refundable? (see page 6)'], rowh=0.42, texts=[('Official application fee', 'Authority', None, None), ('Our service fee', 'Us', None, None), ('Courier', 'Courier / us', None, None), ('Photos', 'Photo studio / us', None, None), ('Translation', 'Translator / us', None, None), ('Other: ______________', None, None, None), ('TOTAL', None, None, None)])
    h2('Receipt policy')
    for t in ['We give a numbered receipt for every payment, showing how much went to the official fee, to our service fee and to any add-ons.', 'The official fee is the amount charged by [authority]. We [pass it on to the authority on / by ____ / you pay it directly to the authority].', 'Our service fee covers [what it covers]. Extra services (courier, photos, translation) are optional and listed above.', 'Paying an add-on or our service fee does not speed up or influence any decision by the authority.', 'Instalments: [terms, dates, amounts], if offered.', 'Ask for your receipt. Keep it with your application documents.']: bullet(t)
    newpage(); h1('No-guarantee statement')
    para('Read and confirm with the client before taking payment. Edit it to be accurate for your desk.', 10, color=GREY, after=10)
    for t in ['We help you prepare and submit your application paperwork. The decision on your application is made only by [authority / embassy / office]. We do not make that decision and we cannot control or predict it.',
              'We do not guarantee that your application will be approved, or that it will be processed by a particular date, even if your documents are complete.',
              'Processing times and requirements are set by the authority and can change without notice. Please check the authority\'s official website for the latest information.',
              'You are responsible for the accuracy and truth of all information and documents you give us. We will not submit anything we believe to be false. Giving false information can lead to refusal and other serious consequences.',
              'Our service fee is for our work on your paperwork. It is not a payment for a result.']: para(t, 11, after=8)
    para('I have read and understood this statement.      Client: ______________________   Date: ____ / ____ / ______', 10.5)
    newpage(); h1('Refund and complaint policy')
    para('Write your real policy in the blanks. Be specific. Check what your location requires before you publish it.', 10, color=GREY, after=6)
    table(8, [2.4, 4.8], ['Situation', 'What we will do'], rowh=0.62, texts=[('Client cancels before we start work', None), ('Client cancels after work has started', None), ('Official fee already paid to the authority', None), ('Service fee when the application is refused', None), ('Add-ons already bought (courier, photos, translation)', None), ('We cannot provide the service', None), ('Time to receive a refund and how it is paid', None)])
    h2('Complaints')
    for t in ['Tell us at [email / phone / address] and include your receipt number. We will reply within [number] working days.', 'If you are not satisfied with our reply, you can contact [regulator / consumer body / association, if any] at [contact].', 'We keep a log of complaints and how we resolved them.']: bullet(t)
    newpage(); h1('Client acknowledgement')
    para('Tick each line and sign. Keep one copy for the client and one for your file.', 10, color=GREY, after=8)
    for t in ['☐ I was shown the scope of services, including what is not done.', '☐ I was shown all fees, and which part goes to the authority.', '☐ I understand there is no guarantee of approval or of a processing time.', '☐ I was shown the refund and complaint policy.', '☐ I understand that if I have a legal question I should speak to a licensed attorney or accredited adviser.', '☐ I confirm the information and documents I give are true and complete to the best of my knowledge.']: para(t, 11, after=8)
    para('')
    para('Client name: ______________________   Signature: ______________________   Date: ____ / ____ / ______', 11, after=10)
    para('Staff name: ______________________   Signature: ______________________   Receipt no. of first payment: ______________', 11)
    newpage(); disclaimer(['This pack is a set of templates and checklists for administrative help. It is not legal advice and it does not create a lawyer-client relationship.',
        'Rules for who may help with visas or immigration, whether registration, a licence or a bond is needed, what you may charge and what you must disclose differ by country, state and city. Check them before you offer services, and have your final wording reviewed by a qualified professional where you operate.',
        'The wording is generic and contains no jurisdiction-specific legal statements. Fill in every blank honestly. Remove anything that is not true for your desk.',
        'Nothing here guarantees compliance, approvals or the outcome of any application or dispute.'])
    ST['d'].save(os.path.join(OUT, 'client-intake-scope-terms-pack.docx'))
# ============================ D17 SEASON OPENING, CLOSING AND MAINTENANCE PLANNER ============================
def d17():
    begin('166534')
    para('Season Opening, Closing and Maintenance Planner', 22, True, ST['acc'], after=2)
    para('Countdown checklists, a closing and winterizing record and a maintenance log for campground owners', 11, color=GREY, after=10)
    h2('What is in this pack')
    for t in ['Opening countdown from about 6 weeks out to opening day, with owners and done dates (page 2)', 'Closing checklist and winterizing record (page 3)', 'Maintenance log by area, with date, issue, fix, cost and who did it (page 4)', 'Permits, insurance and certificates tracker (page 5)', 'Annual repair and replacement list (page 6)', 'Disclaimer (page 7)']: bullet(t)
    h2('How to use it')
    for t in ['Write your opening date on page 2 and fill in the target date for each line. Reverse your own closing list for opening: power on, water and sewage tested, restrooms cleaned, winter damage fixed.', 'Add steps that are specific to your park. These are generic examples, not a complete list.', 'Keep the logs from year to year: they show what failed last season and what you spent.']: bullet(t)
    para('')
    para('Templates and checklists only. Not safety, engineering, insurance or legal advice. Follow your own rules, your equipment makers\' instructions and what your authorities and insurer require.', 10, True)
    newpage(); h1('Opening countdown')
    para('Opening date: ____ / ____ / ______      Prepared by: ____________________', 10, after=6)
    OP = [('About 6 weeks out', ['Review last season\'s closing notes and maintenance log', 'Check insurance, permits and certificates are valid for the season (page 6)', 'Order supplies: cleaning, store stock, fuel, ice and firewood supply', 'Book seasonal staff and training dates', 'Contact contractors for jobs you cannot do yourself']),
          ('4 weeks out', ['Walk the park: roads, sites, trees, signs and fences; list damage', 'Inspect buildings, restrooms and shower houses for winter damage', 'Test the water system, heaters and fixtures; plan any repairs', 'Check electrical pedestals and hookups', 'Check playground and shared equipment']),
          ('2 weeks out', ['Turn on power and water as your procedure says; test and flush', 'Test sewage / dump station', 'Service mowers and tools; refuel and test', 'Update the website, rates and reservation system', 'Stock the store; set the till float']),
          ('Week of opening', ['Final clean of restrooms, cabins and common areas', 'Safety walk with the new staff and fire equipment check', 'Post signs, maps and park rules', 'Test the phones, radios, card reader and internet', 'Walk the sites that are booked first'])]
    for nm, steps in OP:
        h2(nm); table(len(steps) + 1, [0.4, 4.6, 1.3, 0.9], ['', 'Task', 'Owner', 'Done / date'], rowh=0.24, font=9, texts=[('☐', s_, None, None) for s_ in steps])
    newpage(); h1('Closing checklist and winterizing record')
    para('Closing date: ____ / ____ / ______   Winterize water systems about 1 to 2 weeks after closing, as your own plan says: write your own dates below.', 10, color=GREY, after=6)
    CL = ['Last guest out; final site walk and note damage', 'Empty and clean restrooms, showers and cabins', 'Drain, blow out or protect water lines and fixtures as your plan says', 'Winterize pumps, heaters and the dump station as the makers require', 'Shut off and secure power, gas and propane as required', 'Remove or store docks, signs, picnic tables and equipment', 'Secure doors, windows and gates; remove food and trash', 'Take final meter readings; record in the maintenance log', 'Write season notes: what worked, what failed, what to buy']
    table(len(CL) + 1, [0.4, 4.6, 1.3, 0.9], ['', 'Task', 'Owner', 'Done / date'], rowh=0.3, font=9.5, texts=[('☐', s_, None, None) for s_ in CL])
    h2('Winterizing record'); table(7, [2.0, 1.2, 1.2, 1.2, 1.6], ['System', 'Date done', 'Done by', 'Method', 'Notes'], rowh=0.35, font=9, texts=[(x, None, None, None, None) for x in ['Water supply', 'Restrooms and showers', 'Dump station', 'Cabins / rentals', 'Pumps and heaters', 'Power and propane']])
    newpage(); h1('Maintenance log')
    para('Write every repair so you can spot repeat problems and plan spending.', 10, color=GREY, after=6)
    table(19, [0.9, 1.4, 2.2, 1.6, 0.8, 0.9], ['Date', 'Area / site', 'Issue', 'Fix and by whom', 'Cost', 'Done?'], rowh=0.36, font=9)
    newpage(); h1('Permits, insurance and certificates')
    para('List what applies to your park (ask your authorities and your insurer). Write the renewal dates so you can plan ahead.', 10, color=GREY, after=6)
    table(11, [2.4, 1.6, 1.2, 1.2, 0.8], ['Item', 'Issued by / contact', 'Expires', 'Renew by', 'Done'], rowh=0.42, font=9, texts=[(x, None, None, None, None) for x in ['Business licence', 'Insurance policy', 'Health / water certificate', 'Fire safety inspection', 'Electrical inspection', 'Septic or sewage permit', 'Food or store licence (if any)', 'Propane / fuel permit (if any)', 'Other: ____________']])
    newpage(); h1('Annual repair and replacement list')
    para('Write what needs repairing or replacing before next season, with a rough cost and priority.', 10, color=GREY, after=6)
    table(15, [3.0, 1.3, 1.2, 1.2, 0.8], ['Item', 'Priority (1-3)', 'Rough cost', 'Target month', 'Done'], rowh=0.4, font=9)
    newpage(); disclaimer(['This pack is a set of templates and checklists. It is not safety, engineering, insurance, legal or employment advice.', 'The checklists are generic examples. Your park, equipment and local rules decide what you must do. Follow the instructions of equipment makers and the requirements of your authorities and insurer.', 'Nothing here guarantees safety, compliance or that nothing will go wrong.'])
    ST['d'].save(os.path.join(OUT, 'season-opening-closing-maintenance-planner.docx'))
d04(); d10(); d14(); d17(); print('built 4 docx')
