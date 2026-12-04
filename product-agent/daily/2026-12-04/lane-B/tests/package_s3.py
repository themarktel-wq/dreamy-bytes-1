# Lane B S3 packaging (2026-12-04). Run from repo root.
import os, json, shutil, subprocess, re
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
R = 'product-agent'; L = R + '/daily/2026-12-04/lane-B'; P = L + '/products'
plan = {x['id']: x for x in json.load(open(L + '/plan.json'))['products']}
slug = lambda n: re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', n.lower())).strip('-')
price = lambda x: 'Price: Rs {:,} PKR (about ${} USD)'.format(x['price_pkr'], x['price_usd'])
def w(p, s): open(p, 'w').write(s)
def brief(x, main): return '# Brief: %s\n\nID: %s | Niche: %s | Type: %s\n\nUnique concept: %s\n\nPersona: %s\n\nPain points: %s\n\nPitch points: %s\n\n%s\n\nMain file: %s\n' % (x['name'], x['id'], x['niche'], x['type'], x['unique_concept'], x['persona'], x['pain_points'], x['pitch_points'], price(x), main)
def cover(d, *a): subprocess.check_call(['python3', R + '/tools/covers/cover.py', d + '/cover.png'] + list(a))
def folder(pid):
    x = plan[pid]; d = P + '/' + slug(x['name']); os.makedirs(d, exist_ok=True); return x, d
# ---- B06 n8n
x, d = folder('d20261204-B06'); os.makedirs(d + '/workflows', exist_ok=True)
for f in os.listdir('/tmp/claude-0/b06out/workflows'): shutil.copy('/tmp/claude-0/b06out/workflows/' + f, d + '/workflows/' + f)
wb = Workbook(); ws = wb.active; ws.title = 'Orders'
H = ['order_id', 'name', 'phone', 'address', 'city', 'product', 'amount', 'status', 'sent_at', 'phone_clean', 'confirmed_at', 'reason', 'flag']
ws.append(H)
for i, c in enumerate(H): ws.cell(1, i + 1).font = Font(bold=True); ws.cell(1, i + 1).fill = PatternFill('solid', fgColor='DCE6F2')
for r in [['1001', 'Ali Raza', '0300-1234567', 'House 12, Street 5, Block C, Gulshan, near Al-Noor Masjid', 'Karachi', 'Linen Kurta', 4500, '', '', '', '', '', ''],
          ['1002', 'Sana Malik', '+92 321 7654321', 'Shop 4, Main Market, opposite bank', 'Lahore', 'Embroidered Shawl', 6200, '', '', '', '', '', ''],
          ['1003', 'Hamza Khan', '021-1234567', 'Ghar 45, Gali 3, Multan', 'Multan', 'Wrap Dress', 5200, '', '', '', '', '', '']]: ws.append(r)
for col, wd in zip('ABCDEFGHIJKLM', [10, 14, 16, 46, 12, 18, 10, 12, 26, 16, 26, 36, 20]): ws.column_dimensions[col].width = wd
for row in ws.iter_rows(min_row=2, min_col=1, max_col=13):
    for c in row: c.number_format = '@' if c.column != 7 else 'General'
st = wb.create_sheet('Start Here')
for line in ['COD Confirm: sample Orders sheet', 'All names, phones and addresses are fictional. Replace them with your own orders.', 'Upload to Google Sheets. Keep the tab named Orders and the header row exactly as it is.', 'Your order form (Google Form, Facebook/Instagram lead form via Zapier, etc.) adds rows with status left blank.', 'status, sent_at, phone_clean, confirmed_at, reason and flag are filled in by the workflows. Keep those columns as plain text.', 'Statuses: blank/new, awaiting, confirmed, cancelled, no-reply, bad-phone.']: st.append([line])
st['A1'].font = Font(bold=True, size=14); st.column_dimensions['A'].width = 110
wb.save(d + '/Orders-sample.xlsx')
w(d + '/README.md', """# COD Confirm n8n Flow for Sheet-Based Stores

Three importable n8n workflows plus a sample sheet for cash-on-delivery sellers who collect orders in a Google Sheet (from Facebook or Instagram forms, a website form or manual entry) and do not use Shopify. New orders get a confirmation message (English or Roman Urdu), customers reply YES or NO, and orders nobody confirms are flagged "call before dispatch" or auto-cancelled, with the reason logged in the sheet.

**What you get**
- `workflows/cod-confirm-01-send-confirmations.json`: every 15 minutes, finds new rows, normalises the phone number to +92 format, sends the confirmation, marks the order awaiting; invalid phone numbers are marked bad-phone and you are emailed
- `workflows/cod-confirm-02-customer-reply.json`: webhook for customer replies (YES / haan / ji / ok confirms, NO / nahi / cancel cancels with the reason logged, anything else is forwarded to you). Accepts WhatsApp Cloud API webhook payloads, Twilio-style fields, or simple JSON
- `workflows/cod-confirm-03-no-reply-check.json`: hourly; flags orders with no reply after your wait time and emails you; optional auto-cancel
- `Orders-sample.xlsx`: sheet layout with fictional sample rows and a Start Here tab
- English and Roman Urdu message templates (editable in the Config node)

**Setup (about 20 minutes)**
1. Upload `Orders-sample.xlsx` to Google Sheets (tab `Orders`); paste the sheet ID into the Config node of each workflow.
2. Import the 3 workflows into your n8n. Fill the Config node: store name, your email, language, wait hours, auto-cancel yes or no.
3. Attach credentials: Google Sheets OAuth2 and SMTP. The WhatsApp Cloud API and SMS nodes are DISABLED until you add credentials and enable the one you use (placeholders only, no secrets included).
4. Point your WhatsApp or SMS provider incoming-message webhook at the Production URL of workflow 2.
5. Test with your own phone number, then activate all three.

**Who it is for:** Cash-on-delivery sellers who want to confirm before dispatch without a monthly app.

**Notes**
- Needs your own n8n (self-hosted or cloud), a Google account and a WhatsApp Business or SMS provider account. WhatsApp business-initiated messages usually need an approved template: check your provider's rules. Customers must have agreed to be contacted.
- Tested only in a local simulator with mocked services. Not run against live n8n, Google Sheets, WhatsApp or SMS. A node may ask you to re-select a field on import.
- Instead of an n8n Wait node, the flow polls the sheet (15 minutes and hourly), which survives n8n restarts.

""" + price(x) + "\n")
w(d + '/brief.md', brief(x, 'workflows/ (3 files) + Orders-sample.xlsx'))
w(d + '/qa-report.md', """# QA: COD Confirm n8n Flow for Sheet-Based Stores

Tested (local simulator tools/n8n/d20261204_b06/sim.js with mocked Google Sheets, email, WhatsApp and SMS; 26 scenarios, all pass):
- Sending: new and "new" rows get the Roman Urdu message with name, order, amount; phone formats +92 with spaces, 0092, 0300..., ten digits, 92... all normalise to +923001234567; landline and empty phone are rejected (owner alert, status bad-phone, no message); already awaiting/confirmed/cancelled/no-reply rows are not messaged again; several orders in one run; blank rows and empty sheet
- Replies: YES, "Haan ji", ok confirm the newest awaiting order for that phone; NO / "nahi..." cancels and logs the customer's words; Twilio-style and WhatsApp Cloud API payloads; other text forwarded to the owner without changing the order; unknown numbers, already confirmed orders and empty bodies
- Timeouts: flagged "call before dispatch" after the wait time, still waiting before it, no auto-cancel unless enabled, other statuses and broken timestamps ignored
- Every expression and Code node is executed, including the disabled WhatsApp and SMS nodes (templates in both languages checked); no undefined/NaN in message text; sheet updates carry the right order_id and values
- Not tested here: the autoCancel = yes path (default is no; the cancel branch exists in the Decide code but has no simulator scenario)

NOT tested:
- A real n8n instance, real Google Sheets, SMTP, WhatsApp Cloud API or SMS provider
- WhatsApp template approval rules and delivery
- Time zones: timestamps are UTC

Generator: tools/n8n/d20261204_b06/build.py; tests: gen_tests.py and sim.js (kept outside the product folder)
Deviation from spec: three workflow files; polling the sheet instead of a Wait node; sheet row trigger replaced by a 15-minute schedule read

State: pass (simulator only)
""")
cover(d, 'COD Confirm n8n Flow', 'Confirm every order before dispatch, in English or Roman Urdu', 'YES / NO replies update your sheet|Unconfirmed orders flagged or cancelled|No monthly app, works with any form', '#0f6b5c', 'Needs your own n8n. Simulator-tested only.')
# ---- B07 / B09 / B10 HTML
x, d = folder('d20261204-B07'); w(d + '/brief.md', brief(x, 'AddressGate.html'))
cover(d, 'Address Gate', 'Catch incomplete COD addresses before you dispatch', 'Score 0-100 with missing details|Confirm message in English and Roman Urdu|Batch check from CSV', '#0f6b5c', 'Single HTML file. Works offline. Keyword check, not a map lookup.')
w(d + '/README.md', """# Address Gate: COD Address Quality Checker

Paste a customer's name, phone, address and city and get a score from 0 to 100, a list of what is missing and a ready confirmation message in English and Roman Urdu that asks only for the missing details. Check many orders at once by pasting CSV lines.

**What you get**
- One HTML file, no install, no account, works offline
- Checks: Pakistani mobile pattern (03XX-XXXXXXX, +92 3XX, 0092), address length, a house/shop/flat number, an area, sector, block or street word, a landmark, a city from your list, and duplicate phone numbers in the session
- Editable word lists for areas, landmarks and cities (saved in your browser)
- Copy-ready messages: ask the missing questions, or "reply YES to confirm" when the address is complete
- Batch mode with CSV export of scores and missing items

**Who it is for:** Cash-on-delivery sellers and the staff who confirm orders.

**Notes**
- A keyword and pattern check only. It does not look up maps or verify that a street exists. Use it to ask the right questions before dispatch.
- Your word lists stay in this browser. Nothing is uploaded.

""" + price(x) + "\n")
w(d + '/qa-report.md', """# QA: Address Gate: COD Address Quality Checker

Tested (Playwright, Chromium, 27 checks, all pass):
- 8 sample address cases with hand-computed scores: complete (100), +92 and 0092 phone formats, landline rejected (80), city-only address (35), no number (80), no landmark (85), unknown city, city taken from the address text, Roman Urdu address (gali, mohalla, opposite)
- Duplicate phone is a warning and does not change the score
- UI: score, English and Roman Urdu messages for an incomplete address (asks missing questions only) and a complete one (asks for YES)
- Batch CSV with quoted commas, duplicate phone across formats, results CSV export
- Editable city list takes effect and persists after reload; reset; no horizontal overflow at 390px wide; no console errors

NOT tested:
- Real customer addresses; accuracy on local naming (many valid addresses will not match the keyword lists until you add your area words)
- Firefox, Safari, mobile browsers

Test script: daily/2026-12-04/lane-B/tests/test_addressgate.js (kept outside the product folder)
Deviation from spec: none (duplicate phone is a warning, not part of the score)

State: pass
""")
x, d = folder('d20261204-B09'); w(d + '/brief.md', brief(x, 'DropCap.html'))
cover(d, 'Drop Cap', 'Never oversell a size in your Instagram drop', 'Stock plus preorder cap per size|Waitlist promotes when someone cancels|Packing list and COD totals', '#9b2f5b', 'Single HTML file. Works offline. No subscription.')
w(d + '/README.md', """# Drop Cap: Instagram Drop and Preorder Size Manager

Set a cap for every style, colour and size in a drop (stock in hand plus a preorder allowance), take orders as they arrive and never sell a size you do not have. Requests beyond the cap are blocked or added to a waitlist, and a cancellation automatically promotes the first waitlisted order that fits.

**What you get**
- One HTML file, no install, no account, works offline; data stays in your browser
- Variant table: style, colour, size, price, stock, preorder allowance; live cap, reserved, left and waitlist counts
- Order entry with statuses reserved, paid, packed, shipped, waitlist, cancelled
- Oversell check, sell-through by size, payment-pending list (or COD cash-to-collect list for Pakistan)
- Printable packing list and CSV export of all orders
- Sample drop and Reset

**Who it is for:** Boutiques selling through Instagram or WhatsApp drops.

**Notes**
- Your data lives in this browser only. Use Export orders (CSV) to keep a copy.
- It tracks counts you enter; it does not connect to Instagram, WhatsApp or payment apps.

""" + price(x) + "\n")
w(d + '/qa-report.md', """# QA: Drop Cap: Instagram Drop and Preorder Size Manager

Tested (Playwright, Chromium, 27 checks, all pass):
- Cap = stock + allowance with hand-checked sample numbers; reserving up to the cap works; the next order is blocked and not created
- Explicit waitlist add; cancelling a held order promotes the first waitlisted order that fits and skips one that does not (qty 5 vs 1 left)
- Oversell check flags a variant after stock is reduced and clears when restored
- COD toggle changes the payment list heading; prepaid pending list excludes paid orders; packing list content
- CSV export header and amount (price x qty); persistence after reload; Reset; print shows the packing list only; no horizontal overflow at 390px wide; no console errors

NOT tested:
- Firefox, Safari, mobile browsers
- Real drops with many hundreds of orders (performance)

Test script: daily/2026-12-04/lane-B/tests/test_dropcap.js (kept outside the product folder)
Deviation from spec: none

State: pass
""")
x, d = folder('d20261204-B10'); w(d + '/brief.md', brief(x, 'SizeRun.html'))
cover(d, 'SizeRun', 'Mark down the leftovers, not the whole store', 'Finds styles with a broken size run|Sell-through, weeks of cover and GMROI|Reorder, hold, mark down or clear', '#2f4b9b', 'Single HTML file. Sample data is made up (EXAMPLE).')
w(d + '/README.md', """# SizeRun: Broken Size and Markdown Tracker

Enter what you bought and sold per style, colour and size. SizeRun works out sell-through, weeks on the floor, weeks of cover, size-run health and GMROI, and tells you what to do with each style: REORDER, HOLD, MARK DOWN LEFTOVERS or CLEAR. It also shows how much stock at cost is sitting in broken size runs, so you mark down the leftovers instead of the whole range.

**What you get**
- One HTML file, no install, no account, works offline; data stays in your browser
- Style editor with colour and size lines (bought, sold, in stock), cost, price and received date
- Computed: sell-through %, weeks on floor, weeks of cover at the current sales rate, run health against your core sizes (default S, M, L), leftover sizes, GMROI
- Editable action rules and thresholds (reorder, clear, mark down, run intact)
- Summary of stock at cost on broken runs
- CSV import and export; 10 made-up EXAMPLE styles and Reset

**Who it is for:** Boutique owners and buyers.

**Notes**
- The sample styles are fictional. Replace them with yours or import a CSV (style, cost, price, received, colour, size, bought, sold).
- GMROI here = gross margin on units sold divided by the average of opening and current inventory at cost. The action rules are rules of thumb you can edit, not advice for your specific business.
- Your data lives in this browser only. Use Export CSV to keep a copy.

""" + price(x) + "\n")
w(d + '/qa-report.md', """# QA: SizeRun: Broken Size and Markdown Tracker

Tested (Playwright, Chromium, 31 checks, all pass), with values computed by hand before the test was written (as-of 2026-12-04):
- Wrap Dress: sell-through 25/30 = 83.3%, 64 days = 9.1 weeks, run health 1/3 = 33%, GMROI 1000/350 = 2.86, leftovers L:3 XL:2, action MARK DOWN LEFTOVERS
- Linen Shirt: 80.0%, 3.4 weeks, run health 100%, GMROI 2.67, cover 0.9 weeks, action REORDER
- Rule outputs for CLEAR (two styles), HOLD (too young to clear; broken run but under 8 weeks), MARK DOWN (second style), REORDER (second style)
- Summary: stock at cost on broken runs = 261 (100 + 36 + 125); counts per action
- Changing core sizes and editing a line recalculates; no NaN/Infinity for a new empty style
- CSV export (50 lines), edit-and-reimport roundtrip, re-import of the original, persistence after reload; no horizontal overflow at 390px wide; no console errors
- A deliberate formula mutation (GMROI average inventory) made 3 checks fail, so the tests detect errors

NOT tested:
- Firefox, Safari, mobile browsers
- Real store data; rule defaults are generic rules of thumb
- Time zones (all dates are plain calendar dates; weeks are counted from the as-of date you set)

Test script: daily/2026-12-04/lane-B/tests/test_sizerun.js (kept outside the product folder)
Deviation from spec: as-of date is a setting (not today's date automatically); CLEAR takes precedence over MARK DOWN when both would apply

State: pass
""")
# ---- B08 docx
x, d = folder('d20261204-B08')
shutil.copy('/tmp/claude-0/s4docs/Returns-Warranty-and-Genuine-Product-Policy-Pack.docx', d + '/Returns-Warranty-and-Genuine-Product-Policy-Pack.docx')
w(d + '/brief.md', brief(x, 'Returns-Warranty-and-Genuine-Product-Policy-Pack.docx'))
cover(d, 'Returns, Warranty and Genuine-Product Policy Pack', 'Counter-ready policies for mobile accessory shops', 'Defect vs change-of-mind returns|Warranty terms, claim form, supplier log|Counter script in English and Roman Urdu', '#2f5d8a', 'Shop admin templates. Not legal advice.')
w(d + '/README.md', """# Returns, Warranty and Genuine-Product Policy Pack

A Word pack of counter-ready policies for mobile accessory shops. It separates defect claims (warranty, supplier claims, proof of purchase) from change-of-mind returns, sets out honest wording for original, compatible and generic products, and gives your staff the same polite answers in English and Roman Urdu.

**What you get (8 pages, editable in Word)**
- Shop return policy to print and post: defect vs change of mind vs not returnable
- Warranty terms with exclusions (physical damage, liquid, unofficial chargers, burn marks, third-party repairs)
- Genuine-product notice with original / compatible / generic labels
- Counter script, English and Roman Urdu, for common arguments
- Warranty claim form and a supplier claim log (blank table)
- Receipt footer text (English, Roman Urdu and a one-line version)
- Notes page

**Who it is for:** Accessory shop owners and counter staff.

**Notes**
- Shop admin templates, not legal advice. Consumer rules vary by place and some rights cannot be limited by a shop policy: check your local rules and have the final wording reviewed. Promise only what your suppliers back up.
- Works in Word, LibreOffice and Google Docs (upload the file).

""" + price(x) + "\n")
w(d + '/qa-report.md', """# QA: Returns, Warranty and Genuine-Product Policy Pack

Tested:
- Built with python-docx; reopened with python-docx without errors
- Converted to PDF with LibreOffice headless: 8 pages; counter-script page checked visually
- Searched the text for TODO, TBD, lorem, XXX, undefined: none found ([bracketed fields] are intentional placeholders)
- All spec parts present: return policy, warranty terms and exclusions, genuine-product notice, counter script (English and Roman Urdu), claim form, supplier claim log, receipt footer, notes page

NOT tested:
- Microsoft Word itself, Google Docs import, printing on paper
- Legal or consumer-law review; Roman Urdu wording not reviewed by a native editor

Generator: tools/docs/d20261204_laneb_s3.py
Deviation from spec: none

State: pass
""")
print('packaged')
