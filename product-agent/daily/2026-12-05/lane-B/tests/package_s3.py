# Lane B S3 packaging (2026-12-05). Run from repo root.
import os, json, shutil, subprocess, re
R='product-agent'; L=R+'/daily/2026-12-05/lane-B'; P=L+'/products'
plan={x['id']:x for x in json.load(open(L+'/plan.json'))['products']}
slug=lambda n: re.sub(r'-+','-',re.sub(r'[^a-z0-9]+','-',n.lower())).strip('-')
price=lambda x:'Price: Rs {:,} PKR (about ${} USD)'.format(x['price_pkr'],x['price_usd'])
def w(p,s): open(p,'w').write(s)
def brief(x,main): return '# Brief: %s\n\nID: %s | Niche: %s | Type: %s\n\nUnique concept: %s\n\nPersona: %s\n\nPain points: %s\n\nPitch points: %s\n\n%s\n\nMain file: %s\n'%(x['name'],x['id'],x['niche'],x['type'],x['unique_concept'],x['persona'],x['pain_points'],x['pitch_points'],price(x),main)
def cover(d,*a): subprocess.check_call(['python3',R+'/tools/covers/cover.py',d+'/cover.png']+list(a))
def make(pid,main,ctitle,csub,cbul,acc,foot,what,who,notes,qa,src=None,html=True):
    x=plan[pid]; d=P+'/'+slug(x['name']); os.makedirs(d,exist_ok=True)
    if src: shutil.copy(src,d+'/'+main)
    w(d+'/brief.md',brief(x,main)); cover(d,ctitle,csub,cbul,acc,foot)
    w(d+'/README.md','# %s\n\n%s\n\n**What you get**\n%s\n\n**Who it is for:** %s\n\n**Notes**\n%s\n\n%s\n'%(x['name'],x['unique_concept'],what,who,notes,price(x)))
    w(d+'/qa-report.md',qa)
HT='- One HTML file, no install, no account, works offline; data stays in your browser (localStorage)\n'
NOTE_HTML='- Your data lives in this browser only. Use the export buttons to keep a copy.\n- Tested in Chromium only (see qa-report in the build folder).'
make('d20261205-B06','ContentBriefBuilder.html','SEO Content Brief Builder','Writer briefs with a one-line search intent','Outline, questions, links, competitors|Meta title and description counters|Copy as Markdown or print','#1d6b4f','Single HTML file. Works offline.',
 HT+'- Fields: working title, primary and secondary keywords, intent type plus a one-sentence intent, audience, tone, word-count range with a competitor-average helper, deadline\n- Heading outline builder (H2/H3, move up and down), questions to answer, internal links with anchors, sources, competitor pages and what they miss\n- Meta title (60) and description (155) character counters, CTA, do and do-not lists\n- Completeness meter with the list of missing items\n- Library of briefs, duplicate and delete\n- Copy as Markdown, copy as plain text, download .md, export and import JSON, print','Freelance SEOs who work with outside writers.',NOTE_HTML+'\n- Copy buttons fall back to a manual-copy message if your browser blocks clipboard access; Download .md and Print always work.\n- The competitor helper suggests a range of the competitor average minus and plus 10%, rounded to 50 words. It is a starting point, not a rule.',
 """# QA: SEO Content Brief Builder

Tested (Playwright, Chromium, 34 checks, all pass):
- Empty brief is 0% with 14 missing items; the example brief is 100%; removing the deadline gives 93% (13 of 14) and lists it; max below min fails the word-count item
- Meta counters: 60/60 and 155/155 are fine, 61/60 and 156/155 turn red and count as missing
- Competitor helper: counts 1000, 1500, 2000 give average 1500 and range 1350 to 1650; empty input asks for counts
- Outline: up, down, up on the first item (no-op), delete
- Markdown export has title, H2/H3 outline, link anchors, competitor gaps, meta counters; plain text has no Markdown symbols; Download .md filename and content; JSON export and import roundtrip
- Library: new, duplicate, delete, persistence after reload; print shows the brief only; no horizontal overflow at 390px wide
- A real bug was found and fixed during testing: clipboard write failures were not caught and the page claimed "Copied"; it now falls back and reports honestly

NOT tested:
- Real clipboard in a normal browser window (the test browser blocks clipboard access, so only the prepared text and the fallback message were checked)
- Firefox, Safari, mobile browsers

Test script: daily/2026-12-05/lane-B/tests/test_contentbrief.js (kept outside the product folder)
Deviation from spec: none

State: pass
""")
make('d20261205-B07','CreativeTestTracker.html','Creative Test Tracker','Hypothesis, naming and verdicts for ad tests','Success metric locked before launch|Naming builder and CPA/ROAS colours|Winners and learnings library','#b4410f','Single HTML file. Sample data is made up (EXAMPLE).',
 HT+'- Test record: hypothesis, variable, campaign/audience/hook/angle/format, dates, budget and results (spend, impressions, 3-second views, link clicks, purchases or leads, revenue)\n- Naming builder with an editable template, for example campaign_audience_hook_angle_format_date\n- Computed CPA, ROAS, hook rate, link CTR with green/amber/red colours against your target\n- Success metric, target and minimum spend are locked once a test starts; below the minimum spend the verdict is INCONCLUSIVE\n- Views: tests, winners library, learnings by variable, per client; CSV and JSON export\n- Sample tests and Reset','Freelance Meta, TikTok and Google ads managers.',NOTE_HTML+'\n- The verdict rule is simple on purpose: it ignores seasonality, attribution windows and statistical significance. Treat it as a discipline tool, not proof.\n- Sample clients and numbers are fictional.',
 """# QA: Creative Test Tracker with Naming Builder

Tested (Playwright, Chromium, 30 checks, all pass), with sample values computed by hand first:
- Test 1: CPA 120/8 = 15.00, ROAS 560/120 = 4.67, hook rate 28.0%, CTR 1.50%, verdict win, green
- Test 2: CPA 30.00 is red (limit 24.00), verdict lose; Test 3: spend 25 below minimum 40 gives inconclusive with a below-minimum flag; Test 4: ROAS 3.50 against target 3 is a win
- Running and planned tests show no verdict; closing a running test (spend 150, ROAS 0.87) gives lose
- Naming builder output, no start date gives "tbd", editable template
- Locking: target, metric and hypothesis are disabled once started, the code also refuses a locked change, results stay editable; starting needs a hypothesis, target, start date and minimum spend; the minimum-spend suggestion is 2 x target
- Winners library, learnings by variable, per-client totals; CSV header and computed columns; JSON export and import; copy name; add test; persistence; no horizontal overflow at 390px wide
- Test expectations were corrected twice during testing (my hand arithmetic); the product code did not change for those

NOT tested:
- Real campaign data, platform exports, significance testing
- Firefox, Safari, mobile browsers; real clipboard

Test script: daily/2026-12-05/lane-B/tests/test_creativetest.js (kept outside the product folder)
Deviation from spec: verdicts are decided when you close a test; there is no manual verdict override

State: pass
""")
make('d20261205-B10','ContentChaser.html','Content Chaser','Chase client content, show why launch moved','Client asset checklist with due dates|One-click chase messages (EN / Roman Urdu)|Launch date shifts automatically','#5a3d8a','Single HTML file. Sample project is made up (EXAMPLE).',
 HT+'- Project: client, planned start, planned launch, build days needed after content, an as-of date\n- Asset checklist (standard web design items on one click): owner, required for launch, due, received, status, days late\n- Projected launch = the later of your planned launch and (last required client item + build days); overdue items count as arriving on the as-of date; the cause of any shift is named\n- Chase message generator: polite or firm, English or Roman Urdu, with the item, dates and the shifted launch\n- Printable client status page; JSON export and import; sample project and Reset','Freelance web designers.',NOTE_HTML+'\n- Build days are calendar days. Pair this with a contract that says client delays move the launch date.\n- The as-of date does not update itself: press "Use today\'s date" when you open the project.',
 """# QA: Content Chaser

Tested (Playwright, Chromium, 30 checks, all pass), with the launch maths computed by hand first:
- Sample (as of 10 Dec, planned launch 29 Dec, 18 build days): last required item is Photos on 15 Dec, 15 Dec + 18 days = 2 Jan 2027, a shift of 4 days; the cause is named
- Overdue list (3 items) and days-late values (4, 2, 2; received late 2 and 1; on time blank)
- Receiving photos moves the launch to 30 Dec (+1); receiving contact copy puts it back on time (the planned date has room); optional and designer-owned items never move the launch
- Chase messages: polite and firm, English and Roman Urdu, item name, due date, days late, deadline 2 days from the as-of date; shifted-launch wording only when the launch has moved; not-yet-due wording
- Client status page and print-only view; standard template adds 12 items with due dates from the planned start; export, import, reset, persistence, copy, no horizontal overflow at 390px wide
- Display of dates fixed during testing (leading zero removed)

NOT tested:
- Real projects, time zones (dates are plain calendar dates), business-day logic (build days are calendar days)
- Firefox, Safari, mobile browsers; real clipboard

Test script: daily/2026-12-05/lane-B/tests/test_contentchaser.js (kept outside the product folder)
Deviation from spec: sample project; client-facing page is the print view of the page (no separate link)

State: pass
""")
D='/tmp/claude-0/s5docs/'
make('d20261205-B08','Client-Onboarding-and-Expectations-Pack-for-Ad-Managers.docx','Client Onboarding and Expectations Pack','For freelance ad managers: the first 30 days','Discovery questionnaire and fit scorecard|Access checklist and expectations letter|30-day plan, reporting and billing notes','#2f6f8f','Admin templates. Not legal or financial advice.',
 '- 8 pages, editable in Word, fillable tables\n- Discovery questionnaire (business, goals, budget, history, funnel and tracking readiness)\n- Fit and vetting scorecard (10 criteria, 0 to 2 each)\n- Access checklist (partner access, pixel and conversions API, backup payment method, Google Ads access)\n- Expectations letter: launch is not maturity, what is judged and when\n- 30-day plan and review calendar, reporting cadence agreement\n- Payment and billing notes (backup card, currency, who funds spend, local tax)\n- Notes page','Freelance Meta, TikTok and Google ads managers onboarding a new client.','- Admin templates, not legal, financial or tax advice, and no guarantee of results. Platform rules change often: check the current rules of each platform.\n- Works in Word, LibreOffice and Google Docs (upload the file).',
 """# QA: Client Onboarding and Expectations Pack for Ad Managers

Tested:
- Built with python-docx; reopened with python-docx without errors
- Converted to PDF with LibreOffice headless: 8 pages (as specified)
- Searched the text for TODO, TBD, lorem, XXX, undefined: none found
- All eight spec parts present

NOT tested:
- Microsoft Word itself, Google Docs import, printing on paper
- Review by a lawyer, accountant or the ad platforms; scorecard thresholds are suggestions

Generator: tools/docs/d20261205_laneb_s3.py
Deviation from spec: none

State: pass
""",src=D+'Client-Onboarding-and-Expectations-Pack-for-Ad-Managers.docx')
make('d20261205-B09','Website-Design-Agreement-and-Revision-Rules-Pack.docx','Website Design Agreement Pack','Contract with the revision rules written in','Two revision rounds, minor vs major table|Milestone payments and change orders|Timeline-adjust clause for late content','#5a3d8a','Starting templates. Have a lawyer review. Not legal advice.',
 '- 11 pages, editable in Word with [bracketed fields]\n- Agreement, scope and deliverables list, milestone schedule with payments\n- Revision rules (two rounds per milestone as an example) with a minor/major table\n- Change request form and pricing\n- Client responsibilities and a timeline-adjust clause (client delays move the launch, not the payment dates)\n- Ownership and licences (after final payment), hosting/domain/third-party costs, support period\n- Termination, liability and general terms; acceptance and launch sign-off form','Freelance web designers.','- Starting templates drafted from patterns in public sample contracts. Not legal advice. Law differs by place: have a local lawyer review before use.\n- Works in Word, LibreOffice and Google Docs (upload the file).',
 """# QA: Website Design Agreement and Revision Rules Pack

Tested:
- Built with python-docx; reopened with python-docx without errors
- Converted to PDF with LibreOffice headless: 11 pages (spec: 9 to 11)
- Searched the text for TODO, TBD, lorem, XXX, undefined: none found ([bracketed fields] are intentional placeholders)
- All spec parts present: agreement, scope, milestones with payments, revision rounds with minor/major table, change request form, client responsibilities and timeline clause, ownership and licences, hosting/domain/third-party costs, support period, termination, acceptance form, notes page

NOT tested:
- Microsoft Word itself, Google Docs import, printing on paper
- Any legal review; the limitation-of-liability and ownership clauses especially need a lawyer for your jurisdiction

Generator: tools/docs/d20261205_laneb_s3.py
Deviation from spec: none

State: pass
""",src=D+'Website-Design-Agreement-and-Revision-Rules-Pack.docx')
sl=slug
notes={'d20261205-B06':'QA pass, Playwright 34 checks (Chromium only); clipboard bug found and fixed','d20261205-B07':'QA pass, Playwright 30 checks (Chromium only)','d20261205-B08':'QA pass: opens, PDF 8 pages, no placeholder text; no legal/financial review','d20261205-B09':'QA pass: opens, PDF 11 pages, no placeholder text; no legal review','d20261205-B10':'QA pass, Playwright 30 checks (Chromium only)'}
out=[{'id':x['id'],'name':x['name'],'slug':sl(x['name']),'state':'delivered','type':x['type'],'software':x['software'],'note':notes[x['id']]} for x in plan.values() if x['assigned_stage']=='build2']
json.dump(out,open(L+'/status-build2.json','w'),indent=1); print('packaged',len(out))
