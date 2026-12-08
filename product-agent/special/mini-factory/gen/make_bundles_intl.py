#!/usr/bin/env python3
"""Usage: python3 -I make_bundles_intl.py -> out/INTL-BUNDLES-01/ (USD 12.99-34.99, <=3 bundles per product, collage covers, START-HERE, README, MANIFEST, BUNDLE-MAP, LISTING-COPY)."""
import os, sys, csv, glob, shutil, re, hashlib, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import intl_core as I, engine
OUT = I.OUT; NI = I.NICHES; TY = I.TYPES
prods = []
for b in sorted(f for f in os.listdir(OUT) if f.startswith('INTL-BATCH-') and not f.endswith('.zip')):
    for r in csv.DictReader(open(f'{OUT}/{b}/MANIFEST.csv')): r['dir'] = f'{OUT}/{b}/{r["slug"]}'; r['price_usd'] = float(r['price_usd']); prods.append(r)
def G(*gs): return {i for i, n in NI.items() if n['group'] in gs}
S = lambda s: set(s.split())
CL = [
 ('online-sellers', 'Online Seller Toolkit', 'Online Sellers (Etsy, Shopify, Amazon, eBay)', '#C2410C', G('i-sellers') | S('farmers-market-vendor home-baker-cottage')),
 ('freelancer-business', 'Freelancer Business Toolkit', 'Freelancers and Remote Workers', '#0F766E', G('i-remote')),
 ('real-estate-landlords', 'Landlord and Property Pro Toolkit', 'Landlords, Property Managers and Agents', '#475569', G('i-property')),
 ('trades-home-services', 'Trades and Home Services Toolkit', 'Contractors and Home Service Businesses', '#B45309', G('i-trades')),
 ('food-business', 'Food Business Toolkit', 'Food Trucks, Cafes, Bakers and Caterers', '#DC2626', G('i-food')),
 ('health-professionals', 'Health Professional Toolkit', 'Nurses, Therapists and Clinic Staff', '#0891B2', G('i-health')),
 ('fitness-studios', 'Fitness and Studio Owner Toolkit', 'Trainers, Coaches and Studio Owners', '#EA580C', G('i-fitness')),
 ('creator-business', 'Creator Business Toolkit', 'Photographers, Podcasters, Authors and Creators', '#DB2777', G('i-creative')),
 ('events-planners', 'Event and Wedding Planner Toolkit', 'Event Planners, Couples and Hosts', '#BE185D', G('i-events')),
 ('community-orgs', 'Community Organisation Toolkit', 'Nonprofits, Church Groups, PTAs and HOAs', '#0D9488', G('i-community')),
 ('service-professionals', 'Service Professional Toolkit', 'Pet, Childcare, Notary, Tax and Design Pros', '#7C3AED', G('i-services')),
 ('students-college', 'College and Grad Student Toolkit', 'College, Grad and Professional-Exam Students', '#2563EB', S('college-student-us grad-student-researcher international-student-us nursing-student-us medical-student-us law-student-us accounting-student-cpa certification-exam-student language-learner college-professor-adjunct') | G('i-education')),
 ('job-search', 'Job Search and Career Toolkit', 'Job Seekers and Career Changers', '#4F46E5', G('i-career') | S('new-grad-job-seeker')),
 ('moving-relocation', 'Moving and Relocation Toolkit', 'People Moving, Expats and Military Families', '#CA8A04', S('relocation-mover military-spouse expat-professional first-time-home-buyer international-student-us moving-company')),
 ('family-home-money', 'Family Home and Money Toolkit', 'Busy Families and Households', '#CA8A04', S('stay-at-home-parent new-parent-baby homeschool-parent back-to-school-parent thanksgiving-holiday-host birthday-party-parent homeowner-maintenance car-buyer-owner first-time-home-buyer seniors-retiree')),
 ('caregiver-pack', 'Caregiver and Childcare Toolkit', 'Caregivers, Nannies and Childcare Providers', '#0E7490', S('senior-caregiver-family cna-caregiver nanny-babysitter daycare-owner-us new-parent-baby seniors-retiree stay-at-home-parent')),
 ('adhd-focus', 'ADHD-Friendly Focus and Reset Toolkit', 'People Who Need Simple Planning', '#4D7C0F', S('adhd-friendly-planner college-student-us grad-student-researcher side-hustler remote-job-seeker stay-at-home-parent freelance-writer virtual-assistant project-manager executive-assistant')),
 ('side-hustle-money', 'Side Hustle Money Toolkit', 'Side Hustlers and Gig Workers', '#16A34A', S('side-hustler gig-driver-delivery etsy-seller dropshipper print-on-demand-seller handyman-service personal-trainer-us dog-walker-sitter freelance-writer virtual-assistant musician-gigging affiliate-blogger')),
]
ORDER = ['Business Templates and Forms', 'Planners', 'Checklists', 'Events and Weddings', 'Career and Resume', 'Study and Education', 'Home and Family', 'Sales and Customer', 'Operations and Inventory', 'Health Fitness and Meal', 'Content and Social Media', 'Trackers', 'Budget and Finance']
use = collections.Counter(); out = f'{OUT}/INTL-BUNDLES-01'; shutil.rmtree(out, ignore_errors=True); os.makedirs(out); man = []; mp = []
def groups():
    for key, title, aud, color, nic in CL:
        for vol in (1, 2):
            cand = [r for r in prods if r['niche_id'] in nic and use[r['slug']] < 3 and r['slug'] not in taken]; byt = {}
            for r in sorted(cand, key=lambda r: (use[r['slug']], -r['price_usd'], r['slug'])): byt.setdefault(r['type_id'], r)
            ranked = sorted(byt.values(), key=lambda r: -r['price_usd']); mem = []; tot = 0
            for r in ranked:
                if len(mem) >= 12 or tot + r['price_usd'] > 58: continue
                mem.append(r); tot += r['price_usd']
            tot = round(tot, 2)
            if len(mem) < 6 or tot < 20: print('SKIP', key, vol, len(mem), tot); break
            for r in mem: taken.add(r['slug'])
            yield (key + ('' if vol == 1 else '-vol2'), title + ('' if vol == 1 else ' Vol. 2'), aud, color, mem, tot)
taken = set()
for key, title, aud, color, mem, tot in groups():
    price = min(34.99, max(12.99, round(tot * 0.6) - 0.01)); ratio = price / tot
    if ratio > 0.70: print('ratio high', key, tot, price)
    for r in mem: use[r['slug']] += 1
    mem = sorted(mem, key=lambda r: (ORDER.index(r['category']), -r['price_usd'])); slug = 'intl-bundle-' + key; d = f'{out}/{slug}'; os.makedirs(d); covers = []
    for i, r in enumerate(mem, 1):
        sub = f'{d}/{i:02d}-' + re.sub(r'[^A-Za-z0-9]+', '-', TY[r['type_id']]['name']).strip('-'); os.makedirs(sub)
        for f in sorted(glob.glob(r['dir'] + '/*')):
            if os.path.splitext(f)[1] in ('.xlsx', '.docx', '.pdf'): shutil.copy(f, sub)
        covers.append(r['dir'] + '/cover.png'); mp.append(dict(bundle_slug=slug, order=i, member_slug=r['slug'], member_title=r['title'], type_id=r['type_id'], niche_id=r['niche_id'], single_price_usd=r['price_usd']))
    engine.bundle_collage_cover(f'{d}/cover.png', title, aud, color, len(mem), covers)
    rs = int(round(price * 280 / 10.0)) * 10
    L = [f'# {title}', '', f'{len(mem)} ready-to-use spreadsheets and printables for {aud.lower()}, chosen because they belong together. Open the numbered folders in order; every file already has a worked example and tips to delete and replace.', f'Bought one by one these files cost about ${tot:.2f}; this bundle is about {int(round(ratio * 100))} percent of that.', '', '## What is inside']
    for i, r in enumerate(mem, 1): L.append(f"{i}. {r['title']} - {TY[r['type_id']]['function'][0].upper() + TY[r['type_id']]['function'][1:]}")
    L += ['', '## Who it is for', f'{aud} who want a practical, connected set of sheets and forms instead of building them one by one.', '', '## Good to know', 'Examples, names and amounts are invented and shown in US dollars; use any currency. Spreadsheets work in Excel, Google Sheets and LibreOffice without macros. Printables come in US Letter and A4. Planning and record-keeping aids, not professional, legal, medical, financial or tax advice; no results are promised.', '', f'Price: Rs {rs} (USD {price:.2f})']
    open(f'{d}/README.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    SH = [f'# START HERE: {title}', '', f'{len(mem)} files in {len(mem)} numbered folders. Suggested order: the folder numbers.', '']
    for i, r in enumerate(mem, 1):
        fs = [os.path.basename(f) for f in sorted(glob.glob(f'{d}/{i:02d}-*/*'))]; SH.append(f"{i}. Folder {i:02d} - {r['title']} ({', '.join(fs)}).")
    SH += ['', '## Tips for the first week', '- Spreadsheets: read the "Start here" sheet, then replace the sample rows with your own.', '- Printables: use the US Letter or A4 PDF, or edit the Word file.', '- Start with the first three folders and use them for a week.', '', 'Examples are invented. Nothing here is professional advice.']
    open(f'{d}/START-HERE.md', 'w', encoding='utf-8').write('\n'.join(SH) + '\n')
    man.append(dict(slug=slug, title=title, type_id='bundle', niche_id=key, category='Bundle', niche=aud, group='intl-bundle', format='xlsx+docx+pdf', price_rs=rs, price_usd=round(price, 2), files_count=len(mem), individual_sum_usd=tot, price_ratio=round(ratio, 2)))
with open(out + '/MANIFEST.csv', 'w', newline='') as f: w = csv.DictWriter(f, fieldnames=list(man[0])); w.writeheader(); w.writerows(man)
with open(out + '/BUNDLE-MAP.csv', 'w', newline='') as f: w = csv.DictWriter(f, fieldnames=list(mp[0])); w.writeheader(); w.writerows(mp)
with open(out + '/LISTING-COPY.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['slug', 'listing_title', 'short_description', 'tags', 'price_usd', 'price_rs'])
    for m in man:
        w.writerow([m['slug'], f"{m['title']} | {m['files_count']} Templates | Excel, Google Sheets & Printable PDF", f"{m['files_count']} connected spreadsheets and printables for {m['niche'].lower()}; worked examples and usage guides included. About {int(round(m['price_ratio'] * 100))}% of the single-item price.", 'bundle;value pack;excel template;google sheets template;printable pdf;small business;instant download;digital download;usd', m['price_usd'], m['price_rs']])
print(len(man), 'bundles; max reuse', max(use.values()), 'products used', len(use), [(m['slug'], m['files_count'], m['price_usd'], m['individual_sum_usd']) for m in man])
