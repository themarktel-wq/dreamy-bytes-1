#!/usr/bin/env python3
"""Usage: python3 -I build_batch.py BATCH_NO [quota_json_key] [--limit N] [--only slugfile]
Selects (type,niche) combos from STRATEGY, builds products into ../out/BATCH-NN/<slug>/, writes MANIFEST.csv."""
import os, sys, csv, json, hashlib, shutil, collections, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine
from t8 import REG
import t9
HERE = os.path.dirname(os.path.abspath(__file__)); ST = HERE + '/../STRATEGY'
NICHES = engine.load_niches()
tax = json.load(open(ST + '/taxonomy.json')); TYPES = {t['id']: t for c in tax['categories'] for t in c['types']}
CAP = json.load(open(ST + '/capacity.json'))
for _l in open(HERE + '/types_extra.txt', encoding='utf-8'):
    if _l.strip() and not _l.startswith('#'):
        _c, _i, _n, _f, _p, _fn = _l.rstrip('\n').split('|'); TYPES[_i] = dict(category=_c, id=_i, name=_n, formats=_f.split(','), price_rs=int(_p), function=_fn, strong_groups=[], ok_groups=[], variant_cap=12)
OFFER_BAD = {'courier-agent', 'upwork-freelancer', 'fiverr-seller', 'youtuber', 'etsy-seller', 'daraz-seller', 'nurse', 'online-course-instructor', 'restaurant-owner'}
OFFER_TYPES = {'service-menu', 'daily-rate-card', 'client-intake-form', 'decor-brief', 'booking-form-event', 'lead-tracker', 'caption-templates', 'post-idea-bank', 'message-templates', 'reels-script-planner', 'feedback-form', 'content-calendar-30'}
KIDS_BAD = {'online-course-instructor', 'newlyweds', 'eid-planner', 'new-parent', 'gulf-expat-sending-money-home', 'umrah-hajj-traveller', 'pet-owner', 'ramadan-household'}
HOMEY = {'homemaker', 'working-mother', 'joint-family-household', 'parent-of-school-kids', 'new-parent', 'newlyweds', 'ramadan-household', 'eid-planner'}
ONLY = {
 'stock-sheet': {'kiryana-general-store', 'instagram-clothing-seller', 'stationery-book-shop', 'pharmacy-owner', 'home-baker', 'florist'},
 'tool-checkout': {'electrician', 'mobile-repair-shop', 'ac-technician', 'tailor', 'event-decorator', 'home-cleaning-service', 'landlord-rental-owner'},
 'class-fee-tracker': {'home-tuition-teacher', 'academy-coaching-centre-owner', 'montessori-preschool-teacher', 'cricket-academy-coach', 'yoga-instructor', 'personal-trainer', 'hostel-owner'},
 'membership-tracker': {'gym-owner', 'yoga-instructor', 'personal-trainer', 'academy-coaching-centre-owner', 'cricket-academy-coach', 'beauty-parlour'},
 'attendance-register': {'school-teacher', 'home-tuition-teacher', 'academy-coaching-centre-owner', 'montessori-preschool-teacher', 'cricket-academy-coach', 'yoga-instructor', 'gym-owner'},
 'udhaar-ledger': {'kiryana-general-store', 'instagram-clothing-seller', 'stationery-book-shop', 'pharmacy-owner', 'tailor', 'mobile-repair-shop', 'home-baker', 'cafe-owner', 'barber-shop'},
 'appointment-day-planner': {'beauty-parlour', 'barber-shop', 'gp-family-clinic', 'dental-clinic', 'personal-trainer', 'yoga-instructor', 'home-tuition-teacher', 'photographer'},
 'exam-revision-tracker': {n for n in NICHES if NICHES[n]['group'] == 'students' and n != 'hostel-student'}, 'study-timetable': {n for n in NICHES if NICHES[n]['group'] == 'students' and n != 'hostel-student'},
 'assignment-tracker': {'engineering-undergrad', 'bba-mba-student', 'ca-acca-student', 'hostel-student'}, 'gpa-calculator': {'engineering-undergrad', 'bba-mba-student'},
 'past-paper-log': {'school-student-matric', 'o-a-level-student', 'mdcat-aspirant', 'css-aspirant', 'ca-acca-student'}, 'lesson-plan': {'school-teacher', 'home-tuition-teacher', 'academy-coaching-centre-owner', 'montessori-preschool-teacher'},
 'family-calendar': HOMEY - {'eid-planner'}, 'utility-bill-tracker': HOMEY - {'eid-planner', 'new-parent'} | {'landlord-rental-owner', 'hostel-owner'}, 'home-maintenance': {'homemaker', 'joint-family-household', 'working-mother', 'landlord-rental-owner', 'hostel-owner', 'newlyweds', 'parent-of-school-kids'},
 'eid-planner': HOMEY - {'eid-planner', 'new-parent'}, 'ramadan-budget': {'ramadan-household', 'joint-family-household', 'homemaker', 'working-mother', 'parent-of-school-kids'}, 'iftar-sehri-planner': {'ramadan-household', 'homemaker', 'joint-family-household', 'working-mother', 'home-chef-tiffin-service'},
 'job-application-tracker': {'fresh-graduate', 'gulf-job-applicant', 'job-seeker'}, 'interview-prep': {'fresh-graduate', 'gulf-job-applicant', 'job-seeker'}, 'resume-sections': {'fresh-graduate', 'gulf-job-applicant', 'job-seeker'}, 'thirty-60-90': {'fresh-graduate', 'gulf-job-applicant', 'job-seeker'},
 'gulf-job-docs': {'gulf-job-applicant', 'electrician', 'ac-technician'}, 'clinic-daily-register': {'gp-family-clinic', 'dental-clinic', 'pharmacy-owner'}, 'client-progress-sheet': {'gym-owner', 'personal-trainer', 'yoga-instructor', 'cricket-academy-coach'},
 'session-package-tracker': {'personal-trainer', 'yoga-instructor', 'gym-owner', 'dental-clinic', 'home-tuition-teacher', 'beauty-parlour'}, 'workout-plan': {'gym-owner', 'personal-trainer', 'yoga-instructor', 'cricket-academy-coach', 'working-mother', 'hostel-student'},
 'meal-planner-week': HOMEY - {'eid-planner'} | {'hostel-student', 'gym-owner', 'personal-trainer'},
}
NOT = {'guest-list': {'florist', 'event-decorator', 'marquee-banquet-owner'}, 'wedding-checklist': {'corporate-event-organiser', 'birthday-party-planner'}, 'wedding-budget': {'corporate-event-organiser', 'birthday-party-planner'}, 'function-timeline': {'florist'},
       'opening-closing': {'ride-hailing-driver'}, 'handover-checklist': {'ride-hailing-driver'}, 'launch-checklist': {n for n in NICHES if NICHES[n]['group'] == 'students'}, 'feedback-form': {'nurse'}, 'lead-tracker': set(),
       'sop-template': set(), 'complaint-log': set(), 'analytics-log': OFFER_BAD, 'content-calendar-30': OFFER_BAD}
for _t in ('wedding-checklist','wedding-budget','guest-list','function-timeline','vendor-contact-sheet','event-run-sheet','decor-brief','booking-form-event'): NOT.setdefault(_t,set()).add('eid-planner')
HOME_G = {n for n in NICHES if NICHES[n]['group'] == 'home'} | {'couple-planning-wedding'}
for _t in ('analytics-log','complaint-log','content-calendar-30','feedback-form','season-peak-planner','sop-template','service-menu','client-intake-form','lead-tracker','daily-rate-card','post-idea-bank','caption-templates','pricing-factors','reels-script-planner','message-templates','handover-checklist','opening-closing','safety-walkthrough','daily-cash-book','stock-sheet','launch-checklist','maintenance-schedule'):
    NOT.setdefault(_t, set()).update(HOME_G)
for _t in ('wedding-checklist','wedding-budget','guest-list','function-timeline','vendor-contact-sheet','event-run-sheet','decor-brief','booking-form-event'):
    NOT.setdefault(_t, set()).update({'ramadan-household','new-parent','homemaker','eid-planner','working-mother','parent-of-school-kids'})
for _t in ('process-cheatsheet','weekly-planner','goal-90day','habit-30day','habit-web','pomodoro-timer'): NOT.setdefault(_t, set()).add('eid-planner')
for _t in ('caption-templates','post-idea-bank','reels-script-planner','content-calendar-30','analytics-log'): NOT.setdefault(_t, set()).add('ride-hailing-driver')
EV = {n for n in NICHES if NICHES[n]['group'] == 'events'} | {'couple-planning-wedding', 'joint-family-household', 'newlyweds'}
for _t in ('wedding-checklist','wedding-budget','guest-list','function-timeline','vendor-contact-sheet','event-run-sheet','decor-brief','booking-form-event'): ONLY[_t] = EV
KIDS = {'reward-chart', 'maths-drill', 'reading-log-kids', 'weekly-timetable-kids', 'homework-planner', 'kids-allowance'}
KID_OK = {n for n in NICHES if NICHES[n]['group'] in ('teachers', 'home')} - KIDS_BAD - {'eid-planner'}
def allowed(t, n):
    if t in ONLY and n not in ONLY[t]: return False
    if n in NOT.get(t, ()): return False
    if t in OFFER_TYPES and n in OFFER_BAD: return False
    if t in KIDS and n not in KID_OK: return False
    return True
def select(quota, used_pairs, seed_t=None, seed_n=None, spill=True, extra=None):
    valid = collections.defaultdict(list)
    for r in csv.DictReader(open(ST + '/valid_combos.csv')):
        t, n = r['type_id'], r['niche_id']
        if t in REG and n in NICHES and allowed(t, n) and (t, n) not in used_pairs: valid[t].append((n, r['fit']))
    for t_ in REG:
        for n_ in ONLY.get(t_, ()):
            if n_ in NICHES and (t_, n_) not in used_pairs and allowed(t_, n_) and all(n_ != x for x, _f in valid[t_]):
                valid[t_].append((n_, 'ok'))
                if extra is not None: extra.append((t_, n_))
    chosen = []; niche_use = collections.Counter(seed_n or {}); tcount = collections.Counter(seed_t or {}); short = {}
    bycat = collections.defaultdict(list)
    for t in REG: bycat[TYPES[t]['category']].append(t)
    def take(cat, want):
        got = 0; progress = True
        while got < want and progress:
            progress = False
            for t in sorted(bycat[cat], key=lambda t: tcount[t]):
                if got >= want: break
                if tcount[t] >= TYPES[t]['variant_cap']: continue
                cands = [(0 if f == 'strong' else 1, 0 if NICHES[n]['pakistan'] else 1, niche_use[n], n) for n, f in valid[t] if (t, n) not in {(a, b) for a, b in chosen} and niche_use[n] < 25]
                if not cands: continue
                n = min(cands)[3]; chosen.append((t, n)); niche_use[n] += 1; tcount[t] += 1; got += 1; progress = True
        return got
    for cat, q in quota.items():
        g = take(cat, q)
        if g < q: short[cat] = q - g
    spare = sum(short.values()) if spill else 0
    for cat in CAP['priority_rank']:
        if spare <= 0: break
        if cat in quota:
            g = take(cat, spare); spare -= g
    return chosen, short, spare

def slugify(t, n): return re.sub(r'[^a-z0-9]+', '-', f'{t}-{n}'.lower()).strip('-')
def build_one(out_root, t, nid):
    n = NICHES[nid]; ty = dict(TYPES[t]); kind, fn = REG[t]; nm_ = ty['name'] if not (t == 'function-timeline' and nid not in ('couple-planning-wedding', 'wedding-planner', 'newlyweds', 'joint-family-household', 'marquee-banquet-owner')) else 'Function Timeline'; ty['name'] = nm_; title = f"{nm_} for {n['aud']}"; slug = slugify(t, nid); d = f'{out_root}/{slug}'
    os.makedirs(d, exist_ok=True); res = fn(n); files = []
    if kind == 'xlsx':
        f = f'{d}/{slug}.xlsx'; engine.xlsx(f, title, n, res); files.append(f); content = json.dumps(res, sort_keys=True, default=str); feats = ['Working formulas that update as you type', 'Drop-downs and a summary where useful', 'Sample rows in grey italics to show how to fill it in'] ; fm = ['xlsx']
        if res.get('extra_sheets'): feats.append('Extra sheet(s): ' + ', '.join(s for s, _ in res['extra_sheets']))
        feats = [f"Columns written for {n['aud'].lower()}: " + ', '.join(c[0] for c in res['cols'][:6])] + feats
    elif kind == 'doc':
        blocks, land, feats = res; tips_ = n['tips'] + engine.GROUP_TIPS.get(n['group'], []); blocks = [bl for bl in blocks if not (bl[0] == 'note' and n['tips'][0] in bl[1])] + [('h', 'Tips for your work'), ('bullets', tips_)]; fm = [x for x in ty['formats'] if x in ('docx', 'pdf')] or ['pdf']
        if 'docx' in fm: f = f'{d}/{slug}.docx'; engine.docx(f, title, n, blocks, land); files.append(f)
        if 'pdf' in fm: f = f'{d}/{slug}.pdf'; engine.pdf(f, title, n, blocks, land); files.append(f)
        content = json.dumps(blocks, sort_keys=True)
    else:
        body, js, feats = res; f = f'{d}/{slug}.html'; engine.html(f, title, n, body, js); files.append(f); content = body + js; fm = ['html']
    ty['formats_built'] = fm; ty['id'] = t; engine.cover(f'{d}/cover.png', title, n, ty, fm); engine.readme(f'{d}/README.md', title, n, ty, files, feats)
    return dict(slug=slug, title=title, type_id=t, niche_id=nid, category=ty['category'], niche=n['name'], group=n['group'], format='+'.join(fm), price_rs=ty['price_rs'], price_usd=round(ty['price_rs'] / 280, 2),
                content_hash=hashlib.sha1((content + nid).encode()).hexdigest()[:16], pakistan=int(n['pakistan']))

# ---------------- batch-2 rules (new types / new niches) ----------------
G = lambda *gs: {n for n in NICHES if NICHES[n]['group'] in gs}
PRODUCT = {'kiryana-general-store', 'instagram-clothing-seller', 'stationery-book-shop', 'hardware-shop', 'jewellery-seller', 'mobile-accessories-shop', 'perfume-attar-seller', 'fabric-cloth-merchant', 'home-baker', 'bakery-owner', 'mithai-sweets-shop', 'frozen-food-seller', 'takeaway-karahi-biryani', 'chai-juice-stall', 'florist', 'pharmacy-owner', 'tailor'}
SVC = {'beauty-parlour', 'barber-shop', 'makeup-artist', 'mehndi-artist', 'gym-owner', 'laundry-dry-cleaner', 'car-wash', 'pet-groomer', 'home-cleaning-service', 'printing-photocopy-shop'}
STU = G('students') - {'hostel-student', 'scholarship-applicant'}
CAREER = G('career'); TRADES = {'electrician', 'mobile-repair-shop', 'ac-technician', 'plumber', 'carpenter', 'auto-workshop', 'solar-installer', 'painter-contractor'}
ONLY.update({
 'invoice-simple': (PRODUCT | SVC | TRADES | {'graphic-designer', 'web-developer', 'video-editor', 'content-writer', 'bookkeeper-accountant', 'virtual-assistant', 'social-media-manager', 'photographer', 'caterer', 'event-decorator', 'travel-agent', 'courier-agent', 'packers-and-movers', 'home-chef-tiffin-service', 'restaurant-owner', 'cafe-owner', 'construction-contractor', 'dj-sound-hire', 'online-course-instructor'}) - {'online-course-instructor', 'restaurant-owner'},
 'quotation-estimate': TRADES | {'construction-contractor', 'event-decorator', 'caterer', 'dj-sound-hire', 'packers-and-movers', 'graphic-designer', 'web-developer', 'video-editor', 'photographer', 'home-cleaning-service', 'tailor', 'real-estate-agent', 'wedding-planner', 'marquee-banquet-owner', 'interior? '} - {'interior? '},
 'order-tracker': PRODUCT - {'kiryana-general-store', 'pharmacy-owner', 'chai-juice-stall', 'hardware-shop'},
 'cod-reconciliation': {'instagram-clothing-seller', 'perfume-attar-seller', 'jewellery-seller', 'mobile-accessories-shop', 'fabric-cloth-merchant', 'frozen-food-seller', 'daraz-seller', 'stationery-book-shop'},
 'customer-database': PRODUCT | SVC | {'dental-clinic', 'tailor'}, 'weekly-sales-summary': PRODUCT | SVC | {'cafe-owner', 'restaurant-owner'},
 'returns-log': {'instagram-clothing-seller', 'jewellery-seller', 'mobile-accessories-shop', 'perfume-attar-seller', 'fabric-cloth-merchant', 'stationery-book-shop', 'hardware-shop'},
 'sales-log-commission': {'real-estate-agent', 'property-dealer', 'travel-agent', 'mobile-accessories-shop', 'fabric-cloth-merchant', 'solar-installer', 'jewellery-seller', 'car-rental-owner', 'auto-workshop', 'hardware-shop'},
 'staff-leave-tracker': {'gym-owner', 'bakery-owner', 'restaurant-owner', 'cafe-owner', 'beauty-parlour', 'hardware-shop', 'academy-coaching-centre-owner', 'laundry-dry-cleaner', 'car-wash', 'guest-house-hotel', 'dental-clinic', 'gp-family-clinic', 'mithai-sweets-shop'},
 'job-card': TRADES | {'tailor', 'laundry-dry-cleaner', 'printing-photocopy-shop', 'car-wash'}, 'tenant-record': {'landlord-rental-owner', 'hostel-owner', 'real-estate-agent', 'property-dealer'},
 'rent-receipt': {'landlord-rental-owner', 'hostel-owner', 'real-estate-agent', 'property-dealer'}, 'occupancy-sheet': {'hostel-owner', 'guest-house-hotel', 'landlord-rental-owner'},
 'committee-tracker': {'homemaker', 'working-mother', 'joint-family-household', 'kiryana-general-store', 'tailor', 'school-teacher', 'home-tuition-teacher', 'hostel-student', 'beauty-parlour'},
 'household-budget': (HOMEY - {'eid-planner'}) | {'gulf-expat-sending-money-home'}, 'remittance-tracker': {'gulf-expat-sending-money-home', 'gulf-job-applicant'},
 'emergency-contacts': HOMEY | {'pet-owner', 'umrah-hajj-traveller', 'hostel-student', 'landlord-rental-owner'}, 'pet-care-log': {'pet-owner'},
 'syllabus-tracker': STU, 'scholarship-tracker': {'scholarship-applicant', 'fresh-graduate', 'engineering-undergrad', 'bba-mba-student', 'computer-science-student', 'law-student'}, 'mistake-notebook': STU, 'flashcard-sheet': STU,
 'skills-inventory': CAREER | {'computer-science-student', 'graphic-designer', 'virtual-assistant', 'web-developer', 'content-writer', 'video-editor', 'bookkeeper-accountant', 'social-media-manager'}, 'cover-letter-frame': CAREER,
 'networking-tracker': CAREER | {'graphic-designer', 'web-developer', 'virtual-assistant', 'social-media-manager'}, 'salary-negotiation-prep': CAREER - {'government-job-aspirant', 'intern'}, 'govt-job-prep': {'government-job-aspirant', 'fresh-graduate', 'css-aspirant', 'job-seeker'},
 'seating-plan': {'wedding-planner', 'couple-planning-wedding', 'marquee-banquet-owner', 'birthday-party-planner', 'joint-family-household', 'newlyweds', 'corporate-event-organiser'},
 'gift-register': {'couple-planning-wedding', 'joint-family-household', 'newlyweds', 'wedding-planner', 'eid-planner', 'birthday-party-planner'},
 'catering-quantity': {'caterer', 'marquee-banquet-owner', 'wedding-planner', 'couple-planning-wedding', 'birthday-party-planner', 'home-chef-tiffin-service', 'mithai-sweets-shop'},
 'party-planner': {'birthday-party-planner', 'parent-of-school-kids', 'working-mother', 'joint-family-household', 'homemaker', 'event-decorator'},
 'bridal-appointment-sheet': {'makeup-artist', 'mehndi-artist', 'beauty-parlour', 'tailor', 'photographer', 'florist', 'event-decorator', 'jewellery-seller'},
 'hashtag-sheet': PRODUCT | SVC | {'instagram-creator', 'photographer', 'blogger'}, 'brand-guide-1page': PRODUCT | SVC | {'instagram-creator', 'photographer', 'graphic-designer', 'bakery-owner'},
 'collab-tracker': {'instagram-creator', 'photographer', 'blogger', 'podcaster', 'makeup-artist', 'mehndi-artist', 'home-baker'}, 'launch-content-plan': PRODUCT | SVC | {'instagram-creator', 'photographer', 'blogger', 'podcaster', 'web-developer'},
})
for _t, _add in {'stock-sheet': PRODUCT, 'udhaar-ledger': PRODUCT | {'laundry-dry-cleaner', 'printing-photocopy-shop', 'car-wash'}, 'exam-revision-tracker': STU, 'study-timetable': STU, 'past-paper-log': {'ielts-candidate'}, 'assignment-tracker': {'law-student', 'nursing-student', 'computer-science-student'},
                 'membership-tracker': {'football-coach', 'dietitian-nutritionist', 'physiotherapist', 'laundry-dry-cleaner'}, 'attendance-register': {'football-coach'}, 'class-fee-tracker': {'football-coach', 'dietitian-nutritionist'},
                 'interview-prep': CAREER, 'resume-sections': CAREER, 'thirty-60-90': CAREER, 'job-application-tracker': CAREER, 'gulf-job-docs': {'plumber', 'carpenter'}, 'clinic-daily-register': {'physiotherapist', 'veterinarian'},
                 'client-progress-sheet': {'dietitian-nutritionist', 'physiotherapist', 'football-coach'}, 'session-package-tracker': {'physiotherapist', 'dietitian-nutritionist', 'makeup-artist'},
                 'appointment-day-planner': {'physiotherapist', 'veterinarian', 'makeup-artist', 'mehndi-artist', 'pet-groomer', 'dietitian-nutritionist'}}.items():
    ONLY[_t] = set(ONLY.get(_t, set())) | _add
for _t in ('wedding-checklist', 'wedding-budget', 'guest-list', 'function-timeline', 'vendor-contact-sheet', 'event-run-sheet', 'decor-brief', 'booking-form-event'): ONLY[_t] = EV | {'dj-sound-hire'}
for _t in ('stock-sheet', 'udhaar-ledger', 'daily-cash-book', 'weekly-sales-summary', 'customer-database', 'lead-tracker', 'sales-log-commission'): NOT.setdefault(_t, set()).update(HOME_G)

TRANS = G('transport')
for _t in ('wedding-budget', 'wedding-checklist', 'guest-list', 'decor-brief'): ONLY[_t] = ONLY[_t] - {'dj-sound-hire'}
for _t in ('caption-templates', 'post-idea-bank', 'reels-script-planner', 'content-calendar-30', 'analytics-log', 'hashtag-sheet', 'brand-guide-1page', 'launch-content-plan', 'feedback-form', 'pricing-factors', 'opening-closing', 'handover-checklist', 'weekly-sales-summary', 'customer-database'): NOT.setdefault(_t, set()).update(TRANS)
ONLY['analytics-log'] = PRODUCT | SVC | {'instagram-creator', 'photographer', 'blogger', 'podcaster', 'graphic-designer', 'social-media-manager', 'bakery-owner'}
ONLY['maintenance-schedule'] = G('trades', 'food', 'fitness', 'property', 'transport') | {'laundry-dry-cleaner', 'car-wash', 'printing-photocopy-shop', 'home-cleaning-service', 'beauty-parlour', 'barber-shop'}
for _t in ('exam-revision-tracker', 'study-timetable', 'syllabus-tracker', 'mistake-notebook', 'flashcard-sheet'): ONLY[_t] = ONLY[_t] - {'scholarship-applicant'}
ONLY['emergency-contacts'] = ONLY['emergency-contacts'] - {'eid-planner'}; ONLY['session-package-tracker'] = ONLY['session-package-tracker'] - {'makeup-artist'}
WEAK = {'opening-closing': {'property-dealer', 'daraz-seller'}, 'complaint-log': {'rickshaw-driver', 'truck-transport-owner'}, 'season-peak-planner': {'delivery-rider'}, 'habit-web': {'school-van-driver'}, 'launch-checklist': {'courier-agent', 'makeup-artist'},
        'daily-cleaning-log': {'courier-agent', 'mehndi-artist'}, 'weekly-planner': {'umrah-hajj-traveller'}, 'process-cheatsheet': {'truck-transport-owner', 'gulf-expat-sending-money-home'}, 'habit-30day': {'gulf-expat-sending-money-home'}, 'goal-progress': {'truck-transport-owner'},
        'safety-walkthrough': {'printing-photocopy-shop'}, 'goal-90day': {'rickshaw-driver'}}
for _t, _v in WEAK.items(): NOT.setdefault(_t, set()).update(_v)
BATCH2 = {'Sales and Customer': 38, 'Business Templates and Forms': 28, 'Operations and Inventory': 15, 'Events and Weddings': 32, 'Study and Education': 33, 'Career and Resume': 28, 'Content and Social Media': 26, 'Home and Family': 30,
          'Budget and Finance': 28, 'Checklists': 10, 'Health Fitness and Meal': 8, 'Printables for Kids': 8, 'Cheat Sheets and Quick References': 8, 'Planners': 5, 'Trackers': 3}

exec(open(HERE + '/rules3.py', encoding='utf-8').read())
if __name__ == '__main__':
    OUT = HERE + '/../out'
    if sys.argv[1] == 'upgrade':     # re-generate a sample of batch-1 products (same slugs) with the v2 engine
        want = ['stock-sheet', 'udhaar-ledger', 'daily-cash-book', 'lead-tracker', 'class-fee-tracker', 'membership-tracker', 'service-menu', 'daily-rate-card', 'client-intake-form', 'message-templates', 'wedding-budget', 'guest-list', 'vendor-contact-sheet',
                'function-timeline', 'event-run-sheet', 'exam-revision-tracker', 'assignment-tracker', 'past-paper-log', 'job-application-tracker', 'interview-prep', 'content-calendar-30', 'caption-templates', 'eid-planner', 'ramadan-budget', 'utility-bill-tracker',
                'monthly-budget', 'complaint-log', 'season-peak-planner', 'attendance-register', 'maintenance-schedule']
        old = list(csv.DictReader(open(OUT + '/BATCH-01/MANIFEST.csv'))); pick = []
        for t in want:
            r = [x for x in old if x['type_id'] == t]
            if r: pick.append(r[len(pick) % len(r)])
        out = OUT + '/BATCH-01-v2'; shutil.rmtree(out, ignore_errors=True); os.makedirs(out); rows = []
        for r in pick: rows.append(build_one(out, r['type_id'], r['niche_id']))
        with open(out + '/MANIFEST.csv', 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
        with open(out + '/UPGRADED.csv', 'w', newline='') as f:
            w = csv.writer(f); w.writerow(['slug', 'title', 'what_changed']); [w.writerow([r['slug'], r['title'], 'v2: new category cover with icon; as-of date cell instead of silent TODAY(); 8+ sample rows; 5 tips; dropdown + number validation; colour flags; A4 print setup + footer']) for r in rows]
        print('upgraded', len(rows)); sys.exit()
    bn = int(sys.argv[1]); out = f'{OUT}/BATCH-{bn:02d}'; quota = {2: BATCH2, 3: BATCH3}.get(bn) or CAP['batch_quotas_300_each'][f'batch{bn}']
    prev = set(); st = collections.Counter(); sn = collections.Counter()
    for f in sorted(os.listdir(OUT)) if os.path.isdir(OUT) else []:
        m = f'{OUT}/{f}/MANIFEST.csv'
        if f.startswith('BATCH-') and f != f'BATCH-{bn:02d}' and not f.endswith('-v2') and os.path.exists(m):
            for r in csv.DictReader(open(m)): prev.add((r['type_id'], r['niche_id'])); st[r['type_id']] += 1; sn[r['niche_id']] += 1
    extra_used = []; chosen, short, spare = select(quota, prev, st, sn, spill=(bn == 2), extra=extra_used)
    ex_path = ST + '/extra_valid_combos.csv'; old_ex = set(tuple(r) for r in csv.reader(open(ex_path))) if os.path.exists(ex_path) else set(); cs_ = set(chosen); keep = {(a, b_) for a, b_ in extra_used if (a, b_) in cs_}
    if '--dry' not in sys.argv:
        with open(ex_path, 'w', newline='') as f_:
            w_ = csv.writer(f_)
            for r_ in sorted(old_ex | keep): w_.writerow(r_)
    lim = int(sys.argv[sys.argv.index('--limit') + 1]) if '--limit' in sys.argv else None
    if lim: chosen = chosen[:lim]
    print('selected', len(chosen), 'short', short, 'unfilled', spare)
    if '--dry' in sys.argv:
        for t, n in chosen: print(t, n)
        sys.exit()
    shutil.rmtree(out, ignore_errors=True); os.makedirs(out); rows = []
    for k, (t, n) in enumerate(chosen):
        try: rows.append(build_one(out, t, n))
        except Exception as e: print('FAIL', t, n, repr(e)); raise
        if k % 50 == 0: print(k, flush=True)
    with open(out + '/MANIFEST.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print('built', len(rows))
