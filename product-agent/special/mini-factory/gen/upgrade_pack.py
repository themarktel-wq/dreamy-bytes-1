#!/usr/bin/env python3
"""Usage: python3 -I upgrade_pack.py  -> out/UPGRADE-PACK/: top ~100 products of batches 1-3 rebuilt with v3 value-adds under the SAME slugs (+Rs 50/100 where justified); UPGRADED.csv, MANIFEST.csv, FEATURES.json."""
import os, sys, csv, json, shutil, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_v3 as V, build_batch as B
OUT = V.OUT; allp = []
for b in ('BATCH-01', 'BATCH-02', 'BATCH-03'):
    for r in csv.DictReader(open(f'{OUT}/{b}/MANIFEST.csv')): r['batch'] = b; allp.append(r)
PRI = ['udhaar-ledger', 'daily-cash-book', 'invoice-simple', 'quotation-estimate', 'order-tracker', 'cod-reconciliation', 'stock-sheet', 'pricing-calculator', 'break-even-calculator', 'weekly-sales-summary', 'customer-database', 'income-expense-ledger', 'committee-tracker', 'class-fee-tracker', 'attendance-register', 'membership-tracker',
       'lead-tracker', 'job-card', 'tenant-record', 'occupancy-sheet', 'ingredient-costing', 'menu-engineering', 'wastage-log', 'exam-revision-tracker', 'past-paper-log', 'syllabus-tracker', 'study-timetable', 'assignment-tracker', 'gradebook', 'wedding-budget', 'guest-list', 'vendor-contact-sheet', 'seating-plan', 'catering-quantity',
       'ramadan-budget', 'eid-planner', 'household-budget', 'utility-bill-tracker', 'content-calendar-30', 'job-application-tracker', 'fleet-fuel-sheet', 'parts-inventory', 'monthly-budget', 'returns-log', 'complaint-log', 'referral-tracker', 'wedding-checklist', 'event-run-sheet', 'client-intake-form', 'service-menu', 'interview-prep', 'resume-sections', 'sop-template', 'function-timeline',
       'decor-brief', 'booking-form-event', 'message-templates', 'daily-rate-card', 'feedback-form', 'opening-closing']
pick = []; by = collections.defaultdict(list)
for r in allp: by[r['type_id']].append(r)
for t in PRI:
    c = sorted(by[t], key=lambda r: (-int(r['pakistan']), r['niche_id'])); seen = set()
    for r in c:
        if r['niche_id'] in seen: continue
        if len([p for p in pick if p['type_id'] == t]) >= 3: break
        pick.append(r); seen.add(r['niche_id'])
    if len(pick) >= 100: break
pick = pick[:100]; have_ = {p['slug'] for p in pick}; pick += [r for r in allp if r['category'] == 'Events and Weddings' and r['group'] == 'home' and r['slug'] not in have_ and B.REG[r['type_id']][0] != 'none']; out = f'{OUT}/UPGRADE-PACK'; shutil.rmtree(out, ignore_errors=True); os.makedirs(out); rel = V.related_map(); rows = []; feats = {}; up = []
for r in pick:
    kind = B.REG[r['type_id']][0]; bump = 100 if kind == 'xlsx' else 50
    x = V.build3(out, r['type_id'], r['niche_id'], bump=bump - 0, rel=rel); assert x['slug'] == r['slug'], (x['slug'], r['slug'])
    x['price_rs'] = int(r['price_rs']) + bump; x['price_usd'] = round(x['price_rs'] / 280, 2)
    # README price line must match
    p_ = f"{out}/{x['slug']}/README.md"; t_ = open(p_).read().splitlines(); t_[-1] = f"Price: Rs {x['price_rs']} (USD {x['price_rs'] / 280:.2f})"; open(p_, 'w').write('\n'.join(t_) + '\n')
    feats[x['slug']] = x.pop('features'); x['content_hash'] = ''; rows.append({k: x.get(k, '') for k in ('slug', 'title', 'type_id', 'niche_id', 'category', 'niche', 'group', 'format', 'price_rs', 'price_usd', 'content_hash', 'pakistan')})
    up.append([r['slug'], r['price_rs'], x['price_rs'], 'v3: ' + ('Worked example + Help sheets, Dashboard with charts, Urdu second-line headings, start-fresh steps, USAGE-GUIDE.pdf' if kind == 'xlsx' else 'Quick-start page, filled example page, low-ink black-and-white PDF, editable Word, USAGE-GUIDE.pdf')])
with open(out + '/MANIFEST.csv', 'w', newline='') as f: w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
with open(out + '/UPGRADED.csv', 'w', newline='') as f: w = csv.writer(f); w.writerow(['slug', 'old_price_rs', 'new_price_rs', 'what_changed']); w.writerows(up)
json.dump(feats, open(out + '/FEATURES.json', 'w'), indent=0)
print(len(rows), 'upgraded;', collections.Counter(r['category'] for r in rows))
