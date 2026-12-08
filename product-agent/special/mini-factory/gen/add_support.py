#!/usr/bin/env python3
"""Adds 'bundle-support' products to BATCH-03 so thin Pakistan business niches reach 9+ relevant files for their starter kit. Usage: python3 -I add_support.py"""
import os, sys, csv, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_batch as B, bundle_rules as M
OUT = os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + '/../out'); ST = B.ST
manif = []
for b in ('BATCH-01', 'BATCH-02', 'BATCH-03'): manif += list(csv.DictReader(open(f'{OUT}/{b}/MANIFEST.csv')))
used = {(r['type_id'], r['niche_id']) for r in manif}; ncount = collections.Counter(r['niche_id'] for r in manif)
valid = collections.defaultdict(set)
for r in csv.DictReader(open(ST + '/valid_combos.csv')): valid[r['type_id']].add(r['niche_id'])
NEED = {'hostel-owner': 'hostel-owner', 'landlord-rental-owner': 'landlord-rental-owner', 'beauty-parlour': 'beauty-parlour', 'kiryana-general-store': 'kiryana-general-store', 'ac-technician': 'ac-technician', 'home-chef-tiffin-service': 'home-chef-tiffin-service'}
FREE = ['upwork-freelancer', 'fiverr-seller', 'virtual-assistant', 'graphic-designer', 'web-developer', 'video-editor', 'content-writer', 'social-media-manager', 'bookkeeper-accountant']
def relevant(nid, key):
    al = M.ALLOW.get(key, M.BIZC)
    return [r for r in manif if r['niche_id'] in ([nid] if key != 'freelancer' else FREE) and r['category'] in al and r['type_id'] not in M.BAD_T]
extra_rows = []; ex_path = ST + '/extra_valid_combos.csv'; ex_new = []
def candidates(nid, key):
    al = M.ALLOW.get(key, M.BIZC); have = {r['type_id'] for r in relevant(nid, key)}
    out = []
    for t in B.REG:
        if B.TYPES[t]['category'] not in al or t in M.BAD_T or t in have or (t, nid) in used: continue
        if not B.allowed(t, nid): continue
        if nid in valid[t] or nid in B.ONLY.get(t, ()):
            if t in B.ONLY and nid not in B.ONLY[t]: continue
            out.append((B.TYPES[t]['price_rs'] * 0 + (0 if nid in valid[t] else 1), -B.TYPES[t]['price_rs'], t))
    return [t for _, _, t in sorted(out)]
plan = []
for key, nid in NEED.items():
    need = 9 - len(relevant(nid, key))
    for t in candidates(nid, key)[:max(0, need)]: plan.append((t, nid))
for t, n in [('time-log-hours', 'fiverr-seller'), ('invoice-simple', 'graphic-designer'), ('quotation-estimate', 'web-developer'), ('expense-claim', 'virtual-assistant')]:
    if (t, n) not in used and B.allowed(t, n): plan.append((t, n))
print('support products:', len(plan)); [print(' ', t, n) for t, n in plan]
if '--dry' in sys.argv: sys.exit()
b3 = f'{OUT}/BATCH-03'; rows = list(csv.DictReader(open(b3 + '/MANIFEST.csv'))); fields = list(rows[0])
for t, n in plan:
    r = B.build_one(b3, t, n); r['pakistan'] = r.get('pakistan', 1); rows.append({k: r.get(k, '') for k in fields})
    if n not in valid[t]: ex_new.append((t, n))
with open(b3 + '/MANIFEST.csv', 'w', newline='') as f: w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)
old = set(tuple(r) for r in csv.reader(open(ex_path))) if os.path.exists(ex_path) else set()
with open(ex_path, 'w', newline='') as f:
    w = csv.writer(f)
    for r in sorted(old | set(ex_new)): w.writerow(r)
print('BATCH-03 now', len(rows))
