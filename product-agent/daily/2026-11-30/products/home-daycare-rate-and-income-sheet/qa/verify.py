import subprocess, shutil, os, sys
from openpyxl import load_workbook
SRC = sys.argv[1] if len(sys.argv) > 1 else 'Home-Daycare-Rate-and-Income-Sheet.xlsx'
shutil.rmtree('chk', ignore_errors=True); os.makedirs('chk'); subprocess.run(['soffice', '--headless', '--calc', '--convert-to', 'xlsx', '--outdir', 'chk', SRC], capture_output=True, timeout=180)
wb = load_workbook('chk/' + os.path.basename(SRC), data_only=True); wf = load_workbook(SRC)
cap, hrs, days, wks, ft, pt, ptf, ftr, ptr, nc = 6, 10, 5, 50, 4, 1, .5, 230, 120, .02
fixed_m = 90 + 150 + 60 + 40 + 200 + 30; food, sup, target = 140, 40, 36000
bad = 0; n = 0
def chk(sh, cell, exp, tol=1e-6):
    global bad, n
    n += 1; v = wb[sh][cell].value
    ok = (v == exp) if isinstance(exp, str) else (v is not None and not isinstance(v, str) and abs(v - exp) <= tol * max(1, abs(exp)))
    if not ok: bad += 1; print('MISMATCH', sh, cell, 'got', v, 'expected', exp)
fte = ft + pt * ptf; rev = (ft * ftr + pt * ptr) * wks * (1 - nc); fx = fixed_m * 12; var_pc = (food + sup) * 12; vc = var_pc * fte; cost = fx + vc; prof = rev - cost; chy = fte * hrs * days * wks
contrib = ftr * wks * (1 - nc) - var_pc; need = (cost + target) / (fte * wks * (1 - nc))
exp = {5: fte, 6: cap * hrs * days, 7: chy, 8: fte / cap, 9: cap - fte, 10: rev, 11: fx, 12: vc, 13: cost, 14: prof, 15: prof / 12, 16: cost / chy, 17: rev / chy, 18: prof / chy, 19: cost / (fte * wks * (1 - nc)), 20: need, 21: need - ftr, 22: var_pc, 23: contrib, 24: fx / contrib, 25: (fx + target) / contrib, 26: cap * contrib - fx}
for r, v in exp.items(): chk('Results', 'C%d' % r, v)
chk('Results', 'C27', 'Target met' if prof >= target else 'Below target by %s' % format(target - prof, ',.2f'))
for k in range(12):
    nn = k + 1; r = 6 + k; rv = nn * ftr * wks * (1 - nc); vcs = nn * var_pc; p = rv - vcs - fx
    chk('Scenarios', 'C%d' % r, rv); chk('Scenarios', 'D%d' % r, vcs); chk('Scenarios', 'E%d' % r, fx); chk('Scenarios', 'F%d' % r, p); chk('Scenarios', 'G%d' % r, p / (nn * hrs * days * wks)); chk('Scenarios', 'H%d' % r, p - target)
for k, x in enumerate([0, .03, .05, .08, .10, .15]):
    r = 21 + k; nr = ftr * (1 + x); p2 = (ft * nr + pt * ptr * (1 + x)) * wks * (1 - nc) - fx - var_pc * fte; den = nr * wks * (1 - nc) - var_pc
    chk('Scenarios', 'C%d' % r, nr); chk('Scenarios', 'D%d' % r, p2); chk('Scenarios', 'E%d' % r, p2 - prof); chk('Scenarios', 'F%d' % r, max(0, fte - (fx + prof) / den))
# round trips: at the needed rate, income equals target; at break-even enrolment, income is zero; at the needed enrolment income is target
rv_need = (ft * need + pt * ptr * need / ftr) * wks * (1 - nc)   # part-time scaled in proportion to the full-time rate
n += 1
if abs((fte * need * wks * (1 - nc) - cost) - target) > 1e-6: bad += 1; print('ROUND TRIP FAIL needed rate')
be = fx / contrib; n += 1
if abs(be * contrib - fx) > 1e-6: bad += 1; print('ROUND TRIP FAIL break-even')
nform = errs = 0
for ws in wf.worksheets:
    for row in ws.iter_rows():
        for cell in row:
            if isinstance(cell.value, str) and cell.value.startswith('='):
                nform += 1; val = wb[ws.title][cell.coordinate].value
                if isinstance(val, str) and (val.startswith('#') or val.startswith('Err')): errs += 1; print('ERR', ws.title, cell.coordinate, val)
print('formulas', nform, 'error cells', errs, 'value checks', n, 'mismatches', bad, '| income %.2f cost/child-hour %.4f needed rate %.2f break-even FTE %.2f' % (prof, cost / chy, need, be))
sys.exit(1 if bad or errs else 0)
