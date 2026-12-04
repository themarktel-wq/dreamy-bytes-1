# python3 d20261204_video_profit_test.py <xlsx> : recalc in LibreOffice and compare with an independent calculation from the input cells
import sys, os, subprocess, tempfile, datetime as dt
from openpyxl import load_workbook
src = os.path.abspath(sys.argv[1]); fails = 0; n = 0
def chk(ok, m, extra=''):
    global fails, n; n += 1
    if not ok: fails += 1; print('FAIL', m, extra)
def near(a, b, m): chk(isinstance(a, (int, float)) and abs(a - b) < 1e-6, m, f'{a} vs {b}')
def recalc(path):
    d = tempfile.mkdtemp(); subprocess.run(['soffice', '--headless', '--calc', '--convert-to', 'xlsx', '--outdir', d, path], check=True, capture_output=True, timeout=180)
    return load_workbook(os.path.join(d, os.path.basename(path)), data_only=True)
def D(x): return x.date() if hasattr(x, 'date') else x
def run(label, path):
    inp = load_workbook(path); rc = recalc(path)
    for ws in rc:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and (c.value.startswith('#') or c.value.startswith('Err:')): chk(False, f'{label} error {ws.title}!{c.coordinate}', c.value)
    st = inp['Settings']; hourly = st['B3'].value; start = D(st['B4'].value); cost = st['B5'].value; saved = st['B6'].value; vpm = st['B7'].value
    V = inp['Videos']; rows = []
    for r in range(5, 105):
        if V.cell(r, 1).value:
            x = [V.cell(r, j).value or 0 for j in range(1, 13)]
            rows.append(dict(r=r, date=D(V.cell(r, 2).value), fmt=V.cell(r, 3).value, hrs=x[3], cash=sum(x[4:8]), inc=sum(x[8:12])))
    rv = rc['Videos']
    for d in rows:
        r = d['r']; prof = d['inc'] - d['cash']
        near(rv.cell(r, 13).value, d['inc'], f'{label} income r{r}'); near(rv.cell(r, 14).value, d['cash'], f'{label} cost r{r}'); near(rv.cell(r, 15).value, prof, f'{label} profit r{r}')
        if d['hrs'] > 0: near(rv.cell(r, 16).value, prof / d['hrs'], f'{label} profit/hr r{r}')
        else: chk(rv.cell(r, 16).value in (None, ''), f'{label} profit/hr blank r{r}')
        near(rv.cell(r, 17).value, d['hrs'] * hourly, f'{label} time value r{r}'); near(rv.cell(r, 18).value, prof - d['hrs'] * hourly, f'{label} after time r{r}')
        if d['cash'] > 0: near(rv.cell(r, 19).value, prof / d['cash'], f'{label} ROI r{r}')
        else: chk(rv.cell(r, 19).value in (None, ''), f'{label} ROI blank r{r}')
    sm = rc['Summary']
    def addm(d, k): y = d.year + (d.month - 1 + k) // 12; return dt.date(y, (d.month - 1 + k) % 12 + 1, 1)
    m0 = dt.date(start.year, start.month, 1); tot = 0
    for k in range(12):
        ms = addm(m0, k); me = addm(m0, k + 1); sel = [d for d in rows if ms <= d['date'] < me]
        inc = sum(d['inc'] for d in sel); cs = sum(d['cash'] for d in sel); hr = sum(d['hrs'] for d in sel); rr = 5 + k
        chk(D(sm.cell(rr, 1).value) == ms, f'{label} month {k} label', str(sm.cell(rr, 1).value)); near(sm.cell(rr, 2).value, len(sel), f'{label} m{k} videos'); near(sm.cell(rr, 3).value, inc, f'{label} m{k} income'); near(sm.cell(rr, 4).value, cs, f'{label} m{k} cost'); near(sm.cell(rr, 5).value, inc - cs, f'{label} m{k} profit'); near(sm.cell(rr, 6).value, hr, f'{label} m{k} hours')
        if hr > 0: near(sm.cell(rr, 7).value, (inc - cs) / hr, f'{label} m{k} per hour')
        tot += len(sel)
    near(sm['B17'].value, tot, label + ' total videos')
    for r in range(22, 28):
        f = sm.cell(r, 1).value
        if f:
            sel = [d for d in rows if d['fmt'] == f]
            if sel:
                near(sm.cell(r, 2).value, len(sel), f'{label} fmt {f} count'); near(sm.cell(r, 3).value, sum(d['inc'] - d['cash'] for d in sel) / len(sel), f'{label} fmt {f} avg profit')
                near(sm.cell(r, 4).value, sum(d['inc'] - d['cash'] for d in sel) / sum(d['hrs'] for d in sel), f'{label} fmt {f} profit/hr'); near(sm.cell(r, 5).value, sum(d['inc'] for d in sel) / len(sel), f'{label} fmt {f} avg income')
    hr_ = rc['Hire or not']; N = len(rows)
    ap = sum(d['inc'] - d['cash'] for d in rows) / N if N else 0; ai = sum(d['inc'] for d in rows) / N if N else 0; hv = [d['hrs'] for d in rows if d['hrs'] > 0]; ah = sum(hv) / len(hv) if hv else 0   # blank hours are ignored, like AVERAGE
    near(hr_['B3'].value, ap, label + ' avg profit'); near(hr_['B4'].value, ai, label + ' avg income'); near(hr_['B5'].value, ah, label + ' avg hours')
    near(hr_['B6'].value, saved * hourly, label + ' time saved value'); near(hr_['B7'].value, cost, label + ' cost'); net = saved * hourly - cost; near(hr_['B8'].value, net, label + ' net per video')
    chk(hr_['B9'].value == ('Hiring pays off on time value alone' if net >= 0 else 'Hiring does not pay off on time value alone'), label + ' verdict', hr_['B9'].value)
    near(hr_['B10'].value, cost * vpm, label + ' monthly cost'); near(hr_['B11'].value, saved * vpm, label + ' hours freed'); near(hr_['B12'].value, ah - saved, label + ' hours after')
    after = ah - saved
    if after > 0: near(hr_['B13'].value, saved * vpm / after, label + ' extra videos possible')
    else: chk(hr_['B13'].value == 'n/a', label + ' extra n/a')
    if ap > 0: near(hr_['B14'].value, cost * vpm / ap, label + ' break-even videos')
    else: chk(str(hr_['B14'].value).startswith('n/a'), label + ' break-even n/a')
    if ai > 0: near(hr_['B16'].value, cost / ai, label + ' income uplift')
    return rows, ap, ai, ah
rows, ap, ai, ah = run('sample', src)
print('sample: videos', len(rows), 'avg profit', round(ap, 2), 'avg income', round(ai, 2), 'avg hours', round(ah, 2)); chk(len(rows) == 8, 'sample has 8 videos')
# hand-computed: video 1 = hours 10, costs 0+0+5+10=15, income 40+0+0+20=60 -> profit 45, 4.5/h; video 8 = hours 10+(7*3)%7=10, cost 120+25+5+0=150, income 215+300+10+20=545
wb = load_workbook(src); V = wb['Videos']
chk(sum(V.cell(5, j).value or 0 for j in range(9, 13)) - sum(V.cell(5, j).value or 0 for j in range(5, 9)) == 45, 'hand check video 1 profit 45')
# scenario: different settings (loss-making, no hours), blank workbook
tmp = tempfile.mkdtemp(); wb['Settings']['B3'] = 60; wb['Settings']['B5'] = 400; wb['Settings']['B6'] = 2; wb['Settings']['B7'] = 10; V['D6'] = None; V['I6'] = 0
p2 = os.path.join(tmp, 's2.xlsx'); wb.save(p2); run('edited', p2)
wb3 = load_workbook(src)
for r in range(5, 105):
    for c in range(1, 13): wb3['Videos'].cell(r, c).value = None
p3 = os.path.join(tmp, 's3.xlsx'); wb3.save(p3); rc3 = recalc(p3)
for ws in rc3:
    for row in ws.iter_rows():
        for c in row: chk(not (isinstance(c.value, str) and (c.value.startswith('#') or c.value.startswith('Err:'))), f'blank {ws.title}!{c.coordinate}')
chk(str(rc3['Hire or not']['B14'].value).startswith('n/a'), 'blank: break-even n/a')
w = load_workbook(src); chk(len(w['Summary']._charts) == 1, 'chart present'); chk(w['Videos']['M5'].value.startswith('='), 'live formulas')
print(f'{n} checks, {fails} failed'); sys.exit(1 if fails else 0)
