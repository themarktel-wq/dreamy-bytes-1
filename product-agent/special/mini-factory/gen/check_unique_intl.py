#!/usr/bin/env python3
"""Usage: python3 -I check_unique_intl.py MANIFEST.csv [...]: INTL uniqueness: (type,niche) unique within given manifests AND vs all Pakistan manifests (MANIFEST-ALL.csv); slug not in vault slugs / Pakistan slugs; same-niche type-name similarity; caps 12/type, 10/niche."""
import csv, sys, os, re, collections
H = os.path.dirname(os.path.abspath(__file__)); OUT = H + '/../out'
toks = lambda s: set(re.findall(r'[a-z0-9]+', s.lower())); norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
pk = list(csv.DictReader(open(OUT + '/MANIFEST-ALL.csv'))); pkslugs = {norm(r['slug']) for r in pk} | {re.sub(r'[^a-z0-9]', '', l.strip()) for l in open(H + '/../STRATEGY/existing_vault_slugs.txt') if l.strip()}; pkk = {(r['type_id'], r['niche_id']) for r in pk}
rows = [r for f in sys.argv[1:] for r in csv.DictReader(open(f))]; bad = []; seen = {}; ct = collections.Counter(); cn = collections.Counter()
for r in rows:
    k = (r['type_id'], r['niche_id']); s = r['slug']
    if k in seen: bad.append(f'DUP {k}: {s} / {seen[k]}')
    if k in pkk: bad.append(f'DUP with Pakistan set {k}')
    seen[k] = s
    if norm(s) in pkslugs: bad.append(f'slug exists: {s}')
    ct[r['type_id']] += 1; cn[r['niche_id']] += 1
tp = [r['title'].rsplit(' for ', 1)[0] for r in rows]
for i in range(len(rows)):
    for j in range(i + 1, len(rows)):
        if rows[i]['title'].lower() == rows[j]['title'].lower(): bad.append('DUP TITLE ' + rows[i]['title'])
        elif rows[i]['niche_id'] == rows[j]['niche_id']:
            a, b = toks(tp[i]), toks(tp[j])
            if len(a & b) / max(1, len(a | b)) >= 0.8: bad.append(f"NEAR-DUP TITLE {rows[i]['title']} ~ {rows[j]['title']}")
for t, n in ct.items():
    if n > 12: bad.append(f'TYPE CAP {t} {n}')
for n, c in cn.items():
    if c > 10: bad.append(f'NICHE CAP {n} {c}')
print(f'{len(rows)} rows checked, {len(bad)} violations', bad[:8])
