# Lane B S3 packaging (2026-12-03). Run from repo root: python3 product-agent/daily/2026-12-03/lane-B/tests/package_s3.py
import os, json, shutil, subprocess, glob
R = 'product-agent'; L = R + '/daily/2026-12-03/lane-B'; P = L + '/products'
plan = {x['id']: x for x in json.load(open(L + '/plan.json'))['products']}
def slug(n):
    import re; return re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', n.lower())).strip('-')
def price(x): return 'Price: Rs {:,} PKR (about ${} USD)'.format(x['price_pkr'], x['price_usd'])
def brief(x, main):
    return '# Brief: %s\n\nID: %s | Niche: %s | Type: %s\n\nUnique concept: %s\n\nPersona: %s\n\nPain points: %s\n\nPitch points: %s\n\n%s\n\nMain file: %s\n' % (x['name'], x['id'], x['niche'], x['type'], x['unique_concept'], x['persona'], x['pain_points'], x['pitch_points'], price(x), main)
def cover(d, title, sub, bullets, acc, foot):
    subprocess.check_call(['python3', R + '/tools/covers/cover.py', d + '/cover.png', title, sub, bullets, acc, foot])
def w(path, s): open(path, 'w').write(s)
items = {
 'd20261203-B06': dict(main='Walker-Incident-and-Emergency-Pack.docx', title='Walker Incident and Emergency Pack', sub='Calm checklists and forms for dog walkers and sitters', bullets='Emergency card and incident report|Bite, fight and lost-dog checklists|Vet authorization and client letter', acc='#1f6f5c', foot='Admin templates only. Not legal, veterinary or insurance advice.',
   readme="""# Walker Incident and Emergency Pack

A Word pack for dog walkers and pet sitters, so there is a calm procedure and a clean written record when something goes wrong on a walk or a stay.

**What you get (8 pages, editable in Word, fillable tables and blank lines)**
- One-page walker emergency card to print and keep in your bag
- Incident report: who, which dog, where, when, what happened, witnesses, photos, injuries, vet seen
- Dog bite and dog fight steps (separate safely, do not reach in with your hands, get care, exchange details, report where local rules require it)
- Lost or escaped dog checklist with a call log
- Client vet authorization and emergency contact form
- Client incident notification letter with bracketed fields
- Follow-up log and a disclaimer page

**Who it is for:** Solo dog walkers, sitters and small walking businesses.

**Notes**
- Administrative templates and general checklists only. Not legal, veterinary, medical or insurance advice. Reporting rules differ by place: check your local rules and your insurance policy.
- Works in Word, LibreOffice and Google Docs (upload the file).

""" + price(plan['d20261203-B06']) + "\n",
   qa="""# QA: Walker Incident and Emergency Pack

Tested:
- Built with python-docx; reopened with python-docx without errors
- Converted to PDF with LibreOffice headless: 8 pages, forms did not overflow, one page checked visually (incident report table)
- Searched the text for TODO, TBD, lorem, XXX, undefined: none found
- Every section of the spec is present: emergency card, incident report, bite/fight steps, lost dog checklist, vet authorization form, client letter, follow-up log, disclaimer

NOT tested:
- Microsoft Word itself, Google Docs import, printing on paper
- Legal or insurer review: content is general guidance only and is marked as such

Generator: tools/docs/d20261203_laneb_s3.py
Deviation from spec: none

State: pass
"""),
 'd20261203-B08': dict(main='Behavior-Consult-Intake-and-Session-Notes-Pack.docx', title='Behavior Consult Intake and Session Notes Pack', sub='From first call to 4-week follow-up for dog trainers', bullets='Intake and safety screen with referral note|Session notes and owner summary|4-week follow-up and referral letter', acc='#5b4b8a', foot='Trainer admin templates. Not veterinary diagnosis.',
   readme="""# Behavior Consult Intake and Session Notes Pack

One Word pack that takes a behavior consult from the first call to the follow-up: a detailed intake questionnaire, a safety screen, session notes, an owner summary you can send the same day, a 4-week check-in and a blank referral letter.

**What you get (8 pages, editable in Word, plain fillable tables)**
- Intake questionnaire: owner, dog, source, triggers and distance, body language, bite or fight history, health and medication, vet informed, home setup, goals
- Safety screen with a referral note: if pain, a sudden change or aggression is present, refer to the vet or a veterinary behaviorist
- Session notes template with a 1 to 5 dog response scale and homework with reps
- Owner summary one-pager
- 4-week follow-up check-in
- Referral letter (blank)

**Who it is for:** Dog trainers and behavior consultants.

**Notes**
- Trainer admin templates. Not veterinary diagnosis or treatment advice.
- Works in Word, LibreOffice and Google Docs (upload the file).

""" + price(plan['d20261203-B08']) + "\n",
   qa="""# QA: Behavior Consult Intake and Session Notes Pack

Tested:
- Built with python-docx; reopened with python-docx without errors
- Converted to PDF with LibreOffice headless: 8 pages
- Searched the text for TODO, TBD, lorem, XXX, undefined: none found
- All six spec parts present: intake, safety screen with vet referral wording, session notes, owner summary, 4-week follow-up, referral letter

NOT tested:
- Microsoft Word itself, Google Docs import, printing on paper
- Review by a veterinary behaviorist: the pack is an admin template and says so

Generator: tools/docs/d20261203_laneb_s3.py
Deviation from spec: none

State: pass
"""),
 'd20261203-B10': dict(main='Training-Agreement-and-Refund-Policy-Pack.docx', title='Training Agreement and Refund Policy Pack', sub='Plain-language agreements for dog trainers', bullets='Private, group and board-and-train terms|Tiered refund table and trainer-cancels clause|Risk acknowledgement, photo release, log', acc='#8a5a1c', foot='Starting templates. Have a local lawyer review. Not legal advice.',
   readme="""# Training Agreement and Refund Policy Pack

A set of plain-language Word templates for dog trainers: package agreement, group class policy with a tiered refund table, board-and-train agreement, risk acknowledgement, photo release and a cancellation log. Replace the [bracketed fields] and edit anything that does not fit your business.

**What you get (7 pages, editable in Word)**
- Please-read notes page
- Private lesson and package agreement
- Group class policy with an example refund table (15+ days full, 5 to 14 days half, under 5 days none, trainer cancels = full credit)
- Board-and-train agreement: daily care, approved methods placeholder, vet authorization, pick-up, results not guaranteed
- Participation and risk acknowledgement
- Photo and video release
- Cancellation and make-up log

**Who it is for:** Trainers starting classes, private lessons or board-and-train.

**Notes**
- Starting templates drafted from general patterns in published samples. Not legal advice. Laws differ by place, so have a local lawyer review before use.
- Works in Word, LibreOffice and Google Docs (upload the file).

""" + price(plan['d20261203-B10']) + "\n",
   qa="""# QA: Training Agreement and Refund Policy Pack

Tested:
- Built with python-docx; reopened with python-docx without errors
- Converted to PDF with LibreOffice headless: 7 pages
- Searched the text for TODO, TBD, lorem, XXX, undefined: none found (the [bracketed fields] are intentional placeholders for the trainer)
- All spec parts present: private agreement, group policy with tiered refund table and trainer-cancels clause, board-and-train, risk acknowledgement, photo release, cancellation log, lawyer-review notes page

NOT tested:
- Microsoft Word itself, Google Docs import
- Any legal review: wording is generic, jurisdictions differ, and the pack says so on the first page

Generator: tools/docs/d20261203_laneb_s3.py
Deviation from spec: none

State: pass
"""),
}
for pid, c in items.items():
    x = plan[pid]; d = P + '/' + slug(x['name']); os.makedirs(d, exist_ok=True)
    shutil.copy('/tmp/claude-0/s3docs/' + c['main'], d + '/' + c['main'])
    w(d + '/README.md', c['readme']); w(d + '/brief.md', brief(x, c['main'])); w(d + '/qa-report.md', c['qa'])
    cover(d, c['title'], c['sub'], c['bullets'], c['acc'], c['foot'])
# B09
x = plan['d20261203-B09']; d = P + '/' + slug(x['name'])
w(d + '/brief.md', brief(x, 'PuppyCohortBoard.html'))
cover(d, 'Puppy Class Cohort and Waitlist Board', 'Fill every six-week class and never lose a puppy to age or vaccines', 'Cap, age window and vaccine check|Offer next spot from the waitlist|Roster print and CSV export', '#8a5a1c', 'Single HTML file. Works offline. No subscription.')
w(d + '/README.md', """# Puppy Class Cohort and Waitlist Board

Plan six-week puppy cohorts with a class cap, an age window and a vaccination-by-start check. The board works out each puppy's age on the first and last class, flags puppies who are too young, will age out before the course ends, or have a late or missing vaccine date, and re-offers freed spots to the waitlist in order (skipping anyone who is not eligible).

**What you get**
- One HTML file, no install, no account, works offline; data stays in your browser (localStorage)
- Class setup: name, start date, weeks, day and time, capacity, age window in weeks, vaccine lead days
- Puppy table with owner, birth date, vaccine date, status (enrolled, waitlist, withdrawn) and deposit
- Flags: too young, will age out, vaccine late or missing
- Offer next spot button, automatic waitlist positions, spots-left counter
- Printable cohort roster and CSV export
- Sample cohort and Reset

**Who it is for:** Dog trainers and small schools that run group puppy classes.

**Notes**
- Vaccine and age rules are your own: follow your vet and insurer requirements. The page is a scheduling aid, not veterinary advice.
- Your data lives in this browser only. Use Export CSV to keep a copy.

""" + price(x) + "\n")
w(d + '/qa-report.md', """# QA: Puppy Class Cohort and Waitlist Board

Tested (Playwright, Chromium, 29 checks, all pass):
- Date math with fixed dates: exactly 8 weeks (56 days) is allowed, 55 days is too young; exactly 21 weeks at the last class flags age-out, 20 weeks 6 days does not; a leap-year case
- Vaccine deadline = start minus lead days; a vaccine date after it is flagged
- Class full: offer refused. After a withdrawal: offer skips ineligible waitlist entries and picks the first eligible one; waitlist positions renumber
- No eligible entry: clear message. Fixing a vaccine date makes the puppy eligible
- Editing the age window updates flags; CSV export has header and one row per puppy with flags
- Add, delete, persistence after reload, Reset, print shows the roster only, no horizontal overflow at 390px wide, no console errors

NOT tested:
- Firefox, Safari, mobile browsers, Internet Explorer
- Real class data or time zones other than the browser's date inputs (dates are plain calendar dates)

Test script: daily/2026-12-03/lane-B/tests/test_puppycohort.js (kept outside the product folder)
Deviation from spec: none

State: pass
""")
print('packaged')
