import os, shutil, subprocess, json, csv
from openpyxl import Workbook
R = 'daily/2026-12-05/lane-C/products'
P = [
 dict(k='C01', slug='scopesheet-no-code-scoping-and-quote-builder', name='ScopeSheet: No-Code Project Scoping and Quote Builder', usd=29, pkr=8120, acc='#0c8599', type='single-file-html-app-or-builder', sw=True,
  cover=('ScopeSheet', 'No-code project scoping and quote builder', 'Features to hours to price|Discovery fee + maintenance line|Print-ready quote page', 'One HTML file, works offline'),
  desc='Turns a feature checklist into an hours range, a price range, a paid discovery fee, payment milestones and an annual maintenance line, so freelance no-code builders quote consistently. It prints a clean quote page with assumptions and exclusions.',
  feats=['Editable feature library: hours low and high, complexity multiplier (simple, standard, complex) and quantity per feature', 'Settings: hourly rate, contingency %, paid discovery fee (optionally credited to the build), annual maintenance % (default 15%, a rule-of-thumb range of 10 to 20% is noted), quote at low, midpoint or high', 'Payment milestones with percentages and amounts, and a warning if they do not add up to 100%', 'Print-ready quote page with scope table, price, milestones, assumptions, exclusions and an acceptance line', 'JSON export and import, saved in your browser, no account needed'],
  who='Freelance and small-agency builders on Bubble, Webflow, Airtable, Zapier / Make and similar platforms.',
  files=[('daily/2026-12-05/lane-C/products/scopesheet-no-code-scoping-and-quote-builder/ScopeSheet.html', None)],
  concept='Consistent, itemised scoping and quoting for no-code projects, including a paid discovery fee and a maintenance line.',
  res='Scoping is slow and poor scoping causes rebuilds; paid discovery phases are common | https://forum.bubble.io/t/how-to-build-any-app-for-10k-productising-no-code-development-business-of-bubble/284974 , https://www.lowcode.agency/blog/how-to-work-with-no-code-agency | 2026-12-05 | qual (promotional) | low-medium. Maintenance budget of 10 to 20% of build cost per year is a consultancy rule of thumb | https://ferdinebi.github.io/software-engineering-with-ai/maintenance-retainer/ | 2026-12-05 | qual/quant | low-medium. Project prices conflict between sources | https://www.jobbers.io/no-code-low-code-freelancing-bubble-webflow-zapier-2026/ | 2026-12-05 | quant | low.',
  qa=['Playwright (Chromium) suite tools/tests/d20261205_scopesheet.test.js: 31 checks pass (hours with multipliers and quantities, low/high/mid prices with contingency, discovery credit, milestones, maintenance, validation, add/remove feature, persistence, print quote content, print CSS, HTML escaping, JSON export/import, bad import, reset, no console errors, no overflow at 390 px). Expected values were computed by hand.', 'One test expectation typo of mine was corrected (the product maths was right).'],
  notqa=['Chromium only: not tested in Safari, Firefox or on a phone', 'No real printing on paper (print CSS checked by emulating print media)', 'All defaults (rate, hours, multipliers, 15% maintenance) are examples, not market benchmarks', 'Not tested with real client quotes']),
 dict(k='C02', slug='handoffkit-client-handoff-warranty-retainer-pack', name='HandoffKit: Client Handoff, Warranty and Retainer Pack', usd=24, pkr=6720, acc='#0c8599', type='docx-pdf-doc-template', sw=False,
  cover=('HandoffKit', 'Client handoff, warranty and retainer pack', 'Handoff document + access list|Warranty window clause (template)|Retainer tiers + bug-vs-feature rule', '5 Word templates, not legal advice'),
  desc='Five Word templates for the end of a no-code build: a client handoff document, a warranty and support window clause, a retainer tier sheet, a bug-vs-feature checklist and a renewal calendar. They turn unpaid post-launch support into a written, billable process.',
  feats=['1. Project Handoff Document: summary, access list, data model, automations, how-to tasks, limits, backups, sign-off', '2. Warranty and Support Window Clause: template wording with a 30-day example in brackets, what is and is not covered, response times, add-ons', '3. Retainer Tier Sheet: three tiers with blanks for price, hours and response, plus the terms to settle', '4. Bug vs Feature Checklist: five questions, outcome table, examples and a request log', '5. Renewal and Follow-Up Calendar: dated actions from go-live to the annual review', 'Every placeholder is in [brackets]; each file carries a "template only, not legal advice" notice'],
  who='Freelance no-code builders who keep getting unpaid support requests after launch.',
  files=[],
  concept='Written end-of-build process: handoff, warranty window, retainer tiers and a bug-vs-feature rule. Templates only.',
  res='Post-handoff support should be in writing (warranty window or retainer); 10 to 20% of build cost per year is a consultancy rule of thumb for maintenance | https://ferdinebi.github.io/software-engineering-with-ai/maintenance-retainer/ , https://www.lowcode.agency/blog/fixed-price-vs-retainer-for-your-zapier-development | 2026-12-05 | qual/quant | low-medium.',
  qa=['Generated with python-docx (tools/docs/d20261205c_handoffkit.py). Re-opened with python-docx (5 files, tables and paragraphs present) and converted to PDF with LibreOffice (1 to 2 pages each); one page rendered and checked by eye (column widths were fixed after the first render).'],
  notqa=['Not opened in Microsoft Word or Google Docs: only LibreOffice and python-docx', 'NOT LEGAL ADVICE: the warranty clause wording, liability language and example numbers (30 days, response times) were not reviewed by a lawyer and law differs by country and state', 'Fonts: Calibri is requested; other systems substitute', 'Not used with a real client']),
 dict(k='C03', slug='buildlog-no-code-project-profit-scope-creep-tracker', name='BuildLog: No-Code Project Profit and Scope-Creep Tracker', usd=22, pkr=6160, acc='#0c8599', type='excel-google-sheets-template', sw=False,
  cover=('BuildLog', 'No-code project profit and scope-creep tracker', 'Quoted vs actual hours|Effective hourly rate|Scope-creep flags', 'Excel / Google Sheets, no macros'),
  desc='Log your fixed-price no-code projects and every hour you spend. BuildLog shows quoted vs actual hours, your effective hourly rate, how many hours went on change requests and meetings, and flags projects that are over budget, drifting in scope or paying below your target rate.',
  feats=['Projects sheet: client, platform, quote, deposit, quoted hours, status, with automatic actual hours by category, overrun %, effective $ per hour, quoted $ per hour, change-request share and a flag', 'TimeLog sheet: date, project, hours, category (build, change, meeting, support)', 'Dashboard: total quoted, hours, blended effective rate, change-request hours and share, flagged projects and a chart', 'Editable thresholds: target rate, over-budget % (default 20%), change-request share (default 25%)', '6 sample projects with 105 time entries, Start Here guide, drop-down lists, no macros'],
  who='No-code freelancers who price by project and want to know what each project really paid per hour.',
  files=[('tools/sheets/d20261205c/out/BuildLog.xlsx', 'BuildLog.xlsx')],
  concept='Quoted vs actual hours and effective rate per project, with scope-creep flags.',
  res='Poor scoping causes rebuilds and unpaid work | https://www.lowcode.agency/blog/how-to-work-with-no-code-agency | 2026-12-05 | qual (promotional) | low-medium. Hourly rates span $50 to $500 by level | https://www.jobbers.io/no-code-low-code-freelancing-bubble-webflow-zapier-2026/ | 2026-12-05 | quant | low.',
  qa=['Built with openpyxl (tools/sheets/d20261205c/lanec1.py). Recalculated with LibreOffice headless: 1,108 formulas, zero errors, 42 value checks (actual and change hours, overrun %, effective rate, change share, flags and dashboard totals computed independently in Python and matched).'],
  notqa=['Microsoft Excel itself and the Google Sheets import were not opened (LibreOffice only)', 'Thresholds and the $75 target rate are placeholders, not market benchmarks', 'Capacity: 60 projects and 500 time entries', 'Not used with real projects']),
 dict(k='C04', slug='change-request-triage-bug-vs-feature-n8n-flow', name='Change Request Triage: Bug vs Feature n8n Flow', usd=25, pkr=7000, acc='#0c8599', type='n8n-workflows', sw=True,
  cover=('Change Request Triage', 'Bug vs feature n8n flow', 'Keyword rules label bug or feature|Hours estimate lookup|Warranty-aware reply drafts', 'n8n workflow + sample sheets'),
  desc='An n8n workflow for freelancers on retainers: client requests arrive by webhook, keyword rules label each one bug or feature (default feature), an hours estimate is looked up, the project warranty window is checked, and the right reply is drafted: a free-fix acknowledgement for a bug inside warranty, otherwise an estimate. Every request is logged to a sheet.',
  feats=['Webhook trigger (POST JSON from any form tool) -> project warranty lookup in Google Sheets -> classification -> reply email -> log row', 'Editable keyword lists (bug and feature), estimate table (keyword:hours) and hourly rate', 'Safe default: every reply is emailed to you as a DRAFT; set autoReply to yes to send straight to clients', 'Handles unknown project ids, missing warranty dates, invalid client emails and empty messages', 'Sample projects and requests sheets (xlsx and csv), sample request payload and a SETUP guide'],
  who='Freelancers and small studios who support clients after launch and want consistent, quick answers.',
  files=[('tools/n8n/d20261205c/out/workflows/change-request-triage.json', 'change-request-triage.json')],
  concept='Keyword-rule triage of client requests into bug or feature with warranty-aware reply drafts.',
  res='Post-handoff support should be in writing: warranty window or retainer | https://ferdinebi.github.io/software-engineering-with-ai/maintenance-retainer/ | 2026-12-05 | qual | low-medium.',
  qa=['Workflow generated by tools/n8n/d20261205c/build.py and run through the local simulator (sim.js) with mocked Google Sheets and email: 19 of 19 scenarios pass (bug inside and outside warranty, feature, default feature, estimate lookup with summed keywords, word boundaries, tie goes to feature, warranty last day inclusive, unknown project, missing warranty date, invalid email, autoReply draft vs yes, empty message, custom lists, empty sheet).', 'A gap found by the tests (the words "crashed" and "broke" were missing from the default bug keywords) was fixed.'],
  notqa=['SIMULATOR ONLY: never run inside a real n8n instance, and no real Google Sheets, SMTP or form webhook call was made. A node may ask you to re-select a field on import', 'Keyword rules are crude: they will misclassify some requests. Review the drafts', 'Estimates are lookups from your table, not real scoping', 'Date maths uses UTC dates']),
 dict(k='C05', slug='stackcost-client-monthly-tool-cost-estimator', name='StackCost: Client Monthly Tool Cost Estimator', usd=19, pkr=5320, acc='#0c8599', type='single-file-html-app-or-builder', sw=True,
  cover=('StackCost', 'Client monthly tool cost estimator', 'Seat vs editor vs operation pricing|Side-by-side scenarios|Print-ready estimate', 'One HTML file, works offline'),
  desc='Estimates a client\'s monthly and annual software cost across seat-based, editor-only and operation-based tools, for up to three scenarios side by side, from an editable price table. Prices that you have not entered show "enter price" instead of a wrong number.',
  feats=['Editable price table with four charging models: editors only, every member, operation tiers and flat monthly fee', 'Seeded with a few figures from public comparisons (Airtable and Notion seats, Make free tier), each marked "verify on the vendor page"; unknown prices are left blank on purpose', 'Three scenarios (editors, members, operations per month) compared side by side with monthly and annual totals', 'Annual or monthly billing prices, currency symbol, warnings when a tool has no price or usage is above the last tier', 'Print-ready estimate, JSON export and import, saved in your browser'],
  who='No-code builders proposing a tool stack and a monthly running cost to a client.',
  files=[('daily/2026-12-05/lane-C/products/stackcost-client-monthly-tool-cost-estimator/StackCost.html', None)],
  concept='Client running-cost estimate across differently priced tools, with honest handling of missing prices.',
  res='Airtable Team $20/$24 and Business $45/$54 per seat, Airtable bills editors only; Notion Plus $10/$12 per member; Make has 1,000 free operations; sources partly conflict | https://www.adalo.com/posts/airtable-pricing/ , https://superdupr.com/blog/notion-vs-airtable | 2026-12-05 | quant | medium-low.',
  qa=['Playwright (Chromium) suite tools/tests/d20261205_stackcost.test.js: 32 checks pass (editor vs member seat logic, operation tiers incl. boundary at 1,000 / 1,001, missing tier price warning and incomplete totals, above-last-tier, monthly vs annual billing, flat tool, add/remove tool, zero seats, currency, HTML escaping, persistence, print content and CSS, JSON export/import, bad file, reset, no console errors, no overflow at 390 px).'],
  notqa=['Chromium only: not tested in Safari, Firefox or on a phone', 'The seeded prices come from public comparison pages that conflict and change: they were NOT verified on vendor pages, and Zapier and the paid Make tiers are deliberately blank', 'Taxes, add-ons and overage charges are not modelled', 'Not tested with real client stacks']),
]
status = []
for p in P:
    d = os.path.join(R, p['slug']); os.makedirs(d, exist_ok=True)
    for src, dst in p['files']:
        if dst: shutil.copy(src, os.path.join(d, dst))
    t, s, b, f = p['cover']
    subprocess.run(['python3', 'tools/covers/cover.py', os.path.join(d, 'cover.png'), t, s, b, p['acc'], f], check=True)
    open(os.path.join(d, 'README.md'), 'w').write('# %s\n\n%s\n\n**What you get**\n%s\n\n**Who it is for:** %s\n\n**Notes:** the sample data is made up, not real results or market benchmarks. This is a planning and record-keeping tool; it is not legal, tax or financial advice.\n\nPrice: Rs %s PKR (about $%d USD)\n' % (p['name'], p['desc'], '\n'.join('- ' + x for x in p['feats']), p['who'], format(p['pkr'], ','), p['usd']))
    open(os.path.join(d, 'brief.md'), 'w').write('# Brief: %s\nNiche: no-code builders (lane C, S2 build 1, 2026-12-05)\nConcept: %s\nResearch (from lane-C/research-no-code-builders.md): %s\nConfidence: medium-low. Most sources are vendor or agency marketing; no evidence yet of buyer demand for this specific product. Price: $%d / Rs %s.\n' % (p['name'], p['concept'], p['res'], p['usd'], format(p['pkr'], ',')))
    open(os.path.join(d, 'qa-report.md'), 'w').write('# QA: %s\n\n**Tested**\n%s\n\n**NOT tested**\n%s\n\nState: pass\n' % (p['name'], '\n'.join('- ' + x for x in p['qa']), '\n'.join('- ' + x for x in p['notqa'])))
    status.append(dict(id='d20261205-' + p['k'], name=p['name'], slug=p['slug'], state='delivered', type=p['type'], software=p['sw'], note=p['qa'][0][:160]))
# HandoffKit docx
subprocess.run(['python3', 'tools/docs/d20261205c_handoffkit.py', os.path.join(R, 'handoffkit-client-handoff-warranty-retainer-pack')], check=True)
# n8n samples + setup
d = os.path.join(R, 'change-request-triage-bug-vs-feature-n8n-flow'); os.makedirs(d + '/sample', exist_ok=True)
ph = ['project_id', 'client', 'project', 'warranty_end']; pr = [['P001', 'Acme Dental', 'Patient portal', '2026-12-31'], ['P002', 'Greenleaf Studio', 'Marketing site', '2026-10-15'], ['P003', 'Northline Logistics', 'Dispatch dashboard', '2027-01-20']]
rh = ['date', 'client', 'project_id', 'request', 'type', 'in_warranty', 'hours_low', 'hours_high', 'action', 'notes']
with open(d + '/sample/projects-sample.csv', 'w', newline='') as fh: w = csv.writer(fh); w.writerow(ph); w.writerows(pr)
with open(d + '/sample/requests-header.csv', 'w', newline='') as fh: csv.writer(fh).writerow(rh)
wb = Workbook(); ws = wb.active; ws.title = 'Projects'; ws.append(ph)
for r in pr: ws.append(r)
w2 = wb.create_sheet('Requests'); w2.append(rh)
for w_ in (ws, w2):
    for col in 'ABCDEFGHIJ': w_.column_dimensions[col].width = 20
wb.save(d + '/sample/change-request-sheets-sample.xlsx')
json.dump({'client_name': 'Dana Smith', 'client_email': 'dana@example.com', 'project_id': 'P001', 'subject': 'Signup form', 'message': 'The signup form is broken and the confirmation email is not sending.'}, open(d + '/sample/request-sample.json', 'w'), indent=1)
open(d + '/SETUP.md', 'w').write("""# Change Request Triage setup (about 25 minutes)

1. In n8n choose Workflows > Import from file and pick `change-request-triage.json`.
2. Create a Google Sheet with tabs **Projects** and **Requests** (import `sample/change-request-sheets-sample.xlsx`). In Projects, `warranty_end` (YYYY-MM-DD, plain text) is the last day of free bug fixes for that project.
3. Open the **Config** node: sheetId, businessName, builderName, ownerEmail, emailFrom. Edit bugKeywords, featureKeywords, estimateTable (keyword:hours pairs, matches are added together), defaultHours, hourlyRate and highFactor (the high estimate is hours x highFactor, rounded up).
4. Leave `autoReply` as `draft` while you test: every reply is emailed to you as a draft. Set it to `yes` only when you trust the rules.
5. Attach credentials on nodes that show a warning icon: Google Sheets OAuth2 and your SMTP account.
6. Copy the Production URL of the Webhook node into your request form tool (POST, JSON). The fields are client_name, client_email, project_id, subject and message: see `sample/request-sample.json`. Click Execute workflow and send the sample first.

## How a request is handled
- Keywords are matched as whole words or phrases. More bug keywords than feature keywords = bug; otherwise feature (the default).
- A bug on a project whose warranty_end is today or later gets a "fixed at no charge" acknowledgement. Everything else gets an hours and price estimate. Unknown project ids and projects without a warranty date count as outside warranty and the draft says so.
- A request with an empty message only alerts you. Every handled request is appended to Requests.

## Please note
Keyword rules are crude and will sometimes misclassify: review the drafts before trusting auto-reply. Estimates come from your table, they are not scoping. Tested in a simulator only, never in a live n8n.
""")
json.dump(status, open('daily/2026-12-05/lane-C/status-build1.json', 'w'), indent=1)
print('packed', len(status))
