"""Lane C 2026-12-03 C10: Board Rate Increase Pack (5 docx templates). usage: python3 d20261203_board_rate_pack.py <outdir>"""
import sys, os, re
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_COLOR_INDEX, WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
NOTE = 'Template only, not legal advice. Check your boarding agreement and local law before sending. Replace everything in [brackets].'
ACC = RGBColor(0x8a, 0x4b, 0x08)

def new(title):
    d = Document(); s = d.sections[0]; s.left_margin = s.right_margin = Inches(1); s.top_margin = Inches(0.9); s.bottom_margin = Inches(0.9)
    st = d.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(11); st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
    st.paragraph_format.space_after = Pt(6)
    for n, sz in (('Heading 1', 20), ('Heading 2', 14)):
        h = d.styles[n]; h.font.name = 'Calibri'; h.font.size = Pt(sz); h.font.color.rgb = ACC; h.font.bold = True; h.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
    f = s.footer.paragraphs[0]; f.alignment = WD_ALIGN_PARAGRAPH.CENTER; r = f.add_run(NOTE); r.font.size = Pt(8); r.font.color.rgb = RGBColor(0x6b, 0x72, 0x80)
    d.core_properties.title = title; d.core_properties.author = ''
    return d
def runs(p, text, bold=False, italic=False, size=None):
    for part in re.split(r'(\[[^\]]+\])', text):
        if not part: continue
        r = p.add_run(part); r.bold = bold; r.italic = italic
        if size: r.font.size = Pt(size)
        if part.startswith('[') and part.endswith(']'): r.font.highlight_color = WD_COLOR_INDEX.YELLOW
    return p
def para(d, text, bold=False, italic=False, size=None, align=None, after=None):
    p = d.add_paragraph(); runs(p, text, bold, italic, size)
    if align: p.alignment = align
    if after is not None: p.paragraph_format.space_after = Pt(after)
    return p
def bullet(d, text):
    p = d.add_paragraph(style='List Bullet'); runs(p, text); return p
def number(d, text):
    p = d.add_paragraph(style='List Number'); runs(p, text); return p
def shade(cell, color):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement('w:shd'); sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), color); tcPr.append(sh)
def table(d, header, rows, widths=None, bold_last=False):
    t = d.add_table(rows=1, cols=len(header)); t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(header):
        c = t.rows[0].cells[i]; c.text = ''; r = c.paragraphs[0].add_run(h); r.bold = True; r.font.size = Pt(10); r.font.color.rgb = RGBColor(255, 255, 255); shade(c, '8A4B08')
    for ri, row in enumerate(rows):
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = ''; p = cells[i].paragraphs[0]; runs(p, str(v), bold=(bold_last and ri == len(rows) - 1), size=10)
            if i > 0 and re.match(r'^[\$\-\+\d,\.%\s/]+$', str(v)): p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            if ri % 2 == 1: shade(cells[i], 'F6F1EA')
    if widths:
        for row in t.rows:
            for i, w in enumerate(widths): row.cells[i].width = Inches(w)
    d.add_paragraph().paragraph_format.space_after = Pt(2)
    return t
def howto(d, lines):
    t = d.add_table(rows=1, cols=1); t.style = 'Table Grid'; c = t.rows[0].cells[0]; shade(c, 'FFF4C2'); c.text = ''
    p = c.paragraphs[0]; r = p.add_run('HOW TO USE THIS PAGE (delete this box before you send it)'); r.bold = True; r.font.size = Pt(9)
    for ln in lines:
        q = c.add_paragraph(); runs(q, ln, size=9); q.paragraph_format.space_after = Pt(1)
    d.add_paragraph()
def letterhead(d):
    para(d, '[Barn name]', bold=True, size=16, after=0); para(d, '[Street address, town, postcode]  |  [Phone]  |  [Email]', size=9, after=10)

# ---------------- 01 notice letter
def d1():
    d = new('Board Rate Increase Notice Letter'); d.add_heading('Board Rate Increase Notice: two ready-to-edit letters', 1)
    howto(d, ['Pick Version A (short) or Version B (detailed, with the cost table from file 02). Delete the version you do not use.', 'Fill every yellow [bracket]. Check your boarding agreement for the notice period it requires and for how rate changes must be delivered.', 'Send it one to one (email plus a printed copy) and offer a short chat. Send the notice to everyone on the same day so nobody hears it second-hand.'])
    d.add_heading('Version A: short notice', 2); letterhead(d)
    para(d, '[Date]'); para(d, 'Dear [Boarder name],'); para(d, 'Thank you for keeping [Horse name] at [Barn name]. I am writing to let you know that board rates will change on [Effective date].')
    para(d, 'Your monthly board for [Horse name] ([Board type]) will go from [Current monthly rate] to [New monthly rate], an increase of [Increase amount] ([Increase percent] percent).')
    para(d, 'Feed, hay, bedding, labor and insurance have all cost more to us over the past [period, for example 12 months], and this change covers part of that. The enclosed rate sheet shows the new rates for every board type and for extras.')
    para(d, 'Nothing about the care [Horse name] receives is changing: [list what stays the same, for example daily turnout, twice-daily feeding, stall cleaning, arena access].')
    para(d, 'If you would like to talk it over, or if the timing is hard for you, please call or message me by [Reply-by date] and we will find a way that works. Thank you for being part of the barn.')
    para(d, 'Kind regards,', after=24); para(d, '[Your name]\n[Title, Barn name]')
    d.add_page_break(); d.add_heading('Version B: detailed notice', 2); letterhead(d)
    para(d, '[Date]'); para(d, '[Boarder name]\n[Address or email]'); para(d, 'Re: Board rate change effective [Effective date]', bold=True); para(d, 'Dear [Boarder name],')
    para(d, 'I want to explain a change that affects you before it happens, and to show you how I arrived at it.')
    para(d, 'What is changing', bold=True); para(d, 'From [Effective date], the monthly board for [Horse name] ([Board type]) will be [New monthly rate] instead of [Current monthly rate]. This is the first change since [Date of last increase].')
    para(d, 'Why', bold=True); para(d, 'Over the last [period], the barn\'s costs rose in these areas (details in the enclosed cost table):')
    bullet(d, 'Hay and feed: [percent] percent higher'); bullet(d, 'Bedding: [percent] percent higher'); bullet(d, 'Labor: [describe, for example added a second staff member for evening feed]'); bullet(d, 'Insurance, utilities and repairs: [percent] percent higher')
    para(d, 'Together these add about [Monthly cost growth per horse] per horse per month. The new rate recovers [Share recovered, for example about 90 percent] of that, so the barn is not trying to make a large margin from this change.')
    para(d, 'What stays the same', bold=True); bullet(d, '[Care and services included in board]'); bullet(d, '[Rules and policies that are unchanged]'); bullet(d, '[Any extras whose price is not changing]')
    para(d, 'What I would like from you', bold=True); para(d, 'Please read the rate sheet and, if you are happy to continue at the new rate, you do not need to do anything. If you would like to discuss it, or if you are thinking about other options, I would rather hear it from you now: please contact me by [Reply-by date].')
    para(d, 'Thank you for the trust you place in us with [Horse name].', after=24); para(d, '[Your name]\n[Title, Barn name]\n[Phone and email]')
    d.save(OUT + '/01-Rate-Increase-Notice-Letter.docx')

# ---------------- 02 cost justification
def d2():
    d = new('Cost Justification Table'); d.add_heading('Cost Justification Table', 1)
    howto(d, ['Part 1 is a filled example with made-up numbers for a 20-horse barn. Part 2 is the blank version for your own numbers.', 'Use monthly barn totals from your books or receipts (a year ago, and now). Do not guess: boarders respond better to real figures.', 'Per-horse increase = total monthly change / number of horses. Compare it with the increase you are proposing.'])
    items = [('Hay', 3600, 4250), ('Grain and feed', 900, 1020), ('Bedding', 1100, 1260), ('Labor', 4200, 4700), ('Insurance', 600, 690), ('Utilities', 750, 820), ('Repairs and supplies', 500, 560)]
    a = sum(x[1] for x in items); b = sum(x[2] for x in items); horses = 20; per = (b - a) / horses; prop = 75
    d.add_heading('Part 1: example (illustrative numbers, replace with yours)', 2)
    rows = [(n, '${:,.0f}'.format(x), '${:,.0f}'.format(y), '${:,.0f}'.format(y - x), '{:.1f}%'.format((y - x) / x * 100)) for n, x, y in items]
    rows.append(('TOTAL per month', '${:,.0f}'.format(a), '${:,.0f}'.format(b), '${:,.0f}'.format(b - a), '{:.1f}%'.format((b - a) / a * 100)))
    table(d, ['Cost item (barn total per month)', '12 months ago', 'Now', 'Change', 'Change %'], rows, [2.6, 1.1, 1.0, 1.0, 0.9], bold_last=True)
    para(d, 'Number of boarded horses: {}'.format(horses)); para(d, 'Cost growth per horse per month: ${:,.2f}  (${:,.0f} divided by {} horses)'.format(per, b - a, horses), bold=True)
    para(d, 'Proposed board increase: ${}  per horse per month, which recovers {:.0f}% of the cost growth.'.format(prop, prop / per * 100), bold=True)
    para(d, 'Sentence you can paste into the letter: "Our monthly costs rose from ${:,.0f} to ${:,.0f} over the last 12 months, about ${:,.2f} per horse. The new rate recovers {:.0f}% of that."'.format(a, b, per, prop / per * 100), italic=True)
    d.add_page_break(); d.add_heading('Part 2: your numbers', 2)
    table(d, ['Cost item (barn total per month)', '[Period start]', 'Now', 'Change', 'Change %'], [(n, '[$]', '[$]', '[$]', '[%]') for n in ['Hay', 'Grain and feed', 'Bedding', 'Labor', 'Insurance', 'Utilities', 'Repairs and supplies', '[Other]']] + [('TOTAL per month', '[$]', '[$]', '[$]', '[%]')], [2.6, 1.1, 1.0, 1.0, 0.9], bold_last=True)
    para(d, 'Number of boarded horses: [number]'); para(d, 'Cost growth per horse per month: [total change] divided by [horses] = [$]', bold=True); para(d, 'Proposed board increase: [$] per horse per month, which recovers [percent] percent of the cost growth.', bold=True)
    d.add_heading('Before you send', 2)
    for t in ['Check that the proposed increase is not larger than what you can explain with these numbers.', 'Think about phasing a large increase over two steps, and about a short grace for long-standing boarders.', 'Keep the receipts or ledger pages behind each line in case a boarder asks.']: bullet(d, t)
    d.save(OUT + '/02-Cost-Justification-Table.docx')
    return dict(a=a, b=b, per=per, pct=prop / per * 100)

# ---------------- 03 rate sheet
def d3():
    d = new('Board Rate Sheet'); d.add_heading('Board Rate Sheet', 1)
    howto(d, ['Part 1 is a filled example with made-up rates. Part 2 is the blank sheet. Keep only the board types and extras you actually offer.', 'Give the sheet to every boarder with the notice letter. Update the date each time rates change.'])
    d.add_heading('Part 1: example', 2); para(d, '[Barn name] Board Rates, effective 1 March', bold=True)
    table(d, ['Board type', 'What is included', 'Current / month', 'New / month'], [('Full board', 'Stall, hay twice daily, grain, bedding, daily turnout, stall cleaning', '$700', '$775'), ('Partial board', 'Stall or run-in, hay, turnout; owner supplies grain and extras', '$480', '$535'), ('Pasture board', 'Pasture, shared shelter, hay in winter, water checks', '$300', '$335'), ('Self-care', 'Stall and facilities; owner does all care', '$230', '$255')], [1.2, 3.2, 1.1, 1.0])
    d.add_heading('Extras', 2); table(d, ['Extra', 'Current', 'New'], [('Blanketing (per change)', '$5', '$6'), ('Medication administration (per day)', '$8', '$9'), ('Tack locker (per month)', '$25', '$30'), ('Trailer parking (per month)', '$40', '$45'), ('Extra hay (per flake)', '$3', '$4')], [3.2, 1.4, 1.4])
    d.add_page_break(); d.add_heading('Part 2: blank sheet', 2); para(d, '[Barn name] Board Rates, effective [Effective date]', bold=True)
    table(d, ['Board type', 'What is included', 'Current / month', 'New / month'], [('[Board type]', '[What is included]', '[$]', '[$]') for _ in range(4)], [1.2, 3.2, 1.1, 1.0])
    table(d, ['Extra', 'Current', 'New'], [('[Extra]', '[$]', '[$]') for _ in range(6)], [3.2, 1.4, 1.4])
    para(d, 'Payment: due on the [day] of each month, by [methods]. See the Late Payment Addendum for grace period and late fees.'); para(d, 'Questions: [Name], [phone], [email].')
    d.save(OUT + '/03-Board-Rate-Sheet.docx')

# ---------------- 04 addendum
def d4():
    d = new('Late Payment Addendum'); d.add_heading('Late Payment Addendum (sample language)', 1)
    t = d.add_table(rows=1, cols=1); t.style = 'Table Grid'; c = t.rows[0].cells[0]; shade(c, 'FEE2E2'); c.text = ''
    r = c.paragraphs[0].add_run('SAMPLE LANGUAGE ONLY. THIS IS NOT LEGAL ADVICE. '); r.bold = True; r.font.size = Pt(10)
    r2 = c.paragraphs[0].add_run('Late-fee limits, notice periods, rules about holding or selling a horse for unpaid board, and how a rate change must be delivered differ by state, province and country. Have a lawyer in your area review this addendum and your boarding agreement before you use them.'); r2.font.size = Pt(10)
    d.add_paragraph(); para(d, 'This addendum is part of the boarding agreement between [Barn name] ("the Barn") and [Boarder legal name] ("the Boarder") for the horse [Horse name] and takes effect on [Effective date].')
    clauses = [('1. Board is due monthly', 'Board and any extras are due on the [day] day of each month, in advance, by [accepted methods].'),
               ('2. Grace period', 'Payment received within [number] days after the due date is treated as on time and carries no late fee.'),
               ('3. Late fees', 'If payment is not received by the end of the grace period, the following fees apply to the unpaid amount: (a) [percent] percent on day [number]; (b) an additional flat fee of [amount] on day [number]; (c) an additional [percent] percent on day [number]. [Check that these amounts are allowed where you operate.]'),
               ('4. Payments are applied', 'Payments are applied to the oldest unpaid charge first, then to late fees [or: to late fees first], then to current charges.'),
               ('5. Returned or declined payments', 'A payment that is returned or declined may carry a fee of [amount] and the original due date still applies.'),
               ('6. Payment plan option', 'If the Boarder is unable to pay in full on time, the Boarder may ask before the due date for a written payment plan. The Barn may agree to a plan in its discretion, and fees under clause 3 [do / do not] apply while the plan is followed.'),
               ('7. Notice of an overdue balance', 'The Barn will notify the Boarder in writing (email is sufficient) when a balance is [number] days overdue and again at [number] days overdue.'),
               ('8. Continued non-payment', 'If a balance remains unpaid after [number] days, the Barn may take the steps set out in the boarding agreement and permitted by [state or country] law. [Describe only steps your lawyer has confirmed, such as ending the boarding arrangement with written notice. Do not copy this line unchanged.]'),
               ('9. Rate changes', 'The Barn will give at least [number] days\' written notice before a change in board rates takes effect.'),
               ('10. Same rules for everyone', 'This policy applies to all boarders. Exceptions are made only in writing by [Name, role].')]
    for h, tx in clauses: para(d, h, bold=True, after=1); para(d, tx)
    para(d, 'Signatures', bold=True)
    table(d, ['', 'Barn', 'Boarder'], [('Name', '[Name]', '[Name]'), ('Signature', '', ''), ('Date', '[Date]', '[Date]')], [1.2, 2.6, 2.6])
    d.save(OUT + '/04-Late-Payment-Addendum.docx')

# ---------------- 05 FAQ
def d5():
    d = new('Boarder FAQ'); d.add_heading('Boarder FAQ: Our new board rates', 1)
    howto(d, ['Hand this out with the notice letter so the same answers go to everyone. Edit each answer so it is true for your barn.'])
    qa = [('Why are board rates going up?', 'Our costs for hay, feed, bedding, labor and insurance have risen. The enclosed cost table shows the numbers. The increase covers [percent] percent of the rise in our cost per horse.'),
          ('How did you decide on the new rate?', 'We added up what it costs us to care for one horse for a month, compared it with a year ago, and set the new board to recover most of the difference. We did not add a profit margin on top of that.'),
          ('When does the new rate start?', 'On [Effective date]. The first invoice at the new rate is the one dated [Date of first invoice].'),
          ('Is everyone paying the same increase?', '[Yes, the increase is the same percent for every board type / It differs by board type as shown on the rate sheet.] The same rules apply to every boarder.'),
          ('What does the board include?', '[List: feed, bedding, turnout, stall cleaning, water checks, arena access, etc.] Nothing in the care routine is being reduced.'),
          ('Can I pay in a different way or on a different schedule?', 'Please talk to [Name] before the due date. We can look at [payment plan, split payment, quarterly prepay discount] where it makes sense.'),
          ('What if I cannot afford the new rate?', 'Please tell us as early as you can. We would rather talk about options than be surprised. Contact [Name] by [Reply-by date].'),
          ('What if I decide to move my horse?', 'Please read your boarding agreement for the notice period required ([number] days). We will help with the transition, including [for example records, hay for the trailer ride].'),
          ('Will the rates go up again?', 'We review rates [once a year, in month]. You will always get at least [number] days written notice before a change.'),
          ('Who do I talk to?', '[Name], [role], [phone], [email]. I am usually at the barn [days and times].')]
    for q, a in qa: para(d, q, bold=True, after=1); para(d, a)
    d.save(OUT + '/05-Boarder-FAQ.docx')

d1(); ex = d2(); d3(); d4(); d5()
print('built 5 docx; example totals', ex)
