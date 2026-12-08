#!/usr/bin/env python3
"""Usage: python3 -I build_batch.py BATCH_NO [quota_json_key] [--limit N] [--only slugfile]
Selects (type,niche) combos from STRATEGY, builds products into ../out/BATCH-NN/<slug>/, writes MANIFEST.csv."""
import os, sys, csv, json, hashlib, shutil, collections, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine
from t4 import REG
HERE = os.path.dirname(os.path.abspath(__file__)); ST = HERE + '/../STRATEGY'
NICHES = engine.load_niches()
tax = json.load(open(ST + '/taxonomy.json')); TYPES = {t['id']: t for c in tax['categories'] for t in c['types']}
CAP = json.load(open(ST + '/capacity.json'))
OFFER_BAD = {'upwork-freelancer', 'fiverr-seller', 'youtuber', 'etsy-seller', 'daraz-seller', 'nurse', 'online-course-instructor', 'restaurant-owner'}
OFFER_TYPES = {'service-menu', 'daily-rate-card', 'client-intake-form', 'decor-brief', 'booking-form-event', 'lead-tracker', 'caption-templates', 'post-idea-bank', 'message-templates', 'reels-script-planner', 'feedback-form', 'content-calendar-30'}
KIDS_BAD = {'online-course-instructor', 'newlyweds', 'eid-planner', 'new-parent'}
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
def select(quota, used_pairs):
    valid = collections.defaultdict(list)
    for r in csv.DictReader(open(ST + '/valid_combos.csv')):
        t, n = r['type_id'], r['niche_id']
        if t in REG and n in NICHES and allowed(t, n) and (t, n) not in used_pairs: valid[t].append((n, r['fit']))
    chosen = []; niche_use = collections.Counter(); tcount = collections.Counter(); short = {}
    bycat = collections.defaultdict(list)
    for t in REG: bycat[TYPES[t]['category']].append(t)
    def take(cat, want):
        got = 0; progress = True
        while got < want and progress:
            progress = False
            for t in sorted(bycat[cat], key=lambda t: tcount[t]):
                if got >= want: break
                if tcount[t] >= TYPES[t]['variant_cap']: continue
                cands = [(0 if f == 'strong' else 1, 0 if NICHES[n]['pakistan'] else 1, niche_use[n], n) for n, f in valid[t] if (t, n) not in {(a, b) for a, b in chosen}]
                if not cands: continue
                n = min(cands)[3]; chosen.append((t, n)); niche_use[n] += 1; tcount[t] += 1; got += 1; progress = True
        return got
    for cat, q in quota.items():
        g = take(cat, q)
        if g < q: short[cat] = q - g
    spare = sum(short.values())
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
        blocks, land, feats = res; fm = [x for x in ty['formats'] if x in ('docx', 'pdf')] or ['pdf']
        if 'docx' in fm: f = f'{d}/{slug}.docx'; engine.docx(f, title, n, blocks, land); files.append(f)
        if 'pdf' in fm: f = f'{d}/{slug}.pdf'; engine.pdf(f, title, n, blocks, land); files.append(f)
        content = json.dumps(blocks, sort_keys=True)
    else:
        body, js, feats = res; f = f'{d}/{slug}.html'; engine.html(f, title, n, body, js); files.append(f); content = body + js; fm = ['html']
    ty['formats_built'] = fm; engine.cover(f'{d}/cover.png', title, n, ty, fm); engine.readme(f'{d}/README.md', title, n, ty, files, feats)
    return dict(slug=slug, title=title, type_id=t, niche_id=nid, category=ty['category'], niche=n['name'], group=n['group'], format='+'.join(fm), price_rs=ty['price_rs'], price_usd=round(ty['price_rs'] / 280, 2),
                content_hash=hashlib.sha1((content + nid).encode()).hexdigest()[:16], pakistan=int(n['pakistan']))
if __name__ == '__main__':
    bn = int(sys.argv[1]); out = f'{HERE}/../out/BATCH-{bn:02d}'; quota = CAP['batch_quotas_300_each'][f'batch{bn}']
    prev = set()
    for f in sorted(os.listdir(HERE + '/../out')) if os.path.isdir(HERE + '/../out') else []:
        m = f'{HERE}/../out/{f}/MANIFEST.csv'
        if f != f'BATCH-{bn:02d}' and os.path.exists(m): prev |= {(r['type_id'], r['niche_id']) for r in csv.DictReader(open(m))}
    chosen, short, spare = select(quota, prev)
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
