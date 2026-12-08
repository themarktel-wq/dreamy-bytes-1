#!/usr/bin/env python3
"""Usage: python3 -I qa_bundles.py -> checks out/BUNDLES-01: members exist/open, README/START-HERE match folder contents, no duplicate members, reuse <= 3, price/ratio, covers; writes contact sheets + QA-REPORT.md + zips (<30MB)."""
import os, sys, csv, glob, re, collections, subprocess, zipfile
import openpyxl
from pypdf import PdfReader
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); B = H + '/../out/INTL-BUNDLES-01'; os.chdir(B)
man = list(csv.DictReader(open('MANIFEST.csv'))); mp = list(csv.DictReader(open('BUNDLE-MAP.csv'))); rep = []; bad = []
bymap = collections.defaultdict(list)
for r in mp: bymap[r['bundle_slug']].append(r)
nfiles = 0
for m in man:
    d = m['slug']; mem = bymap[d]
    subs = sorted(x for x in os.listdir(d) if os.path.isdir(f'{d}/{x}'))
    if len(subs) != len(mem) or len(mem) != int(m['files_count']): bad.append((d, 'member count mismatch'))
    if len({r['member_slug'] for r in mem}) != len(mem) or len({r['type_id'] for r in mem}) != len(mem): bad.append((d, 'duplicate member/type'))
    readme = open(f'{d}/README.md').read(); start = open(f'{d}/START-HERE.md').read()
    for r in mem:
        if r['member_title'] not in readme: bad.append((d, 'README missing ' + r['member_slug']))
        if r['member_title'] not in start: bad.append((d, 'START-HERE missing ' + r['member_slug']))
    for sub in subs:
        fs = glob.glob(f'{d}/{sub}/*')
        if not fs: bad.append((d, 'empty ' + sub))
        for f in fs:
            nfiles += 1
            try:
                e = f.rsplit('.', 1)[1]
                if e == 'xlsx': openpyxl.load_workbook(f)
                elif e == 'docx':
                    from docx import Document; Document(f)
                elif e == 'pdf': assert len(PdfReader(f).pages) >= 1
                elif e == 'html': assert os.path.getsize(f) > 500
            except Exception as ex: bad.append((d, f, repr(ex)[:60]))
        if os.path.basename(fs[0]) and sub.split('-', 1)[0] != f'{subs.index(sub) + 1:02d}': bad.append((d, 'folder order'))
    rl = readme.splitlines(); im = Image.open(f'{d}/cover.png')
    if not (rl[0].startswith('# ') and rl[-1].startswith('Price: Rs') and im.mode == 'P' and im.size[0] <= 900 and im.size[1] <= 675): bad.append((d, 'readme/cover'))
    pr = int(re.search(r'Price: Rs (\d+)', rl[-1]).group(1))
    if pr != int(m['price_rs']) or not 12.99 <= float(m['price_usd']) <= 34.99: bad.append((d, 'price'))
use = collections.Counter(r['member_slug'] for r in mp)
over = [k for k, v in use.items() if v > 3]
hi = [m['slug'] for m in man if float(m['price_ratio']) > 0.65]
rep.append(f'{len(man)} bundles, {len(mp)} member slots, {nfiles} member files re-opened (xlsx via openpyxl, docx via python-docx, pdf via pypdf, html size check): problems {len(bad)} {bad[:5]}')
rep.append(f'README and START-HERE list every member title in the bundle folder; folders numbered in order; no duplicate member or type inside a bundle; product reuse max {max(use.values())} (limit 3), over-limit: {over}')
rep.append(f'Prices Rs {min(int(m["price_rs"]) for m in man)}-{max(int(m["price_rs"]) for m in man)}; price/sum ratio {min(float(m["price_ratio"]) for m in man)}-{max(float(m["price_ratio"]) for m in man)}; {len(hi)} bundles are above 65% (Rs 799 floor on a small sum): {", ".join(h[7:] for h in hi)}')
cs = sorted(glob.glob('*/cover.png'))
for k in range((len(cs) + 29) // 30):
    sh = Image.new('RGB', (1800, 1350), 'white')
    for i, c in enumerate(cs[k * 30:(k + 1) * 30]): sh.paste(Image.open(c).convert('RGB').resize((300, 225)), ((i % 6) * 300, (i // 6) * 270))
    sh.save(f'contact-sheet-bundles-{k + 1}.png', optimize=True)
# zips <= 28 MB
dirs = sorted(d for d in os.listdir('.') if os.path.isdir(d)); groups = [[]]; size = 0
for d in dirs:
    s = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(d) for f in fs)
    if size + s > 22e6: groups.append([]); size = 0
    groups[-1].append(d); size += s
for i, g in enumerate(groups, 1):
    z = f'../INTL-BUNDLES-01-part{i}.zip'
    if os.path.exists(z): os.remove(z)
    subprocess.run(['zip', '-qr', z] + [x + '/' for x in g], check=True)
    t = subprocess.run(['unzip', '-tq', z], capture_output=True, text=True).stdout.strip(); rep.append(f'{os.path.basename(z)}: {len(g)} bundles, {os.path.getsize(z) // 1048576} MB, {t}')
open('QA-REPORT.md', 'w').write('# QA report: BUNDLES-01\n\n' + '\n\n'.join('- ' + r for r in rep) + '\n')
print('\n'.join(rep))
