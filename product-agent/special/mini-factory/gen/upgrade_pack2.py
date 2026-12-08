#!/usr/bin/env python3
"""Usage: python3 -I upgrade_pack.py  -> out/UPGRADE-PACK/: top ~100 products of batches 1-3 rebuilt with v3 value-adds under the SAME slugs (+Rs 50/100 where justified); UPGRADED.csv, MANIFEST.csv, FEATURES.json."""
import os, sys, csv, json, shutil, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_v3 as V, build_batch as B
OUT = V.OUT; allp = []
for r in csv.DictReader(open(f'{OUT}/MANIFEST-ALL.csv')):
    if r['batch'] in ('BATCH-01', 'BATCH-02', 'BATCH-03') and r['version'] == 'v1' and r['is_bundle'] == '0': allp.append(r)
pick = [r for r in allp if B.REG[r['type_id']][0] != 'none']; out = f'{OUT}/UPGRADE-PACK-2'; shutil.rmtree(out, ignore_errors=True); os.makedirs(out); rel = V.related_map(); rows = []; feats = {}; up = []
for r in pick:
    kind = B.REG[r['type_id']][0]; bump = 100 if kind == 'xlsx' else 50
    try: x = V.build3(out, r['type_id'], r['niche_id'], bump=bump - 0, rel=rel)
    except Exception as e: print('SKIP', r['slug'], repr(e)[:100]); continue
    assert x['slug'] == r['slug'], (x['slug'], r['slug'])
    x['price_rs'] = int(r['price_rs']) + bump; x['price_usd'] = round(x['price_rs'] / 280, 2)
    # README price line must match
    p_ = f"{out}/{x['slug']}/README.md"; t_ = open(p_).read().splitlines(); t_[-1] = f"Price: Rs {x['price_rs']} (USD {x['price_rs'] / 280:.2f})"; open(p_, 'w').write('\n'.join(t_) + '\n')
    feats[x['slug']] = x.pop('features'); x['content_hash'] = ''; rows.append({k: x.get(k, '') for k in ('slug', 'title', 'type_id', 'niche_id', 'category', 'niche', 'group', 'format', 'price_rs', 'price_usd', 'content_hash', 'pakistan')})
    up.append([r['slug'], r['price_rs'], x['price_rs'], 'v3: ' + ('Worked example + Help sheets, Dashboard with charts, Urdu second-line headings, start-fresh steps, USAGE-GUIDE.pdf' if kind == 'xlsx' else 'Quick-start page, filled example page, low-ink black-and-white PDF, editable Word, USAGE-GUIDE.pdf')])
with open(out + '/MANIFEST.csv', 'w', newline='') as f: w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
with open(out + '/UPGRADED.csv', 'w', newline='') as f: w = csv.writer(f); w.writerow(['slug', 'old_price_rs', 'new_price_rs', 'what_changed']); w.writerows(up)
json.dump(feats, open(out + '/FEATURES.json', 'w'), indent=0)
print(len(rows), 'upgraded;', collections.Counter(r['category'] for r in rows))
