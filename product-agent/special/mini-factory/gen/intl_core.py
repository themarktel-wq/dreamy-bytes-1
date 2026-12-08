"""INTL core: English/USD niches + types, engine localisation (US Letter + A4 PDFs, $ format, no Urdu), build_intl()."""
import os, sys, re, glob, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine, t10
from t1 import REG
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(HERE + '/../out')
engine.UR.clear()
engine.LOC.update(paper=1, page='LETTER', money_fmt='"$"#,##0.00', money_word='dollars (or your currency)', print_label='US Letter and A4', phone='(555) 010-0123', place='Austin, TX', names=['Emma Smith', 'Liam Johnson', 'Olivia Lee', 'Noah Garcia'], money_ex=lambda i: '$' + format(120 + 35 * (i % 5), ','), docx_cm=(21.59, 27.94))
COL = {'i-sellers': '#C2410C', 'i-food': '#DC2626', 'i-property': '#475569', 'i-trades': '#B45309', 'i-remote': '#0F766E', 'i-career': '#4F46E5', 'i-health': '#0891B2', 'i-fitness': '#EA580C', 'i-creative': '#DB2777', 'i-events': '#BE185D', 'i-community': '#0D9488', 'i-family': '#CA8A04', 'i-services': '#7C3AED', 'i-education': '#2563EB'}
engine.GROUP_COLOR.update(COL)
NICHES = {}
for ln in open(HERE + '/niche_data_intl.txt', encoding='utf-8'):
    if ln.startswith('#') or not ln.strip(): continue
    i, g, aud, cl, it, ta, co, ti = ln.rstrip('\n').split('|')
    NICHES[i] = dict(id=i, name=aud[:-1] if aud.endswith('s') else aud, group=g, pakistan=False, aud=aud, client=cl, items=it.split(';'), tasks=ta.split(';'), costs=co.split(';'), tips=ti.split(';'), color=COL[g])
TYPES = {}
for ln in open(HERE + '/types_intl.txt', encoding='utf-8'):
    if ln.startswith('#') or not ln.strip(): continue
    c, i, nme, f, p, fn = ln.rstrip('\n').split('|'); TYPES[i] = dict(category=c, id=i, name=nme, formats=f.split(','), price_usd=float(p), function=fn)
def rs(usd): return int(round(usd * 280 / 10.0)) * 10
def slugify(t, n): return re.sub(r'[^a-z0-9]+', '-', f'{t}-{n}'.lower()).strip('-')
def readme_i(path, title, n, ty, files, feats):
    L = [f'# {title}', '', f"{ty['function'][0].upper() + ty['function'][1:]}. Made for {n['aud'].lower()}: categories, example entries and tips use words from that work, not a generic template.", "Ready to use right away: replace the invented examples with your own entries. A one-page USAGE-GUIDE.pdf is included.", '', '## What you get']
    L += [f'- {f}' for f in feats] + ['', '## Files'] + [f'- {os.path.basename(f)}' for f in files]
    L += ['', '## Who it is for', f"{n['aud']} who want a ready-made {ty['name'].lower()} instead of starting from a blank page.", '', '## Good to know', 'Examples, names and amounts are invented and shown in US dollars; use any currency. Plain English labels, works in Excel, Google Sheets and LibreOffice (tested by recalculating in LibreOffice). ' + ('Printable files come in US Letter and A4. ' if ty['formats_built'][0] == 'pdf' else 'Spreadsheets print on US Letter or A4. ') + 'An organising aid, not professional, legal, medical, financial or tax advice, and no results are promised.', '', f"Price: Rs {rs(ty['price_usd'])} (USD {ty['price_usd']:.2f})"]
    open(path, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
def build_intl(out_root, t, nid):
    n = dict(NICHES[nid]); ty = dict(TYPES[t]); kind, fn = REG[t]; title = f"{ty['name']} for {n['aud']}"; slug = slugify(t, nid); d = f'{out_root}/{slug}'; os.makedirs(d, exist_ok=True)
    n['related'] = []; res = fn(n); files = []; feats = []
    if kind == 'xlsx':
        f = f'{d}/{slug}.xlsx'; fa = engine.xlsx(f, title, n, res); files.append(f); fm = ['xlsx']; steps = [re.sub(r'^\d+\.\s*', '', h) for h in res.get('howto', [])][:5]
        feats = [(f"Main sheet with {fa['sample_rows']} realistic example rows, {fa['formula_cols']} calculated columns and {fa['dropdown_cols']} dropdown columns", {'t': 'xlsx_rows', 'min': fa['sample_rows']}), (f"Dashboard sheet: KPI cards and {fa['charts']} chart(s) built from your entries" if fa['charts'] else 'Dashboard sheet: KPI cards built from your entries', {'t': 'xlsx_charts', 'min': fa['charts']}),
                 ('Worked example sheet: the same table filled in end to end with a reading guide', {'t': 'sheet', 'name': 'Worked example'}), ('Help sheet: start-fresh steps, common mistakes, FAQ and related files', {'t': 'sheet', 'name': 'Help'}), ('Start-here sheet: how to use, 5 tips and an as-of date cell', {'t': 'sheet', 'name': 'Start here'}),
                 ('US Letter landscape print setup that fits to one page wide (also prints on A4), repeating header and page footer', {'t': 'print'})]
        if fa['flags']: feats.append(('Red/amber/green colour flags and dropdown/number validation', {'t': 'xlsx_flags'}))
    else:
        blocks, land, dfeat = res; tips_ = n['tips']; blocks = [bl for bl in blocks if not (bl[0] == 'note' and n['tips'][0] in bl[1])] + [('h', 'Tips for your work'), ('bullets', tips_)]
        ex = engine.example_blocks(blocks, n); full = engine.quickstart_blocks(ty['function'], bool(ex)) + blocks + ([('break',)] + ex if ex else [])
        engine.LOC['page'] = 'LETTER'; engine.docx(f'{d}/{slug}.docx', title, n, full, land); engine.pdf(f'{d}/{slug}.pdf', title, n, full, land); engine.pdf(f'{d}/{slug}-lowink.pdf', title, n, full, land, mono=True)
        engine.LOC['page'] = 'A4'; engine.pdf(f'{d}/{slug}-a4.pdf', title, n, full, land); engine.LOC['page'] = 'LETTER'
        files += [f'{d}/{slug}.docx', f'{d}/{slug}.pdf', f'{d}/{slug}-a4.pdf', f'{d}/{slug}-lowink.pdf']; fm = ['pdf', 'docx']
        steps = ['Read the quick-start page', 'Fill in the top fields', 'Tick or write as you go using the blank pages', 'Check the filled example page if unsure', 'Print the low-ink PDF for daily use']
        feats = [('1-page quick-start at the front', {'t': 'file', 'name': f'{slug}.pdf'}), ('Printable pages in US Letter and A4, in colour and as a black-and-white low-ink PDF', {'t': 'file', 'name': f'{slug}-a4.pdf'}), ('Editable Word file to change wording, items or add your logo', {'t': 'file', 'name': f'{slug}.docx'})]
        feats += [(x, {'t': 'none'}) for x in dfeat[:2]]
        if ex: feats.append(('Filled-in example page after the blank pages', {'t': 'pdf_pages', 'min': 3}))
    ty['formats_built'] = fm; ty['price_rs'] = rs(ty['price_usd'])
    engine.usage_guide_pdf(f'{d}/USAGE-GUIDE.pdf', title, n, [x for x, _ in feats], steps or ['Open the file', 'Replace the sample entries', 'Use it for a week', 'Review the totals', 'Adjust and keep going'], engine._GEN_MIST[:4]); files.append(f'{d}/USAGE-GUIDE.pdf'); feats.append(('1-page USAGE-GUIDE.pdf: what you get, 5 steps, common mistakes', {'t': 'file', 'name': 'USAGE-GUIDE.pdf'}))
    engine.cover(f'{d}/cover.png', title, n, ty, fm); readme_i(f'{d}/README.md', title, n, ty, files, [x for x, _ in feats])
    return dict(slug=slug, title=title, type_id=t, niche_id=nid, category=ty['category'], niche=n['name'], group=n['group'], format='+'.join(fm), price_rs=rs(ty['price_usd']), price_usd=ty['price_usd'], pakistan=0, features=feats)
