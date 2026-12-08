#!/usr/bin/env python3
"""Usage: python3 -I make_bundles.py  -> builds out/BUNDLES/<slug>/ (README.md, cover.png, files/...) from batch 1-3 products + MANIFEST.csv (bundle=BUNDLE)."""
import os, sys, csv, json, glob, shutil, hashlib, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine
H = os.path.dirname(os.path.abspath(__file__)); OUT = H + '/../out'; N = engine.load_niches()
tax = json.load(open(H + '/../STRATEGY/taxonomy.json')); TY = {t['id']: t for c in tax['categories'] for t in c['types']}
prods = []
for b in ('BATCH-01', 'BATCH-02', 'BATCH-03'):
    for r in csv.DictReader(open(f'{OUT}/{b}/MANIFEST.csv')):
        v2 = f'{OUT}/BATCH-01-v2/{r["slug"]}'; r['dir'] = v2 if os.path.isdir(v2) else f'{OUT}/{b}/{r["slug"]}'; prods.append(r)
from bundle_rules import BIZC, ALLOW, BAD_T
def pick(cands, k=12):
    seen_t = set(); out = []; bycat = collections.defaultdict(list)
    for r in cands: bycat[r['category']].append(r)
    while len(out) < k and any(bycat.values()):
        for cat in sorted(bycat, key=lambda c: -len(bycat[c])):
            while bycat[cat] and bycat[cat][0]['type_id'] in seen_t: bycat[cat].pop(0)
            if bycat[cat] and len(out) < k: r = bycat[cat].pop(0); out.append(r); seen_t.add(r['type_id'])
    return out
BUN = [('wedding-planner', 'Wedding Planner Starter Kit', ['wedding-planner']), ('joint-family-household', 'Joint Family Home Pack', ['joint-family-household']), ('homemaker', 'Homemaker Starter Kit', ['homemaker']), ('ramadan-household', 'Ramadan Household Kit', ['ramadan-household']),
       ('home-tuition-teacher', 'Home Tuition Teacher Starter Kit', ['home-tuition-teacher']), ('academy-coaching-centre-owner', 'Academy and Coaching Centre Pack', ['academy-coaching-centre-owner']), ('hostel-owner', 'Hostel Owner Starter Kit', ['hostel-owner']), ('landlord-rental-owner', 'Landlord Starter Kit', ['landlord-rental-owner']),
       ('beauty-parlour', 'Beauty Parlour Starter Kit', ['beauty-parlour']), ('instagram-clothing-seller', 'Instagram Clothing Seller Kit', ['instagram-clothing-seller']), ('kiryana-general-store', 'Kiryana Shop Pack', ['kiryana-general-store']), ('ac-technician', 'AC Technician Starter Kit', ['ac-technician']),
       ('home-chef-tiffin-service', 'Home Chef and Tiffin Service Kit', ['home-chef-tiffin-service']), ('fresh-graduate', 'Fresh Graduate Career Kit', ['fresh-graduate']),
       ('freelancer', 'Freelancer Starter Pack', ['upwork-freelancer', 'fiverr-seller', 'virtual-assistant', 'graphic-designer', 'web-developer', 'video-editor', 'content-writer', 'social-media-manager', 'bookkeeper-accountant'])]
out = f'{OUT}/BUNDLES'; shutil.rmtree(out, ignore_errors=True); os.makedirs(out); rows = []
for key, title, nich in BUN:
    al = ALLOW.get(key, BIZC); cands = [r for r in prods if r['type_id'] not in {'freelancer': {'habit-30day', 'launch-checklist', 'expense-claim'}}.get(key, set()) and r['niche_id'] in nich and r['category'] in al and (r['type_id'] not in BAD_T or key in ('beauty-parlour', 'instagram-clothing-seller', 'freelancer', 'wedding-planner') and r['type_id'] in ('analytics-log', 'hashtag-sheet', 'brand-guide-1page', 'launch-content-plan', 'lead-tracker'))]; ch = pick(cands, 12)
    if len(ch) < 8: print('skip', key, len(ch)); continue
    aud = N[nich[0]]['aud'] if len(nich) == 1 else 'Freelancers'; color = N[nich[0]]['color'] if len(nich) == 1 else '#0F766E'
    slug = f'bundle-{key}-starter-kit'; d = f'{out}/{slug}'; os.makedirs(d + '/files'); total = 0; kinds = []; lst = []
    for i, r in enumerate(ch, 1):
        ty = TY[r['type_id']]; stem = f'{i:02d}-' + ty['name'].replace('/', '-').replace(' ', '-').replace('(', '').replace(')', '')
        if len(nich) > 1: stem += '-' + N[r['niche_id']]['name'].split()[0].replace('/', '')
        exts = []
        for f in sorted(glob.glob(r['dir'] + '/*')):
            ext = os.path.splitext(f)[1]
            if ext in ('.xlsx', '.docx', '.pdf', '.html'): shutil.copy(f, f'{d}/files/{stem}{ext}'); exts.append(ext[1:])
        total += ty['price_rs']; kinds.append(exts[0]); lst.append((i, ty['name'], ty['function'], '+'.join(exts), r['niche']))
    price = max(799, min(1499, int(round(total * 0.5 / 100.0) * 100))); price = price if price % 100 == 0 else price
    if price in (800, 900): price -= 1
    engine.bundle_cover(f'{d}/cover.png', title, aud, color, len(ch), kinds)
    L = [f'# {title}: {len(ch)} ready-to-use files', '', f"A set of {len(ch)} Excel, Word and printable files for {aud.lower()}, chosen so they cover the whole week of work instead of one task. Every file already has example data and tips; delete the samples and type your own.", f"Buying the files one by one would cost about Rs {total}; the bundle is priced lower. Files are unchanged copies of the single products.", '', '## What is inside']
    for i, nm_, fn, ext, nn in lst: L.append(f"{i}. {nm_} ({ext}) - {fn[0].upper() + fn[1:]}" + (f' [{nn}]' if len(nich) > 1 else ''))
    L += ['', '## Who it is for', f'{aud} who want a practical starter set of sheets and forms instead of building them from scratch.', '', '## Good to know', 'Sample data is for illustration only. These are planning and record-keeping aids, not professional, legal, medical or tax advice, and they promise no results. Excel files work in Excel, LibreOffice and Google Sheets without macros.', '', f'Price: Rs {price} (USD {price / 280:.2f})']
    open(f'{d}/README.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    rows.append(dict(slug=slug, title=f'{title}: {len(ch)} ready-to-use files', type_id='bundle', niche_id=key, category='Bundle', niche=aud, group=N[nich[0]]['group'] if len(nich) == 1 else 'freelancers', format='xlsx+docx+pdf', price_rs=price, price_usd=round(price / 280, 2),
                     content_hash=hashlib.sha1('|'.join(r['slug'] for r in ch).encode()).hexdigest()[:16], pakistan=1, bundle='BUNDLE', files_count=len(ch), individual_sum_rs=total, included_slugs=' '.join(r['slug'] for r in ch)))
with open(out + '/MANIFEST.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(len(rows), 'bundles'); [print(r['slug'], r['files_count'], r['individual_sum_rs'], r['price_rs']) for r in rows]
