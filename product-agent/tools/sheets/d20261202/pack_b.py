import json, os, shutil, subprocess, sys
sys.argv = ['x', '/tmp/claude-0/laneb_out']
src = open('laneb.py').read().split("meta = []")[0]
ns = {'__name__': 'x'}; exec(compile(src, 'laneb.py', 'exec'), ns)
SPECS = ns['SPECS']; BASE = '../../../daily/2026-12-02/lane-B/products'
NICHE = {'B01': 'farmers-market sellers', 'B02': 'farmers-market sellers', 'B03': 'farmers-market sellers', 'B04': 'farmers-market sellers', 'B05': 'farmers-market sellers', 'B06': 'car detailers', 'B07': 'car detailers', 'B08': 'car detailers', 'B09': 'car detailers', 'B10': 'car detailers', 'B11': 'car detailers', 'B12': 'auto repair shops'}
WHO = {'farmers-market sellers': 'farmers-market and craft-fair vendors selling food, plants or handmade goods', 'car detailers': 'mobile and shop-based car detailers', 'auto repair shops': 'owner-operators and service managers of independent auto repair shops'}
status = []
for sp in SPECS:
    k = sp['id'][-3:]; niche = NICHE[k]; d = '%s/%s' % (BASE, sp['slug']); os.makedirs(d, exist_ok=True)
    fn = sp['title'].replace(' ', '-').replace(':', '') + '.xlsx'; shutil.copy('/tmp/claude-0/laneb_out/%s.xlsx' % sp['id'], '%s/%s' % (d, fn))
    bullets = '|'.join(['Formulas and summary tab built in', 'Made-up sample data to start', 'Excel, Google Sheets, LibreOffice'])
    subprocess.run(['python3', '../../covers/cover.py', d + '/cover.png', sp['title'], 'Spreadsheet template for ' + niche, bullets, sp['accent'], 'Sample data is made-up. Not accounting, tax or legal advice.'], check=True)
    pkr = sp['price'] * 280
    open(d + '/README.md', 'w').write('# %s\n\n%s\n\n**What you get**\n- Start Here guide, Settings tab and a log or table with automatic formulas (about 200 rows ready)\n- Summary tab with totals and a breakdown\n- Example data so you can see it work; delete it and enter your own\n- Works in Excel, Google Sheets and LibreOffice; no macros\n\n**Who it is for:** %s.\n\n**Notes:** the starting data is a made-up example, not real results or market benchmarks. Not accounting, tax or legal advice.\n\nPrice: Rs %s PKR (about $%d USD)\n' % (sp['title'], sp['what'], WHO[niche], format(pkr, ','), sp['price']))
    open(d + '/brief.md', 'w').write('# Brief: %s\nNiche: %s (lane B, S4b backfill 2026-12-02)\nConcept: %s\nResearch: NONE done this session (no S1 plan existed; backfill built from the niche list only). Confidence: low. Market demand and price point are UNVERIFIED.\n' % (sp['title'], niche, sp['what']))
    open(d + '/qa-report.md', 'w').write('# QA: %s\nTested: built with openpyxl; recalculated with LibreOffice headless; zero formula errors across all formulas; selected output values checked by hand against the formulas (see tools/sheets/d20261202/verify_b.py).\nNOT tested: Microsoft Excel itself, Google Sheets import, mobile apps, real customer data. No market testing, no web research on pricing.\nState: pass (spreadsheet only)\n' % sp['title'])
    status.append(dict(id=sp['id'], name=sp['title'], slug=sp['slug'], state='delivered', type='xlsx', software=False, note='niche %s; qa pass (LibreOffice recalc); no market research' % niche))
json.dump(status, open('../../../daily/2026-12-02/lane-B/status-backfill.json', 'w'), indent=1)
print(len(status))
