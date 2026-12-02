# python3 d20261203_egg_label_pack.py <out.docx>   builds the Egg Carton Label and Compliance Checklist Pack
import sys
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ROW_HEIGHT_RULE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
out = sys.argv[1]
GR = RGBColor(0xB4, 0x53, 0x09); GREY = RGBColor(0x6B, 0x72, 0x80)
d = Document(); sec = d.sections[0]
sec.page_width = Inches(8.5); sec.page_height = Inches(11)
for a in ('left_margin', 'right_margin'): setattr(sec, a, Inches(0.5))
sec.top_margin = Inches(0.5); sec.bottom_margin = Inches(0.5)
st = d.styles['Normal']; st.font.name = 'Arial'; st.font.size = Pt(10.5); st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Arial')
st.paragraph_format.space_after = Pt(4); st.paragraph_format.space_before = Pt(0)
def shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement('w:shd'); sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), hexcol); tcPr.append(sh)
def cant_split(row):
    trPr = row._tr.get_or_add_trPr(); e = OxmlElement('w:cantSplit'); trPr.append(e)
def fixed(tbl):
    tbl.autofit = False; tblPr = tbl._tbl.tblPr; lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblPr.append(lay)
NEWPAGE = [False]
def para(text='', size=None, bold=False, color=None, align=None, after=None, italic=False, container=None):
    p = (container or d).add_paragraph(); r = p.add_run(text); r.bold = bold; r.italic = italic
    if NEWPAGE[0]: p.paragraph_format.page_break_before = True; NEWPAGE[0] = False
    if size: r.font.size = Pt(size)
    if color: r.font.color.rgb = color
    if align: p.alignment = align
    if after is not None: p.paragraph_format.space_after = Pt(after)
    return p
def h1(t): p = para(t, 18, True, GR, after=6); return p
def h2(t): p = para(t, 12, True, after=3); p.paragraph_format.space_before = Pt(8); return p
def bullet(t): p = d.add_paragraph(style='List Bullet'); p.add_run(t); p.paragraph_format.space_after = Pt(2); return p
def table(rows, cols, widths, header=None, rowh=None, font=9.5):
    t = d.add_table(rows=rows, cols=cols); t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER; fixed(t)
    for r in t.rows:
        cant_split(r)
        for i, c in enumerate(r.cells): c.width = Inches(widths[i])
        if rowh: r.height = Inches(rowh); r.height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
    if header:
        for i, h in enumerate(header):
            c = t.rows[0].cells[i]; c.text = ''; rr = c.paragraphs[0].add_run(h); rr.bold = True; rr.font.size = Pt(font); rr.font.color.rgb = RGBColor(255, 255, 255); shade(c, 'B45309')
    return t
def cell_text(c, text, size=9.5, bold=False, color=None, align=None):
    c.text = ''; p = c.paragraphs[0]; r = p.add_run(text); r.font.size = Pt(size); r.bold = bold
    if color: r.font.color.rgb = color
    if align: p.alignment = align
    p.paragraph_format.space_after = Pt(0)
# ---------------- page 1: start here
para('Egg Carton Label and Compliance Checklist Pack', 22, True, GR, after=2)
para('For egg sellers moving from friends to farmers markets, a co-op or regular customers', 11, color=GREY, after=10)
h2('What is in this pack')
for t in ['State-rule worksheet: who to call and what to ask, with space to write what you were told and the date (pages 2 to 3)',
          'Label sheet, 30 per page: short labels for cartons (page 4)', 'Label sheet, 6 per page: large labels with room for your safe-handling statement (page 5)',
          'Egg handling log: collect, wash or dry, candle if required, storage temperature, pack date (page 6)', 'Customer handout: storing and handling eggs, ready to edit (page 7)', 'Disclaimer (page 8)']: bullet(t)
h2('How to use the labels')
for t in ['Fill in the first label with your details, then copy and paste its text into the other cells. Fields in [square brackets] are placeholders to replace.',
          'Print at 100 percent (Actual size) on plain paper first and hold it against a carton. The grids are generic: they are not matched to any one brand of label stock, so adjust row heights if your sheets differ.',
          'Write the pack date by hand on each label unless you edit the date before printing each batch.',
          'The safe-handling statement is a PLACEHOLDER. Do not guess the wording: ask your state agriculture department what is required and check the federal labelling rule they point you to (for example 21 CFR 101.17(h)), then type the required text in.']: bullet(t)
para('')
para('Rules differ by state and sometimes by county or city, and they change. This pack lists questions to ask and places to record answers. It does not state what your rules are.', 10, True, after=2)
NEWPAGE[0] = True
# ---------------- page 2-3: state worksheet
h1('State-rule worksheet')
para('Call or email, then write down what you were told. Date every answer. Re-check at least once a year.', 10, color=GREY, after=6)
h2('Who to contact')
t = table(6, 5, [2.1, 1.6, 1.3, 1.5, 0.9], ['Contact', 'Name', 'Phone / email', 'Website or notes', 'Date'])
for i, name in enumerate(['State department of agriculture (egg or food safety program)', 'County extension office', 'Local health department', 'Farmers market manager / co-op', 'Insurance agent']):
    cell_text(t.rows[i + 1].cells[0], name, 9)
    t.rows[i + 1].height = Inches(0.42); t.rows[i + 1].height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
h2('What to ask, and what to write down')
Q = ['Do I need a license, registration or permit to sell eggs? Does it depend on flock size, dozens per week or where I sell?',
     'Is there a small-flock or small-seller exemption, and exactly what are its limits?',
     'Where may I sell: from the farm, at a farmers market, to a store or restaurant, by delivery, online, through a co-op?',
     'Must eggs be washed, graded, sized or candled? Is washing allowed or discouraged?',
     'What storage and transport temperature is required, and for how long after collection?',
     'Carton rules: may I reuse cartons? Must old brand names be covered?',
     'Required label wording: name and address, pack date, count or weight, grade or size, "keep refrigerated", safe-handling statement? Exact words and type size?',
     'Do the same rules apply to subscription, CSA or pre-paid sales? (Do not assume they are exempt.)',
     'Is any inspection, testing or sampling required, and how often?',
     'What records must I keep, and for how long?',
     'Do my market, co-op or insurer ask for anything extra (certificate, insurance cover, vendor permit)?']
t = table(len(Q) + 1, 4, [2.9, 2.5, 1.3, 0.7], ['Question to ask', 'What I was told / what to write', 'Who and how (call, email, link)', 'Date'], font=9)
for i, q in enumerate(Q):
    cell_text(t.rows[i + 1].cells[0], f'{i+1}. {q}', 9); t.rows[i + 1].height = Inches(0.6); t.rows[i + 1].height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
h2('What I will write on my label (from the answers above)')
for _ in range(3): para('_' * 95, 9, color=GREY, after=6)
NEWPAGE[0] = True
# ---------------- page 4: 30-up
LBL30 = '[FARM NAME]\n[Street, Town, State]  [Phone]\nEggs: 1 dozen        Pack date: ____/____/____\nKeep refrigerated'
para('Label sheet: 30 per page (3 across, 10 down). Short labels. Delete this line before printing.', 8, color=GREY, after=2)
t = table(10, 3, [2.6, 2.6, 2.6], rowh=0.93); t.alignment = WD_TABLE_ALIGNMENT.CENTER
for r in t.rows:
    for c in r.cells:
        c.text = ''; lines = LBL30.split('\n')
        for k, ln in enumerate(lines):
            p = c.paragraphs[0] if k == 0 else c.add_paragraph(); p.paragraph_format.space_after = Pt(0); p.paragraph_format.line_spacing = 1.0
            rr = p.add_run(ln); rr.font.size = Pt(8 if k else 9); rr.bold = (k == 0 or k == 3)
        c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        for p in c.paragraphs[1:]: p.alignment = WD_ALIGN_PARAGRAPH.CENTER
NEWPAGE[0] = True
# ---------------- page 5: 6-up
para('Label sheet: 6 per page (2 across, 3 down). Room for the safe-handling statement. Delete this line before printing.', 8, color=GREY, after=2)
t = table(3, 2, [3.9, 3.9], rowh=3.1)
for r in t.rows:
    for c in r.cells:
        c.text = ''; items = [('[FARM NAME]', 15, True), ('[Street, Town, State]', 10, False), ('[Phone / website]', 10, False), ('', 6, False), ('Eggs: 1 dozen   [Size / grade, if required]', 11, True), ('Pack date: ____ / ____ / ____', 11, False), ('KEEP REFRIGERATED', 12, True), ('', 6, False),
                              ('[SAFE-HANDLING STATEMENT: type the wording your state requires here. Ask your state agriculture department and check 21 CFR 101.17(h).]', 8, False)]
        for k, (tx, sz, b) in enumerate(items):
            p = c.paragraphs[0] if k == 0 else c.add_paragraph(); p.paragraph_format.space_after = Pt(1); rr = p.add_run(tx); rr.font.size = Pt(sz); rr.bold = b
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
NEWPAGE[0] = True
# ---------------- page 6: log
h1('Egg handling log')
para('One row per collection. Fill in only the columns your state or market asks for; keep the page as your record.', 10, color=GREY, after=4)
cols = ['Date', 'Collected (eggs)', 'Cracked / discarded', 'Washed or dry-cleaned? how', 'Candled? (if required)', 'Storage temp', 'Pack date', 'Dozens packed', 'Initials']
t = table(21, 9, [0.75, 0.85, 0.85, 1.25, 0.9, 0.7, 0.75, 0.75, 0.6], cols, font=8)
for r in t.rows[1:]: r.height = Inches(0.4); r.height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
NEWPAGE[0] = True
# ---------------- page 7: handout
h1('Customer handout: storing and handling your eggs')
para('Edit this page to match the wording your state requires, then print it for your table or put one in each box.', 10, color=GREY, after=8)
para('[FARM NAME]', 14, True, after=2); para('[Address / phone / website]', 10, after=10)
h2('Storage')
for t_ in ['Keep eggs refrigerated as soon as you get home.', 'Keep them in the carton, on a shelf, not in the door.', 'Our pack date is on the carton. [Add your own advice on how long they keep, if you give one.]']: bullet(t_)
h2('Handling')
for t_ in ['Wash your hands and any surface or tool that touched raw eggs.', 'Throw out cracked or dirty eggs.', 'Cook eggs thoroughly, especially for young children, older adults, pregnant people and anyone with a weakened immune system.']: bullet(t_)
h2('Questions or a problem with an egg?')
para('Contact us: [phone / email]. Tell us the pack date on the carton.', 10.5)
para('')
para('[Replace or add the safe-handling wording required by your state.]', 9, italic=True, color=GREY)
NEWPAGE[0] = True
# ---------------- page 8: disclaimer
h1('Disclaimer: please read')
for t_ in ['This pack is a set of printable templates and checklists. It is not legal advice, food-safety advice or regulatory guidance.',
           'It does not tell you what the rules are where you live. Rules about selling eggs differ by state and sometimes by county or city, and they change. You are responsible for finding and following the rules that apply to you.',
           'Ask your state department of agriculture (and your local health department) before you sell. Use the State-rule worksheet to record what they tell you and the date.',
           'The label layouts are generic examples. They are not guaranteed to meet any labelling requirement. The safe-handling statement is intentionally left blank for you to fill in with the wording your authority requires.',
           'Nothing here should be read as a claim that eggs from your farm are safe or compliant.']:
    para(t_, 10.5, after=6)
d.save(out)
