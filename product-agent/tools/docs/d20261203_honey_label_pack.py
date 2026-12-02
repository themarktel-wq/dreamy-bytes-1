# python3 d20261203_honey_label_pack.py <out.docx>   builds the Honey Label and Lot Record Pack (D14)
import sys
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ROW_HEIGHT_RULE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
out = sys.argv[1]
GR = RGBColor(0xA1, 0x62, 0x07); GREY = RGBColor(0x6B, 0x72, 0x80)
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
            c = t.rows[0].cells[i]; c.text = ''; rr = c.paragraphs[0].add_run(h); rr.bold = True; rr.font.size = Pt(font); rr.font.color.rgb = RGBColor(255, 255, 255); shade(c, 'A16207')
    return t
def cell_text(c, text, size=9.5, bold=False, color=None, align=None):
    c.text = ''; p = c.paragraphs[0]; r = p.add_run(text); r.font.size = Pt(size); r.bold = bold
    if color: r.font.color.rgb = color
    if align: p.alignment = align
    p.paragraph_format.space_after = Pt(0)

G_PER_OZ = 28.3495
def grams(oz): return int(oz * G_PER_OZ + 0.5)   # convert first, then round to whole grams
def netline(oz): return ('NET WT %d OZ (%s) (%d g)' % (oz, lbs_oz(oz).upper(), grams(oz))) if oz >= 16 else ('NET WT %d OZ (%d g)' % (oz, grams(oz)))
def lbs_oz(oz): return ('%d lb' % (oz // 16) + (' %d oz' % (oz % 16) if oz % 16 else '')) if oz >= 16 else '%d oz' % oz
NEWPAGE[0] = False
para('Honey Label and Lot Record Pack', 22, True, GR, after=2)
para('Fill-in label templates, a harvest-to-jar lot log and a state-rule checklist for beekeepers who bottle honey', 11, color=GREY, after=10)
h2('What is in this pack')
for t in ['Net weight conversion table: ounces to grams, converted first and then rounded (page 2)',
          'Label sheets for 8 oz, 12 oz and 16 oz jars, 8 labels per page with the net weight block in the lower part of the label (pages 3 to 5)',
          'Harvest and lot log: apiary, extraction date, moisture reading, jars filled, best-by (page 6)', 'State-rule worksheet: who to ask, what to confirm, date checked (page 7)', 'Disclaimer (page 8)']: bullet(t)
h2('How to use the labels')
for t in ['Fill in the first label with your details, then copy and paste its text into the other cells. Fields in [square brackets] are placeholders to replace.',
          'The net weight line is already set for each jar size in ounces and grams. Check it against your own jar and your state rules before you print.',
          'Print at 100 percent (Actual size) on plain paper first and hold it against a jar. The grids are generic and not matched to any brand of label stock: adjust row heights to fit your sheets.',
          'Give every batch a lot code (see the log) and write it on the label so you can trace a jar back to its harvest.',
          'Anything in this pack that looks like a rule is a question to ask your state, not an answer. Fill in the worksheet and put the wording your authority requires on your label.']: bullet(t)
para('')
para('Label rules differ by state and change over time. This pack does not state what your rules are.', 10, True, after=2)
NEWPAGE[0] = True
# ---------- page 2: conversion table
h1('Net weight: ounces to grams')
para('Computed with 1 oz = 28.3495 g, converted first and then rounded to the nearest whole gram. Some places ask for different rounding or for pounds and ounces together: ask your state which form to print.', 10, color=GREY, after=6)
SIZES = [4, 6, 8, 12, 16, 20, 24, 32, 48, 80]
t = table(len(SIZES) + 1, 4, [1.2, 1.5, 1.3, 3.8], ['Net weight (oz)', 'Written as', 'Grams (rounded)', 'Label line to copy'], font=10)
for i, oz in enumerate(SIZES):
    cells = t.rows[i + 1].cells
    cell_text(cells[0], '%d oz' % oz, 10); cell_text(cells[1], lbs_oz(oz), 10); cell_text(cells[2], '%d g' % grams(oz), 10)
    cell_text(cells[3], netline(oz), 9, True)
    t.rows[i + 1].height = Inches(0.36); t.rows[i + 1].height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
para('')
para('Your own sizes', 12, True, after=3)
t = table(6, 3, [2.0, 2.0, 3.8], ['Net weight (oz)', 'Grams (oz x 28.3495, rounded)', 'Label line'], font=10)
for r in t.rows[1:]: r.height = Inches(0.36); r.height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
para('')
para('Net weight means the honey only, not the jar. Weigh a few filled jars to check your fill. Where to place the net weight on the label (for example the lower part of the principal display panel) and the type size differ by place: ask your state.', 9, italic=True, color=GREY)
NEWPAGE[0] = True
# ---------- pages 3-5: label sheets
def label_sheet(oz, label_name):
    para('Label sheet: %s jar, 8 per page (2 across, 4 down). Delete this line before printing.' % label_name, 8, color=GREY, after=2)
    t = table(4, 2, [3.9, 3.9], rowh=2.35)
    for r in t.rows:
        for c in r.cells:
            c.text = ''
            items = [('[HONEY NAME, e.g. Wildflower Honey]', 14, True), ('[Producer / apiary name]', 10, False), ('[Street, Town, State, ZIP]   [Phone]', 9, False), ('', 4, False),
                     ('Lot: ________    Best by: ____ / ____', 10, False), ('[Optional line: floral source, "raw", harvest year]', 8, False), ('', 10, False),
                     (netline(oz), 12, True)]
            for k, (tx, sz, b) in enumerate(items):
                p = c.paragraphs[0] if k == 0 else c.add_paragraph(); p.paragraph_format.space_after = Pt(1); rr = p.add_run(tx); rr.font.size = Pt(sz); rr.bold = b
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
for oz, nm in [(8, '8 oz'), (12, '12 oz'), (16, '16 oz (1 lb)')]:
    label_sheet(oz, nm); NEWPAGE[0] = True
# ---------- page 6: lot log
h1('Harvest and lot log')
para('One row per extraction or bottling day. Copy the lot code onto every label from that batch. Keep this page as your record.', 10, color=GREY, after=4)
para('Lot code idea: year-month-day of extraction plus a yard letter, e.g. 26-0815-A. Use any scheme that is unique and that you can find again.', 9, italic=True, color=GREY, after=4)
cols = ['Lot code', 'Apiary / yard', 'Extraction date', 'Moisture % (refractometer)', 'Honey type / source', 'Jars: 8 oz', 'Jars: 12 oz', 'Jars: 16 oz', 'Other / best-by', 'Initials']
t = table(17, 10, [0.8, 0.9, 0.8, 0.85, 1.1, 0.5, 0.5, 0.5, 1.0, 0.55], cols, font=7.5)
for r in t.rows[1:]: r.height = Inches(0.42); r.height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
para('')
para('Totals this season: ________ jars of 8 oz     ________ jars of 12 oz     ________ jars of 16 oz     ________ other', 9.5)
NEWPAGE[0] = True
# ---------- page 7: state worksheet
h1('State-rule worksheet')
para('Call or email, then write down what you were told. Date every answer. Re-check at least once a year.', 10, color=GREY, after=6)
h2('Who to contact')
t = table(5, 5, [2.2, 1.6, 1.3, 1.4, 0.8], ['Contact', 'Name', 'Phone / email', 'Website or notes', 'Date'])
for i, name in enumerate(['State department of agriculture or health (food program)', 'County extension office', 'State beekeepers association', 'Farmers market manager']):
    cell_text(t.rows[i + 1].cells[0], name, 9); t.rows[i + 1].height = Inches(0.4); t.rows[i + 1].height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
h2('What to ask, and what to write down')
Q = ['Do I need a license, registration or kitchen inspection to sell honey? Does it depend on volume or where I sell (farm, market, shop, online)?',
     'Is honey from my own hives exempt in some cases, and what exactly are the limits?',
     'Which items must appear on the label: product name, my name and address, net weight, ingredients, lot code? What is the exact wording?',
     'Where on the label must the net weight go, and what type size? Do I show ounces, grams or both?',
     'May I write "raw", "local" or a floral source on the label? Any conditions?',
     'Does the state allow a lot code and best-by date, or must it be shown a particular way?',
     'Do bulk, repacked or purchased honey have different rules from my own honey?',
     'What records must I keep (lot, harvest, sales) and for how long?',
     'Does my market, shop or insurer ask for anything extra?']
t = table(len(Q) + 1, 4, [2.9, 2.5, 1.3, 0.7], ['Question to ask', 'What I was told / what to write', 'Who and how (call, email, link)', 'Date'], font=9)
for i, q in enumerate(Q):
    cell_text(t.rows[i + 1].cells[0], '%d. %s' % (i + 1, q), 9); t.rows[i + 1].height = Inches(0.5); t.rows[i + 1].height_rule = WD_ROW_HEIGHT_RULE.AT_LEAST
h2('What I will print on my label (from the answers above)')
for _ in range(2): para('_' * 95, 9, color=GREY, after=4)
NEWPAGE[0] = True
# ---------- page 8: disclaimer
h1('Disclaimer: please read')
for t_ in ['This pack is a set of printable templates and checklists. It is not legal advice, food-safety advice or regulatory guidance.',
           'It does not tell you what the rules are where you live. Rules about labelling and selling honey differ by state and sometimes by county or city, and they change. You are responsible for finding and following the rules that apply to you.',
           'Ask your state department of agriculture or health before you sell. Use the State-rule worksheet to record what they tell you and the date.',
           'The label layouts and the net weight lines are generic examples. They are not guaranteed to meet any labelling requirement. The grams figures are computed from 1 oz = 28.3495 g and rounded to the nearest whole gram; check the form and rounding your authority requires.',
           'Nothing here should be read as a claim that your honey is safe or compliant.']:
    para(t_, 10.5, after=6)
d.save(out)
