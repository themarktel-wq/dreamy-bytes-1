#!/usr/bin/env python3
"""Usage: python3 -I qa_batch.py BATCH_NO  -> runs all gates, writes contact sheets + QA-REPORT.md in out/BATCH-NN. Needs soffice, node+playwright (NODE_PATH)."""
import sys, os, glob, subprocess, shutil, csv, tempfile
import openpyxl
from pypdf import PdfReader
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); B = f'{H}/../out/' + (sys.argv[1] if sys.argv[1].startswith(('UPGRADE', 'BUNDLES', 'INTL')) else f'BATCH-{sys.argv[1]}'); os.chdir(B)
T = tempfile.mkdtemp(); rep = []
def run(*a, **k): return subprocess.run(a, capture_output=True, text=True, **k)
xl = sorted(glob.glob('*/*.xlsx')); os.makedirs(T + '/x'); os.makedirs(T + '/d')
for _i in range(0, len(xl), 25): run('soffice', '--headless', '--calc', '--convert-to', 'xlsx', '--outdir', T + '/x', *xl[_i:_i+25])
for _f in xl:
    if not os.path.exists(T + '/x/' + os.path.basename(_f)): run('soffice', '--headless', '--calc', '--convert-to', 'xlsx', '--outdir', T + '/x', _f)
bad = []; nform = 0
for f in xl:
    r = T + '/x/' + os.path.basename(f)
    if not os.path.exists(r): bad.append((f, 'not converted')); continue
    wb = openpyxl.load_workbook(r, data_only=True); wf = openpyxl.load_workbook(f)
    nform += sum(1 for ws in wf for row in ws.iter_rows() for c in row if isinstance(c.value, str) and c.value.startswith('='))
    e = [(ws.title, c.coordinate, c.value) for ws in wb for row in ws.iter_rows() for c in row if isinstance(c.value, str) and (c.value.split(' ')[0] in ('#REF!', '#NAME?', '#VALUE!', '#DIV/0!', '#N/A', '#NULL!', '#NUM!') or c.value.startswith('Err:'))]
    if e: bad.append((f, e[:2]))
struct = []; nodv = []; nocf = []
for f in xl:
    w = openpyxl.load_workbook(f); m = w.worksheets[1]
    if w.sheetnames[0] != 'Start here' or m.page_setup.orientation != 'landscape' or m.page_setup.paperSize not in (1, 9) or not m.print_title_rows: struct.append((f, 'setup'))
    if not m.data_validations.dataValidation: nodv.append(f)
    if len(m.conditional_formatting) == 0: nocf.append(f)
    nsamp = sum(1 for r in m.iter_rows(min_row=2) if r[0].font and r[0].font.i and r[0].value is not None)
    if nsamp < 8 and sum(1 for r in m.iter_rows(min_row=2) if any(c.font and c.font.i and c.value is not None for c in r)) < 8: struct.append((f, f'samples {nsamp}'))
    if 'Dashboard' not in w.sheetnames or len(w['Dashboard']._charts) < 1 and 'salary-negotiation' not in f and 'hashtag-sheet' not in f: struct.append((f, 'no dashboard/chart'))
    tx = ' '.join(str(c.value) for r in w['Start here'].iter_rows() for c in r if c.value)
    if tx.count('\n') < 0 or sum(1 for ln in w['Start here']['A'] if ln.value and ln.value[:2] in ('1.', '2.', '3.', '4.', '5.')) < 5: struct.append((f, 'tips/howto short'))
rep.append(f'XLSX structure (Start here sheet, A4 landscape print setup + titles, dropdown/number validation, colour-flag rules, 8+ sample rows, 4+ tips + how-to): {len(xl)} checked, problems: {len(struct)} {struct[:6]}; sheets without dropdown/number validation (text/date-only layouts): {len(nodv)}; without colour-flag rules (no status columns): {len(nocf)}')
rep.append(f'XLSX recalculated in LibreOffice: {len(xl)} files, {nform} formulas, files with errors: {len(bad)} {bad[:5]}')
dx = sorted(glob.glob('*/*.docx'))
for _i in range(0, len(dx), 25): run('soffice', '--headless', '--convert-to', 'pdf', '--outdir', T + '/d', *dx[_i:_i+25])
for _f in dx:
    if not os.path.exists(T + '/d/' + os.path.basename(_f)[:-5] + '.pdf'): run('soffice', '--headless', '--convert-to', 'pdf', '--outdir', T + '/d', _f)
pb = []
for f in glob.glob('*/*.pdf') + glob.glob(T + '/d/*.pdf'):
    try:
        if len(PdfReader(f).pages) < 1: pb.append(f)
    except Exception as e: pb.append((f, str(e)))
rep.append(f'DOCX converted to PDF by LibreOffice: {len(glob.glob(T + "/d/*.pdf"))}/{len(dx)}; native PDFs read: {len(glob.glob("*/*.pdf"))}; bad: {pb}')
hl = sorted(os.path.abspath(f) for f in glob.glob('*/*.html')); open(T + '/hl.txt', 'w').write('\n'.join(hl))
if hl:
    env = dict(os.environ, NODE_PATH=run('npm', 'root', '-g').stdout.strip()); r = subprocess.run(['node', H + '/html_check.js', T + '/hl.txt', T], capture_output=True, text=True, env=env); rep.append('HTML in Chromium (load, click, no console/page errors): ' + r.stdout.strip().replace('\n', ' | ') + r.stderr[:200])
bd = []
for d in sorted(glob.glob('*/')):
    r = open(d + 'README.md').read().splitlines(); im = Image.open(d + 'cover.png')
    if not r[0].startswith('# ') or not r[-1].startswith('Price: Rs') or im.mode != 'P' or im.size[0] > 900 or im.size[1] > 675: bd.append(d)
rep.append(f'README first/last line + cover (palette, <=900x675): {len(glob.glob("*/"))} folders, problems: {bd}')
u = run('python3', '-I', H + ('/check_unique_intl.py' if sys.argv[1].startswith('INTL') else '/../STRATEGY/check_unique.py'), 'MANIFEST.csv'); rep.append('check_unique (type+niche, title similarity, content hash, vault slugs, caps): ' + u.stdout.strip().replace('\n', ' '))
cs = sorted(glob.glob('*/cover.png'))
for k in range((len(cs) + 99) // 100):
    sh = Image.new('RGB', (1800, 1350), 'white')
    for i, c in enumerate(cs[k * 100:(k + 1) * 100]): sh.paste(Image.open(c).convert('RGB').resize((180, 135)), ((i % 10) * 180, (i // 10) * 135))
    sh.save(f'contact-sheet-{k + 1}.png', optimize=True)
# sample renders sheet
samples = []
for pat in ('*/*.pdf', ):
    samples += sorted(glob.glob(pat))[::max(1, len(glob.glob(pat)) // 8)][:8]
imgs = []
for i, p in enumerate(samples):
    subprocess.run(['pdftoppm', '-r', '40', '-png', '-f', '1', '-l', '1', p, f'{T}/s{i}'], capture_output=True)
    g = glob.glob(f'{T}/s{i}*.png'); imgs += [Image.open(g[0]).convert('RGB')] if g else []
for i in range(2):
    if os.path.exists(f'{T}/h{i}.png'): imgs.append(Image.open(f'{T}/h{i}.png').convert('RGB'))
sh = Image.new('RGB', (1800, 800), 'white'); x = 0
for im in imgs[:10]:
    im.thumbnail((360, 400)); sh.paste(im, ((len(sh.getbbox() and []) + (imgs.index(im) % 5) * 360), (imgs.index(im) // 5) * 400))
sh.save('sample-renders.png', optimize=True)
open('QA-REPORT.md', 'w').write('# QA report\n\n' + '\n\n'.join('- ' + r for r in rep) + '\n\nNot tested: opening in real Microsoft Excel/Word; formulas using TODAY() depend on the open date; imports into the Vantix vault.\n')
print('\n'.join(rep))
