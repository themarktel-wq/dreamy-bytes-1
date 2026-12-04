"""Builds the vault pack: python3 package.py  ->  pack/<slug>/{index.html,README.md,cover.png} and ai-dropship-10-products.zip"""
import os, shutil, subprocess, zipfile
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
COVER = os.path.join(HERE, '..', '..', 'tools', 'covers', 'cover.py')
PK = 280
P = [
 ('p01-winner-radar', 'winner-radar-product-research-workbench', 'Winner Radar: AI-Era Product Research Workbench', 49, '#6d5efc', 'Score and rank product ideas before you spend', ['Radar score out of 100', 'Red-flag detector + validation checklist', '12 ready AI research prompts'],
  'Stop guessing which product to test. Winner Radar scores every idea on seven honest ratings plus real unit economics, draws a radar chart, flags red flags automatically, and writes 12 ready-to-paste AI research prompts for each product.',
  ['Radar Score out of 100 from 7 ratings and real profit per order', 'Break-even ROAS and max CPA for every product', 'Automatic red flags: money-losing, thin margin, no demand proof, slow shipping, crowded niche', 'Compare up to 4 products on one overlaid radar chart', '6-point validation checklist so you do not spend before you verify', '12 AI prompts per product (audience, pain words, angles, objections, supplier questions, honest claims, test plan)', 'Shortlist page you can print; CSV export; sample data included', 'Offline, one file, nothing leaves your browser'], 'dropshippers and ecommerce sellers choosing which product to test next'),
 ('p02-profitpilot', 'profitpilot-dropshipping-profit-and-scale-simulator', 'ProfitPilot: True Profit and 30-Day Scale Simulator', 39, '#10b981', 'Know your real profit and cash needs before ads', ['Break-even ROAS + CPA', '30-day scaling simulation', 'Stress test + cash needed'],
  'Most stores look profitable on paper and lose money after ads, refunds and fees. ProfitPilot shows the true profit per order, the break-even ROAS, a 30-day scaling simulation with rising CPM and falling conversion, stress tests, and the cash you must hold.',
  ['True profit per order including fees, refunds, disputes and unpaid orders', 'Break-even ROAS and target ROAS for 10% or 20% profit', 'Ad funnel: CPM, CTR, CVR to CPA with a colour heat-grid', '30-day simulator: budget rises only on profitable days, CPM rises, conversion slips', 'Cash balance chart with payout delay: see the cash you need at the worst point', 'Stress test: CPM up, conversion down, returns doubled, cost up, slow payouts', 'Price ladder and the lowest price for a chosen break-even ROAS', 'Save and compare scenarios; CSV export; offline'], 'anyone running or planning paid ads for a dropshipping or ecommerce product'),
 ('p03-adforge', 'adforge-studio-ad-hooks-scripts-copy-and-image-prompts', 'AdForge Studio: Ad Hooks, Scripts, Copy and AI Image Prompts', 39, '#f97316', 'One brief in, a whole ad test out', ['48 hooks from 12 frameworks', 'UGC scripts + ad copy', 'Test matrix + claim guard'],
  'Fill in one product brief and AdForge Studio builds 48 hooks, three video script formats with timings, ad copy in three lengths, 12 AI image prompts, a named creative test matrix with kill and scale lines, and a claim checker that flags risky wording.',
  ['48 hooks from 12 proven frameworks, filled with your words', '3 UGC / demo / review script formats with timecodes and shot notes', 'Primary text in short, medium and long, plus headlines, with character counts', '12 AI image prompts with a built-in avoid list', 'Creative test matrix: ad names, budgets, kill and scale lines from your break-even CPA', 'Claim guard: flags guarantees, health and weight claims, fake urgency, brand names and more', 'Starred library, copy buttons, CSV export; offline'], 'sellers who create their own Meta, TikTok or Shorts ads'),
 ('p04-supplier-shield', 'supplier-shield-vetting-sample-and-shipping-tracker', 'Supplier Shield: Vet, Sample, Track and Negotiate', 39, '#0ea5e9', 'Know a supplier before it costs you', ['20-point weighted vetting', 'Shipping-truth log', '10 negotiation messages'],
  'Supplier Shield scores suppliers with a 20-point weighted checklist and red flags, tracks samples against the listing, logs real delivery times against the promise, and gives you ten negotiation messages with your details filled in.',
  ['20-point weighted vetting checklist with RED stop-flags', 'Trust score and a clear verdict: do not order, find out more, order a sample', 'Sample tracker with listing-vs-reality gap', 'Shipping reality log: average, median, worst and % later than promised', '10 negotiation and follow-up messages (samples, lead time, price breaks, late, damaged and more)', 'Landed-cost scoreboard comparing suppliers; CSV export; offline'], 'dropshippers choosing or monitoring suppliers'),
 ('p05-storeaudit', 'storeaudit-100-ecommerce-store-conversion-audit', 'StoreAudit 100: Ecommerce Store Conversion Audit', 29, '#ec4899', '100 checks, one prioritised fix list', ['100-point audit', 'Impact vs effort fix list', 'Printable report'],
  'StoreAudit 100 walks you through 100 checks across homepage, collections, product page, trust, checkout, speed, compliance and post-purchase, scores each section, and turns your failures into a fix list sorted by payoff.',
  ['100 weighted checks in 8 sections', 'Section scores, overall grade and score history to see progress', 'Fix list sorted by impact and effort with Quick win and Big one labels', 'Funnel check against approximate public benchmarks (clearly sourced and labelled)', 'Printable report; CSV export; offline'], 'store owners who have traffic but few sales, and freelancers who audit stores'),
 ('p06-launch-command', 'launch-command-center-ad-test-kill-hold-scale-engine', 'Launch Command Center: Ad Test Kill, Hold or Scale Engine', 49, '#ef4444', 'Stop guessing: every ad gets a clear verdict', ['Kill / hold / scale verdicts', 'Fix hook, body, page or checkout', '30-day test plan'],
  'Log your daily ad numbers and Launch Command Center gives every ad a clear verdict with the reason: kill, hold, scale, or fix the hook, body, landing page or checkout. Thresholds are editable and based on your break-even CPA.',
  ['Rules engine: WAIT, KILL, SCALE, FIX HOOK, FIX BODY, FIX LANDING PAGE, FIX CHECKOUT, HOLD', 'Every verdict comes with a plain-English reason and your numbers', 'Daily log by ad with hook rate, hold rate, add-to-cart rate and CPA', 'Charts: spend vs revenue, CPA by ad', '14-day scale planner with small budget steps', '30-day plan checklist and a post-mortem log; CSV export; offline'], 'sellers testing creatives on Meta, TikTok or similar'),
 ('p07-support-vault', 'support-and-dispute-vault-macros-and-chargeback-kit', 'Support and Dispute Vault: Macros, Chargeback Kit and Risk Screen', 29, '#14b8a6', 'Answer fast. Prove it when it matters.', ['51 support macros in 3 tones', 'Dispute evidence kits', 'Policy and delay-notice builders'],
  'Fifty-one customer support macros in three tones, dispute evidence checklists with a response builder, policy drafts, a delay notice builder, an order risk screen and a dispute log with deadlines and a rolling dispute-rate meter.',
  ['51 reply macros in 8 categories, tone switch (friendly, neutral, formal), your details filled in', 'Dispute evidence kit for 6 reasons with checklist and response draft', 'Shipping, returns and damaged-item policy drafts (not legal advice)', 'Delay notice builder', 'Order risk screen with a ship, verify or hold result', 'Dispute log with days left and dispute-rate warning; offline'], 'stores that handle their own customer support and payment disputes'),
 ('p08-niche-spinner', 'niche-spinner-product-idea-slot-machine', 'Niche Spinner: The Product Idea Slot Machine', 29, '#a855f7', 'Spin ideas. Test them. Keep the good ones.', ['Slot-machine idea generator', 'Season radar', 'SCAMPER lab + scorecard'],
  'A fun product-idea machine: spin a problem, an audience, a product type and an angle to get fresh ideas, then test them with SCAMPER questions, kill questions, a quick scorecard, a season radar and a voting board.',
  ['Four reels with lock buttons, over 300,000 combinations', 'Instant one-line pitch, ad hook and product title for every spin', 'SCAMPER lab and 5 kill questions for any saved idea', 'Season radar of gifting and routine moments (moving dates flagged)', 'Scorecard and brainstorm board with votes; CSV export; offline'], 'anyone searching for a product or niche to test'),
 ('p09-bundle-lab', 'bundle-and-pricing-lab-aov-booster', 'Bundle and Pricing Lab: AOV Booster', 39, '#f59e0b', 'Raise order value without giving margin away', ['Bundle designer + margin guard', 'AOV simulator', 'Free-shipping threshold finder'],
  'Design bundles and quantity discounts with margin guardrails, simulate how much bundles, upsells and a free-shipping nudge could add to your monthly profit, and find a sensible free-shipping threshold and price endings.',
  ['Bundle designer with compare-at, customer saving and margin guard', 'Quantity tier table and profit chart', 'AOV simulator: bundles, post-purchase upsell and shipping nudge to monthly profit lift', 'Free-shipping threshold finder from your order-value mix', 'Price endings and honest compare-at price ideas; printable summary; offline'], 'sellers who want higher order value without hurting profit'),
 ('p10-tycoon', 'dropship-tycoon-30-day-practice-sandbox', 'Dropship Tycoon: The 30-Day Practice Sandbox', 29, '#22c55e', '30 days. Pretend money. Real lessons.', ['Run a virtual store', 'Margins, CPM, cash flow, refunds', 'Replayable seeds + scores'],
  'A practice game: run a virtual dropshipping store for 30 days with $1,000 of pretend money. Choose products, creatives, prices and budgets and see what real margins, ad costs, payout delays and refunds do to your cash. Replay the same world to improve.',
  ['6 products, 3 creatives each, price and budget controls', 'Payout delays, refunds, supplier delays, viral spikes and cost spikes', 'A plain-English tip after every day explaining what happened', '10-lesson handbook; grade A to F; local score table', 'Seeded worlds: same seed, same luck, so you can replay and compare; offline'], 'beginners who want to learn without losing money, and teams training new staff'),
]
out = os.path.join(HERE, 'pack')
shutil.rmtree(out, ignore_errors=True)
os.makedirs(out)
for src, slug, name, usd, acc, sub, bullets, desc, feats, who in P:
    d = os.path.join(out, slug)
    os.makedirs(d)
    shutil.copy(os.path.join(HERE, 'dist', src + '.html'), os.path.join(d, 'index.html'))
    subprocess.run(['python3', COVER, os.path.join(d, 'cover.png'), name.split(':')[0], sub, '|'.join(bullets), acc, 'Single HTML file  |  Works offline  |  Your data stays in your browser'], check=True)
    im = Image.open(os.path.join(d, 'cover.png')).convert('RGB')
    im.thumbnail((900, 675))
    im.quantize(128, method=Image.MEDIANCUT, dither=Image.NONE).save(os.path.join(d, 'cover.png'), optimize=True)
    readme = f"""# {name}

{desc}

**Features**

""" + '\n'.join('- ' + f for f in feats) + f"""

**Who it is for:** {who}.

**How it works:** open `index.html` in any modern browser. No account, no internet needed, no tracking. Your data is saved in your browser; use Export and Import to back it up or move it.

**Good to know:** this tool does arithmetic and templates on the numbers you enter. It does not look up live market data and it does not promise results or income. AI prompts and templates are starting points for you to check.

Price: Rs {usd * PK:,} (USD {usd})
"""
    open(os.path.join(d, 'README.md'), 'w', encoding='utf-8').write(readme)
total = sum(p[3] for p in P)
zp = os.path.join(HERE, 'ai-dropship-10-products.zip')
if os.path.exists(zp): os.remove(zp)
with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for r, _, fs in os.walk(out):
        for f in fs:
            full = os.path.join(r, f); z.write(full, os.path.relpath(full, out))
print('products', len(P), 'sum USD', total, 'zip KB', round(os.path.getsize(zp) / 1024))
