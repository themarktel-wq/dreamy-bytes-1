"""python3 package.py -> pack/<folder>/ (README.md, cover.png, files) + dropship-kits-10-products.zip"""
import os, shutil, subprocess, sys, zipfile
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); D = f'{HERE}/dist'; P = f'{HERE}/pack'
COVER = f'{HERE}/../../tools/covers/cover.py'
shutil.rmtree(P, ignore_errors=True); os.makedirs(P)
RATE = 280
STORES = [('pawpal-pet-store', 'PawPal Pet Store', 'Pet supplies', '#e8590c', 'pets and dog owners'), ('nestwise-home-store', 'NestWise Home Store', 'Home organising', '#2f7d5b', 'home organising and storage'), ('deskcraft-wfh-store', 'DeskCraft WFH Store', 'Desk and office', '#4f46e5', 'work-from-home and desk setups')]
def cover(folder, title, sub, bullets, acc, foot):
    out = f'{P}/{folder}/cover.png'
    subprocess.run([sys.executable, COVER, out, title, sub, bullets, acc, foot], check=True)
    im = Image.open(out).convert('RGB'); im.thumbnail((900, 675)); im.quantize(256, dither=Image.NONE).save(out, optimize=True)
def readme(folder, title, desc, feats, who, rs, extra=''):
    t = f"# {title}\n\n{desc}\n\n## What you get\n" + ''.join(f'- {f}\n' for f in feats) + f"\n## Who it is for\n{who}\n\n## Honest notes\n{extra}\n\nPrice: Rs {rs} (USD {rs / RATE:.2f})\n"
    open(f'{P}/{folder}/README.md', 'w', encoding='utf-8').write(t)
def mk(folder): os.makedirs(f'{P}/{folder}', exist_ok=True); return f'{P}/{folder}'
LIST = []
for i, (slug, name, niche, acc, who) in enumerate(STORES, 1):
    f = f'{i:02d}-{slug}'; d = mk(f); shutil.copy(f'{D}/{slug}.html', f'{d}/index.html')
    cover(f, name, f'Ready-made online store for {niche.lower()}', '8 products with cart and checkout|Edit everything in the browser|Export and host anywhere', acc, 'One HTML file. No monthly fee.')
    readme(f, f'{name} - Ready-Made Online Store', f'A complete, good-looking store for {who}. Open index.html: 8 products, shopping cart, free-shipping progress bar, product pop-ups, FAQ, policies and a mobile layout. Click the small gear to change brand name, colours, products, prices and policies, then press Export to download your own copy.',
           ['8 sample products with prices, bullets and clean illustrations', 'Cart drawer with quantity, subtotal and free-shipping bar (remembers the cart)', 'In-browser editor: brand, colours, products, prices, policies, FAQ', 'Export button: saves your finished store as a single HTML file', 'Phone and desktop layouts, tested in Chromium', 'Set a checkout link (Shopify/Stripe/WhatsApp) to take real orders'], f'Anyone who wants to launch a {niche.lower()} store quickly, or sell ready stores to clients.', 1499,
           'The product pictures are drawn placeholders: replace them with your supplier photos. The built-in checkout is a demo until you paste your own checkout link. Policies are drafts, not legal advice. No sales are promised.')
    LIST.append(f)
for i, (slug, name, niche, acc, who) in enumerate(STORES, 4):
    f = f'{i:02d}-{slug}-30-ads'; d = mk(f); os.makedirs(f'{d}/ads')
    for fn in os.listdir(f'{D}/ads/{slug}'):
        if fn.endswith('.png'): shutil.copy(f'{D}/ads/{slug}/{fn}', f'{d}/ads/{fn}')
    for fn in ('captions.csv', 'video-scripts.txt'): shutil.copy(f'{D}/ads/{slug}/{fn}', f'{d}/{fn}')
    cover(f, f'{name}: 30 Ready Ads', '30 ad images + captions + video scripts', '30 PNG ads 1080x1350|30 captions in a CSV|10 short video scripts', acc, 'Facebook / Instagram / TikTok ready')
    readme(f, f'{name} - 30 Ready Ads Pack', f'30 finished ad images (1080x1350, six layouts), a CSV of 30 matching captions and headlines, and 10 short UGC-style video scripts for the {name} products.',
           ['30 PNG ad images, 1080x1350', 'captions.csv: primary text, headline, description and button for every ad', '10 video scripts: hook, problem, demo, call to action', 'Matches the ready store of the same name'], 'Store owners who need ad creative today, and freelancers who resell ad packs.', 999,
           'Ads use drawn product illustrations: swap in real photos of your product before running them. Captions make no result claims and no fake reviews. Check each platform\'s ad rules.')
    LIST.append(f)
f = '07-60-product-listings-shopify'; d = mk(f); shutil.copy(f'{D}/listings/shopify-products-60.csv', f'{d}/shopify-products-60.csv')
cover(f, '60 Product Listings', 'Shopify import CSV, ready to edit', '60 listings in 6 niches|Titles, bullets, tags, SEO|Imports as drafts', '#0b7285', 'Drafts only - add your photos')
readme(f, '60 Ready Product Listings (Shopify CSV)', 'Sixty complete product listings in six niches (pet, home organising, desk and office, kitchen, travel, car and outdoors). Import the CSV into Shopify and every product is created as a draft with title, description, tags and SEO fields.',
       ['60 unique products in 6 groups of 10', 'Shopify import format, all set to draft', 'Titles, benefit bullets, descriptions, tags, SEO title and description', 'Prices are suggestions: edit to match your supplier cost'], 'New and growing Shopify stores that need listings fast.', 1299,
       'Images are blank: add your own. The CSV was validated for format by script but not imported into a live Shopify store. Descriptions avoid medical and result claims; still read them before publishing.')
LIST.append(f)
f = '08-ai-dropship-autopilot-n8n'; d = mk(f); shutil.copytree(f'{HERE}/n8n/workflows', f'{d}/workflows')
# setup guide
import json
guide = '# Setup guide\n\nImport each JSON in n8n (Workflows > Import from file), add credentials, edit the Config node, then activate.\n\n'
sys.path.insert(0, f'{HERE}/../../tools/n8n')
for fn in sorted(os.listdir(f'{d}/workflows')):
    w = json.load(open(f'{d}/workflows/{fn}')); guide += f'## {fn}\n'
    guide += ([n for n in w['nodes'] if 'stickyNote' in n['type']][0]['parameters']['content']) + '\n\n'
open(f'{d}/SETUP.md', 'w').write(guide + '\nShared Google Sheet: tab Orders with header row order, email, first, items, address, phone, total, date, tracking, status, ship_date, review_asked, delay_noticed. Extra tabs: Reminders, Descriptions.\n')
cover(f, 'AI Dropship Autopilot', '8 n8n automations for a dropship store', 'Orders, tracking, reviews|AI cart recovery and copy|Late-delivery watch + digest', '#862e9c', 'Import the JSON into n8n')
readme(f, 'AI Dropship Autopilot - 8 n8n Workflows', 'Eight n8n workflows that run the boring parts of a dropship store: order to supplier, tracking emails, AI abandoned-cart reminders, AI product descriptions, review requests, late-delivery warnings, a daily digest and COD confirmation SMS.',
       ['01 Order to supplier (log, brief supplier, confirm to customer)', '02 Tracking updater', '03 Abandoned cart with an AI-written email', '04 AI product description writer', '05 Review request after delivery', '06 Late delivery watch', '07 Daily sales digest', '08 COD confirmation SMS', 'SETUP.md and setup notes per workflow'], 'Dropship owners who already use (or want to try) n8n with Shopify and Google Sheets.', 1999,
       'All 8 workflows pass a built-in simulator that runs the logic with sample data. They were NOT run on a live n8n server: expect to fix small credential or field-name issues on first import. You supply your own AI key (cost is yours).')
LIST.append(f)
f = '09-store-policies-and-support-pack'; d = mk(f)
for fn in os.listdir(f'{D}/docs'): shutil.copy(f'{D}/docs/{fn}', f'{d}/{fn}')
cover(f, 'Policies and Support Pack', 'Store policies, 51 replies, dispute kit', '6 policy drafts|51 customer replies|Dispute evidence + letters', '#c92a2a', 'Editable Word documents')
readme(f, 'Store Policies and Support Pack (Word)', 'Three editable Word documents: store policies (shipping, returns, damaged items, contact, privacy, terms), 51 ready customer-support replies, and a payment-dispute response kit with an evidence checklist and letter for each dispute type.',
       ['01 Store policies pack (6 drafts)', '02 Support macros: 51 replies in 8 categories', '03 Dispute response kit: 6 reasons, evidence lists, letters', 'Prevention checklist'], 'Anyone launching a store who wants calm, professional answers ready.', 1299,
       'These are drafts, not legal advice. Laws differ by country: have a qualified person review the policies before publishing. Dispute outcomes are decided by banks and are not guaranteed.')
LIST.append(f)
f = '10-30-day-launch-roadmap-and-tracker'; d = mk(f)
for fn in os.listdir(f'{D}/roadmap'): shutil.copy(f'{D}/roadmap/{fn}', f'{d}/{fn}')
cover(f, '30-Day Launch Roadmap', 'Day-by-day plan + Excel tracker', '30 daily tasks|Budget, suppliers, ad log|KPI sheet with formulas', '#e67700', 'Excel + Word')
readme(f, '30-Day Dropship Launch Roadmap + Excel Tracker', 'A day-by-day plan from picking products to reviewing results, plus an Excel workbook with the task list, budget, supplier comparison, ad test log and weekly KPIs. Formulas calculate landed cost, cost per order, conversion, profit and ROAS for you.',
       ['Roadmap in Word: 30 one-task days in 6 phases', 'Excel: Roadmap (status dropdown + progress), Budget, Suppliers, Ad log, KPI', 'Yellow cells are inputs; everything else is calculated', 'Simple rules that save money'], 'First-time sellers who want a clear path and not a pile of tools.', 999,
       'It is a plan, not a promise of sales. Formulas were checked by recalculating in LibreOffice.')
LIST.append(f)
# bundle zip
z = f'{HERE}/dropship-kits-10-products.zip'
with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
    for root, _, files in os.walk(P):
        for fn in files:
            fp = os.path.join(root, fn); zf.write(fp, os.path.relpath(fp, P))
print(len(LIST), 'products', round(os.path.getsize(z) / 1e6, 2), 'MB')
