#!/usr/bin/env python3
"""Usage: python3 -I check_unique.py MANIFEST.csv [more MANIFEST.csv ...]
Manifest columns needed: slug,title,type_id,niche_id (optional: content_hash). Checks all dedup rules against ALL files given
(pass earlier batches too) and against existing vault slugs. Exit 1 if any violation."""
import csv, sys, os, re, collections, json
H = os.path.dirname(os.path.abspath(__file__))
tax = json.load(open(H + '/capacity.json')); cap = tax['variant_cap_default']
valid = {(r['type_id'], r['niche_id']) for r in csv.DictReader(open(H + '/valid_combos.csv'))}
valid |= {(r[0], r[1]) for r in csv.reader(open(H + '/extra_valid_combos.csv'))} if os.path.exists(H + '/extra_valid_combos.csv') else set()
generic = {r['type_id'] for r in csv.DictReader(open(H + '/valid_combos.csv'))}
tj = json.load(open(H + '/taxonomy.json'))
tcap = {t['id']: t['variant_cap'] for c in tj['categories'] for t in c['types']}
existing = {re.sub(r'[^a-z0-9]', '', l.strip()) for l in open(H + '/existing_vault_slugs.txt') if l.strip()}
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower()); toks = lambda s: set(re.findall(r'[a-z0-9]+', s.lower()))
rows = [r for f in sys.argv[1:] for r in csv.DictReader(open(f))]
bad = []; seen = {}; ct = collections.Counter(); cn = collections.Counter(); hashes = {}; titles = []
for r in rows:
    k = (r['type_id'], r['niche_id']); s = r['slug']
    if k in seen: bad.append(f"DUP (type,niche) {k}: {s} / {seen[k]}")
    seen[k] = s
    if k not in valid: bad.append(f"INVALID combo (skip-rated) {k}: {s}")
    ct[r['type_id']] += 1; cn[r['niche_id']] += 1
    if norm(s) in existing: bad.append(f"EXISTING vault slug: {s}")
    h = r.get('content_hash')
    if h:
        if h in hashes: bad.append(f"DUP content hash: {s} / {hashes[h]}")
        hashes[h] = s
    t = toks(r['title'])
    titles.append((r['title'], s))
tp = [r['title'].rsplit(' for ', 1)[0] for r in rows]
for i in range(len(rows)):
    for j in range(i + 1, len(rows)):
        if rows[i]['niche_id'] == rows[j]['niche_id'] and rows[i]['type_id'] != rows[j]['type_id']:
            a, b = toks(tp[i]), toks(tp[j])
            if tp[i].lower() == tp[j].lower() or len(a & b) / max(1, len(a | b)) >= 0.8: bad.append(f"NEAR-DUP TITLE (same niche, similar type name): '{rows[i]['title']}' ~ '{rows[j]['title']}'")
        elif rows[i]['title'].lower() == rows[j]['title'].lower(): bad.append(f"DUP TITLE: {rows[i]['title']}")
for t, n in ct.items():
    if n > tcap.get(t, cap): bad.append(f"TYPE CAP exceeded: {t} has {n} > {tcap.get(t, cap)}")
for n, c in cn.items():
    if c > 25: bad.append(f"NICHE CAP exceeded: {n} has {c} > 25")
print(f"{len(rows)} rows checked, {len(bad)} violations")
for b in bad[:50]: print(' ', b)
sys.exit(1 if bad else 0)
