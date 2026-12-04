# python3 d20261204_component_stock_test.py <xlsx> : recalc in LibreOffice, compare with an independent calculation from the input cells
import sys, os, subprocess, tempfile, math
from openpyxl import load_workbook
src = os.path.abspath(sys.argv[1]); fails = 0; n = 0
def chk(ok, m, extra=''):
    global fails, n; n += 1
    if not ok: fails += 1; print('FAIL', m, extra)
def recalc(path):
    d = tempfile.mkdtemp(); subprocess.run(['soffice', '--headless', '--calc', '--convert-to', 'xlsx', '--outdir', d, path], check=True, capture_output=True, timeout=180)
    return load_workbook(os.path.join(d, os.path.basename(path)), data_only=True)
def near(a, b, m): chk(a is not None and not isinstance(a, str) and abs(a - b) < 1e-6, m, f'{a} vs {b}')
def run(label, path):
    inp = load_workbook(path); rc = recalc(path)
    for ws in rc:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and (c.value.startswith('#') or c.value.startswith('Err:')): chk(False, f'{label} error cell {ws.title}!{c.coordinate}', c.value)
    C = inp['Components']; P = inp['Pieces']; B = inp['BOM']
    comps = {}
    for r in range(5, 105):
        if C.cell(r, 1).value: comps[C.cell(r, 1).value] = dict(row=r, cost=C.cell(r, 5).value, qty=C.cell(r, 6).value, rp=C.cell(r, 7).value, sup=C.cell(r, 8).value, lead=C.cell(r, 9).value)
    pieces = {P.cell(r, 1).value: dict(row=r, price=P.cell(r, 2).value, plan=P.cell(r, 3).value or 0) for r in range(5, 25) if P.cell(r, 1).value}
    bom = [(B.cell(r, 1).value, B.cell(r, 2).value, B.cell(r, 3).value) for r in range(5, 205) if B.cell(r, 2).value]
    pc = {k: round(sum(q * comps[s]['cost'] for (pp, s, q) in bom if pp == k), 2) for k in pieces}
    rcP = rc['Pieces']
    for k, v in pieces.items():
        near(rcP.cell(v['row'], 4).value, pc[k], f'{label} cost {k}')
        if v['price']: near(rcP.cell(v['row'], 6).value, (v['price'] - pc[k]) / v['price'], f'{label} margin% {k}')
        chk(rcP.cell(v['row'], 7).value == sum(1 for x in bom if x[0] == k), f'{label} bom lines {k}')
    need = {s: 0 for s in comps}
    for (pp, s, q) in bom: need[s] += q * pieces[pp]['plan']
    rcR = rc['Reorder']; tot_order = 0; short_n = 0; ord_n = 0; sup = {}; low = 0; value = 0
    for s, d in comps.items():
        r = d['row']; sh = max(0, need[s] - d['qty']); od = max(0, d['rp'] + need[s] - d['qty']); oc = od * d['cost']
        near(rcR.cell(r, 5).value, need[s], f'{label} need {s}'); near(rcR.cell(r, 6).value, sh, f'{label} shortage {s}'); near(rcR.cell(r, 8).value, od, f'{label} order {s}'); near(rcR.cell(r, 10).value, oc, f'{label} order cost {s}')
        tot_order += oc; short_n += sh > 0; ord_n += od > 0; value += d['cost'] * d['qty']; low += d['qty'] <= d['rp']
        sp = sup.setdefault(d['sup'], [0, 0, 0]); sp[0] += od > 0; sp[1] += oc; sp[2] = max(sp[2], d['lead'] if od > 0 else 0)
        chk(rc['Components'].cell(r, 11).value == ('LOW' if d['qty'] <= d['rp'] else 'ok'), f'{label} status {s}')
    S = rc['Summary']
    near(S['B3'].value, value, label + ' stock value'); near(S['B4'].value, len(comps), label + ' components counted'); near(S['B5'].value, low, label + ' low count'); near(S['B6'].value, short_n, label + ' shortage count')
    near(S['B7'].value, ord_n, label + ' order lines'); near(S['B8'].value, tot_order, label + ' order total'); near(S['B9'].value, sum(pieces[k]['plan'] * pc[k] for k in pieces), label + ' plan piece cost')
    for r in range(14, 22):
        nm = S.cell(r, 1).value
        if nm: near(S.cell(r, 2).value, sup[nm][0], f'{label} supplier lines {nm}'); near(S.cell(r, 3).value, sup[nm][1], f'{label} supplier cost {nm}'); near(S.cell(r, 4).value, sup[nm][2], f'{label} supplier lead {nm}')
    chk(S['B23'].value == 'ok', label + ' supplier totals check', S['B23'].value)
    return comps, pieces, bom, need, short_n, tot_order
comps, pieces, bom, need, short_n, tot = run('sample', src)
print('sample: components', len(comps), 'pieces', len(pieces), 'bom lines', len(bom), 'shortages', short_n, 'order total', round(tot, 2))
chk(len(comps) == 40 and len(pieces) == 8, 'sample has 40 components and 8 pieces'); chk(short_n > 0, 'sample plan has shortages')
# hand-computed: Piece 1 (p=0): comps idx (0,3,6) qty (1,2,3)
costs = {k: v['cost'] for k, v in comps.items()}; chk(abs(sum(q * costs[s] for (pp, s, q) in bom if pp == 'Piece 1 (sample)') - (1 * costs['C001'] + 2 * costs['C004'] + 3 * costs['C007'])) < 1e-9, 'hand check Piece 1 lines')
# scenario 2: no plan, zero stock, unknown SKU, extra supplier
wb = load_workbook(src)
for r in range(5, 25): wb['Pieces'].cell(r, 3).value = 0
wb['Components']['F5'] = 0; wb['Components']['F6'] = 1000
wb['BOM']['B100'] = 'ZZZ'; wb['BOM']['A100'] = 'Piece 1 (sample)'; wb['BOM']['C100'] = 2
tmp = tempfile.mkdtemp(); p2 = os.path.join(tmp, 's2.xlsx'); wb.save(p2)
rc = recalc(p2); chk(rc['BOM']['D100'].value == '? SKU not found', 'unknown SKU flagged'); near(rc['BOM']['E100'].value, 0, 'unknown SKU cost 0')
chk(rc['Summary']['B3'].value is not None, 'summary computes after edits')
# scenario 3: blank workbook (all data cleared) has no errors
wb3 = load_workbook(src)
for sh, cols, rows in (('Components', range(1, 10), range(5, 105)), ('Pieces', range(1, 4), range(5, 25)), ('BOM', range(1, 4), range(5, 205))):
    for r in rows:
        for cc in cols: wb3[sh].cell(r, cc).value = None
p3 = os.path.join(tmp, 's3.xlsx'); wb3.save(p3); rc3 = recalc(p3)
for ws in rc3:
    for row in ws.iter_rows():
        for c in row: chk(not (isinstance(c.value, str) and (c.value.startswith('#') or c.value.startswith('Err:'))), f'blank {ws.title}!{c.coordinate}')
near(rc3['Summary']['B3'].value, 0, 'blank stock value 0')
w = load_workbook(src); chk(w['Components']['J5'].value.startswith('=') and w['Reorder']['H5'].value.startswith('='), 'live formulas'); chk(len(w['BOM'].data_validations.dataValidation) == 2, 'validation lists present')
print(f'{n} checks, {fails} failed'); sys.exit(1 if fails else 0)
