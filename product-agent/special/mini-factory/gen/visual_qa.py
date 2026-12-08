#!/usr/bin/env python3
"""Usage: python3 -I visual_qa.py BATCH_NAME [every_n=5]  -> renders every Nth product (xlsx/docx via LibreOffice, pdf via pdftoppm, html via Chromium) into montage sheets VIEW-NN.png and lists them in viewed.txt"""
import sys, os, glob, subprocess, tempfile, math
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); B = f'{H}/../out/' + (sys.argv[1] if sys.argv[1].startswith(('UPGRADE', 'BUNDLES', 'INTL')) else f'BATCH-{sys.argv[1]}'); N = int(sys.argv[2]) if len(sys.argv) > 2 else 5; DPI = sys.argv[3] if len(sys.argv) > 3 else '45'; PER = int(sys.argv[4]) if len(sys.argv) > 4 else 12; os.chdir(B)
T = tempfile.mkdtemp(); prods = sorted(d.rstrip('/') for d in glob.glob('*/'))[::N]; tiles = []; viewed = []
for p in prods:
    f = glob.glob(p + '/*.xlsx') or glob.glob(p + '/*.docx') or [x for x in glob.glob(p + '/*.pdf') if 'USAGE' not in x and 'lowink' not in x] or glob.glob(p + '/*.html')
    if not f: continue
    f = os.path.abspath(f[0]); base = f'{T}/{p}'; os.makedirs(base)
    if f.endswith('.html'):
        subprocess.run(['node', '-e', "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:700,height:900}});await p.goto('file://'+process.argv[1]);await p.screenshot({path:process.argv[2]});await b.close()})()", f, base + '/p-1.png'], env=dict(os.environ, NODE_PATH=subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()), capture_output=True)
        pages = [base + '/p-1.png']
    else:
        pdf = f if f.endswith('.pdf') else None
        if not pdf: subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', base, f], capture_output=True); pdf = glob.glob(base + '/*.pdf')[0]
        if f.endswith('.xlsx'):
            npg = int(subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout.split('Pages:')[1].split()[0]); want = [2]
            for pg_ in range(1, npg + 1):
                if 'Dashboard: numbers update' in subprocess.run(['pdftotext', '-f', str(pg_), '-l', str(pg_), pdf, '-'], capture_output=True, text=True).stdout: want.append(pg_); break
            pages = []
            for pg_ in want:
                subprocess.run(['pdftoppm', '-r', DPI, '-png', '-f', str(pg_), '-l', str(pg_), pdf, f'{base}/q{pg_}'], capture_output=True); pages += sorted(glob.glob(f'{base}/q{pg_}-*.png'))[:1]
        else:
            subprocess.run(['pdftoppm', '-r', DPI, '-png', '-f', '1', '-l', '2', pdf, base + '/p'], capture_output=True); pages = sorted(glob.glob(base + '/p-*.png'))[:2]
    for pg in pages: tiles.append((p, Image.open(pg).convert('RGB')))
    viewed.append(os.path.basename(f))
per = PER; sheets = math.ceil(len(tiles) / per)
for k in range(sheets):
    sh = Image.new('RGB', (1800, 1000 if PER == 12 else 1000), 'white')
    for i, (p, im) in enumerate(tiles[k * per:(k + 1) * per]):
        cw_, ch_ = (1800 // 4, 335) if PER == 12 else (1800 // 3, 500); im.thumbnail((cw_ - 10, ch_ - 10)); sh.paste(im, ((i % (4 if PER == 12 else 3)) * cw_, (i // (4 if PER == 12 else 3)) * ch_))
    sh.save(f'VIEW-{k + 1:02d}.png', optimize=True)
open('viewed.txt', 'w').write('\n'.join(viewed)); print(len(viewed), 'products rendered into', sheets, 'sheets')
