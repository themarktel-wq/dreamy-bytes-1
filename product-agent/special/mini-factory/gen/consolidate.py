#!/usr/bin/env python3
"""Usage: python3 -I consolidate.py -> out/MANIFEST-ALL.csv + out/LISTING-COPY.csv (one row per product/bundle, latest version)."""
import os, csv, re, subprocess, collections
OUT = os.path.dirname(os.path.abspath(__file__)) + '/../out'
def zipmap():
    m = {}
    for z in sorted(f for f in os.listdir(OUT) if f.endswith('.zip') and f not in ('BUNDLES.zip',)):
        for l in subprocess.run(['unzip', '-Z1', f'{OUT}/{z}'], capture_output=True, text=True).stdout.splitlines():
            p = l.split('/')
            if len(p) >= 2 and p[1]: m[(p[0], p[1])] = z
            if p[0]: m.setdefault(('*', p[0], z.split('-part')[0].replace('.zip', '')), z)
    return m
ZM = zipmap(); rows = collections.OrderedDict(); order = ['BATCH-01', 'BATCH-02', 'BATCH-03', 'BATCH-04', 'BATCH-05', 'BATCH-06', 'BUNDLES-01', 'BUNDLES-02']
for b in order:
    for r in csv.DictReader(open(f'{OUT}/{b}/MANIFEST.csv')):
        r['batch'] = b; r['version'] = 'v1'; r['folder'] = f'out/{b}/{r["slug"]}'; r['zip'] = ZM.get((b, r['slug'])) or ZM.get(('*', r['slug'], b), ''); r['is_bundle'] = 1 if b.startswith('BUNDLES') else 0; r['files_count'] = r.get('files_count', ''); rows[r['slug']] = r
for src, ver in (('BATCH-01-v2', 'v2'), ('UPGRADE-PACK', 'v3-upgrade'), ('UPGRADE-PACK-2', 'v3-upgrade')):
    for r in csv.DictReader(open(f'{OUT}/{src}/MANIFEST.csv')):
        o = rows.get(r['slug'])
        if not o: print('upgrade without original', r['slug']); continue
        o['version'] = ver; o['folder'] = f'out/{src}/{r["slug"]}'; o['zip'] = ZM.get((src, r['slug'])) or ZM.get(('*', r['slug'], src), '') or o['zip']; o['price_rs'] = r['price_rs']; o['price_usd'] = r['price_usd']; o['upgrade_source'] = src
cols = ['slug', 'title', 'category', 'niche', 'niche_id', 'type_id', 'group', 'format', 'price_rs', 'price_usd', 'batch', 'version', 'is_bundle', 'files_count', 'folder', 'zip', 'pakistan']
with open(f'{OUT}/MANIFEST-ALL.csv', 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=cols, extrasaction='ignore'); w.writeheader(); [w.writerow(r) for r in rows.values()]
FMT = {'xlsx': ('Excel / Google Sheets template', ['excel template', 'google sheets']), 'docx': ('Word + printable PDF', ['word template', 'printable pdf']), 'pdf': ('printable PDF', ['printable pdf', 'a4']), 'html': ('interactive web tool', ['html tool'])}
def fmt_label(f):
    parts = [p for p in re.split(r'[+,]', f) if p]; lab = []; tags = []
    for p in parts:
        if p in FMT: lab.append(FMT[p][0]); tags += FMT[p][1]
    return (lab[0] if lab else 'digital template'), tags
def desc(r):
    p = f'{OUT}/../{r["folder"]}/README.md'; L = open(p, encoding='utf-8').read().splitlines() if os.path.exists(p) else []
    para = []
    for l in L[1:]:
        if l.startswith('#') or l.startswith('- ') or l.startswith('Price:'): 
            if para: break
            continue
        if l.strip(): para.append(l.strip())
        elif para: break
    t = ' '.join(para)
    if len(t) > 220: t = t[:220].rsplit(' ', 1)[0].rstrip(',;') + '...'
    return t
with open(f'{OUT}/LISTING-COPY.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['slug', 'listing_title', 'short_description', 'tags', 'price_rs', 'price_usd', 'category', 'folder', 'zip'])
    for r in rows.values():
        lab, ft = fmt_label(r['format']); title = r['title']; lt = f'{title} | {lab} | Pakistan'
        if len(lt) > 120: lt = f'{title} | {lab}'
        d = desc(r)
        tags = [r['category'].lower(), r['niche'].lower(), r['type_id'].replace('-', ' ')] + ft + ['pakistan', 'pkr', 'instant download']
        if r['is_bundle']: tags += ['bundle', 'value pack']
        seen = []; [seen.append(t) for t in tags if t and t not in seen]
        w.writerow([r['slug'], lt, d, ';'.join(seen[:13]), r['price_rs'], r['price_usd'], r['category'], r['folder'], r['zip']])
print(len(rows), 'rows;', sum(1 for r in rows.values() if r['is_bundle']), 'bundles;', collections.Counter(r['version'] for r in rows.values()), 'no zip:', sum(1 for r in rows.values() if not r['zip']))
