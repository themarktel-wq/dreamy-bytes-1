#!/usr/bin/env python3
"""Usage: python3 -I make_bundles2.py -> out/BUNDLES-01/ (bundle folders + MANIFEST.csv + BUNDLE-MAP.csv). Niche bundles + theme bundles from batch 1-3 products only."""
import os, sys, csv, json, glob, shutil, hashlib, collections, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine
from bundle_rules import BAD_T
H = os.path.dirname(os.path.abspath(__file__)); OUT = H + '/../out'; N = engine.load_niches()
tax = json.load(open(H + '/../STRATEGY/taxonomy.json')); TY = {t['id']: t for c in tax['categories'] for t in c['types']}
for _l in open(H + '/types_extra.txt', encoding='utf-8'):
    if _l.strip() and not _l.startswith('#'):
        _c, _i, _n, _f, _p, _fn = _l.rstrip('\n').split('|'); TY[_i] = dict(id=_i, name=_n, function=_fn, category=_c)
prods = []
for b in ('BATCH-01', 'BATCH-02', 'BATCH-03', 'BATCH-04'):
    for r in csv.DictReader(open(f'{OUT}/{b}/MANIFEST.csv')):
        v2 = f'{OUT}/BATCH-01-v2/{r["slug"]}'; r['dir'] = v2 if os.path.isdir(v2) else f'{OUT}/{b}/{r["slug"]}'; r['price_rs'] = int(r['price_rs']); r['new'] = b == 'BATCH-04'; prods.append(r)
BY = {r['slug']: r for r in prods}
C = {'plan': 'Planners', 'trk': 'Trackers', 'fin': 'Budget and Finance', 'chk': 'Checklists', 'biz': 'Business Templates and Forms', 'sal': 'Sales and Customer', 'ops': 'Operations and Inventory', 'stu': 'Study and Education', 'hlt': 'Health Fitness and Meal', 'home': 'Home and Family', 'cnt': 'Content and Social Media', 'car': 'Career and Resume', 'ev': 'Events and Weddings', 'kid': 'Printables for Kids', 'chs': 'Cheat Sheets and Quick References'}
GA = {k: {C[x] for x in v} for k, v in {'students': 'stu chk chs plan trk fin', 'teachers': 'stu kid sal biz chk chs hlt fin plan', 'freelancers': 'plan trk fin chk biz sal ops cnt car chs', 'creators': 'plan trk fin chk biz sal cnt car chs', 'health': 'plan trk fin chk biz sal ops hlt chs', 'fitness': 'plan trk fin chk biz sal ops hlt chs',
      'trades': 'plan trk fin chk biz sal ops chs', 'food': 'plan trk fin chk biz sal ops chs', 'retail': 'plan trk fin chk biz sal ops chs', 'services': 'plan trk fin chk biz sal ops chs', 'property': 'plan trk fin chk biz sal ops home chs', 'transport': 'plan trk fin chk biz sal ops chs',
      'events': 'plan fin chk biz sal ops ev cnt chs', 'home': 'plan trk fin chk hlt home kid chs ev', 'career': 'plan trk fin chk car stu chs'}.items() for v in [v.split()]}
CONTENT_OK = {'beauty-parlour', 'instagram-clothing-seller', 'home-baker', 'bakery-owner', 'makeup-artist', 'mehndi-artist', 'cosmetics-seller', 'perfume-attar-seller', 'jewellery-seller', 'gift-shop', 'daraz-seller', 'etsy-seller', 'fabric-cloth-merchant'}
TPL = {'students': 'Exam Preparation Pack for {a}', 'teachers': 'Classroom Pack for {a}', 'freelancers': 'Starter Pack for {a}', 'creators': 'Creator Kit for {a}', 'health': 'Practice Kit for {a}', 'fitness': 'Studio Kit for {a}', 'events': 'Event Planning Kit for {a}', 'home': 'Home Management Pack for {a}', 'career': 'Career Pack for {a}'}
ORDER = ['Business Templates and Forms', 'Planners', 'Events and Weddings', 'Checklists', 'Study and Education', 'Printables for Kids', 'Home and Family', 'Sales and Customer', 'Operations and Inventory', 'Health Fitness and Meal', 'Trackers', 'Budget and Finance', 'Content and Social Media', 'Career and Resume', 'Cheat Sheets and Quick References']
PHASE = {'Business Templates and Forms': 'Set up', 'Planners': 'Set up', 'Events and Weddings': 'Plan', 'Checklists': 'Plan', 'Study and Education': 'Study', 'Printables for Kids': 'Use', 'Home and Family': 'Use', 'Sales and Customer': 'Run daily', 'Operations and Inventory': 'Run daily', 'Health Fitness and Meal': 'Run daily', 'Trackers': 'Track', 'Budget and Finance': 'Money', 'Content and Social Media': 'Grow', 'Career and Resume': 'Grow', 'Cheat Sheets and Quick References': 'Keep handy'}
use = collections.Counter(); bundles = []
for _r in csv.DictReader(open(f'{OUT}/BUNDLES-01/BUNDLE-MAP.csv')): use[_r['member_slug']] += 1
GA = collections.defaultdict(lambda: set(C.values()), GA)
def pick(cands, k=15):
    byc = collections.defaultdict(list); seen = set(); out = []
    for r in sorted(cands, key=lambda r: (not r['new'], -r['price_rs'])): byc[r['category']].append(r)
    while len(out) < k and any(byc.values()):
        for cat in sorted(byc, key=lambda c: -len(byc[c])):
            while byc[cat] and byc[cat][0]['type_id'] in seen: byc[cat].pop(0)
            if byc[cat] and len(out) < k: r = byc[cat].pop(0); out.append(r); seen.add(r['type_id'])
    return out
def add(key, title, aud, color, members, kind):
    tot = sum(r['price_rs'] for r in members)
    if len(members) < 6 or tot < 1141: return False
    if any(use[r['slug']] >= 3 for r in members) or len({r['type_id'] for r in members}) != len(members): return False
    for r in members: use[r['slug']] += 1
    bundles.append(dict(key=key, title=title, aud=aud, color=color, members=members, kind=kind)); return True
# ---- niche bundles ----
by_niche = collections.defaultdict(list)
for r in prods: by_niche[r['niche_id']].append(r)
NEWN = collections.Counter(r['niche_id'] for r in prods if r['new'])
for nid, rs in sorted(by_niche.items(), key=lambda x: -len(x[1])):
    if NEWN[nid] < 7: continue
    n = N[nid]; al = set(GA[n['group']]) | ({'Content and Social Media'} if nid in CONTENT_OK else set())
    c = [r for r in rs if use[r['slug']] < 3 and r['category'] in al and (r['type_id'] not in BAD_T or (nid in CONTENT_OK and r['type_id'] in ('analytics-log', 'hashtag-sheet', 'brand-guide-1page', 'launch-content-plan', 'lead-tracker')))]
    if n['group'] not in ('creators', 'freelancers'): c = [r for r in c if r['type_id'] not in ('habit-30day', 'habit-web', 'goal-progress', 'pomodoro-timer') or n['group'] in ('students', 'career')]
    c.sort(key=lambda r: (not r['new'], -r['price_rs'])); m = pick(c, 15)
    t = TPL.get(n['group'], '{a} Starter Kit').format(a=n['aud']) if n['group'] in TPL else 'Starter Kit for ' + n['aud']
    if n['group'] == 'teachers' and 'Owner' in n['aud']: t = 'Management Pack for ' + n['aud']
    if not add(f'{nid}', t, n['aud'], n['color'], m, 'niche') and len(rs) >= 8: print('thin niche', nid, len(rs), len(m), sum(r['price_rs'] for r in m))
# ---- theme bundles ----
def theme(key, title, aud, color, types, niches, k=15):
    c = [r for r in prods if r['type_id'] in types and r['niche_id'] in niches and use[r['slug']] < 3]
    byt = {}
    for r in sorted(c, key=lambda r: (use[r['slug']], not r['new'], -r['price_rs'])): byt.setdefault(r['type_id'], r)
    m = list(byt.values())[:k]
    if not add(key, title, aud, color, m, 'theme'): print('FAILED theme', key, len(m), sum(r['price_rs'] for r in m))
ST = {'student-abroad-applicant', 'scholarship-applicant', 'ielts-candidate', 'visa-applicant'}
AG = {'dairy-farmer', 'poultry-farmer', 'crop-farmer', 'vegetable-grower', 'cattle-trader', 'orchard-owner', 'fish-farmer', 'agri-input-shop', 'dairy-shop'}
COMM = {'mosque-committee', 'ngo-project-coordinator', 'charity-fund-collector', 'society-apartment-committee'}
SEAS = {'kiryana-general-store', 'instagram-clothing-seller', 'stationery-book-shop', 'hardware-shop', 'jewellery-seller', 'perfume-attar-seller', 'fabric-cloth-merchant', 'beauty-parlour', 'tailor', 'bakery-owner', 'mithai-sweets-shop', 'gift-shop', 'toy-shop', 'shoe-shop', 'electronics-shop', 'cosmetics-seller', 'tuck-shop-owner', 'agri-input-shop', 'online-grocery', 'frozen-food-seller', 'dairy-shop', 'home-baker', 'cafe-owner', 'ice-cream-parlour', 'florist', 'event-decorator', 'makeup-artist', 'mehndi-artist', 'cattle-trader', 'mobile-accessories-shop', 'furniture-shop', 'thrift-seller'}
CRE = {'upwork-freelancer', 'fiverr-seller', 'virtual-assistant', 'graphic-designer', 'web-developer', 'video-editor', 'content-writer', 'social-media-manager', 'youtuber', 'tiktok-creator', 'instagram-creator', 'photographer', 'etsy-seller', 'daraz-seller', 'online-course-instructor', 'podcaster', 'blogger'}
SVC = {'water-ro-plant', 'driving-instructor', 'delivery-rider', 'ride-hailing-driver', 'car-rental-owner', 'school-van-driver', 'packers-and-movers', 'courier-agent', 'mobile-wallet-agent', 'internet-cafe-owner'}
T = [('abroad-study-visa', 'Study Abroad, IELTS and Visa Application Pack', 'Students Applying Abroad', '#4338CA', {'ielts-band-tracker', 'abroad-application-tracker', 'visa-document-tracker', 'sop-statement-worksheet', 'exam-season-countdown', 'job-application-tracker', 'interview-prep', 'monthly-budget', 'flashcard-sheet', 'new-year-goals-planner', 'goal-90day', 'vocab-tracker', 'resume-sections', 'cover-letter-frame', 'packing-checklist', 'study-timetable', 'past-paper-log'}, ST),
 ('community-fund-admin', 'Mosque, NGO and Community Fund Admin Pack', 'Committees, NGOs and Charity Collectors', '#15803D', {'donation-register', 'volunteer-roster', 'fund-utilization-tracker', 'maintenance-charges-tracker', 'complaint-log', 'feedback-form', 'income-expense-ledger', 'petty-cash', 'committee-tracker', 'maintenance-schedule', 'equipment-register', 'expense-claim', 'attendance-register', 'monthly-budget'}, COMM),
 ('farm-dairy-poultry', 'Farm, Dairy and Livestock Records Pack', 'Farmers, Dairy and Livestock Keepers', '#4D7C0F', {'milk-collection-ledger', 'poultry-flock-log', 'crop-expense-planner', 'livestock-ledger', 'udhaar-ledger', 'income-expense-ledger', 'break-even-calculator', 'daily-cash-book', 'stock-sheet', 'wastage-log', 'pricing-calculator', 'equipment-register', 'goal-90day', 'petty-cash'}, AG),
 ('solar-home-energy', 'Solar and Home Energy Tracking Pack', 'Solar Owners and Home Managers', '#CA8A04', {'net-metering-tracker', 'utility-bill-tracker', 'home-maintenance', 'monthly-budget', 'household-budget', 'maintenance-schedule', 'quotation-estimate', 'equipment-register', 'invoice-simple', 'maintenance-charges-tracker', 'emergency-contacts', 'rent-receipt'}, {'solar-net-metering-owner', 'solar-installer', 'landlord-rental-owner', 'joint-family-household', 'hostel-owner', 'homemaker', 'society-apartment-committee', 'marquee-banquet-owner'}),
 ('seasonal-shop-planner', 'Seasonal Shop Planning Pack (Ramadan, Eid, Wedding, Exams)', 'Small Shop Owners', '#B45309', {'season-promo-calendar', 'loyalty-card', 'referral-tracker', 'purchase-order', 'order-tracker', 'pricing-calculator', 'stock-sheet', 'customer-database', 'new-year-goals-planner', 'daily-cash-book', 'udhaar-ledger', 'cod-reconciliation', 'weekly-sales-summary'}, SEAS),
 ('creator-freelancer-income', 'Freelancer and Creator Income Summary Pack', 'Freelancers and Creators', '#0F766E', {'tax-year-income-summary', 'income-expense-ledger', 'invoice-simple', 'hourly-rate-calc', 'goal-90day', 'new-year-goals-planner', 'expense-claim', 'networking-tracker', 'lead-tracker', 'time-log-hours', 'quotation-estimate', 'client-intake-form', 'monthly-budget'}, CRE),
 ('wallet-cafe-small-shop', 'Wallet Agent, Cafe and Small Counter Money Pack', 'Counter and Wallet Shop Owners', '#16A34A', {'wallet-agent-ledger', 'udhaar-ledger', 'daily-cash-book', 'petty-cash', 'break-even-calculator', 'income-expense-ledger', 'stock-sheet', 'complaint-log', 'customer-database', 'loyalty-card', 'referral-tracker', 'monthly-budget', 'season-promo-calendar'}, {'mobile-wallet-agent', 'internet-cafe-owner', 'tuck-shop-owner', 'mobile-accessories-shop', 'kiryana-general-store', 'printing-photocopy-shop', 'stationery-book-shop'}),
 ('service-drivers-operators', 'Service Operator Pack: Water, Driving and Delivery', 'Service and Delivery Operators', '#0369A1', {'water-delivery-log', 'driving-lesson-tracker', 'fleet-fuel-sheet', 'maintenance-schedule', 'client-intake-form', 'appointment-day-planner', 'feedback-form', 'complaint-log', 'income-expense-ledger', 'break-even-calculator', 'customer-database', 'monthly-budget', 'delivery-route-log', 'daily-cash-book'}, SVC),
 ('ramadan-exam-student', 'Ramadan, Exam Season and Goals Pack for Students', 'Students', '#2563EB', {'ramadan-30day-planner', 'exam-season-countdown', 'new-year-goals-planner', 'study-timetable', 'exam-revision-tracker', 'past-paper-log', 'mistake-notebook', 'flashcard-sheet', 'syllabus-tracker', 'goal-90day', 'pomodoro-timer', 'monthly-budget'}, {'hostel-student', 'fresh-graduate', 'mdcat-aspirant', 'css-aspirant', 'government-job-aspirant', 'ca-acca-student', 'ecat-nust-entry-aspirant', 'mbbs-student', 'nursing-student', 'bba-mba-student', 'computer-science-student', 'engineering-undergrad', 'law-student', 'student-abroad-applicant'}),
 ('clinic-appointments-forms', 'Clinic and Practice Forms and Follow-up Pack', 'Clinics and Practitioners', '#0891B2', {'client-intake-form', 'appointment-day-planner', 'feedback-form', 'complaint-log', 'customer-database', 'equipment-register', 'income-expense-ledger', 'petty-cash', 'maintenance-schedule', 'break-even-calculator', 'quotation-estimate', 'class-fee-tracker', 'goal-90day'}, {'gp-family-clinic', 'dental-clinic', 'physiotherapist', 'veterinarian', 'pet-groomer', 'pharmacy-owner', 'beauty-parlour', 'barber-shop'}),
 ('job-hunt-new-skills', 'Job Hunt and Career Switch Pack', 'Job Seekers and Career Changers', '#4F46E5', {'cover-letter-frame', 'interview-prep', 'job-application-tracker', 'networking-tracker', 'new-year-goals-planner', 'goal-90day', 'resume-sections', 'expense-claim', 'ielts-band-tracker', 'monthly-budget', 'hourly-rate-calc'}, {'remote-job-seeker', 'team-lead-manager', 'hr-officer', 'career-changer', 'interview-candidate', 'intern', 'job-seeker', 'fresh-graduate'}),
]
for key, title, aud, color, types, niches in T: theme('theme-' + key, title, aud, color, types, niches)
# ---- build ----
out = f'{OUT}/BUNDLES-02'; shutil.rmtree(out, ignore_errors=True); os.makedirs(out); man = []; mp = []
def r99(x): return int(round(x / 100.0)) * 100 - 1
for b in bundles:
    mem = sorted(b['members'], key=lambda r: (ORDER.index(r['category']), -r['price_rs'])); tot = sum(r['price_rs'] for r in mem)
    price = r99(tot * 0.6); ratio = price / tot
    if not (0.55 <= ratio <= 0.65): price = int(round(tot * 0.6)); ratio = price / tot
    price = max(799, min(2499, price)); ratio = price / tot
    if not (0.55 <= ratio <= (0.70 if price == 799 else 0.65)): print('skip price ratio', b['key'], tot, price); continue
    k_ = b['key'].replace('theme-', '', 1); slug = 'bundle2-' + k_ + ('' if (b['kind'] == 'theme' or k_.endswith('pack')) else '-bundle'); d = f'{out}/{slug}'; os.makedirs(d)
    covers = []
    for i, r in enumerate(mem, 1):
        ty = TY[r['type_id']]; sub = f'{d}/{i:02d}-' + re.sub(r'[^A-Za-z0-9]+', '-', ty['name']).strip('-'); os.makedirs(sub)
        for f in sorted(glob.glob(r['dir'] + '/*')):
            if os.path.splitext(f)[1] in ('.xlsx', '.docx', '.pdf', '.html'): shutil.copy(f, sub)
        covers.append(r['dir'] + '/cover.png'); mp.append(dict(bundle_slug=slug, order=i, member_slug=r['slug'], member_title=r['title'], type_id=r['type_id'], niche_id=r['niche_id'], category=r['category'], single_price_rs=r['price_rs']))
    engine.bundle_collage_cover(f'{d}/cover.png', b['title'], b['aud'], b['color'], len(mem), covers)
    L = [f"# {b['title']}", '', f"{len(mem)} ready-to-use Excel, Word and printable files for {b['aud'].lower()}, all made in our own factory and chosen because they belong together: you can start with the first folder and work down the list. Every file already has example data and tips to delete and replace.", f"Bought one by one these files cost about Rs {tot}; this bundle is priced at roughly {int(round(ratio * 100))} percent of that.", '', '## What is inside']
    for i, r in enumerate(mem, 1):
        ty = TY[r['type_id']]; L.append(f"{i}. {r['title']} - {ty['function'][0].upper() + ty['function'][1:]}")
    L += ['', '## Who it is for', f"{b['aud']} who want a practical, connected set of sheets and forms instead of building them one by one.", '', '## Good to know', 'Sample data is for illustration only. These are planning and record-keeping aids, not professional, legal, medical or tax advice, and they promise no results. Excel files work in Excel, LibreOffice and Google Sheets without macros.', '', f'Price: Rs {price} (USD {price / 280:.2f})']
    open(f'{d}/README.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    S = [f"# START HERE: {b['title']}", '', f'This pack has {len(mem)} files in {len(mem)} numbered folders. Open them in this order; the folder numbers follow it.', '']
    ph = None
    for i, r in enumerate(mem, 1):
        p = PHASE[r['category']]
        if p != ph: S += ['', f'## {p}', '']; ph = p
        fs = [os.path.basename(f) for f in sorted(glob.glob(f'{d}/{i:02d}-*/*'))]
        S.append(f"{i}. Folder {i:02d} - {r['title']} ({', '.join(fs)}). {TY[r['type_id']]['function'][0].upper() + TY[r['type_id']]['function'][1:]}.")
    S += ['', '## Tips for the first week', '- Excel files: read the "Start here" sheet first, then replace the grey sample rows with your own.', '- Printables: print on A4 (the PDF) or edit the Word file first.', '- Do not try everything at once: pick the first three folders and use them for a week.', '', 'Examples and prices inside are invented. Nothing here is professional advice.']
    open(f'{d}/START-HERE.md', 'w', encoding='utf-8').write('\n'.join(S) + '\n')
    man.append(dict(slug=slug, title=b['title'], type_id='bundle', niche_id=b['key'], category='Bundle', niche=b['aud'], group=(N[b['key']]['group'] if b['key'] in N else 'theme'), format='xlsx+docx+pdf', price_rs=price, price_usd=round(price / 280, 2),
                    content_hash=hashlib.sha1('|'.join(r['slug'] for r in mem).encode()).hexdigest()[:16], pakistan=1, bundle='BUNDLE', bundle_kind=b['kind'], files_count=len(mem), individual_sum_rs=tot, price_ratio=round(ratio, 2)))
with open(out + '/MANIFEST.csv', 'w', newline='') as f: w = csv.DictWriter(f, fieldnames=list(man[0])); w.writeheader(); w.writerows(man)
with open(out + '/BUNDLE-MAP.csv', 'w', newline='') as f: w = csv.DictWriter(f, fieldnames=list(mp[0])); w.writeheader(); w.writerows(mp)
print(len(man), 'bundles;', sum(1 for m in man if m['bundle_kind'] == 'theme'), 'theme;', 'max product reuse', max(use.values()), 'products used', len(use))
