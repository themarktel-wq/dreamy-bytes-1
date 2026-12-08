#!/usr/bin/env python3
"""Usage: python3 -I run_intl.py N [--dry]  -> out/INTL-BATCH-0N/ (selection: ONLY sets, 12 per type, 10 per niche, unique across earlier INTL batches)."""
import os, sys, csv, json, shutil, collections, zlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import intl_core as I
N_ = int(sys.argv[1]); OUT = I.OUT
def G(*gs): return {i for i, n in I.NICHES.items() if n['group'] in gs}
ns = {'G': G}; exec(open(os.path.dirname(os.path.abspath(__file__)) + '/rules_intl.py', encoding='utf-8').read(), ns); ONLY = {t: {n for n in v if n in I.NICHES} for t, v in ns['ONLY'].items()}
prev = set(); st = collections.Counter(); sn = collections.Counter()
for b in sorted(os.listdir(OUT)):
    m = f'{OUT}/{b}/MANIFEST.csv'
    if b.startswith('INTL-BATCH-') and b != f'INTL-BATCH-0{N_}' and os.path.exists(m):
        for r in csv.DictReader(open(m)): prev.add((r['type_id'], r['niche_id'])); st[r['type_id']] += 1; sn[r['niche_id']] += 1
TCAP, NCAP = 12, 10; chosen = []
for t in sorted(ONLY, key=lambda t: len(ONLY[t])):
    cand = sorted(ONLY[t], key=lambda n: (sn[n], zlib.crc32((t + n).encode())))
    for n in cand:
        if st[t] >= TCAP: break
        if (t, n) in prev or sn[n] >= NCAP: continue
        chosen.append((t, n)); st[t] += 1; sn[n] += 1
print('selected', len(chosen), 'types', len({t for t, _ in chosen}), 'niches', len({n for _, n in chosen}))
if '--dry' in sys.argv:
    print(collections.Counter(t for t, _ in chosen).most_common()); sys.exit()
out = f'{OUT}/INTL-BATCH-0{N_}'; shutil.rmtree(out, ignore_errors=True); os.makedirs(out); rows = []; feats = {}
for t, n in chosen:
    x = I.build_intl(out, t, n); feats[x['slug']] = x.pop('features'); x['content_hash'] = ''; rows.append(x)
with open(out + '/MANIFEST.csv', 'w', newline='') as f: w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
json.dump(feats, open(out + '/FEATURES.json', 'w'), indent=0)
print('built', len(rows), collections.Counter(r['category'] for r in rows))
