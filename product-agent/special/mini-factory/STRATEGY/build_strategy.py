#!/usr/bin/env python3
"""Builds taxonomy.json, valid_combos.csv, capacity.json, TAXONOMY.md from niches.txt + types.txt.
Usage: python3 -I build_strategy.py   (run inside STRATEGY/). No products are generated here."""
import json, re, csv, collections, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda f: os.path.join(HERE, f)
GROUPS = ['students','teachers','freelancers','creators','health','fitness','trades','food','retail','services','property','events','home','career','transport']
ALIAS = {'ALL': GROUPS, 'SMB': ['food','retail','services','trades','property','events','transport'],
         'PRO': ['freelancers','creators','teachers','career']}
ALIAS['BIZ'] = ALIAS['SMB'] + ['freelancers', 'creators']
def expand(s):
    out = []
    for t in [x.strip() for x in s.split(',') if x.strip()]:
        out += ALIAS.get(t, [t])
    for g in out: assert g in GROUPS, g
    return sorted(set(out), key=GROUPS.index)
slug = lambda s: re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
niches = []
for ln in open(P('niches.txt'), encoding='utf-8'):
    if ln.startswith('#') or ':' not in ln: continue
    g, names = ln.split(':', 1); g = g.strip()
    for n in names.strip().split(';'):
        pk = n.endswith('*'); n = n.rstrip('*').strip()
        niches.append({'id': slug(n), 'name': n, 'group': g, 'pakistan': pk})
assert len({n['id'] for n in niches}) == len(niches), 'duplicate niche id'
types = []
for ln in open(P('types.txt'), encoding='utf-8'):
    if ln.startswith('#') or not ln.strip(): continue
    f = ln.rstrip('\n').split('|'); f += [''] * (8 - len(f))
    cat, tid, name, fmts, price, fn, strong, ok = f[:8]
    types.append({'category': cat, 'id': tid, 'name': name, 'formats': fmts.split(','), 'price_rs': int(price),
                  'function': fn, 'strong_groups': expand(strong), 'ok_groups': [g for g in expand(ok) if g not in expand(strong)]})
assert len({t['id'] for t in types}) == len(types), 'duplicate type id'
assert len({t['name'].lower() for t in types}) == len(types), 'duplicate type name'
cats = list(dict.fromkeys(t['category'] for t in types))
# ---- existing vault coverage (heuristic: slug keywords) ----
slugs = [l.strip() for l in open(P('existing_vault_slugs.txt')) if l.strip()]
CATKW = {'Planners': 'planner calendar schedule timeline roster', 'Trackers': 'tracker log', 'Budget and Finance': 'budget cash profit margin invoice pric fee revenue cost',
 'Checklists': 'checklist', 'Business Templates and Forms': 'template form intake onboarding sop contract terms', 'Sales and Customer': 'lead crm order cod sales customer follow referral churn rebooking',
 'Operations and Inventory': 'stock inventory reorder route fleet maintenance occupancy batch', 'Study and Education': 'study exam student lesson class',
 'Health Fitness and Meal': 'clinic fitness meal workout patient vet nurse', 'Home and Family': 'household family home', 'Content and Social Media': 'content social reel video hashtag brand',
 'Career and Resume': 'resume cv job interview', 'Events and Weddings': 'wedding event catering', 'Printables for Kids': 'kids child', 'Cheat Sheets and Quick References': 'cheat guide'}
cat_hits = {c: sum(1 for s in slugs if any(k in s for k in CATKW[c].split())) for c in cats}
GEN = set('sheet log tracker planner template form checklist list calculator card pack sheets and the for a of to with'.split())
type_overlap = {}
for t in types:
    key = [w for w in re.findall(r'[a-z]+', t['id']) if w not in GEN and len(w) > 2]
    hits = [s for s in slugs if key and all(k in s for k in key)] if len(key) >= 2 else ([s for s in slugs if key and re.search(r'(^|-)' + key[0] + r'(-|$)', s)] if key else [])
    type_overlap[t['id']] = hits[:5]
def stem(n):
    w = re.sub(r'[^a-z ]', ' ', n.lower()).split()
    w = [x for x in w if len(x) > 3 and x not in ('shop', 'owner', 'seller', 'store', 'with', 'service', 'student', 'learner')]
    return (w[-1].rstrip('s') if w else '')
niche_overlap = {}
for n in niches:
    st = stem(n['name']); hits = [s for s in slugs if st and len(st) > 3 and st in s]
    n['existing_vault_mentions'] = hits[:3]
    niche_overlap[n['id']] = len(hits)
# ---- matrix ----
CAP_GENERIC, CAP_DEFAULT = 8, 12
combos = []; per_type = {}; per_niche = collections.Counter()
for t in types:
    s = [n for n in niches if n['group'] in t['strong_groups']]; o = [n for n in niches if n['group'] in t['ok_groups']]
    cap = CAP_GENERIC if len(t['strong_groups']) == len(GROUPS) else CAP_DEFAULT
    t['variant_cap'] = cap; t['strong_niches'] = len(s); t['ok_niches'] = len(o); t['valid_combos'] = len(s) + len(o)
    t['buildable_variants'] = min(cap, len(s) + len(o)); t['existing_overlap_heuristic'] = type_overlap[t['id']]
    for n in s: combos.append((t['category'], t['id'], n['id'], n['group'], 'strong'))
    for n in o: combos.append((t['category'], t['id'], n['id'], n['group'], 'ok'))
    for n in s + o: per_niche[n['id']] += 1
for n in niches: n['valid_types'] = per_niche[n['id']]
with open(P('valid_combos.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['category', 'type_id', 'niche_id', 'niche_group', 'fit']); w.writerows(combos)
catstat = {}
for c in cats:
    ts = [t for t in types if t['category'] == c]
    catstat[c] = {'types': len(ts), 'valid_combos': sum(t['valid_combos'] for t in ts), 'strong_combos': sum(t['strong_niches'] for t in ts),
                  'capped_capacity': sum(t['buildable_variants'] for t in ts), 'existing_vault_keyword_hits': cat_hits[c]}
DEMAND = {'Planners': 3, 'Trackers': 3, 'Budget and Finance': 3, 'Checklists': 2, 'Business Templates and Forms': 2, 'Sales and Customer': 2, 'Operations and Inventory': 2,
 'Study and Education': 2, 'Health Fitness and Meal': 2, 'Home and Family': 2, 'Content and Social Media': 2, 'Career and Resume': 2, 'Events and Weddings': 3, 'Printables for Kids': 2, 'Cheat Sheets and Quick References': 1}
for c in cats:
    gap = 1 / (1 + cat_hits[c] / 10)
    catstat[c]['demand_score_1to3'] = DEMAND[c]; catstat[c]['gap_factor'] = round(gap, 2); catstat[c]['priority_score'] = round(DEMAND[c] * gap, 2)
rank = sorted(cats, key=lambda c: -catstat[c]['priority_score'])
# ---- quotas, 5 batches x 300, cumulative capacity-capped ----
remaining = {c: catstat[c]['capped_capacity'] for c in cats}
quota = []
for b in range(5):
    q = {c: 0 for c in cats}; left = 300
    for _ in range(50):
        live = [c for c in cats if remaining[c] - q[c] > 0]
        if left <= 0 or not live: break
        wsum = sum(catstat[c]['priority_score'] for c in live)
        give = {c: min(remaining[c] - q[c], int(left * catstat[c]['priority_score'] / wsum)) for c in live}
        if sum(give.values()) == 0: give[max(live, key=lambda c: catstat[c]['priority_score'])] = 1
        for c in live: q[c] += give[c]
        left -= sum(give.values())
    for c in cats: remaining[c] -= q[c]
    quota.append(q)
total_cap = sum(catstat[c]['capped_capacity'] for c in cats)
cap_json = {'categories': len(cats), 'types': len(types), 'niches': len(niches), 'niche_groups': len(GROUPS),
            'raw_type_x_niche_cells': len(types) * len(niches), 'valid_combos_strong_plus_ok': len(combos),
            'strong_combos': sum(1 for c in combos if c[4] == 'strong'), 'ok_combos': sum(1 for c in combos if c[4] == 'ok'),
            'capped_realistic_capacity': total_cap, 'variant_cap_default': CAP_DEFAULT, 'variant_cap_generic': CAP_GENERIC,
            'per_category': catstat, 'priority_rank': rank, 'batch_quotas_300_each': {f'batch{i+1}': q for i, q in enumerate(quota)},
            'capacity_left_after_batch5': remaining}
json.dump(cap_json, open(P('capacity.json'), 'w'), indent=1)
tax = {'version': 1, 'note': 'Strategy only; no products generated. Level1 categories > Level2 types > Level3 niches (grouped).',
       'categories': [{'name': c, 'stats': catstat[c], 'types': [t for t in types if t['category'] == c]} for c in cats],
       'niche_groups': {g: [n for n in niches if n['group'] == g] for g in GROUPS}}
json.dump(tax, open(P('taxonomy.json'), 'w'), indent=1, ensure_ascii=False)
md = ['# Taxonomy (generated by build_strategy.py)\n', f"{len(cats)} categories, {len(types)} product types, {len(niches)} niches in {len(GROUPS)} groups. Valid (strong+ok) type x niche combos: {len(combos)}.\n"]
for c in cats:
    s = catstat[c]; md.append(f"\n## {c}\n{s['types']} types, {s['valid_combos']} valid combos ({s['strong_combos']} strong), realistic capped capacity {s['capped_capacity']}.\n")
    md.append('| id | name | formats | Rs | distinct function | strong groups | ok groups | valid | cap |\n|---|---|---|---|---|---|---|---|---|')
    for t in [t for t in types if t['category'] == c]:
        sg = 'ALL' if len(t['strong_groups']) == len(GROUPS) else ', '.join(t['strong_groups'])
        md.append(f"| {t['id']} | {t['name']} | {'/'.join(t['formats'])} | {t['price_rs']} | {t['function']} | {sg} | {', '.join(t['ok_groups']) or '-'} | {t['valid_combos']} | {t['buildable_variants']} |")
md.append('\n## Niches (level 3)\n')
for g in GROUPS:
    ns = [n for n in niches if n['group'] == g]
    md.append(f"**{g}** ({len(ns)}): " + '; '.join(n['name'] + (' [PK]' if n['pakistan'] else '') for n in ns) + '\n')
open(P('TAXONOMY.md'), 'w').write('\n'.join(md))
print(json.dumps({k: v for k, v in cap_json.items() if k not in ('per_category', 'batch_quotas_300_each')}, indent=1))
for c in rank: print(f"{c:36s} types={catstat[c]['types']:3d} valid={catstat[c]['valid_combos']:5d} strong={catstat[c]['strong_combos']:5d} cap={catstat[c]['capped_capacity']:4d} hits={cat_hits[c]:3d} score={catstat[c]['priority_score']} b1={quota[0][c]} b2={quota[1][c]} b3={quota[2][c]} b4={quota[3][c]} b5={quota[4][c]}")
ov = [(t['id'], t['existing_overlap_heuristic']) for t in types if t['existing_overlap_heuristic']]
print('type overlaps with existing vault slugs:', len(ov)); [print(' ', a, b[:2]) for a, b in ov]
print('niches with existing vault mentions:', sum(1 for n in niches if n['existing_vault_mentions']))
print('niche valid-type min/max:', min(per_niche.values()), max(per_niche.values()), 'niches with 0:', [n['name'] for n in niches if per_niche[n['id']] == 0])
