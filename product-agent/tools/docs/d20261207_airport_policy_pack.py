# Lane B 2026-12-07: Airport Pickup Wait, No-Show and Confirmation Policy Pack (docx via python-docx).
# usage: python3 d20261207_airport_policy_pack.py <out.docx>
import sys
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = sys.argv[1]
ACC = RGBColor(0x1F, 0x6F, 0x5C)
doc = Document()
sec = doc.sections[0]; sec.page_height = Cm(29.7); sec.page_width = Cm(21.0)
for m in ('left_margin', 'right_margin'): setattr(sec, m, Cm(2.2))
sec.top_margin = Cm(2.0); sec.bottom_margin = Cm(2.0)
st = doc.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(11); st.paragraph_format.space_after = Pt(6)
for name, size in (('Heading 1', 20), ('Heading 2', 14), ('Heading 3', 12)):
    h = doc.styles[name]; h.font.name = 'Calibri'; h.font.size = Pt(size); h.font.bold = True; h.font.color.rgb = ACC
    h.paragraph_format.space_before = Pt(12); h.paragraph_format.space_after = Pt(6)

def shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr(); shd = OxmlElement('w:shd'); shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), hexcol); tcPr.append(shd)

def para(text, bold=False, italic=False, size=None, color=None, align=None):
    p = doc.add_paragraph(); r = p.add_run(text); r.bold = bold; r.italic = italic
    if size: r.font.size = Pt(size)
    if color: r.font.color.rgb = color
    if align: p.alignment = align
    return p

def bullets(items):
    for t in items:
        p = doc.add_paragraph(style='List Bullet'); p.add_run(t); p.paragraph_format.space_after = Pt(3)

def numbered(items):
    for t in items:
        p = doc.add_paragraph(style='List Number'); p.add_run(t); p.paragraph_format.space_after = Pt(3)

def table(rows, widths=None, header=True):
    t = doc.add_table(rows=len(rows), cols=len(rows[0])); t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row in enumerate(rows):
        for j, txt in enumerate(row):
            c = t.cell(i, j); c.text = ''; r = c.paragraphs[0].add_run(txt); r.font.size = Pt(10)
            if header and i == 0: r.bold = True; r.font.color.rgb = RGBColor(255, 255, 255); shade(c, '1F6F5C')
            if widths: c.width = Cm(widths[j])
    doc.add_paragraph()
    return t

def note_box(text):
    t = doc.add_table(rows=1, cols=1); t.style = 'Table Grid'; c = t.cell(0, 0); shade(c, 'FFF4C2'); c.text = ''; r = c.paragraphs[0].add_run(text); r.font.size = Pt(10); r.italic = True
    doc.add_paragraph()

def pagebreak(): doc.add_page_break()

# ---- Page 1: cover + how to use
para('Airport Pickup Wait, No-Show and Confirmation Policy Pack', bold=True, size=24, color=ACC)
para('Operator documents for airport transfers: terms of service, driver SOP, booking confirmation, delay messages, customer FAQ (English and Roman Urdu) and an incident note.', italic=True, size=12)
doc.add_paragraph()
para('What is inside', bold=True, size=14, color=ACC)
table([['Part', 'Use it for', 'Page'], ['1. Terms of service', 'Wait time, extra wait, no-show, delays, luggage, cancellation windows', '2-3'], ['2. Driver SOP', 'What the driver does from flight tracking to a no-show', '4'],
       ['3. Booking confirmation', 'Message or email sent to every guest', '5'], ['4. Delay and re-time messages', 'Ready-to-send messages', '6'], ['5. Customer FAQ', 'English and Roman Urdu answers', '7-8'], ['6. Incident note', 'One record for any dispute', '8'], ['7. Notes', 'How to adapt this pack', '9']], widths=[5, 9.5, 2])
para('How to use this pack', bold=True, size=14, color=ACC)
numbered(['Text in [square brackets] is a field for YOU to fill in or change. Search for "[" before you print or send anything.', 'Examples marked EXAMPLE are placeholders (for instance cancellation windows and fees). Set them to your own rules and local law.',
          'Copy Part 1 to your website or booking page, Part 2 to your drivers, Part 3 and 4 into your messaging or booking tool.', 'Keep the incident note (Part 6) for every dispute: a short written record settles most arguments.'])
note_box('This is an operator template, not legal advice. Consumer, transport and tax rules differ by country and city. Have your final wording checked locally.')
pagebreak()

# ---- Part 1: Terms of service
doc.add_heading('1. Terms of service: airport transfers', level=1)
para('[Company name] ("we") provides pre-booked airport transfers. By booking, the lead passenger ("you") agrees to these terms.')
doc.add_heading('1.1 Waiting time', level=2)
bullets(['Included free waiting: [45] minutes for arrivals, counted from the ACTUAL landing time shown by the flight tracker, not the scheduled time.', 'Because you must clear immigration and collect bags, we do not start the clock at the scheduled arrival.',
         'Extra waiting after the included time is charged at [rate] per [15] minutes or part thereof [or: pro rata per minute]. We tell you before extra waiting starts.', 'For departures, the driver waits [15] minutes after the agreed pickup time at the pickup address.'])
doc.add_heading('1.2 Delayed or changed flights', level=2)
bullets(['We track your flight number. If your flight is early or late, we adjust the pickup at no charge.', 'If the flight is cancelled or changed to another day, tell us as soon as possible. [Re-booking is free / a fee of [amount] applies] for changes made more than [24] hours before pickup.',
         'If you booked the wrong flight number or terminal, extra waiting may apply.'])
doc.add_heading('1.3 No-show', level=2)
bullets(['A no-show means we could not meet you after the included waiting time and [two] attempts to contact you by phone or message, [5] minutes apart.', 'In a no-show the driver records the time, the meeting point and the contact attempts, and we confirm with you by message.',
         'No-show fee: [full fare / [percentage] of the fare]. We refund the amount of any airport fees we did not incur.'])
doc.add_heading('1.4 Cancellation and changes (EXAMPLE tiers: set your own)', level=2)
table([['When you cancel', 'Charge (EXAMPLE)'], ['More than [24] hours before pickup', 'No charge'], ['Between [24] and [6] hours before pickup', '[50]% of the fare'], ['Less than [6] hours before pickup, or no-show', '[100]% of the fare']], widths=[9, 6])
doc.add_heading('1.5 Passengers and luggage', level=2)
bullets(['Our [saloon] takes up to [3] passengers and [3] suitcases. Our [van] takes up to [7] passengers and [7] suitcases. Tell us in advance about extra luggage, child seats, wheelchairs or sports equipment.', 'We may refuse a trip if the number of passengers or bags would make it unsafe or illegal.'])
doc.add_heading('1.6 Prices and payment', level=2)
bullets(['The fare quoted at booking includes [tolls, parking and airport fees / excludes: list]. Extra stops and long waits are charged as stated above.', 'Payment: [cash / card / bank transfer] [before / on] the trip.', 'Group transfers: price per person is [fare / number of passengers] when [number] or more share a vehicle.'])
doc.add_heading('1.7 Complaints', level=2)
para('Tell us within [48] hours at [phone / email]. We will reply within [1] working day. Our incident note (Part 6) records the facts.')
pagebreak()

# ---- Part 2: Driver SOP
doc.add_heading('2. Driver SOP: airport pickups', level=1)
doc.add_heading('2.1 Before the trip', level=2)
numbered(['Open the booking. Check name, phone number, flight number, passengers and bags, vehicle type and meeting point.', 'Track the flight. Note the scheduled and the expected landing time. Leave early enough to be at the airport [30] minutes before the expected landing.',
          'Check the airport parking and pickup rules for the terminal. Know where the meeting point is and how long the walk is from parking.', 'Prepare the name board with the guest\'s name as on the booking: [format].'])
doc.add_heading('2.2 At the airport', level=2)
numbered(['Be at the meeting point [15] minutes before the ACTUAL landing time. Stand where the guest can see you. Phone on, flight tracker open.', 'Write down the ACTUAL landing time in the booking app. The free wait clock starts at this time.',
          'During the included wait, stay at the meeting point. Watch arrivals. Do not leave without telling dispatch.', 'When the guest arrives: greet, confirm the name, help with luggage, confirm the destination.'])
doc.add_heading('2.3 If the guest does not appear', level=2)
table([['Time after actual landing', 'Action'], ['0 to included wait ([45] min)', 'Wait at the meeting point. Dispatch may send a message at [30] minutes.'], ['End of included wait', 'Call the guest. Second attempt [5] minutes later. Send a message with the meeting point.'],
       ['After two attempts', 'Tell dispatch. Dispatch tries phone and message. Extra wait applies if the guest asks you to wait.'], ['No contact and no instruction', 'Dispatch confirms the no-show in writing. Take a photo of the name board at the meeting point with the time visible. Then leave.']], widths=[5.5, 10.5])
doc.add_heading('2.4 After the trip', level=2)
bullets(['Record start and end time, extra wait minutes, tolls and parking. Send the receipt.', 'For any dispute, complete the incident note (Part 6) the same day.', 'Never argue about fees with the guest. Say: "Dispatch will confirm this with you."'])
pagebreak()

# ---- Part 3: Booking confirmation
doc.add_heading('3. Booking confirmation template', level=1)
para('Send this message to the guest as soon as the booking is made, and again [24] hours before pickup.')
table([['Field', 'Fill in'], ['Booking reference', '[reference]'], ['Lead passenger name', '[name]'], ['Phone number (with country code)', '[phone]'], ['Flight number and airline', '[flight number]'], ['Scheduled arrival (local time)', '[date and time]'],
       ['Passengers / bags', '[number] passengers, [number] bags'], ['Pickup point', '[terminal and exact meeting point]'], ['Name board text', '[text on the board]'], ['Driver name and phone', '[driver name], [driver phone]'],
       ['Vehicle', '[type, colour, plate number]'], ['Destination', '[address]'], ['Fare and what it includes', '[fare], includes [tolls/parking/fees]'], ['Free waiting', '[45] minutes from ACTUAL landing'], ['Extra waiting', '[rate] per [15] minutes'], ['Contact for changes (24 hours)', '[phone / WhatsApp]']],
      widths=[6.5, 9.5])
para('Message text', bold=True, color=ACC)
para('Hello [name], your airport pickup is confirmed. Flight [flight number], arriving [date and time]. Your driver [driver name] will meet you at [meeting point] holding a board with [board text]. We track your flight, so delays are handled. Included waiting is [45] minutes from actual landing. If you cannot find us, call [driver phone]. Fare: [fare]. Reference: [reference]. Thank you for booking with [company name].', italic=True)
pagebreak()

# ---- Part 4: Delay and re-time messages
doc.add_heading('4. Delay, re-time and no-show messages', level=1)
for title, text in (
    ('Flight delayed (we adjust)', 'Hello [name], we see that flight [flight number] is delayed. New expected landing: [time]. Your driver will be at [meeting point] on time. No action needed.'),
    ('Flight early', 'Hello [name], your flight [flight number] is landing early at [time]. Your driver is on the way and will be at [meeting point] shortly. Please call [driver phone] if you need us sooner.'),
    ('Please confirm the new time', 'Hello [name], your flight [flight number] is now showing [new date and time]. Please reply YES to keep your pickup at [new time], or tell us if your plans changed.'),
    ('Guest not at the meeting point (end of included wait)', 'Hello [name], your driver [driver name] is at [meeting point] and your included waiting time has ended. Please reply or call [driver phone]. Extra waiting is [rate] per [15] minutes.'),
    ('No-show confirmation (after two attempts)', 'Hello [name], we waited at [meeting point] from [actual landing time] to [time] and tried to reach you by phone at [time 1] and [time 2]. We have to record this as a no-show under our terms. If this is a mistake, please reply in the next [60] minutes.'),
    ('Wrong terminal or flight number', 'Hello [name], the flight number on your booking does not match your arrival. Please send your correct flight number and terminal. Extra waiting may apply under our terms.')):
    doc.add_heading(title, level=3); para(text, italic=True)
pagebreak()

# ---- Part 5: FAQ English
doc.add_heading('5. Customer FAQ', level=1)
doc.add_heading('English', level=2)
for q, a in (('My flight is late. Will the driver still be there?', 'Yes. We track your flight number and adjust the pickup. There is no charge for a delay.'),
             ('When does the free waiting time start?', 'From the actual landing time, not the scheduled time. You get [45] minutes included.'),
             ('What if I need more time at immigration or baggage?', 'Tell the driver or call us. Extra waiting after the included time is [rate] per [15] minutes.'),
             ('How will I find the driver?', 'Your confirmation shows the meeting point, the name board text and the driver\'s phone number.'),
             ('What happens if I do not show up?', 'After the included wait and two contact attempts the trip is recorded as a no-show. The fee is described in our terms.'),
             ('Can I change or cancel?', 'Yes. Free before [24] hours. Later changes may be charged, see the cancellation table.'),
             ('How many bags fit?', 'A [saloon] takes [3] suitcases. A [van] takes [7]. Tell us about extra luggage in advance.')):
    p = doc.add_paragraph(); r = p.add_run('Q: ' + q); r.bold = True; p.paragraph_format.space_after = Pt(0); doc.add_paragraph('A: ' + a)
pagebreak()
doc.add_heading('Roman Urdu (Urdu in English letters)', level=2)
for q, a in (('Meri flight late hai. Kya driver phir bhi wahan hoga?', 'Ji haan. Hum aap ke flight number ko track karte hain aur pickup ka waqt adjust kar lete hain. Delay par koi extra charge nahi.'),
             ('Free intezar ka waqt kab se shuru hota hai?', 'Jahaz ke ASAL landing ke waqt se, scheduled waqt se nahi. Aap ko [45] minute free milte hain.'),
             ('Agar immigration ya saman mein zyada waqt lage to?', 'Driver ko batayein ya hamein call karein. Free waqt ke baad extra intezar ka rate [rate] per [15] minute hai.'),
             ('Driver ko kaise dhoondoon?', 'Confirmation message mein meeting point, name board ka text aur driver ka phone number likha hota hai.'),
             ('Agar main na pahunchun to kya hoga?', 'Free waqt aur do dafa raabta karne ke baad trip no-show likh di jati hai. Fee hamari shartein mein likhi hai.'),
             ('Kya main booking badal ya cancel kar sakta hoon?', 'Ji haan. [24] ghante se pehle free hai. Baad mein badalne par charge lag sakta hai, cancellation table dekhein.'),
             ('Kitna saman aa sakta hai?', '[Saloon] mein [3] suitcase aate hain, [van] mein [7]. Zyada saman ho to pehle bata dein.')):
    p = doc.add_paragraph(); r = p.add_run('Sawal: ' + q); r.bold = True; p.paragraph_format.space_after = Pt(0); doc.add_paragraph('Jawab: ' + a)
para('Roman Urdu spelling varies: edit the wording to match how your customers write.', italic=True, size=9)

# ---- Part 6 + 7 on the last page
doc.add_heading('6. Incident note', level=1)
table([['Field', 'Fill in'], ['Booking reference and date', ''], ['Driver and vehicle', ''], ['Scheduled landing / ACTUAL landing', ''], ['Time driver reached the meeting point', ''], ['Contact attempts (times, phone / message)', ''], ['Guest met at (time) / not met', ''],
       ['Extra waiting minutes and charge', ''], ['Photos taken (name board, time)', ''], ['What the guest said (their words)', ''], ['Outcome and who approved it', '']], widths=[7, 9])
doc.add_heading('7. Notes', level=1)
bullets(['This pack is an operator template, not legal advice. Rules on consumer terms, cancellation fees and no-show charges differ by country and city: check yours.', 'All amounts, times and tiers in [brackets] are placeholders or EXAMPLES. Replace each one.',
         'Keep your terms short and visible at booking. Customers accept rules they can see before they pay.'])
doc.save(OUT); print('saved', OUT)
