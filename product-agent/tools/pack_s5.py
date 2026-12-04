# Usage: python3 -I pack_s5.py YYYY-MM-DD OUT_DIR [REPO_ROOT]. Merges delivered lane products into vault packs (max 30 per zip, covers shrunk, no qa/brief files).
import os, sys, json, glob, shutil, zipfile, re
from PIL import Image
DAY = sys.argv[1]
REPO = sys.argv[3] if len(sys.argv) > 3 else os.getcwd()
base = REPO + '/product-agent/daily/' + DAY
out = sys.argv[2]
shutil.rmtree(out, ignore_errors=True)
os.makedirs(out + '/stage')
prods = []
for lane in 'ABCD':
    delivered = {}
    for f in sorted(glob.glob(f'{base}/lane-{lane}/status-*.json')):
        for p in json.load(open(f)):
            if p.get('state') == 'delivered': delivered[p['slug']] = dict(p, lane=lane)
    # products built and QA-passed but whose status file was never written (session hit the usage limit)
    listed = set()
    for f in glob.glob(f'{base}/lane-{lane}/status-*.json'):
        listed |= {p['slug'] for p in json.load(open(f))}
    pdir = f'{base}/lane-{lane}/products'
    for slug in (sorted(os.listdir(pdir)) if os.path.isdir(pdir) else []):
        qa = f'{pdir}/{slug}/qa-report.md'
        if slug not in listed and os.path.exists(qa):
            t = open(qa, encoding='utf-8', errors='ignore').read().lower()
            if 'result: pass' in t or ('pass' in t and 'fail' not in t.split('not tested')[0]):
                delivered[slug] = {'name': slug.replace('-', ' ').title(), 'slug': slug, 'state': 'delivered', 'lane': lane, 'unlisted': True}
                print('UNLISTED but QA pass:', lane, slug)
    for slug, p in delivered.items():
        src = f'{base}/lane-{lane}/products/{slug}'
        if not os.path.isdir(src): print('MISSING folder', lane, slug); continue
        prods.append((lane, slug, p, src))
print('delivered', len(prods))
# duplicates by name (case-insensitive)
seen = {}
for lane, slug, p, src in prods:
    k = re.sub(r'[^a-z0-9]', '', p['name'].lower())
    if k in seen: print('DUPLICATE NAME', p['name'], seen[k])
    seen[k] = p['name']
EXCL = {'qa', 'brief.md', 'qa-report.md', 'evidence-card.md', 'sources.md', 'meta-ads.md', 'landing-page', 'tests', '__pycache__', 'node_modules'}
bad = []
for lane, slug, p, src in prods:
    dst = f'{out}/stage/{slug}'
    os.makedirs(dst)
    for name in os.listdir(src):
        if name in EXCL or name.startswith('.'): continue
        s = os.path.join(src, name)
        if os.path.isdir(s): shutil.copytree(s, f'{dst}/{name}', ignore=shutil.ignore_patterns('qa', 'tests', '__pycache__', 'node_modules'))
        else: shutil.copy(s, dst)
    cv = f'{dst}/cover.png'
    if os.path.exists(cv):
        im = Image.open(cv).convert('RGB')
        im.thumbnail((720, 540))
        im.quantize(96, method=Image.MEDIANCUT, dither=Image.NONE).save(cv, optimize=True)
    if not (os.path.exists(f'{dst}/README.md') and os.path.exists(cv)): bad.append(slug)
    else:
        first = open(f'{dst}/README.md', encoding='utf-8').readline()
        if not first.startswith('# '): bad.append(slug + ' (README first line not "# ")')
print('folders with problems:', bad)
slugs = sorted(os.listdir(out + '/stage'))
chunks = [slugs[i:i + 30] for i in range(0, len(slugs), 30)]
names = []
for n, ch in enumerate(chunks, 1):
    zp = f'{out}/pack-{n:02d}.zip'
    with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for s in ch:
            for root, _, files in os.walk(f'{out}/stage/{s}'):
                for fn in files:
                    full = os.path.join(root, fn)
                    z.write(full, os.path.relpath(full, out + '/stage'))
    print(zp, len(ch), 'products', round(os.path.getsize(zp) / 1048576, 2), 'MB')
    names.append((zp, ch))
json.dump({'delivered': [(l, s, p['name'], p.get('type'), p.get('software')) for l, s, p, _ in prods], 'packs': [(os.path.basename(z), len(c)) for z, c in names]}, open(out + '/index.json', 'w'), indent=1)
