#!/usr/bin/env python3
"""Usage: python3 -I run_batch.py N  (N>=4): select new combos (rules{N}.py), build with the v3 value layer, write MANIFEST.csv + FEATURES.json into out/BATCH-0N/."""
import os, sys, csv, json, shutil, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_batch as B, build_v3 as V
N_ = int(sys.argv[1]); HERE = os.path.dirname(os.path.abspath(__file__)); OUT = V.OUT
exec(open(f'{HERE}/rules{N_}.py', encoding='utf-8').read(), B.__dict__)
quota = getattr(B, f'BATCH{N_}'); prev = set(); st = collections.Counter(); sn = collections.Counter()
for f in sorted(os.listdir(OUT)):
    m = f'{OUT}/{f}/MANIFEST.csv'
    if f.startswith('BATCH-0') and f != f'BATCH-0{N_}' and not f.endswith('-v2') and os.path.exists(m):
        for r in csv.DictReader(open(m)): prev.add((r['type_id'], r['niche_id'])); st[r['type_id']] += 1; sn[r['niche_id']] += 1
for r in csv.DictReader(open(f'{OUT}/UPGRADE-PACK/MANIFEST.csv')): prev.add((r['type_id'], r['niche_id']))
extra = []; chosen, short, spare = B.select(quota, prev, st, sn, spill=False, extra=extra)
print('selected', len(chosen), 'short', short)
if '--dry' in sys.argv:
    by = collections.defaultdict(list)
    for t, n in chosen: by[t].append(n)
    for t, v in sorted(by.items()): print(t, len(v), v[:6])
    sys.exit()
out = f'{OUT}/BATCH-0{N_}'; shutil.rmtree(out, ignore_errors=True); os.makedirs(out); rel = V.related_map(); rows = []; feats = {}
for t, n in chosen:
    x = V.build3(out, t, n, bump=0, rel=rel); feats[x['slug']] = x.pop('features'); x['content_hash'] = ''; rows.append(x)
with open(out + '/MANIFEST.csv', 'w', newline='') as f: w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
json.dump(feats, open(out + '/FEATURES.json', 'w'), indent=0)
ex_path = B.ST + '/extra_valid_combos.csv'; old = set(tuple(r) for r in csv.reader(open(ex_path))) if os.path.exists(ex_path) else set(); keep = {(a, b) for a, b in extra if (a, b) in set(chosen)}
with open(ex_path, 'w', newline='') as f:
    w = csv.writer(f)
    for r in sorted(old | keep): w.writerow(r)
print('built', len(rows), collections.Counter(r['category'] for r in rows))
