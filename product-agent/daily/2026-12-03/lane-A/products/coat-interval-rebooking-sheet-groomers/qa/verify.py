import sys, datetime as dt, math
from openpyxl import load_workbook
src, rec = sys.argv[1], sys.argv[2]
asof_override = dt.date(2026,12,3)
wi = load_workbook(src); wv = load_workbook(rec, data_only=True)
fails = 0; checks = 0
def chk(c, m):
    global fails, checks; checks += 1
    if not c: fails += 1; print('FAIL', m)
# error scan
errs = 0; formulas = 0
for ws in wi.worksheets:
    for row in ws.iter_rows():
        for cell in row:
            if isinstance(cell.value, str) and cell.value.startswith('='): formulas += 1
for ws in wv.worksheets:
    for row in ws.iter_rows():
        for cell in row:
            if isinstance(cell.value, str) and (cell.value in ('#N/A','#VALUE!','#REF!','#DIV/0!','#NAME?','#NUM!','#NULL!') or cell.value.startswith('Err:')): errs += 1; print('ERR', ws.title, cell.coordinate, cell.value)
chk(errs == 0, 'no formula errors (%d found)' % errs)
st = wi['Settings']
interval = {}
for r in range(11, 31):
    if st.cell(r,1).value: interval[st.cell(r,1).value] = st.cell(r,2).value
grace = st.cell(5,2).value; look = st.cell(6,2).value
asof = st['B3'].value
asof = asof.date() if isinstance(asof, dt.datetime) else asof
chk(asof == asof_override, 'as-of override read')
ci = wi['Clients']; cv = wv['Clients']
model = []
for r in range(5, 305):
    client = ci.cell(r,1).value; last = ci.cell(r,6).value; booked = ci.cell(r,7).value; coat = ci.cell(r,4).value; ov = ci.cell(r,8).value
    if last is None:
        chk(cv.cell(r,12).value in (None,''), 'blank row %d has blank status' % r); continue
    last = last.date(); booked = booked.date() if booked else None
    iv = ov if ov not in (None,'') else interval.get(coat)
    nd = last + dt.timedelta(days=7*iv) if iv else None
    wk = round((asof - nd).days/7, 1) if nd else None
    if booked and booked >= asof: s = 'Booked'
    elif nd is None: s = 'Set coat type'
    elif asof > nd + dt.timedelta(days=7*grace): s = 'Overdue'
    elif asof >= nd: s = 'Due now'
    elif nd <= asof + dt.timedelta(days=look): s = 'Due this week'
    else: s = 'OK'
    gotI, gotJ, gotK, gotL = [cv.cell(r,c).value for c in (9,10,11,12)]
    chk(gotI == iv, 'interval row %d: %r vs %r' % (r, gotI, iv))
    chk((gotJ.date() if gotJ else None) == nd, 'next due row %d' % r)
    chk(gotK is None or abs(gotK - wk) < 0.051, 'weeks overdue row %d: %r vs %r' % (r, gotK, wk))
    chk(gotL == s, 'status row %d: %r vs %r' % (r, gotL, s))
    model.append((client, s, (asof - nd).days if nd else None, r))
# due list order: statuses needing contact sorted by days overdue desc, ties by row order (ROW()/100000 adds later rows higher -> earlier in rank)
need = [m for m in model if m[1] in ('Overdue','Due now','Due this week')]
need.sort(key=lambda m: (-(m[2]), m[3]))
dl = wv['Due list']
got = []
for r in range(6, 306):
    if dl.cell(r,1).value not in (None,''): got.append(dl.cell(r,2).value)
chk(got == [m[0] for m in need], 'due list order/content: %d vs %d rows' % (len(got), len(need)))
chk(all(m[1] != 'Booked' for m in need), 'booked clients not on the due list')
# summary line
sm = dl['A2'].value
cnt = lambda s: sum(1 for m in model if m[1]==s)
chk(('Overdue: %d' % cnt('Overdue')) in sm and ('Due now: %d' % cnt('Due now')) in sm and ('Due this week: %d' % cnt('Due this week')) in sm and ('Booked: %d' % cnt('Booked')) in sm, 'summary line counts: ' + sm)
# message sample
if got:
    msg = dl.cell(6,9).value; chk(msg.startswith('Hi ') and 'due for a groom' in msg and 'None' not in msg, 'message text: '+msg)
# rebooking
rb = wi['Rebooking']; rv = wv['Rebooking']
log = [(rb.cell(r,1).value.date(), rb.cell(r,3).value) for r in range(5, 505) if rb.cell(r,1).value]
def month_start(k):
    y, m = asof.year, asof.month - k
    while m <= 0: m += 12; y -= 1
    return dt.date(y, m, 1)
for k in range(12):
    ms = month_start(k); me = month_start(k-1) if k > 0 else None
    nxt = dt.date(ms.year + (ms.month==12), ms.month % 12 + 1, 1)
    vis = [x for x in log if ms <= x[0] < nxt and x[1]]; reb = [x for x in vis if x[1]=='Y']
    r = 5 + k
    chk(rv.cell(r,7).value == len(vis) and rv.cell(r,8).value == len(reb), 'month %s visits/rebooked %r/%r vs %d/%d' % (ms, rv.cell(r,7).value, rv.cell(r,8).value, len(vis), len(reb)))
    if vis:
        pct = len(reb)/len(vis); chk(abs(rv.cell(r,9).value - pct) < 1e-9, 'rate month %s' % ms)
        target = st['B7'].value; chk(rv.cell(r,10).value == ('On target' if pct*100 >= target else 'Below target'), 'target flag month %s' % ms)
    else: chk(rv.cell(r,9).value in (None,''), 'blank rate for empty month')
allv = [x for x in log if x[1]]; chk(rv['G18'].value == len(allv) and rv['H18'].value == sum(1 for x in allv if x[1]=='Y'), 'overall totals')
print('formulas:', formulas, '| checks:', checks, '| failed:', fails)
sys.exit(1 if fails else 0)
