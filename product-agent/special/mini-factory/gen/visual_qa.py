#!/usr/bin/env python3
"""Usage: python3 -I visual_qa.py BATCH_NAME [every_n=5]  -> renders every Nth product (xlsx/docx via LibreOffice, pdf via pdftoppm, html via Chromium) into montage sheets VIEW-NN.png and lists them in viewed.txt"""
import sys, os, glob, subprocess, tempfile, math
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); B = f'{H}/../out/BATCH-{sys.argv[1]}'; N = int(sys.argv[2]) if len(sys.argv) > 2 else 5; os.chdir(B)
T = tempfile.mkdtemp(); prods = sorted(d.rstrip('/') for d in glob.glob('*/'))[::N]; tiles = []; viewed = []
for p in prods:
    f = glob.glob(p + '/*.xlsx') or glob.glob(p + '/*.docx') or glob.glob(p + '/*.pdf') or glob.glob(p + '/*.html')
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
                subprocess.run(['pdftoppm', '-r', '50', '-png', '-f', str(pg_), '-l', str(pg_), pdf, f'{base}/q{pg_}'], capture_output=True); pages += sorted(glob.glob(f'{base}/q{pg_}-*.png'))[:1]
        else:
            subprocess.run(['pdftoppm', '-r', '45', '-png', '-f', '1', '-l', '2', pdf, base + '/p'], capture_output=True); pages = sorted(glob.glob(base + '/p-*.png'))[:2]
    for pg in pages: tiles.append((p, Image.open(pg).convert('RGB')))
    viewed.append(os.path.basename(f))
per = 12; sheets = math.ceil(len(tiles) / per)
for k in range(sheets):
    sh = Image.new('RGB', (1800, 1000), 'white')
    for i, (p, im) in enumerate(tiles[k * per:(k + 1) * per]):
        im.thumbnail((440, 330)); sh.paste(im, ((i % 4) * 450, (i // 4) * 335))
    sh.save(f'VIEW-{k + 1:02d}.png', optimize=True)
open('viewed.txt', 'w').write('\n'.join(viewed)); print(len(viewed), 'products rendered into', sheets, 'sheets')
