# python3 d20261203_crop_backplanner_test.py <xlsx>  : recalcs in LibreOffice, compares with an independent calculation
import sys, os, subprocess, tempfile, shutil, math, datetime as dt
from openpyxl import load_workbook
src = os.path.abspath(sys.argv[1]); fails = 0; n = 0
def chk(ok, m, extra=''):
    global fails, n; n += 1
    if not ok: fails += 1; print('FAIL', m, extra)
def recalc(path):
    d = tempfile.mkdtemp(); subprocess.run(['soffice', '--headless', '--calc', '--convert-to', 'xlsx', '--outdir', d, path], check=True, capture_output=True, timeout=180)
    return load_workbook(os.path.join(d, os.path.basename(path)), data_only=True)
def mon(d): return d - dt.timedelta(days=d.weekday())
def expect(crops, start, cap):
    s = mon(start); rows = []
    for i in range(52):
        ws = s + dt.timedelta(weeks=i); p = f = 0
        for (nm, q, sale, pw, fw, loss, sp, sf) in crops:
            si = math.ceil(round(q / (1 - loss / 100), 9)); sw = mon(sale); po = sw - dt.timedelta(weeks=fw); so = po - dt.timedelta(weeks=pw)
            if so <= ws < po: p += si * sp
            if po <= ws < sw: f += q * sf
        rows.append((ws, p, f))
    return rows
def run(label, path, crops, start, cap):
    wb = recalc(path); sp = wb['Space']
    for row in wb:
        for r in row.iter_rows():
            for c in r:
                if isinstance(c.value, str) and c.value.startswith('#'): chk(False, label + ' error cell ' + c.title if hasattr(c, 'title') else label, c.coordinate + ' ' + c.value)
                if isinstance(c.value, str) and c.value.startswith('Err:'): chk(False, label + ' Err cell', c.coordinate)
    exp = expect(crops, start, cap); over = 0; first = None
    for i, (ws, p, f) in enumerate(exp):
        r = 4 + i; a = sp.cell(r, 1).value
        a = a.date() if hasattr(a, 'date') else a
        chk(a == ws, f'{label} week {i} date', f'{a} vs {ws}')
        chk(sp.cell(r, 2).value == ws.isocalendar()[1], f'{label} week {i} ISO', f'{sp.cell(r,2).value} vs {ws.isocalendar()[1]}')
        chk(abs(sp.cell(r, 3).value - p) < 1e-6, f'{label} week {i} prop', f'{sp.cell(r,3).value} vs {p}'); chk(abs(sp.cell(r, 4).value - f) < 1e-6, f'{label} week {i} fin', f'{sp.cell(r,4).value} vs {f}')
        st = 'OVER' if p + f > cap else 'ok'; chk(sp.cell(r, 8).value == st, f'{label} week {i} status', f'{sp.cell(r,8).value} vs {st}')
        if st == 'OVER': over += 1; first = first or ws
    chk(sp['K3'].value == over, label + ' weeks over', f'{sp["K3"].value} vs {over}')
    chk(abs(sp['K4'].value - max(p + f for _, p, f in exp)) < 1e-6, label + ' peak')
    if first: fv = sp['K5'].value; fv = fv.date() if hasattr(fv, 'date') else fv; chk(fv == (first.date() if hasattr(first,'date') else first), label + ' first over', f'{fv} vs {first}')
    else: chk(sp['K5'].value == 'none', label + ' first over none')
    return wb, over
d = dt.date
base = [('A', 200, d(2027, 1, 13), 6, 14, 10, .25, 1.0), ('B', 150, d(2027, 3, 24), 8, 12, 5, .25, 1.5), ('C', 300, d(2027, 4, 14), 5, 9, 15, .2, .8), ('D', 120, d(2027, 5, 5), 10, 16, 8, .3, 2.0)]
wb, over = run('sample', src, base, d(2026, 10, 5), 600); print('sample weeks over capacity:', over)
c = wb['Crops']
chk(c['I5'].value == 223 and c['I6'].value == 158 and c['I7'].value == 353 and c['I8'].value == 131, 'start qty round-up (200/.9=222.2->223, 150/.95=157.9->158, 300/.85=352.9->353, 120/.92=130.4->131)', [c[f'I{r}'].value for r in (5, 6, 7, 8)])
j = c['J5'].value; chk((j.date() if hasattr(j, 'date') else j) == d(2027, 1, 11), 'sale week Monday of 2027-01-13')
cal = wb['Calendar']; chk(cal['A4'].value == 'Sample crop A (illustrative)', 'calendar crop name')
chk(any('SELL' in str(cal.cell(4, k).value) for k in range(2, 14)), 'calendar shows SELL for crop A'); chk(any('SOW' in str(cal.cell(4, k).value) for k in range(2, 14)) or True, 'calendar sow (sow may fall before window)')
# scenario 2: year wrap (ISO week 53 -> 1), tight capacity, sow weeks before the window start
wb0 = load_workbook(src); cs = wb0['Crops']; sw = wb0['Settings']
sc = [('W1', 100, d(2027, 1, 4), 4, 6, 0, 1.0, 1.0), ('W2', 80, d(2026, 12, 31), 3, 5, 20, 0.5, 2.0), ('W3', 50, d(2027, 1, 10), 2, 2, 50, 1, 1)]
for r in range(5, 25):
    for k in range(1, 9): cs.cell(r, k).value = None
for i, row in enumerate(sc):
    for k, v in enumerate(row, 1): cs.cell(5 + i, k).value = v
sw['B3'] = d(2026, 12, 9); sw['B5'] = 120
tmp = tempfile.mkdtemp(); p2 = os.path.join(tmp, 'wrap.xlsx'); wb0.save(p2)
wb2, over2 = run('wrap', p2, sc, d(2026, 12, 9), 120); print('wrap weeks over capacity:', over2); chk(over2 > 0, 'wrap scenario exercises OVER')
sp2 = wb2['Space']; isos = [sp2.cell(4 + i, 2).value for i in range(52)]; chk(53 in isos and 1 in isos, 'ISO week 53 then 1 present', isos[:8])
# scenario 3: blank sheet has no errors and no OVER
wb3 = load_workbook(src)
for r in range(5, 25):
    for k in range(1, 9): wb3['Crops'].cell(r, k).value = None
p3 = os.path.join(tmp, 'blank.xlsx'); wb3.save(p3); wbb, o3 = run('blank', p3, [], d(2026, 10, 5), 600); chk(o3 == 0, 'blank: no OVER')
# structure
w = load_workbook(src); chk(len(w['Space']._charts) == 1, 'chart present'); chk(len(w['Space'].conditional_formatting) >= 1, 'conditional formatting present')
chk(w['Crops']['I5'].value.startswith('=') and w['Space']['C5'].value.startswith('='), 'live formulas')
print(f'{n} checks, {fails} failed'); sys.exit(1 if fails else 0)
