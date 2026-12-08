"""Rendering engine for mini products: xlsx / docx+pdf / html / cover / readme. Pure functions, deterministic."""
import os, re, json, datetime, html as _html
LOC = dict(paper=9, page='A4', money_fmt='#,##0', money_word='rupees', print_label='A4', phone='0300-1234567', place='Gulberg, Lahore', names=['Ayesha Khan', 'Bilal Ahmed', 'Hina Malik', 'Usman Raza'], money_ex=lambda i: 'Rs ' + format(8000 + 1500 * (i % 5), ','), docx_cm=(21.0, 29.7))
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter as L
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
GROUP_COLOR = {'community': '#0D9488', 'agri': '#65A30D', 'students': '#2563EB', 'teachers': '#7C3AED', 'freelancers': '#0F766E', 'creators': '#DB2777', 'health': '#0891B2', 'fitness': '#EA580C',
               'trades': '#B45309', 'food': '#DC2626', 'retail': '#16A34A', 'services': '#C026D3', 'property': '#475569', 'events': '#BE185D',
               'home': '#CA8A04', 'career': '#4F46E5', 'transport': '#0369A1'}
BASE = datetime.date(2026, 12, 1)

def load_niches():
    tax = json.load(open(os.path.join(HERE, '../STRATEGY/taxonomy.json')))
    meta = {n['id']: n for g in tax['niche_groups'].values() for n in g}
    out = {}
    for ln in open(os.path.join(HERE, 'niche_data.txt'), encoding='utf-8').readlines() + open(os.path.join(HERE, 'niche_data2.txt'), encoding='utf-8').readlines() + open(os.path.join(HERE, 'niche_data3.txt'), encoding='utf-8').readlines():
        if ln.startswith('#') or not ln.strip(): continue
        i, aud, client, items, tasks, costs, tips = ln.rstrip('\n').split('|')
        m = meta[i]
        out[i] = dict(id=i, name=m['name'], group=m['group'], pakistan=m['pakistan'], aud=aud, client=client, items=items.split(';'), tasks=tasks.split(';'),
                      costs=costs.split(';'), tips=tips.split(';'), color=GROUP_COLOR[m['group']])
    for ln in open(os.path.join(HERE, 'niche_data4.txt'), encoding='utf-8'):
        if ln.startswith('#') or not ln.strip(): continue
        i, grp, pk, aud, client, items, tasks, costs, tips = ln.rstrip('\n').split('|')
        out[i] = dict(id=i, name=aud[:-1] if aud.endswith('s') else aud, group=grp, pakistan=bool(int(pk)), aud=aud, client=client, items=items.split(';'), tasks=tasks.split(';'), costs=costs.split(';'), tips=tips.split(';'), color=GROUP_COLOR[grp])
    return out

# ---------------- XLSX ----------------
def _fill(hexc): return PatternFill('solid', start_color=hexc.lstrip('#'), end_color=hexc.lstrip('#'))
def _tint(hexc, k=0.88):
    h = hexc.lstrip('#'); r, g, b = (int(h[i:i+2], 16) for i in (0, 2, 4))
    return '%02X%02X%02X' % tuple(int(c * (1 - k) + 255 * k) for c in (r, g, b))

def xlsx(path, title, n, spec):
    """spec: cols=[(name,kind,extra)] kinds text,date,int,num,money,pct,list,f ; rows=[[...]]; totals={name:'sum'|'avg'|'count'}; blanks=int;
    howto=[str]; extra_sheets=[(name, [(label, value_or_formula)])]"""
    wb = Workbook(); acc = n['color']; thin = Side(style='thin', color='BBBBBB'); box = Border(left=thin, right=thin, top=thin, bottom=thin)
    ws0 = wb.active; ws0.title = 'Start here'
    ws0.column_dimensions['A'].width = 100
    lines = [(title, 'title'), (f"Made for: {n['aud']}", 'sub'), ('', None)] + [(h, 'body') for h in spec.get('howto', [])] + [('', None), ('Tips for your work', 'sub')] + [('- ' + t, 'body') for t in n['tips']] + \
            [('', None), (spec.get('disclaimer', 'The example rows are SAMPLE data. Delete them and type your own. Amounts are examples, not recommendations. Works in Excel, LibreOffice and Google Sheets; no macros.'), 'note')]
    for r, (t, k) in enumerate(lines, 1):
        c = ws0.cell(r, 1, t); c.alignment = Alignment(wrap_text=True, vertical='top')
        if k == 'title': c.font = Font(size=18, bold=True, color=acc.lstrip('#'))
        elif k == 'sub': c.font = Font(size=12, bold=True)
        elif k == 'note': c.font = Font(italic=True, color='666666')
    ws = wb.create_sheet(spec.get('sheet', 'Sheet1'))
    cols = spec['cols']; nc = len(cols); hr = 1
    names = [c[0] for c in cols]; colof = {nm: L(i + 1) for i, nm in enumerate(names)}
    def resolve(tpl, r): return re.sub(r'\{(\^?)([^}]+)\}', lambda m: (f'${colof[m.group(2)]}$2' if m.group(1) else f'{colof[m.group(2)]}{r}'), tpl)
    for i, (nm, kind, *ex) in enumerate(cols, 1):
        c = ws.cell(hr, i, nm + ('\n' + UR[nm] if nm in UR and kind != 'f' else '')); c.font = Font(bold=True, color='FFFFFF'); c.fill = _fill(acc); c.alignment = Alignment(wrap_text=True, vertical='center', horizontal='center'); c.border = box
        ws.column_dimensions[L(i)].width = spec.get('widths', {}).get(nm, {'text': 22, 'date': 13, 'int': 10, 'num': 11, 'money': 14, 'pct': 10, 'list': 18, 'f': 14}[kind])
    ws.row_dimensions[hr].height = 32; ws.freeze_panes = ws.cell(hr + 1, 1)
    rows = spec['rows']; total_rows = len(rows) + spec.get('blanks', 30)
    fmt = {'date': 'dd-mmm-yyyy', 'money': LOC['money_fmt'], 'pct': '0%', 'num': '0.0', 'int': '0'}
    for ri in range(total_rows):
        r = hr + 1 + ri; row = rows[ri] if ri < len(rows) else [None] * nc
        for ci, (nm, kind, *ex) in enumerate(cols, 1):
            v = row[ci - 1] if ci - 1 < len(row) else None
            if kind == 'f': v = resolve(ex[0], r)
            c = ws.cell(r, ci, v); c.border = box
            if kind in fmt: c.number_format = fmt[kind]
            if kind == 'f' and len(ex) > 1 and ex[1] in fmt: c.number_format = fmt[ex[1]]
            if ri < len(rows) and v is not None and kind != 'f': c.font = Font(color='555555', italic=True)
    for ci, (nm, kind, *ex) in enumerate(cols, 1):
        if kind == 'list':
            dv = DataValidation(type='list', formula1='"' + ','.join(ex[0]) + '"', allow_blank=True); ws.add_data_validation(dv); dv.add(f'{L(ci)}{hr+1}:{L(ci)}{hr+total_rows}')
    last = hr + total_rows; tr = last + 1
    if spec.get('totals'):
        ws.cell(tr, 1, 'TOTAL').font = Font(bold=True)
        for nm, fn in spec['totals'].items():
            col = colof[nm]; f = {'sum': 'SUM', 'avg': 'AVERAGE', 'count': 'COUNTA'}[fn]
            c = ws[f'{col}{tr}']; c.value = f'={f}({col}{hr+1}:{col}{last})'; c.font = Font(bold=True); c.fill = _fill(_tint(acc))
            kind = [k for (nn, k, *e) in cols if nn == nm][0]; c.number_format = fmt.get(kind, 'General') if fn != 'count' else '0'
    ws.auto_filter.ref = f'A{hr}:{L(nc)}{last}'
    for nm, kind, *ex in cols:   # conditional-format highlight for flag columns
        pass
    for sname, items in spec.get('extra_sheets', []):
        s2 = wb.create_sheet(sname); s2.column_dimensions['A'].width = 38; s2.column_dimensions['B'].width = 18
        for r, (lab, val) in enumerate(items, 1):
            s2.cell(r, 1, lab).font = Font(bold=(val is None)); 
            if val is not None:
                v = re.sub(r'\{([^}]+)\}', lambda m: f"'{ws.title}'!{colof[m.group(1)]}{hr+1}:{colof[m.group(1)]}{last}" , val) if isinstance(val, str) else val
                cv = s2.cell(r, 2, v); cv.font = Font(bold=True, color=acc.lstrip('#')); cv.fill = _fill(_tint(acc, .9)); cv.alignment = Alignment(horizontal='right')
    wb.active = 1
    wb.properties.title = title; wb.properties.creator = 'Vantix mini'; wb.save(path)

# ---------------- DOC blocks -> DOCX + PDF ----------------
def docx(path, title, n, blocks, landscape=False):
    from docx import Document
    from docx.shared import Pt, RGBColor, Cm
    from docx.enum.section import WD_ORIENT
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    d = Document(); sec = d.sections[0]; sec.page_width, sec.page_height = Cm(LOC['docx_cm'][0]), Cm(LOC['docx_cm'][1])
    if landscape: sec.orientation = WD_ORIENT.LANDSCAPE; sec.page_width, sec.page_height = sec.page_height, sec.page_width
    for s in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'): setattr(sec, s, Cm(1.8))
    st = d.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(10.5); st.paragraph_format.space_after = Pt(2); st.paragraph_format.space_before = Pt(0); st.paragraph_format.line_spacing = 1.0
    d.styles['List Bullet'].paragraph_format.space_after = Pt(1)
    rgb = tuple(int(n['color'][i:i+2], 16) for i in (1, 3, 5)); RC = RGBColor(*rgb)
    def shade(cell, hexc):
        tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement('w:shd'); sh.set(qn('w:val'), 'clear'); sh.set(qn('w:fill'), hexc.lstrip('#')); tcPr.append(sh)
    bt = d.add_table(rows=1, cols=1); bc = bt.rows[0].cells[0]; shade(bc, n['color']); bc.text = ''; bp = bc.paragraphs[0]; br = bp.add_run(title); br.bold = True; br.font.size = Pt(20); br.font.color.rgb = RGBColor(255, 255, 255)
    bp2 = bc.add_paragraph(); br2 = bp2.add_run(f"Made for {n['aud']}"); br2.font.size = Pt(11); br2.font.color.rgb = RGBColor(235, 235, 235); d.add_paragraph()
    for b in blocks:
        k = b[0]
        if k == 'h': p = d.add_paragraph(); r = p.add_run(b[1]); r.bold = True; r.font.size = Pt(13); r.font.color.rgb = RC
        elif k == 'p': p = d.add_paragraph(b[1])
        elif k == 'note': p = d.add_paragraph(); r = p.add_run(b[1]); r.italic = True; r.font.size = Pt(9); r.font.color.rgb = RGBColor(100, 100, 100)
        elif k == 'bullets':
            for t in b[1]: d.add_paragraph(t, style='List Bullet')
        elif k == 'check':
            for t in b[1]: d.add_paragraph('☐  ' + t)
        elif k == 'checked':
            for ci_, t in enumerate(b[1]): d.add_paragraph(('\u2611  ' if ci_ < b[2] else '\u2610  ') + t)
        elif k == 'fields':
            for t in b[1]: d.add_paragraph(f'{t}: ' + '_' * max(8, 62 - len(t)))
        elif k == 'lines':
            for _ in range(b[1]): d.add_paragraph('_' * 78)
        elif k == 'table':
            hdr, rows = b[1], b[2]; t = d.add_table(rows=1 + len(rows), cols=len(hdr)); t.style = 'Table Grid'
            for i, h in enumerate(hdr):
                c = t.rows[0].cells[i]; c.text = ''; rr = c.paragraphs[0].add_run(h); rr.bold = True; rr.font.size = Pt(9.5); rr.font.color.rgb = RGBColor(255, 255, 255); shade(c, n['color'])
            for ri, row in enumerate(rows, 1):
                for ci, v in enumerate(row):
                    c = t.rows[ri].cells[ci]; c.text = ''; c.paragraphs[0].paragraph_format.space_after = Pt(0); rr = c.paragraphs[0].add_run(str(v)); rr.font.size = Pt(9.5)
            d.add_paragraph()
        elif k == 'big':
            p = d.add_paragraph(); r = p.add_run(b[1]); r.font.size = Pt(b[2]); r.font.color.rgb = RGBColor(*tuple(int(b[3][i:i+2], 16) for i in (1, 3, 5)))
            if len(b) > 4: p.alignment = {'c': 1, 'r': 2}.get(b[4], 0)
        elif k == 'grid':
            g = b[1]; t = d.add_table(rows=len(g), cols=len(g[0])); t.style = 'Table Grid'
            for ri, row in enumerate(g):
                for ci, v in enumerate(row):
                    c = t.rows[ri].cells[ci]; c.text = ''; pr = c.paragraphs[0]; pr.alignment = 1; rr = pr.add_run(str(v)); rr.font.size = Pt(b[2] if len(b) > 2 else 12); rr.bold = True
            d.add_paragraph()
        elif k == 'break': d.add_page_break()
    fp = sec.footer.paragraphs[0]; fr = fp.add_run(title + '  |  made for ' + n['aud']); fr.font.size = Pt(8); fr.font.color.rgb = RGBColor(130, 130, 130)
    d.core_properties.title = title; d.core_properties.author = 'Vantix mini'
    d.save(path)

_FONTS = False
def pdf(path, title, n, blocks, landscape=False, mono=False):
    global _FONTS
    from reportlab.lib.pagesizes import A4, LETTER, landscape as LS
    _P = A4 if LOC['page'] == 'A4' else LETTER
    from reportlab.lib import colors
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import cm
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    if not _FONTS:
        pdfmetrics.registerFont(TTFont('DV', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')); pdfmetrics.registerFont(TTFont('DVB', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')); _FONTS = True
    acc = colors.HexColor('#222222' if mono else n['color']); esc = lambda s: _html.escape(str(s))
    S = lambda **k: ParagraphStyle('s', fontName=k.pop('fontName', 'DV'), **k)
    sT = S(fontName='DVB', fontSize=19, leading=23, textColor=acc); sSub = S(fontSize=10, textColor=colors.grey, spaceAfter=6)
    sH = S(fontName='DVB', fontSize=12, leading=15, textColor=colors.black if mono else acc, spaceBefore=8, spaceAfter=3); sP = S(fontSize=9.5, leading=12); sN = S(fontSize=8, leading=10, textColor=colors.grey)
    sC = S(fontSize=8.5, leading=11); sCH = S(fontName='DVB', fontSize=8.5, leading=11, textColor=colors.black if mono else colors.white)
    page = LS(_P) if landscape else _P
    doc = SimpleDocTemplate(path, pagesize=page, leftMargin=1.6 * cm, rightMargin=1.6 * cm, topMargin=1.5 * cm, bottomMargin=1.5 * cm, title=title, author='Vantix mini')
    W = page[0] - 3.2 * cm; sBT = S(fontName='DVB', fontSize=19, leading=24, textColor=colors.black if mono else colors.white); sBS = S(fontSize=10, leading=13, textColor=colors.HexColor('#444444') if mono else colors.HexColor('#EEEEEE'))
    bn = Table([[[Paragraph(esc(title), sBT), Paragraph(esc(f"Made for {n['aud']}"), sBS)]]], colWidths=[W]); bn.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), colors.white if mono else acc), ('BOX', (0, 0), (-1, -1), 1.2, colors.black if mono else acc), ('LEFTPADDING', (0, 0), (-1, -1), 12), ('TOPPADDING', (0, 0), (-1, -1), 10), ('BOTTOMPADDING', (0, 0), (-1, -1), 10)]))
    el = [bn, Spacer(1, 8)]
    for b in blocks:
        k = b[0]
        if k == 'h': el.append(Paragraph(esc(b[1]), sH))
        elif k == 'p': el += [Paragraph(esc(b[1]), sP), Spacer(1, 4)]
        elif k == 'note': el.append(Paragraph(esc(b[1]), sN))
        elif k == 'bullets': el += [Paragraph('• ' + esc(t), sP) for t in b[1]]
        elif k == 'check': el += [Paragraph('☐ &nbsp;' + esc(t), sP) for t in b[1]]
        elif k == 'checked': el += [Paragraph(('\u2611 &nbsp;' if ci_ < b[2] else '\u2610 &nbsp;') + esc(t), sP) for ci_, t in enumerate(b[1])]
        elif k == 'fields': el += [Paragraph(esc(t) + ': ' + '_' * max(8, 58 - len(t)), S(fontSize=9.5, leading=17)) for t in b[1]]
        elif k == 'lines': el += [Paragraph('_' * 92, S(fontSize=9.5, leading=18)) for _ in range(b[1])]
        elif k == 'big':
            el.append(Paragraph(esc(b[1]), ParagraphStyle('big', fontName='DVB', fontSize=b[2], leading=b[2] * 1.25, textColor=colors.HexColor(b[3]), alignment={'c': 1, 'r': 2}.get(b[4] if len(b) > 4 else '', 0))))
        elif k == 'grid':
            g = b[1]; fs_ = b[2] if len(b) > 2 else 12; cw = min(W / len(g[0]), 1.15 * cm)
            tg = Table([[Paragraph(esc(v), ParagraphStyle('g', fontName='DVB', fontSize=fs_, leading=fs_ + 2, alignment=1)) for v in row] for row in g], colWidths=[cw] * len(g[0]), rowHeights=[cw * 0.95] * len(g))
            tg.setStyle(TableStyle([('GRID', (0, 0), (-1, -1), 0.4, colors.HexColor('#CCCCCC')), ('VALIGN', (0, 0), (-1, -1), 'MIDDLE')])); el += [tg, Spacer(1, 6)]
        elif k == 'break': el.append(PageBreak())
        elif k == 'table':
            hdr, rows = b[1], b[2]; cw = b[3] if len(b) > 3 else None
            data = [[Paragraph(esc(h), sCH) for h in hdr]] + [[Paragraph(esc(v), sC) for v in r] for r in rows]
            t = Table(data, colWidths=[W * x for x in cw] if cw else None, repeatRows=1)
            t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#DDDDDD') if mono else acc), ('GRID', (0, 0), (-1, -1), 0.4, colors.HexColor('#BBBBBB')), ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('TOPPADDING', (0, 0), (-1, -1), 2), ('BOTTOMPADDING', (0, 0), (-1, -1), 2)]))
            el += [t, Spacer(1, 6)]
    def foot(cv, dc):
        cv.saveState(); cv.setFont('DV', 7.5); cv.setFillColor(colors.grey); cv.drawString(1.6 * cm, 0.8 * cm, title + '  |  made for ' + n['aud'] + '  |  page %d' % dc.page); cv.restoreState()
    doc.build(el, onFirstPage=foot, onLaterPages=foot)

# ---------------- HTML ----------------
HTML_BASE = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%(title)s</title>
<style>:root{--a:%(acc)s;--bg:#fff;--fg:#1f2430;--soft:%(soft)s}@media(prefers-color-scheme:dark){:root{--bg:#14161c;--fg:#e8eaf0;--soft:#1f232d}}
body{margin:0;font:16px/1.5 system-ui,Segoe UI,Arial,sans-serif;background:var(--bg);color:var(--fg)}main{max-width:760px;margin:0 auto;padding:20px 16px 60px}
h1{font-size:1.5rem;margin:.2em 0;color:var(--a)}.sub{opacity:.7;margin:0 0 16px}.card{background:var(--soft);border-radius:12px;padding:14px 16px;margin:12px 0}
button{background:var(--a);color:#fff;border:0;border-radius:8px;padding:9px 14px;font-size:1rem;cursor:pointer}button.g{background:transparent;color:var(--a);border:1px solid var(--a)}
input[type=text],input[type=number]{padding:8px;border-radius:8px;border:1px solid #9994;background:var(--bg);color:var(--fg);font-size:1rem}
.bar{height:12px;background:#9993;border-radius:8px;overflow:hidden}.bar>i{display:block;height:100%%;background:var(--a);width:0;transition:width .3s}
label.row{display:flex;gap:10px;align-items:flex-start;padding:7px 0;border-bottom:1px solid #9992}label.row input{margin-top:5px;width:18px;height:18px}.done span{text-decoration:line-through;opacity:.55}
.note{font-size:.85rem;opacity:.7}.grid{display:grid;gap:8px}</style></head><body><main><h1>%(title)s</h1><p class="sub">For %(aud)s</p>%(body)s
<p class="note">Saved only in this browser (local storage). Clearing site data resets it. %(tipnote)s</p></main><script>
function save(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}function load(k,d){try{var v=localStorage.getItem(k);return v?JSON.parse(v):d}catch(e){return d}}
%(js)s</script></body></html>"""
def html(path, title, n, body, js):
    acc = n['color']
    s = HTML_BASE % dict(title=_html.escape(title), acc=acc, soft='#' + _tint(acc, .93), aud=_html.escape(n['aud']), body=body, js=js, tipnote='')
    open(path, 'w', encoding='utf-8').write(s)

# ---------------- COVER ----------------
def _F(b, s): return ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf' % ('Bold' if b else 'Regular'), s)
def cover(path, title, n, ttype, fmts):
    W, H = 1800, 1350; rgb = tuple(int(n['color'][i:i+2], 16) for i in (1, 3, 5)); soft = tuple(int(c * .1 + 255 * .9) for c in rgb)
    im = Image.new('RGB', (W, H), soft); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 90], fill=rgb); d.text((70, 20), ttype['category'].upper(), font=_F(1, 44), fill='white')
    # title
    ws, lines = title.split(), ['']
    for w in ws:
        if d.textlength((lines[-1] + ' ' + w).strip(), font=_F(1, 118)) > W - 160: lines.append(w)
        else: lines[-1] = (lines[-1] + ' ' + w).strip()
    y = 170
    for ln in lines[:4]: d.text((80, y), ln, font=_F(1, 118), fill=(25, 28, 38)); y += 140
    d.rounded_rectangle([80, y + 20, W - 80, y + 120], 24, fill=rgb); d.text((120, y + 40), f"For {n['aud']}", font=_F(1, 60), fill='white')
    # motif: preview card by format
    my = max(y + 190, 800); fm = fmts[0]
    d.rounded_rectangle([80, my, W - 80, H - 150], 28, fill='white', outline=rgb, width=6)
    x0, y0, x1, y1 = 130, my + 40, W - 130, H - 190
    if fm == 'xlsx':
        cw = (x1 - x0) // 5; rh = (y1 - y0) // 6
        for r in range(6):
            for c in range(5):
                d.rectangle([x0 + c * cw, y0 + r * rh, x0 + (c + 1) * cw, y0 + (r + 1) * rh], outline=(190, 190, 200), width=3, fill=rgb if r == 0 else (soft if r % 2 else 'white'))
    elif fm == 'html':
        d.rectangle([x0, y0, x1, y0 + 50], fill=(225, 225, 235)); d.ellipse([x0 + 15, y0 + 12, x0 + 41, y0 + 38], fill=rgb)
        for r in range(4):
            yy = y0 + 90 + r * ((y1 - y0 - 100) // 4); d.rectangle([x0 + 20, yy, x0 + 60, yy + 40], outline=rgb, width=5); d.rectangle([x0 + 90, yy + 10, x1 - 120 - r * 90, yy + 30], fill=(205, 205, 220))
    else:
        for r in range(5):
            yy = y0 + 20 + r * ((y1 - y0 - 40) // 5); d.rectangle([x0, yy, x0 + 36, yy + 36], outline=rgb, width=5); d.line([x0 + 70, yy + 18, x1 - r * 80, yy + 18], fill=(190, 190, 205), width=6)
    chips = {'xlsx': 'Excel / Google Sheets', 'docx': 'Word (editable)', 'pdf': 'Printable PDF', 'html': 'Opens in any browser'}
    cx = 80
    for f in fmts:
        t = chips[f]; w = int(d.textlength(t, font=_F(1, 42))) + 60
        d.rounded_rectangle([cx, H - 120, cx + w, H - 50], 35, fill=rgb); d.text((cx + 30, H - 108), t, font=_F(1, 42), fill='white'); cx += w + 20
    im = im.resize((900, 675), Image.LANCZOS).quantize(64, method=Image.MEDIANCUT, dither=Image.NONE); im.save(path, optimize=True)

def readme(path, title, n, ttype, files, extra_features):
    usd = ttype['price_rs'] / 280
    fmt_txt = {'xlsx': 'an Excel / Google Sheets file with working formulas', 'docx': 'an editable Word file', 'pdf': 'a print-ready PDF', 'html': 'a single HTML file that opens in any browser and needs no internet'}
    what = ' and '.join(fmt_txt[f] for f in ttype['formats_built'])
    L = [f'# {title}', '', f"{ttype['function'][0].upper() + ttype['function'][1:]}. Adapted for {n['aud'].lower()}: the categories, example entries and tips use words from that work, not a generic template.", f"You get {what}. Ready to use right away: fill in your own details and keep or delete the sample entries.", '', '## What is inside']
    L += [f'- {f}' for f in extra_features] + ['- Example entries marked as samples, so you can see how it works', f"- Niche tips: {n['tips'][0].lower().rstrip('.')}" ]
    L += ['', '## Files'] + [f'- {os.path.basename(f)}' for f in files]
    L += ['', '## Who it is for', f"{n['aud']} who want a simple, ready-made {ttype['name'].lower()} instead of starting from a blank page.", '', '## Good to know',
          'Sample data is for illustration only. This is a planning/record-keeping aid, not professional, legal, medical or tax advice, and it makes no promise of results.', '', f"Price: Rs {ttype['price_rs']} (USD {usd:.2f})"]
    open(path, 'w', encoding='utf-8').write('\n'.join(L) + '\n')

# ================= v2 upgrades (override earlier definitions) =================
GROUP_TIPS = {
 'community': ['Give a receipt for every donation and keep a copy.', 'Share a simple monthly account with the people you serve.'],
 'agri': ['Record every input and every sale by field or animal; memory is not a ledger.', 'Check seasonal rates before you sell and keep the slips.'],
 'students': ['Study in short blocks with a break; two hours of focus beats five hours of scrolling.', 'Review today\'s notes tomorrow morning for ten minutes.'],
 'teachers': ['Write the next class plan before you leave today.', 'Keep one running list of what to re-teach.'],
 'freelancers': ['Agree scope and payment dates in writing before you start.', 'Set aside part of every payment for slow months.'],
 'creators': ['Post consistently on a schedule you can really keep.', 'Save what worked: hook, format and time of posting.'],
 'health': ['Keep patient-related details private and only record what you need.', 'Follow your own clinical protocols; this sheet is for organising, not for medical decisions.'],
 'fitness': ['Record real numbers each session; progress is easier to see than to remember.', 'Remind members or clients of cancellation rules politely and early.'],
 'trades': ['Take photos before and after each job for your own records.', 'Write down parts and prices on the job so billing is quick and fair.'],
 'food': ['Check expiry and storage temperature every day.', 'Cost every dish; a popular item can still lose money.'],
 'retail': ['Count stock on a fixed day each week.', 'Write credit (udhaar) the same day; memory fades quickly.'],
 'services': ['Confirm the booking the evening before.', 'Ask for feedback while the customer is still in front of you.'],
 'property': ['Put every agreement and payment in writing with a date.', 'Inspect and photograph the property at move-in and move-out.'],
 'events': ['Confirm every vendor in writing a week before the event.', 'Keep a short list of backup vendors for the key services.'],
 'home': ['Review the plan together once a week; ten minutes is enough.', 'Keep a small buffer in every budget for surprises.'],
 'career': ['Tailor each application to the job instead of sending the same CV.', 'Follow up politely after one week.'],
 'transport': ['Record income and fuel the same day.', 'Service the vehicle on a schedule, not only when it fails.'],
}
CF_RED = ['Overdue', 'REORDER', 'CALL', 'Chase', 'Renew now', 'Expired', 'Over budget', 'Over', 'Past deadline', 'Do first', 'OUT']
CF_AMB = ['Due soon', 'Renew soon', 'Expiring soon', 'Low sessions', 'Start now', 'Follow up now', 'Keep revising', 'Part paid', 'In progress']
CF_GRN = ['OK', 'Paid in full', 'Reached', 'Active', 'Clear', 'Done', 'Returned', 'Within budget', 'Yes', 'Closed']

def xlsx(path, title, n, spec):
    from openpyxl.formatting.rule import FormulaRule
    wb = Workbook(); acc = n['color']; thin = Side(style='thin', color='BBBBBB'); box = Border(left=thin, right=thin, top=thin, bottom=thin)
    cols = spec['cols']; nc = len(cols); names = [c[0] for c in cols]; colof = {nm: L(i + 1) for i, nm in enumerate(names)}
    blob = repr(spec.get('cols')) + repr(spec.get('extra_sheets', [])) + repr(spec.get('after', []))
    uses_today = 'TODAY()' in blob; TD = "'Start here'!$B$4"
    if len(spec['rows']) < 8: raise ValueError(f'{title}: only {len(spec["rows"])} sample rows (need 8+)')
    ws0 = wb.active; ws0.title = 'Start here'; ws0.column_dimensions['A'].width = 92; ws0.column_dimensions['B'].width = 16; ws0.page_setup.orientation = 'landscape'; ws0.page_setup.paperSize = LOC['paper']; ws0.page_setup.fitToWidth = 1; ws0.page_setup.fitToHeight = 0; ws0.sheet_properties.pageSetUpPr.fitToPage = True
    tips = n['tips'] + GROUP_TIPS.get(n['group'], [])
    lines = [(title, 'title'), (f"Made for: {n['aud']}", 'sub'), ('How to use', 'sub')]
    if uses_today: lines.append(('As-of date for "days left" and flags (leave =TODAY(), or type a date to see the sheet on another day):', 'asof'))
    else: lines.append(('', None))
    inp_ = ', '.join([c[0] for c in cols if c[1] != 'f'][:6]) + (' ...' if len([c[0] for c in cols if c[1] != 'f']) > 6 else '')
    lines += [(h, 'body') for h in spec.get('howto', [])] + [('Grey italic rows are SAMPLE data. START FRESH: on the main sheet select only the input cells of the grey rows (' + inp_ + ') and press Delete. Leave the white formula columns alone.', 'body'), ('Sheets in this file: Start here, ' + spec.get('sheet', 'Sheet1') + ', Dashboard (printable summary), Worked example (a filled-in example), Help (FAQ, common mistakes, related files).', 'body'), ('', None), ('Tips for your work', 'sub')] + [(f'{i + 1}. ' + t, 'body') for i, t in enumerate(tips)] + \
            [('', None), (spec.get('disclaimer', 'Amounts and names are examples, not recommendations. Works in Excel, LibreOffice and Google Sheets; no macros. Print: landscape, fit to one page wide.'), 'note')]
    for r, (t, k) in enumerate(lines, 1):
        c = ws0.cell(r, 1, t); c.alignment = Alignment(wrap_text=True, vertical='top')
        if k == 'title': c.font = Font(size=18, bold=True, color=acc.lstrip('#'))
        elif k == 'sub': c.font = Font(size=12, bold=True)
        elif k == 'note': c.font = Font(italic=True, color='666666')
        elif k == 'asof':
            b = ws0.cell(r, 2, '=TODAY()'); b.number_format = 'dd-mmm-yyyy'; b.fill = _fill(_tint(acc, .8)); b.font = Font(bold=True); b.border = box; assert r == 4
    def resolve(tpl, r):
        t = re.sub(r'\{(\^?)([^}]+)\}', lambda m: (f'${colof[m.group(2)]}$2' if m.group(1) else f'{colof[m.group(2)]}{r}'), tpl)
        return t.replace('TODAY()', TD)
    ws = wb.create_sheet(spec.get('sheet', 'Sheet1')); hr = 1
    for i, (nm, kind, *ex) in enumerate(cols, 1):
        c = ws.cell(hr, i, nm + ('\n' + UR[nm] if nm in UR and kind != 'f' else '')); c.font = Font(bold=True, color='FFFFFF'); c.fill = _fill(acc); c.alignment = Alignment(wrap_text=True, vertical='center', horizontal='center'); c.border = box
        ws.column_dimensions[L(i)].width = spec.get('widths', {}).get(nm, {'text': 22, 'date': 13, 'int': 10, 'num': 11, 'money': 14, 'pct': 10, 'list': 18, 'f': 14}[kind])
    ws.row_dimensions[hr].height = 46 if any(c[0] in UR and c[1] != 'f' for c in cols) else 34; ws.freeze_panes = ws.cell(hr + 1, 1)
    rows = spec['rows']; total_rows = len(rows) + spec.get('blanks', 30)
    fmt = {'date': 'dd-mmm-yyyy', 'money': LOC['money_fmt'], 'pct': '0%', 'num': '0.0', 'int': '0'}
    for ri in range(total_rows):
        r = hr + 1 + ri; row = rows[ri] if ri < len(rows) else [None] * nc
        for ci, (nm, kind, *ex) in enumerate(cols, 1):
            v = row[ci - 1] if ci - 1 < len(row) else None
            if kind == 'f': v = resolve(ex[0], r)
            c = ws.cell(r, ci, v); c.border = box
            if kind in fmt: c.number_format = fmt[kind]
            if kind == 'f' and len(ex) > 1 and ex[1] in fmt: c.number_format = fmt[ex[1]]
            if ri < len(rows) and v is not None and kind != 'f': c.font = Font(color='555555', italic=True)
    last = hr + total_rows
    for ci, (nm, kind, *ex) in enumerate(cols, 1):
        rng = f'{L(ci)}{hr+1}:{L(ci)}{last}'
        if kind == 'list':
            dv = DataValidation(type='list', formula1='"' + ','.join(ex[0]) + '"', allow_blank=True); ws.add_data_validation(dv); dv.add(rng)
        if kind in ('int', 'num', 'money'):
            dv = DataValidation(type='decimal', operator='greaterThanOrEqual', formula1='0', allow_blank=True, showErrorMessage=True, errorTitle='Number needed', error='Please type a number (0 or more).'); ws.add_data_validation(dv); dv.add(rng)
        if kind in ('f', 'list'):
            first = f'{L(ci)}{hr+1}'
            for words, colr in ((CF_RED, 'F8CBAD'), (CF_AMB, 'FFE699'), (CF_GRN, 'C6E0B4')):
                f = 'OR(' + ','.join(f'EXACT({first},"{w}")' for w in words) + ')'
                ws.conditional_formatting.add(rng, FormulaRule(formula=[f], fill=PatternFill('solid', start_color=colr, end_color=colr), stopIfTrue=True))
    tr = last + 1
    if spec.get('totals'):
        ws.cell(tr, 1, 'TOTAL').font = Font(bold=True)
        for nm, fn in spec['totals'].items():
            col = colof[nm]; f = {'sum': 'SUM', 'avg': 'AVERAGE', 'count': 'COUNTA'}[fn]
            c = ws[f'{col}{tr}']; c.value = f'={f}({col}{hr+1}:{col}{last})'; c.font = Font(bold=True); c.fill = _fill(_tint(acc))
            kind = [k for (nn, k, *e) in cols if nn == nm][0]; c.number_format = fmt.get(kind, 'General') if fn != 'count' else '0'
    if spec.get('after'):   # label/value rows under the table: value number = input, string with {Col} / @i = formula
        r0 = tr + 2; vc = L(nc)
        for i, (lab, val) in enumerate(spec['after']):
            lc = ws.cell(r0 + i, 2 if nc >= 4 else 1, lab); lc.font = Font(bold=True); lc.alignment = Alignment(horizontal='right') if nc >= 4 else Alignment()
            if isinstance(val, str): val = re.sub(r'@(\d+)', lambda m: f'{vc}{r0 + int(m.group(1))}', re.sub(r'\{([^}]+)\}', lambda m: f'{colof[m.group(1)]}{hr+1}:{colof[m.group(1)]}{last}', val))
            c = ws.cell(r0 + i, nc, val); c.border = box; c.fill = _fill(_tint(acc, .85)); c.number_format = '#,##0.00' if not (isinstance(val, (int, float)) and val < 1) else '0%'
    ws.auto_filter.ref = f'A{hr}:{L(nc)}{last}'
    ws.page_setup.orientation = 'landscape'; ws.page_setup.paperSize = LOC['paper']; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.print_title_rows = '1:1'; ws.page_margins.left = ws.page_margins.right = 0.4; ws.oddFooter.center.text = title + ' - page &P of &N'
    for sname, items in spec.get('extra_sheets', []):
        s2 = wb.create_sheet(sname); s2.column_dimensions['A'].width = 40; s2.column_dimensions['B'].width = 18; s2.sheet_properties.tabColor = acc.lstrip('#'); s2.sheet_view.showGridLines = False
        for r, (lab, val) in enumerate(items, 1):
            s2.cell(r, 1, lab).font = Font(bold=(val is None))
            if val is not None:
                v = re.sub(r'\{([^}]+)\}', lambda m: f"'{ws.title}'!{colof[m.group(1)]}{hr+1}:{colof[m.group(1)]}{last}", val).replace('TODAY()', TD) if isinstance(val, str) else val
                cv = s2.cell(r, 2, v); cv.font = Font(bold=True, color=acc.lstrip('#')); cv.fill = _fill(_tint(acc, .9)); cv.alignment = Alignment(horizontal='right')

    # ---- Dashboard sheet (KPI cards + charts, all formulas) ----
    from openpyxl.chart import BarChart, PieChart, Reference
    sq = "'" + ws.title + "'!"
    wd = wb.create_sheet('Dashboard'); wd.sheet_view.showGridLines = False; wd.sheet_properties.tabColor = acc.lstrip('#'); ws0.sheet_properties.tabColor = acc.lstrip('#'); ws.sheet_properties.tabColor = acc.lstrip('#')
    for c_, w_ in zip('ABCDEFGH', (26, 16, 4, 26, 16, 4, 26, 16)): wd.column_dimensions[c_].width = w_
    wd['A3'] = 'Prepared by: ______________________    For: ______________________    Date: ______________'; wd['A3'].font = Font(color='666666')
    wd['A1'] = title; wd['A1'].font = Font(size=16, bold=True, color=acc.lstrip('#')); wd['A2'] = 'Dashboard: numbers update from your entries on the main sheet. Nothing to type here.'; wd['A2'].font = Font(italic=True, color='666666')
    kp = [('Entries', f'=COUNTA({sq}A{hr+1}:A{last})', '0')]
    for nm_, fn_ in (spec.get('totals') or {}).items():
        col_ = colof[nm_]; kind_ = [k for (nn, k, *e) in cols if nn == nm_][0]; f_ = {'sum': 'SUM', 'avg': 'AVERAGE', 'count': 'COUNTA'}[fn_]
        ef = [e for (nn, k, *e) in cols if nn == nm_][0]; nf_ = fmt.get(kind_) or (fmt.get(ef[1]) if len(ef) > 1 else None) or 'General'
        kp.append((('Total ' if fn_ == 'sum' else 'Average ' if fn_ == 'avg' else 'Count ') + nm_, f'={f_}({sq}{col_}{hr+1}:{col_}{last})', '0%' if (fn_ == 'avg' and nf_ == '0%') else nf_))
    for k_, (lab, fx, nf) in enumerate(kp[:3]):
        cc = 'ADG'[k_]; c1 = wd[f'{cc}4']; c1.value = lab; c1.font = Font(size=10, color='FFFFFF', bold=True); c1.fill = _fill(acc); c1.alignment = Alignment(horizontal='left', indent=1)
        nx = chr(ord(cc) + 1); wd.merge_cells(f'{cc}4:{nx}4'); wd.merge_cells(f'{cc}5:{nx}6'); v1 = wd[f'{cc}5']; v1.value = fx; v1.number_format = nf; v1.font = Font(size=22, bold=True, color=acc.lstrip('#')); v1.fill = _fill(_tint(acc, .9)); v1.alignment = Alignment(horizontal='left', vertical='center', indent=1)
    lc = [(i, c) for i, c in enumerate(cols, 1) if c[1] == 'list' and 2 <= len(c[2]) <= 8 and not c[0].isdigit() and not re.match(r'^M\d$', c[0]) and c[0] not in ('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun')]
    if not lc:   # flag columns made by formulas: read the quoted labels out of the formula
        for i, c in enumerate(cols, 1):
            if c[1] == 'f' and len(c) > 2 and len(c) == 3 and c[0] in ('Flag', 'Status', 'Check', 'Renewal flag', 'Goal met?', 'Reorder?', 'Priority', 'Follow-up'):
                words = list(dict.fromkeys(w for w in re.findall(r'"([A-Za-z][A-Za-z ]+)"', c[2]) if len(w) > 1))
                if 2 <= len(words) <= 8: lc = [(i, (c[0], 'list', words))]; break
    r_ = 9
    if lc:
        ci_, c_ = lc[0]; opts = c_[2]; wd.cell(r_, 1, f'Breakdown: {c_[0]}').font = Font(bold=True, size=12)
        for k_, o in enumerate(opts):
            wd.cell(r_ + 1 + k_, 1, o); wd.cell(r_ + 1 + k_, 2, f'=COUNTIF({sq}{L(ci_)}{hr+1}:{L(ci_)}{last},A{r_ + 1 + k_})')
        ch = PieChart() if len(opts) <= 4 else BarChart(); ch.title = f'{c_[0]} count'; ch.height = 7.5; ch.width = 13
        ch.add_data(Reference(wd, min_col=2, min_row=r_ + 1, max_row=r_ + len(opts)), titles_from_data=False); ch.set_categories(Reference(wd, min_col=1, min_row=r_ + 1, max_row=r_ + len(opts)))
        if isinstance(ch, BarChart): ch.legend = None; ch.y_axis.majorGridlines = None; ch.series[0].graphicalProperties.solidFill = acc.lstrip('#')
        else:
            from openpyxl.chart.series import DataPoint
            pal = [acc.lstrip('#'), '94A3B8', 'F59E0B', '10B981', 'EF4444']
            for k_ in range(len(opts)):
                dp = DataPoint(idx=k_); dp.graphicalProperties.solidFill = pal[k_ % 5]; ch.series[0].dPt.append(dp)
        wd.add_chart(ch, f'D{r_}'); r_ += max(len(opts) + 2, 17)
    _all_v = [(i, c) for i, c in enumerate(cols, 1) if c[1] in ('money', 'num') or (c[1] == 'f' and len(c) > 3 and c[3] in ('money', 'num'))]
    _money = [(i, c) for i, c in _all_v if c[1] == 'money' or (c[1] == 'f' and len(c) > 3 and c[3] == 'money')]
    vc = [] if spec.get('no_value_chart') else (_money or _all_v or [(i, c) for i, c in enumerate(cols, 1) if c[1] in ('int', 'pct') or (c[1] == 'f' and len(c) > 3 and c[3] in ('int', 'pct'))])
    if vc:
        vi, vcol = vc[0]; wd.cell(r_, 1, f'Top entries: {vcol[0]}').font = Font(bold=True, size=12); nrow = min(10, len(rows))
        for k_ in range(nrow):
            wd.cell(r_ + 1 + k_, 1, f'={sq}A{hr + 1 + k_}'); wd.cell(r_ + 1 + k_, 2, f'={sq}{L(vi)}{hr + 1 + k_}')
        ch2 = BarChart(); ch2.type = 'bar'; ch2.title = vcol[0] + ' (first entries)'; ch2.height = 8; ch2.width = 16; ch2.legend = None
        ch2.add_data(Reference(wd, min_col=2, min_row=r_ + 1, max_row=r_ + nrow), titles_from_data=False); ch2.series[0].graphicalProperties.solidFill = acc.lstrip('#'); ch2.set_categories(Reference(wd, min_col=1, min_row=r_ + 1, max_row=r_ + nrow)); wd.add_chart(ch2, f'D{r_}')
    wd.page_setup.orientation = 'landscape'; wd.page_setup.paperSize = LOC['paper']; wd.page_setup.fitToWidth = 1; wd.page_setup.fitToHeight = 1; wd.sheet_properties.pageSetUpPr.fitToPage = True
    # ---- Worked example sheet (same table, filled, plus reading guide) ----
    we = wb.create_sheet('Worked example'); we.sheet_properties.tabColor = acc.lstrip('#'); nr = len(rows)
    for rr_ in range(1, nr + 2):
        for cc_ in range(1, nc + 1):
            sc = ws.cell(rr_, cc_); dc = we.cell(rr_, cc_, sc.value); _copy_style(sc, dc)
    for cc_ in range(1, nc + 1): we.column_dimensions[L(cc_)].width = ws.column_dimensions[L(cc_)].width
    we.row_dimensions[1].height = ws.row_dimensions[1].height; we.freeze_panes = 'A2'
    r0 = nr + 4; we.cell(r0, 1, 'Worked example: how to read this page').font = Font(size=13, bold=True, color=acc.lstrip('#'))
    story = spec.get('story') or f"A realistic set of {nr} entries for {n['aud'].lower()}. The numbers and names are invented. Notice how the calculated columns fill themselves and how the totals below change when you edit a sample."
    we.cell(r0 + 1, 1, story).alignment = Alignment(wrap_text=False); rr2 = r0 + 3
    for nm_, kind_, *ex_ in cols:
        we.cell(rr2, 1, nm_).font = Font(bold=True)
        we.cell(rr2, 2, 'calculated for you, never type here' if kind_ == 'f' else {'list': 'pick from the dropdown', 'date': 'type a date', 'text': 'type text', 'money': 'type a number in ' + LOC['money_word'], 'int': 'type a whole number', 'num': 'type a number', 'pct': 'type a percentage'}.get(kind_, 'type here')); rr2 += 1
    rr2 += 1; we.cell(rr2, 1, 'What the example tells you (live formulas)').font = Font(bold=True)
    for nm_, fn_ in (spec.get('totals') or {}).items():
        rr2 += 1; col_ = colof[nm_]; f_ = {'sum': 'SUM', 'avg': 'AVERAGE', 'count': 'COUNTA'}[fn_]
        we.cell(rr2, 1, ('Total ' if fn_ == 'sum' else 'Average ' if fn_ == 'avg' else 'Count of ') + nm_); cv_ = we.cell(rr2, 2, f'={f_}({col_}2:{col_}{nr + 1})'); cv_.font = Font(bold=True)
    we.page_setup.orientation = 'landscape'; we.page_setup.paperSize = LOC['paper']; we.page_setup.fitToWidth = 1; we.page_setup.fitToHeight = 0; we.sheet_properties.pageSetUpPr.fitToPage = True
    # ---- Help sheet ----
    hp = wb.create_sheet('Help'); hp.sheet_properties.tabColor = acc.lstrip('#'); hp.column_dimensions['A'].width = 120; hp.sheet_view.showGridLines = False; rows_h = []
    rows_h += [(f'Help: {title}', 'title'), ('', None), ('Start fresh (reset sample data)', 'sub'), ('1. Open the main sheet and select ONLY the input cells of the grey italic rows (' + inp_ + ').', None), ('2. Press Delete. Do not delete whole rows: the white columns hold formulas.', None), ('3. The Dashboard and totals update by themselves. The Worked example sheet keeps the original example for reference.', None), ('', None), ('Common mistakes', 'sub')]
    rows_h += [(f'- {m}', None) for m in _GEN_MIST] + [('', None), ('FAQ', 'sub')]
    for q_, a_ in _GEN_FAQ: rows_h += [(f'Q: {q_}', 'bold'), (f'A: {a_}', None)]
    rows_h += [('', None), ('Next steps and related files', 'sub'), ('After one month of use, review the Dashboard and decide what to improve first. Other files made for ' + n['aud'].lower() + ':', None)]
    rows_h += [(f'- {t_}', None) for t_ in (n.get('related') or ['(see the other products in the same pack)'])[:6]]
    rows_h += [('', None), ('Compatibility', 'sub'), ('Made to open in Microsoft Excel, LibreOffice and Google Sheets (no macros, no external links). Tested by recalculating in LibreOffice. In Google Sheets, upload to Drive and choose Open with > Google Sheets.', None), ('Examples, names and amounts are invented. This file is an organising aid, not professional, legal, medical or tax advice.', 'note')]
    hp.page_setup.orientation = 'landscape'; hp.page_setup.paperSize = LOC['paper']; hp.page_setup.fitToWidth = 1; hp.page_setup.fitToHeight = 0; hp.sheet_properties.pageSetUpPr.fitToPage = True
    for rr_, (t_, k_) in enumerate(rows_h, 1):
        c_ = hp.cell(rr_, 1, t_); c_.alignment = Alignment(wrap_text=True, vertical='top')
        if k_ == 'title': c_.font = Font(size=16, bold=True, color=acc.lstrip('#'))
        elif k_ == 'sub': c_.font = Font(size=12, bold=True, color=acc.lstrip('#'))
        elif k_ == 'bold': c_.font = Font(bold=True)
        elif k_ == 'note': c_.font = Font(italic=True, color='666666')
    wb.move_sheet('Dashboard', offset=-(wb.sheetnames.index('Dashboard') - 2))
    ws.print_area = f'A1:{L(nc)}{min(last, len(rows) + 22)}'
    wb.active = 1; wb.properties.title = title; wb.properties.creator = 'Vantix mini'; wb.save(path)
    return dict(sheets=wb.sheetnames, charts=len(wd._charts), sample_rows=nr, formula_cols=sum(1 for c in cols if c[1] == 'f'), dropdown_cols=sum(1 for c in cols if c[1] == 'list'), flags=any(c[1] in ('f', 'list') for c in cols), urdu_headers=sum(1 for c in cols if c[0] in UR and c[1] != 'f'), has_totals=bool(spec.get('totals')), inputs=len([c for c in cols if c[1] != 'f']))

# ---- category visual identity covers ----
CAT_STYLE = {'Planners': '#6D28D9', 'Trackers': '#0F766E', 'Budget and Finance': '#15803D', 'Checklists': '#0369A1', 'Business Templates and Forms': '#1D4ED8', 'Sales and Customer': '#C2410C', 'Operations and Inventory': '#92400E',
             'Study and Education': '#2563EB', 'Health Fitness and Meal': '#0E7490', 'Home and Family': '#B45309', 'Content and Social Media': '#BE185D', 'Career and Resume': '#4338CA', 'Events and Weddings': '#9D174D',
             'Printables for Kids': '#F97316', 'Cheat Sheets and Quick References': '#4D7C0F'}
def _hx(h): h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def _icon(d, cat, cx, cy, s, c, c2):
    W = 'white'; K = (30, 33, 45); u = s / 10.0
    def rr(x0, y0, x1, y1, r=1.2, **k): d.rounded_rectangle([cx + x0 * u, cy + y0 * u, cx + x1 * u, cy + y1 * u], int(r * u), **k)
    def el(x0, y0, x1, y1, **k): d.ellipse([cx + x0 * u, cy + y0 * u, cx + x1 * u, cy + y1 * u], **k)
    def pg(pts, **k): d.polygon([(cx + x * u, cy + y * u) for x, y in pts], **k)
    def ln(pts, w=0.5, col=None): d.line([(cx + x * u, cy + y * u) for x, y in pts], fill=col or K, width=max(2, int(w * u)), joint='curve')
    if cat == 'Events and Weddings':
        el(-9, -6, 1, 4, outline=c, width=int(1.1 * u)); el(-2, -6, 8, 4, outline=c2, width=int(1.1 * u)); pg([(1.2, -9), (4, -11), (6.8, -9), (4, -5.5)], fill=c2)
        for k in range(5): pg([(-10 + k * 4.5, -14), (-8 + k * 4.5, -14), (-9 + k * 4.5, -11.5)], fill=[c, c2][k % 2])
        ln([(-10, -14), (10, -14)], 0.3); pg([(-3, 6), (0, 11), (3, 6)], fill=c)
    elif cat == 'Printables for Kids':
        pg([(0, -12), (3, -4), (12, -4), (5, 2), (8, 11), (0, 5.5), (-8, 11), (-5, 2), (-12, -4), (-3, -4)], fill=(255, 214, 51), outline=K, width=int(.5 * u))
        el(-3.5, -3, -1.5, -1, fill=K); el(1.5, -3, 3.5, -1, fill=K); d.arc([cx - 3 * u, cy - 1 * u, cx + 3 * u, cy + 4 * u], 20, 160, fill=K, width=int(.5 * u))
        for k, col in enumerate([(239, 68, 68), (59, 130, 246), (34, 197, 94)]): rr(-15 + k * 2.2, 8, -13.4 + k * 2.2, 15, .8, fill=col); pg([(-15 + k * 2.2, 8), (-13.4 + k * 2.2, 8), (-14.2 + k * 2.2, 6)], fill=col)
    elif cat in ('Study and Education',):
        pg([(-12, -6), (0, -9), (0, 9), (-12, 12)], fill=c, outline=K, width=int(.4 * u)); pg([(12, -6), (0, -9), (0, 9), (12, 12)], fill=c2, outline=K, width=int(.4 * u))
        for k in range(4): ln([(-10, -3 + k * 3), (-2, -5.2 + k * 3)], .3, W); ln([(10, -3 + k * 3), (2, -5.2 + k * 3)], .3, W)
        pg([(-6, -13), (0, -16), (6, -13), (0, -10)], fill=K); ln([(6, -13), (6, -9)], .3)
    elif cat == 'Checklists':
        rr(-9, -12, 9, 12, 1.5, fill=W, outline=c, width=int(.7 * u)); rr(-4, -14, 4, -10, 1, fill=c)
        for k in range(3):
            rr(-6.5, -7 + k * 6, -3, -3.5 + k * 6, .5, outline=c, width=int(.4 * u)); ln([(-6, -5 + k * 6), (-4.8, -3.8 + k * 6), (-2, -7.5 + k * 6)], .5, c2); ln([(-1, -5 + k * 6), (6.5, -5 + k * 6)], .5, (170, 170, 180))
    elif cat == 'Planners':
        rr(-11, -9, 11, 12, 1.5, fill=W, outline=c, width=int(.6 * u)); rr(-11, -9, 11, -4, 1.5, fill=c); ln([(-6, -12), (-6, -7)], .8, K); ln([(6, -12), (6, -7)], .8, K)
        for r in range(3):
            for q in range(5): el(-8 + q * 4 - .9, -1 + r * 4.2 - .9, -8 + q * 4 + .9, -1 + r * 4.2 + .9, fill=c2 if (r * 5 + q) % 4 == 0 else (190, 190, 205))
    elif cat == 'Trackers':
        d.arc([cx - 10 * u, cy - 10 * u, cx + 10 * u, cy + 10 * u], 0, 360, fill=(215, 220, 225), width=int(2 * u)); d.arc([cx - 10 * u, cy - 10 * u, cx + 10 * u, cy + 10 * u], -90, 150, fill=c, width=int(2 * u))
        ln([(-4, 0), (-1, 3.5), (5, -3.5)], 1.1, c2)
        for k, w_ in enumerate([9, 6, 11]): rr(-10, 14 + k * 3, 10, 15.8 + k * 3, .5, fill=(215, 220, 225)); rr(-10, 14 + k * 3, -10 + w_ * 1.6, 15.8 + k * 3, .5, fill=c)
    elif cat == 'Budget and Finance':
        for k in range(4): el(-12, 4 - k * 2.4, -2, 8 - k * 2.4, fill=(250, 204, 21), outline=K, width=int(.35 * u))
        for k, h_ in enumerate([6, 10, 14]): rr(2 + k * 4.2, 10 - h_, 5.4 + k * 4.2, 10, .3, fill=c if k < 2 else c2)
        ln([(-12, -6), (-3, -10), (4, -5), (13, -13)], .6, K); pg([(13, -13), (9.5, -12.5), (12.5, -9.5)], fill=K)
    elif cat == 'Business Templates and Forms':
        pg([(-9, -12), (5, -12), (9, -8), (9, 12), (-9, 12)], fill=W, outline=c, width=int(.6 * u)); pg([(5, -12), (5, -8), (9, -8)], fill=c)
        for k in range(5): ln([(-6, -6 + k * 3), (4 - (k % 2) * 3, -6 + k * 3)], .35, (170, 175, 190))
        ln([(-6, 8), (-3, 5), (-1, 8), (2, 5)], .5, c2); ln([(-6, 9.5), (6, 9.5)], .25, K)
    elif cat == 'Sales and Customer':
        pg([(-12, -11), (12, -11), (3, 0), (3, 10), (-3, 13), (-3, 0)], fill=c); ln([(-11, 14), (-5, 8), (0, 10), (10, 0)], .7, c2); pg([(12, -2), (6, -1), (11, 4)], fill=c2)
    elif cat == 'Operations and Inventory':
        for (x, y, w_) in [(-12, 0, 11), (0, 0, 11), (-6, -10, 11)]:
            rr(x, y, x + w_, y + 10, .4, fill=(222, 184, 135), outline=K, width=int(.35 * u)); ln([(x + w_ / 2, y), (x + w_ / 2, y + 4)], .5, c)
        rr(-12, 12, 12, 14, .3, fill=c)
    elif cat == 'Health Fitness and Meal':
        rr(-9, -9, 9, 9, 2.5, fill=W, outline=c, width=int(.7 * u)); rr(-2, -6, 2, 6, .6, fill=c2); rr(-6, -2, 6, 2, .6, fill=c2); ln([(-14, 13), (-8, 13), (-6, 9), (-3, 16), (0, 11), (3, 13), (14, 13)], .5, c)
    elif cat == 'Home and Family':
        pg([(-13, 0), (0, -12), (13, 0)], fill=c); rr(-9, 0, 9, 12, .3, fill=W, outline=c, width=int(.5 * u)); rr(-2, 4, 3, 12, .3, fill=c2); rr(4, 2, 8, 6, .2, fill=(173, 216, 230)); rr(-8, 2, -4.5, 5.5, .2, fill=(173, 216, 230))
    elif cat == 'Content and Social Media':
        rr(-7, -13, 7, 13, 2.2, fill=K); rr(-5.7, -10.5, 5.7, 9.5, .8, fill=c); pg([(-2, -4), (4, 0), (-2, 4)], fill=W)
        el(8, -12, 13, -7, fill=c2); ln([(10, -8), (10.5, -10.5)], .3, W); pg([(-13, 6), (-9, 6), (-11, 9)], fill=c2)
    elif cat == 'Career and Resume':
        rr(-11, -5, 11, 12, 1.3, fill=c, outline=K, width=int(.4 * u)); rr(-4, -9, 4, -5, 1, outline=K, width=int(.5 * u)); rr(-11, 1, 11, 3, 0, fill=c2); rr(-2, 0, 2, 4, .4, fill=(250, 204, 21), outline=K, width=int(.3 * u))
    else:
        rr(-11, -10, 11, 12, 1.2, fill=(254, 249, 195), outline=K, width=int(.4 * u)); pg([(2, -9), (-4, 2), (0, 2), (-2, 10), (5, -1), (1, -1)], fill=c)
        for k in range(3): ln([(-8, -6 + k * 5), (-4, -6 + k * 5)], .3, (170, 170, 160))

def cover(path, title, n, ttype, fmts):
    W, H = 1800, 1350; cat = ttype['category']; kids = cat == 'Printables for Kids'
    c = _hx(CAT_STYLE[cat]); c2 = _hx(n['color']); soft = (255, 247, 230) if kids else tuple(int(v * .09 + 255 * .91) for v in c)
    im = Image.new('RGB', (W, H), soft); d = ImageDraw.Draw(im)
    if kids:
        for k, col in enumerate([(239, 68, 68), (250, 204, 21), (34, 197, 94), (59, 130, 246), (168, 85, 247)]): d.rounded_rectangle([40 + k * 360, 0, 360 + k * 360, 60], 28, fill=col)
        for (x, y, r_) in [(1580, 1150, 70), (1650, 880, 28)]: d.ellipse([x - r_, y - r_, x + r_, y + r_], fill=(254, 215, 170))
    else:
        d.rectangle([0, 0, W, 70], fill=c); d.polygon([(W, 70), (W, 560), (W - 520, 70)], fill=tuple(int(v * .25 + 255 * .75) for v in c))
    d.text((60, 12 if not kids else 80), cat.upper(), font=_F(1, 44), fill='white' if not kids else c)
    fs = 128; lines = ['']
    while True:
        lines = ['']
        for w in title.split():
            if d.textlength((lines[-1] + ' ' + w).strip(), font=_F(1, fs)) > (W - 160): lines.append(w)
            else: lines[-1] = (lines[-1] + ' ' + w).strip()
        lines = [l for l in lines if l]
        if len(lines) <= 3 or fs <= 84: break
        fs -= 10
    y = 150 if not kids else 170
    for ln_ in lines[:4]: d.text((80, y), ln_, font=_F(1, fs), fill=(24, 27, 38)); y += int(fs * 1.12)
    ny = y + 24; nt = f"For {n['aud']}"; nf = _F(1, 70)
    while d.textlength(nt, font=nf) > W - 240 and nf.size > 44: nf = _F(1, nf.size - 4)
    d.rounded_rectangle([80, ny, 80 + int(d.textlength(nt, font=nf)) + 80, ny + 112], 56, fill=c2); d.text((120, ny + 18), nt, font=nf, fill='white')
    top_ = ny + 130; avail = 1150 - top_; iu = max(8.0, min(19.0, avail / 34.0)); _icon(d, cat, 1400, int(top_ + 17 * iu), int(iu * 10), c, c2, ttype.get('id'))
    chips = {'xlsx': 'Excel / Google Sheets', 'docx': 'Word (editable)', 'pdf': 'Printable PDF', 'html': 'Opens in any browser'}; cx = 80
    for f in fmts:
        t = chips[f]; w = int(d.textlength(t, font=_F(1, 44))) + 64
        d.rounded_rectangle([cx, H - 130, cx + w, H - 50], 40, fill=c); d.text((cx + 32, H - 118), t, font=_F(1, 44), fill='white'); cx += w + 20
    d.text((80, H - 190), 'Ready to use  |  sample data included' if fmts[0] != 'pdf' else 'Print and use  |  ' + LOC['print_label'], font=_F(0, 38), fill=(90, 94, 110))
    im = im.resize((900, 675), Image.LANCZOS).quantize(96, method=Image.MEDIANCUT, dither=Image.NONE); im.save(path, optimize=True)

# ---- type-specific kids motifs ----
_old_icon = _icon
def _kid_icon(d, tid, cx, cy, s, c, c2):
    K = (30, 33, 45); u = s / 10.0; Y = (255, 214, 51); R = (239, 68, 68); B = (59, 130, 246); G = (34, 197, 94); P = (168, 85, 247)
    def rr(x0, y0, x1, y1, r=1.2, **k): d.rounded_rectangle([cx + x0 * u, cy + y0 * u, cx + x1 * u, cy + y1 * u], int(r * u), **k)
    def el(x0, y0, x1, y1, **k): d.ellipse([cx + x0 * u, cy + y0 * u, cx + x1 * u, cy + y1 * u], **k)
    def pg(pts, **k): d.polygon([(cx + x * u, cy + y * u) for x, y in pts], **k)
    def ln(pts, w=0.5, col=None): d.line([(cx + x * u, cy + y * u) for x, y in pts], fill=col or K, width=max(2, int(w * u)), joint='curve')
    ft = _F(1, int(7 * u))
    if tid == 'tracing-sheets':
        rr(-12, -10, 12, 12, 1.5, fill='white', outline=K, width=int(.35 * u)); d.text((cx - 9 * u, cy - 9 * u), 'A B C', font=ft, fill=(200, 200, 205)); ln([(-9, 6), (9, 6)], .3, (170, 170, 180)); ln([(-9, 2), (9, 2)], .3, (170, 170, 180))
        pg([(8, -14), (11, -11), (-1, 4), (-4, 5), (-3, 2)], fill=Y, outline=K); pg([(-3, 2), (-4, 5), (-1, 4)], fill=K)
    elif tid == 'word-search-maker':
        for r in range(4):
            for q in range(4): rr(-12 + q * 5.5, -11 + r * 5.5, -7.5 + q * 5.5, -6.5 + r * 5.5, .5, fill=Y if (r == q) else 'white', outline=K, width=int(.25 * u))
        el(2, 3, 12, 13, outline=B, width=int(1.1 * u)); ln([(10, 11), (14, 15)], 1.4, B)
    elif tid == 'certificate-set':
        rr(-13, -10, 13, 8, 1, fill='white', outline=c, width=int(.7 * u)); ln([(-8, -4), (8, -4)], .4, (190, 190, 200)); ln([(-8, 0), (8, 0)], .4, (190, 190, 200)); el(-4, 4, 4, 12, fill=Y, outline=K, width=int(.35 * u)); pg([(-3, 10), (-5, 15), (-1, 13)], fill=R); pg([(3, 10), (5, 15), (1, 13)], fill=B)
    elif tid == 'chore-chart-kids':
        rr(-12, -11, 12, 12, 1.5, fill='white', outline=K, width=int(.35 * u))
        for k, col in enumerate((R, Y, G, B)): ln([(-8, -6 + k * 5), (-6, -4.2 + k * 5), (-2.5, -8 + k * 5)], .8, col); ln([(0, -6 + k * 5), (9, -6 + k * 5)], .5, (190, 190, 200))
    elif tid == 'birthday-chart':
        rr(-11, 0, 11, 11, 1, fill=(255, 190, 200), outline=K, width=int(.35 * u)); rr(-11, -3, 11, 2, 1, fill=Y, outline=K, width=int(.35 * u))
        for k in range(3): rr(-7 + k * 7, -9, -5.5 + k * 7, -3, .3, fill=(R, B, G)[k]); pg([(-6.2 + k * 7, -12), (-7.4 + k * 7, -9), (-5 + k * 7, -9)], fill=(255, 160, 0))
    elif tid == 'behaviour-chart':
        el(-11, -11, 11, 11, fill=Y, outline=K, width=int(.5 * u)); el(-5, -5, -2.5, -2, fill=K); el(2.5, -5, 5, -2, fill=K); d.arc([cx - 6 * u, cy - 5 * u, cx + 6 * u, cy + 7 * u], 20, 160, fill=K, width=int(.7 * u))
    elif tid == 'daily-routine-kids':
        el(-11, -11, 11, 11, fill='white', outline=K, width=int(.7 * u))
        for k in range(12): ang = k * 30; import math; ln([(8.5 * math.sin(math.radians(ang)), -8.5 * math.cos(math.radians(ang))), (10 * math.sin(math.radians(ang)), -10 * math.cos(math.radians(ang)))], .4)
        ln([(0, 0), (0, -7)], .8, R); ln([(0, 0), (5, 2)], .8, B); el(-1, -1, 1, 1, fill=K)
    elif tid == 'maths-drill':
        for (t, x, y, col) in (('+', -11, -11, R), ('−', 1, -11, B), ('×', -11, 1, G), ('=', 1, 1, P)): rr(x, y, x + 10, y + 10, 1.5, fill=col); d.text((cx + (x + 2.5) * u, cy + (y - 0.5) * u), t, font=_F(1, int(9 * u)), fill='white')
    elif tid == 'reading-log-kids':
        pg([(-13, -7), (0, -10), (0, 9), (-13, 12)], fill=B, outline=K, width=int(.4 * u)); pg([(13, -7), (0, -10), (0, 9), (13, 12)], fill=G, outline=K, width=int(.4 * u)); pg([(0, -17), (2, -13), (6, -13), (3, -10), (4, -6), (0, -8.5), (-4, -6), (-3, -10), (-6, -13), (-2, -13)], fill=Y, outline=K)
    else:
        return None
    return True
def _icon(d, cat, cx, cy, s, c, c2, tid=None):
    if cat == 'Printables for Kids' and tid and _kid_icon(d, tid, cx, cy, s, c, c2): return
    return _old_icon(d, cat, cx, cy, s, c, c2)

# ---- bundle cover ----
def bundle_cover(path, title, aud, color, count, kinds):
    W, H = 1800, 1350; c = _hx(color); soft = tuple(int(v * .10 + 255 * .90) for v in c); im = Image.new('RGB', (W, H), soft); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 70], fill=c); d.text((60, 12), 'BUNDLE  |  STARTER KIT', font=_F(1, 44), fill='white'); d.polygon([(W, 70), (W, 560), (W - 520, 70)], fill=tuple(int(v * .25 + 255 * .75) for v in c))
    fs = 124; lines = ['']
    while True:
        lines = ['']
        for w in title.split():
            if d.textlength((lines[-1] + ' ' + w).strip(), font=_F(1, fs)) > W - 560: lines.append(w)
            else: lines[-1] = (lines[-1] + ' ' + w).strip()
        lines = [l for l in lines if l]
        if len(lines) <= 3 or fs <= 84: break
        fs -= 10
    y = 150
    for ln_ in lines[:4]: d.text((80, y), ln_, font=_F(1, fs), fill=(24, 27, 38)); y += int(fs * 1.12)
    bf = _F(1, 60)
    while d.textlength(f'For {aud}', font=bf) > 1000 and bf.size > 36: bf = _F(1, bf.size - 4)
    d.rounded_rectangle([80, y + 20, 80 + int(d.textlength(f'For {aud}', font=bf)) + 80, y + 120], 50, fill=c); d.text((120, y + 34), f'For {aud}', font=bf, fill='white')
    d.ellipse([W - 560, 360, W - 100, 820], fill=c); d.text((W - 330 - d.textlength(str(count), font=_F(1, 260)) / 2, 400), str(count), font=_F(1, 260), fill='white'); d.text((W - 330 - d.textlength('ready files', font=_F(1, 64)) / 2, 690), 'ready files', font=_F(1, 64), fill='white')
    col = {'xlsx': ((22, 163, 74), 'X'), 'docx': ((37, 99, 235), 'W'), 'pdf': ((220, 38, 38), 'P'), 'html': ((234, 88, 12), 'H')}
    x0, y0 = 80, max(y + 220, 880); per = 6
    for i, k in enumerate(kinds[:12]):
        r_, q_ = divmod(i, per); x = x0 + q_ * 205; yy = y0 + r_ * 200; cc, lt = col[k]
        d.polygon([(x, yy), (x + 120, yy), (x + 160, yy + 40), (x + 160, yy + 170), (x, yy + 170)], fill='white', outline=cc); d.polygon([(x + 120, yy), (x + 120, yy + 40), (x + 160, yy + 40)], fill=cc)
        d.rectangle([x + 20, yy + 90, x + 140, yy + 150], fill=cc); d.text((x + 80 - d.textlength(lt, font=_F(1, 52)) / 2, yy + 93), lt, font=_F(1, 52), fill='white')
    d.text((80, H - 80), 'Excel, Word and printable files  |  sample data included', font=_F(0, 40), fill=(90, 94, 110))
    im = im.resize((900, 675), Image.LANCZOS).quantize(96, method=Image.MEDIANCUT, dither=Image.NONE); im.save(path, optimize=True)

# ---- collage bundle cover ----
def bundle_collage_cover(path, title, aud, color, count, member_covers):
    W, H = 1800, 1350; c = _hx(color); soft = tuple(int(v * .10 + 255 * .90) for v in c); im = Image.new('RGB', (W, H), soft); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 64], fill=c); d.text((60, 8), 'BUNDLE  |  SAVE VS BUYING ONE BY ONE', font=_F(1, 40), fill='white')
    fs = 112
    while True:
        lines = ['']
        for w in title.split():
            if d.textlength((lines[-1] + ' ' + w).strip(), font=_F(1, fs)) > W - 600: lines.append(w)
            else: lines[-1] = (lines[-1] + ' ' + w).strip()
        lines = [l for l in lines if l]
        if len(lines) <= 3 or fs <= 80: break
        fs -= 8
    y = 120
    for ln_ in lines[:3]: d.text((70, y), ln_, font=_F(1, fs), fill=(24, 27, 38)); y += int(fs * 1.1)
    bf = _F(1, 54)
    while d.textlength(f'For {aud}', font=bf) > 1050 and bf.size > 34: bf = _F(1, bf.size - 4)
    d.rounded_rectangle([70, y + 12, 70 + int(d.textlength(f'For {aud}', font=bf)) + 70, y + 100], 44, fill=c); d.text((105, y + 22), f'For {aud}', font=bf, fill='white')
    d.ellipse([W - 470, 90, W - 70, 490], fill=c); nf = _F(1, 200); d.text((W - 270 - d.textlength(str(count), font=nf) / 2, 120), str(count), font=nf, fill='white'); d.text((W - 270 - d.textlength('files', font=_F(1, 60)) / 2, 380), 'files', font=_F(1, 60), fill='white')
    top = max(y + 140, 520); cols = 4; rows_ = 3 if len(member_covers) > 8 else 2; gap = 24; tw = (W - 2 * 70 - gap * (cols - 1)) // cols; th = int(tw * 0.75)
    th = min(th, (H - top - 60 - gap * (rows_ - 1)) // rows_); tw = int(th / 0.75); x0 = (W - (tw * cols + gap * (cols - 1))) // 2
    for i, mc in enumerate(member_covers[:cols * rows_]):
        r_, q_ = divmod(i, cols); t = Image.open(mc).convert('RGB').resize((tw, th), Image.LANCZOS); xx = x0 + q_ * (tw + gap); yy = top + r_ * (th + gap)
        d.rectangle([xx + 8, yy + 8, xx + tw + 8, yy + th + 8], fill=(200, 200, 208)); im.paste(t, (xx, yy)); d.rectangle([xx, yy, xx + tw, yy + th], outline=(120, 120, 130), width=3)
    im = im.resize((900, 675), Image.LANCZOS).quantize(128, method=Image.MEDIANCUT, dither=Image.NONE); im.save(path, optimize=True)

# ======================= VALUE-ADD LAYER (v3) =======================
UR = {'Date': 'تاریخ', 'Name': 'نام', 'Phone': 'فون', 'Notes': 'نوٹس', 'Customer': 'گاہک', 'Balance Rs': 'بقایا رقم', 'Amount Rs': 'رقم', 'Total': 'کل', 'Price Rs': 'قیمت', 'Qty': 'مقدار', 'Description': 'تفصیل', 'Paid Rs': 'ادا شدہ رقم', 'Receipt Rs': 'وصولی', 'Payment Rs': 'ادائیگی', 'Credit given Rs': 'ادھار دیا', 'Address': 'پتہ', 'Item': 'چیز'}
_GEN_FAQ = [('Why do I see #### in a cell?', 'The column is too narrow for the number or date. Drag the column border wider.'), ('A calculated column shows nothing.', 'That is normal when the row is empty: the formula waits for your entries. Type in the input columns of that row.'),
            ('How do I add more rows?', 'The sheet already has empty formatted rows below the samples. If you run out, copy the last row and paste it below (formulas copy with it).'), ('Can I change the dropdown choices?', 'Yes. In Excel: Data > Data Validation. In Google Sheets: Data > Data validation. Edit the list of options separated by commas.'),
            ('Will it work in Google Sheets?', 'Yes: upload the file to Google Drive and open it with Google Sheets. Formulas, dropdowns, colours and charts are supported; check the first screen after upload.'), ('How do I print the summary?', 'Open the Dashboard sheet, then File > Print and choose 1 page wide. Type the name and date in the Prepared lines at the top first.')]
_GEN_MIST = ['Typing over the calculated columns (the white formula cells). Type only in the input columns.', 'Deleting whole rows that contain formulas. Clear only the input cells instead.', 'Entering amounts with text such as "Rs 500". Type just 500: the Rs is in the column title.', 'Mixing date formats. Type dates like 15-Dec-2026 or use the date picker.', 'Forgetting to change the as-of date cell on the Start here sheet when you want to see another day.']

def _copy_style(src, dst):
    from copy import copy
    dst.font = copy(src.font); dst.fill = copy(src.fill); dst.border = copy(src.border); dst.alignment = copy(src.alignment); dst.number_format = src.number_format



# ---- doc value-add helpers ----
def _ex_val(label, n, i=0):
    l = str(label).lower()
    if any(k in l for k in ('date', 'week of', 'month', 'promised', 'delivered on')): return '15 Dec 2026'
    if any(k in l for k in ('phone', 'whatsapp', 'contact')): return LOC['phone']
    if any(k in l for k in ('amount', ' rs', 'budget', 'price', 'fee', 'total', 'advance', 'balance', 'cost', 'quote')): return LOC['money_ex'](i)
    if any(k in l for k in ('venue', 'address', 'area', 'place', 'location')): return LOC['place']
    if 'time' in l: return '10:30 am'
    if 'signature' in l: return '(signed)'
    if any(k in l for k in ('name', 'client', 'customer', 'student', 'parent', 'host', 'tenant', 'member', 'owner', 'guest', 'who', 'player', 'child')): return LOC['names'][i % 4]
    if l in ('qty', 'quantity', 'no', 'no.', 'sets', 'reps'): return str(2 + i)
    return n['items'][i % len(n['items'])]
def example_blocks(blocks, n):
    if any(b[0] in ('big', 'grid') for b in blocks): return None
    out = [('h', f"Worked example: filled in for {n['aud'].lower()}"), ('p', 'The names and numbers below are invented. Use this page as a model for your own entries.')]; got = False
    for b in blocks:
        k = b[0]
        if k == 'h':
            if not b[1].startswith('Tips'): out.append(b)
        elif k == 'fields': out.append(('table', ['Field', 'Example entry'], [[l, _ex_val(l, n, i)] for i, l in enumerate(b[1])], [0.4, 0.6])); got = True
        elif k == 'check': out.append(('checked', b[1], (len(b[1]) + 1) // 2)); got = True
        elif k == 'table':
            hdr, rows = b[1], [list(r) for r in b[2]]; w = b[3] if len(b) > 3 else None
            for ri in range(min(3, len(rows))):
                rows[ri] = [c if str(c).strip() else _ex_val(hdr[ci], n, ri + ci) for ci, c in enumerate(rows[ri])]
            out.append(('table', hdr, rows[:5], w)); got = True
    return out if got else None
def quickstart_blocks(function, has_example):
    return [('h', 'Quick start (1 minute)'), ('p', function[0].upper() + function[1:] + '.'), ('check', ['Read the short note at the top of the next page.', 'Fill in the top fields, then tick or write as you go.'] + (['The last pages show a filled-in example to copy the style from.'] if has_example else []) + ['Print the black-and-white LOW-INK PDF for everyday use; keep the colour PDF for display.', 'Open the Word file when you want to change wording, add your logo or edit the items.']), ('note', 'Examples are invented. This is an organising aid, not professional, legal, medical or tax advice.'), ('break',)]
def usage_guide_pdf(path, title, n, features, steps, mistakes):
    from reportlab.lib.pagesizes import A4, LETTER
    _P = A4 if LOC['page'] == 'A4' else LETTER
    from reportlab.lib import colors
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.units import cm
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    global _FONTS
    if not _FONTS:
        pdfmetrics.registerFont(TTFont('DV', '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')); pdfmetrics.registerFont(TTFont('DVB', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')); _FONTS = True
    acc = colors.HexColor(n['color']); esc = lambda s_: _html.escape(str(s_))
    S = lambda **k: ParagraphStyle('s', fontName=k.pop('fontName', 'DV'), **k)
    doc = SimpleDocTemplate(path, pagesize=_P, leftMargin=1.8 * cm, rightMargin=1.8 * cm, topMargin=1.5 * cm, bottomMargin=1.4 * cm, title='Usage guide: ' + title, author='Vantix mini')
    W = _P[0] - 3.6 * cm; bn = Table([[[Paragraph(esc('Usage guide'), S(fontName='DVB', fontSize=11, leading=14, textColor=colors.HexColor('#EEEEEE'))), Paragraph(esc(title), S(fontName='DVB', fontSize=16, leading=20, textColor=colors.white))]]], colWidths=[W])
    bn.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), acc), ('LEFTPADDING', (0, 0), (-1, -1), 12), ('TOPPADDING', (0, 0), (-1, -1), 8), ('BOTTOMPADDING', (0, 0), (-1, -1), 8)]))
    sH = S(fontName='DVB', fontSize=11.5, leading=15, textColor=acc, spaceBefore=8, spaceAfter=3); sP = S(fontSize=9.3, leading=12.5)
    el = [bn, Spacer(1, 6), Paragraph(esc(f"Made for {n['aud']}. One page: what is inside, how to start, what to avoid."), S(fontSize=9, textColor=colors.grey)), Paragraph('What you get', sH)]
    el += [Paragraph('\u2022 ' + esc(f), sP) for f in features]; el += [Paragraph('Start in 5 steps', sH)] + [Paragraph(f'{i}. ' + esc(t), sP) for i, t in enumerate(steps[:5], 1)]
    el += [Paragraph('Common mistakes to avoid', sH)] + [Paragraph('\u2022 ' + esc(t), sP) for t in mistakes[:4]] + [Paragraph('Tips for your work', sH)] + [Paragraph('\u2022 ' + esc(t), sP) for t in (n['tips'] + GROUP_TIPS.get(n['group'], []))[:4]]
    el += [Paragraph('Works with', sH), Paragraph('Microsoft Excel, LibreOffice and Google Sheets (no macros) for spreadsheets; Microsoft Word or any editor for .docx; any PDF viewer or printer for PDFs; any browser for .html tools.', sP), Spacer(1, 6), Paragraph('Examples, names and amounts are invented. An organising aid, not professional, legal, medical or tax advice; no results are promised.', S(fontSize=8, leading=10, textColor=colors.grey))]
    doc.build(el)
