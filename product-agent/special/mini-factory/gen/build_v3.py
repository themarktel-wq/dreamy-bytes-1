"""v3 builder: value-add layer (Worked example/Help sheets, quick-start + filled example + low-ink PDF, USAGE-GUIDE.pdf, 5+ verified features in README)."""
import os, sys, csv, json, re, glob, hashlib, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine, build_batch as B
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.abspath(HERE + '/../out')
def related_map():
    rel = {}
    for b in sorted(glob.glob(OUT + '/BATCH-0*/MANIFEST.csv')):
        for r in csv.DictReader(open(b)): rel.setdefault(r['niche_id'], []).append((r['type_id'], r['title']))
    return rel
def readme3(path, title, n, ty, price, files, feats):
    L = [f'# {title}', '', f"{ty['function'][0].upper() + ty['function'][1:]}. Adapted for {n['aud'].lower()}: categories, example entries and tips use words from that work, not a generic template.", "Ready to use right away: replace the invented examples with your own entries. A one-page USAGE-GUIDE.pdf is included.", '', '## What you get']
    L += [f'- {f}' for f in feats] + ['', '## Files'] + [f'- {os.path.basename(f)}' for f in files]
    L += ['', '## Who it is for', f"{n['aud']} who want a ready-made {ty['name'].lower()} instead of starting from a blank page.", '', '## Good to know', 'Examples, names and amounts are invented. An organising aid, not professional, legal, medical or tax advice, and no results are promised. Spreadsheets are made to open in Excel, LibreOffice and Google Sheets (tested by recalculating in LibreOffice).', '', f'Price: Rs {price} (USD {price / 280:.2f})']
    open(path, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
def build3(out_root, t, nid, bump=0, rel=None):
    n = dict(B.NICHES[nid]); ty = dict(B.TYPES[t]); kind, fn = B.REG[t]
    nm_ = ty['name'] if not (t == 'function-timeline' and nid not in ('couple-planning-wedding', 'wedding-planner', 'newlyweds', 'joint-family-household', 'marquee-banquet-owner')) else 'Function Timeline'; ty['name'] = nm_
    title = f"{nm_} for {n['aud']}"; slug = B.slugify(t, nid); d = f'{out_root}/{slug}'; os.makedirs(d, exist_ok=True)
    n['related'] = [x for tt, x in (rel or {}).get(nid, []) if tt != t][:6]; res = fn(n); files = []; feats = []; price = ty['price_rs'] + bump
    if kind == 'xlsx':
        f = f'{d}/{slug}.xlsx'; fa = engine.xlsx(f, title, n, res); files.append(f); fm = ['xlsx']; steps = [re.sub(r'^\d+\.\s*', '', h) for h in res.get('howto', [])][:5]
        feats = [(f"Main sheet with {fa['sample_rows']} realistic example rows, {fa['formula_cols']} calculated columns and {fa['dropdown_cols']} dropdown columns", {'t': 'xlsx_rows', 'min': fa['sample_rows']}), (f"Dashboard sheet: KPI cards and {fa['charts']} chart(s) built from your entries, ready to print for a client or boss" if fa['charts'] else 'Dashboard sheet: KPI cards ready to print for a client or boss', {'t': 'xlsx_charts', 'min': fa['charts']}),
                 ('Worked example sheet: the same table filled in end to end with a reading guide', {'t': 'sheet', 'name': 'Worked example'}), ('Help sheet: start-fresh steps, common mistakes, FAQ and related files', {'t': 'sheet', 'name': 'Help'}), ('Start-here sheet: how to use, 5 tips and an as-of date cell', {'t': 'sheet', 'name': 'Start here'}),
                 ('A4 landscape print setup with repeating header and page footer', {'t': 'print'})]
        if fa['urdu_headers']: feats.append((f"Urdu second-line headings on {fa['urdu_headers']} key column(s)", {'t': 'urdu', 'min': fa['urdu_headers']}))
        if fa['flags']: feats.append(('Red/amber/green colour flags and dropdown/number validation', {'t': 'xlsx_flags'}))
    elif kind == 'doc':
        blocks, land, dfeat = res; tips_ = n['tips'] + engine.GROUP_TIPS.get(n['group'], []); blocks = [bl for bl in blocks if not (bl[0] == 'note' and n['tips'][0] in bl[1])] + [('h', 'Tips for your work'), ('bullets', tips_)]
        ex = engine.example_blocks(blocks, n); full = engine.quickstart_blocks(ty['function'], bool(ex)) + blocks + ([('break',)] + ex if ex else [])
        engine.docx(f'{d}/{slug}.docx', title, n, full, land); engine.pdf(f'{d}/{slug}.pdf', title, n, full, land); engine.pdf(f'{d}/{slug}-lowink.pdf', title, n, full, land, mono=True); files += [f'{d}/{slug}.docx', f'{d}/{slug}.pdf', f'{d}/{slug}-lowink.pdf']; fm = ['pdf', 'docx']
        steps = ['Read the quick-start page', 'Fill in the top fields', 'Tick or write as you go using the blank pages', 'Check the filled example page if unsure', 'Print the low-ink PDF for daily use']
        feats = [('1-page quick-start at the front', {'t': 'file', 'name': f'{slug}.pdf'}), ('Blank printable pages (A4) for everyday use, in colour and as a black-and-white low-ink PDF', {'t': 'file', 'name': f'{slug}-lowink.pdf'}), ('Editable Word file to change wording, items or add your logo', {'t': 'file', 'name': f'{slug}.docx'})]
        feats += [(x, {'t': 'none'}) for x in dfeat[:2]]
        if ex: feats.append(('Filled-in example page after the blank pages', {'t': 'pdf_pages', 'min': 3}))
    else:
        body, js, dfeat = res; f = f'{d}/{slug}.html'; engine.html(f, title, n, body, js); files.append(f); fm = ['html']; steps = ['Open the .html file in any browser', 'Add or tick items', 'Come back anytime: it remembers your entries in that browser', 'Use the same browser and do not clear site data', 'Keep a copy of the file as backup']
        feats = [(x, {'t': 'none'}) for x in dfeat] + [('Works offline in any browser, no installation', {'t': 'file', 'name': f'{slug}.html'})]
    ty['formats_built'] = fm; ty['id'] = t
    engine.usage_guide_pdf(f'{d}/USAGE-GUIDE.pdf', title, n, [x for x, _ in feats], steps or ['Open the file', 'Replace the sample entries', 'Use it for a week', 'Review the totals', 'Adjust and keep going'], engine._GEN_MIST[:4]); files.append(f'{d}/USAGE-GUIDE.pdf'); feats.append(('1-page USAGE-GUIDE.pdf: what you get, 5 steps, common mistakes', {'t': 'file', 'name': 'USAGE-GUIDE.pdf'}))
    engine.cover(f'{d}/cover.png', title, n, ty, fm); readme3(f'{d}/README.md', title, n, ty, price, files, [x for x, _ in feats])
    return dict(slug=slug, title=title, type_id=t, niche_id=nid, category=ty['category'], niche=n['name'], group=n['group'], format='+'.join(fm), price_rs=price, price_usd=round(price / 280, 2), pakistan=int(n['pakistan']), features=feats)
