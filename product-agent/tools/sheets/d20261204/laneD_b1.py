# Lane D 2026-12-04 build1 spreadsheet: Jewellery Pricing and Keystone Sheet. usage: python3 laneD_b1.py <outdir>
import sys, os, json, math
sys.path.insert(0, '..')
from xl import *
from openpyxl.styles import Protection
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
def dv_num(ws, rng, lo=0, hi=None):
    d = DataValidation(type='decimal', operator='between' if hi is not None else 'greaterThanOrEqual', formula1=str(lo), formula2=str(hi) if hi is not None else None, allow_blank=True)
    d.error = 'Enter a number' + (' between %s and %s' % (lo, hi) if hi is not None else ' of %s or more' % lo); d.showErrorMessage = True; ws.add_data_validation(d); d.add(rng)
def lock(bk):
    for ws in bk.wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if c.fill and c.fill.fgColor and c.fill.fgColor.rgb in ('00FFF4C2', 'FFFFF4C2'): c.protection = Protection(locked=False)
        ws.protection.sheet = True; ws.protection.formatColumns = False; ws.protection.formatRows = False
bk = Book('d20261204-D02', 'Jewellery Pricing and Keystone Sheet', '#7C3AED', '$15', 'Price every piece from cost, then see retail, keystone wholesale and what is left after fees.')
bk.start('Enter materials, labor time and your overhead for each piece. The sheet builds a retail price from your target margin, wholesale prices at keystone and triple keystone, the retail you would need for keystone wholesale to still pay you, and what you take home after marketplace fees.',
  ['Open Settings and replace the example labor rate, overhead and margins with your own.', 'On Pieces, type one piece per row: up to four material costs and the labor minutes. Grey cells calculate by themselves.', 'Read the Check column: it warns when keystone wholesale falls under your minimum margin or when a piece pays you less than your labor rate.', 'Open Fees to edit the marketplace fee example (listing, transaction, processing, ads) to match your current fees.', 'Open LineSheet to print a wholesale line sheet of every piece you entered.'],
  ['Keystone means the retail price is double the wholesale price (wholesale = 50% of retail). Triple keystone means retail is triple the wholesale. Some guides use other definitions: change the factors on Settings if you use a different one.', 'The fee values on the Fees sheet are examples taken from third-party summaries and may be out of date: check the current fees on your selling platform before relying on them.', 'Retail = full cost / (1 - target margin), rounded up to the step you choose. Materials x 2 ignores your time; this sheet counts it.', 'Marking, description and hallmarking rules for jewellery differ by country. Nothing here is legal advice.'])
st = bk.sheet('Settings'); st.column_dimensions['A'].width = 3; st.column_dimensions['B'].width = 54; st.column_dimensions['C'].width = 18; st.column_dimensions['D'].width = 60
bk.banner(st, 'Settings', 'Yellow cells are yours. Examples shown.', 2)
SET = [('Labor rate ($ per hour)', 30, MONEY, 'What an hour of your making time is worth'), ('Overhead % (added to materials + labor)', 0.20, '0%', 'Tools, workspace, packaging, software'), ('Target margin on retail price', 0.40, '0%', 'Profit as a share of the retail price'), ('Round retail up to the nearest ($)', 1, MONEY, '1 = whole dollar, 5 = nearest $5'),
       ('Keystone: retail is this many times wholesale', 2, '0.0', '2 = wholesale is 50% of retail'), ('Triple keystone: retail is this many times wholesale', 3, '0.0', ''), ('Minimum margin you accept on wholesale', 0.25, '0%', 'Used for the warning and the "retail needed" column'), ('Shop name (for the line sheet)', 'My Jewellery Studio', None, '')]
for i, (lab, v, f, note) in enumerate(SET):
    r = 6 + i; bk.label(st, r, 2, lab, bold=False); bk.inp(st, r, 3, v, f); st.cell(r, 4, note).font = Font(name=FONT, size=9, italic=True, color='6B7280')
dv_num(st, 'C6:C12', 0); dv_num(st, 'C7:C8', 0, 0.95); dv_num(st, 'C12', 0, 0.95); dv_num(st, 'C10:C11', 1)
fs = bk.sheet('Fees'); fs.column_dimensions['A'].width = 3; fs.column_dimensions['B'].width = 54; fs.column_dimensions['C'].width = 16; fs.column_dimensions['D'].width = 62
bk.banner(fs, 'Marketplace fees', 'EXAMPLE values from third-party summaries. Check the current fees on your platform.', 2)
FEE = [('Listing fee per item ($)', 0.20, MONEY, 'Example only'), ('Transaction fee (% of price)', 0.065, '0.0%', 'Example only'), ('Payment processing (% of price)', 0.03, '0.0%', 'Example only'), ('Payment processing fixed ($ per order)', 0.25, MONEY, 'Example only'), ('Advertising fee (% of sale from ads)', 0.15, '0.0%', 'Example only; applies only to sales that came through ads'), ('Share of your sales that come through ads', 0, '0%', 'Set to your own number; 0 = none')]
for i, (lab, v, f, note) in enumerate(FEE):
    r = 6 + i; bk.label(fs, r, 2, lab, bold=False); bk.inp(fs, r, 3, v, f); fs.cell(r, 4, note).font = Font(name=FONT, size=9, italic=True, color='6B7280')
dv_num(fs, 'C6:C11', 0); dv_num(fs, 'C7:C8', 0, 0.5); dv_num(fs, 'C10:C11', 0, 1)
fs.cell(13, 2, 'Shipping, tax, refunds and currency fees are not included.').font = Font(name=FONT, size=10, italic=True)
pz = bk.sheet('Pieces'); bk.banner(pz, 'Pieces', 'One piece per row. Grey = formulas.', 2)
HD = ['Piece', 'Material 1 ($)', 'Material 2 ($)', 'Material 3 ($)', 'Material 4 ($)', 'Labor (minutes)', 'Materials total', 'Labor cost', 'Overhead', 'Full cost', 'RETAIL price', 'Wholesale (keystone)', 'Wholesale (triple keystone)', 'Margin at keystone', 'Retail needed for keystone to meet minimum', 'Marketplace fees', 'Take-home after fees', 'Profit after all costs', 'Pay per labor hour', 'Check']
S_ = 'Settings!$C$%d'; F_ = 'Fees!$C$%d'
FM = {6: '=IF(B{r}="","",SUM(C{r}:F{r}))', 7: '=IF(B{r}="","",G{r}/60*' + S_ % 6 + ')', 8: '=IF(B{r}="","",(H{r}+I{r})*' + S_ % 7 + ')', 9: '=IF(B{r}="","",H{r}+I{r}+J{r})',
      10: '=IF(B{r}="","",CEILING(ROUND(K{r}/(1-' + S_ % 8 + '),6),' + S_ % 9 + '))', 11: '=IF(B{r}="","",L{r}/' + S_ % 10 + ')', 12: '=IF(B{r}="","",L{r}/' + S_ % 11 + ')', 13: '=IF(B{r}="","",IF(M{r}>0,(M{r}-K{r})/M{r},0))',
      14: '=IF(B{r}="","",CEILING(ROUND(K{r}/(1-' + S_ % 12 + ')*' + S_ % 10 + ',6),' + S_ % 9 + '))', 15: '=IF(B{r}="","",' + F_ % 6 + '+L{r}*(' + F_ % 7 + '+' + F_ % 8 + '+' + F_ % 10 + '*' + F_ % 11 + ')+' + F_ % 9 + ')',
      16: '=IF(B{r}="","",L{r}-Q{r})', 17: '=IF(B{r}="","",R{r}-K{r})', 18: '=IF(B{r}="","",IF(G{r}>0,(R{r}-H{r}-J{r})/(G{r}/60),"n/a"))',
      19: '=IF(B{r}="","",IF(O{r}<' + S_ % 12 + ',"Keystone wholesale margin below your minimum",IF(AND(ISNUMBER(T{r}),T{r}<' + S_ % 6 + '),"Pays you under your labor rate","OK")))'}
# shift: table starts at column B (index 0 = B). formula column letters above assume B=piece, C..F materials, G labor, H.. outputs
SAMPLE = [('Sterling stud earrings', 4, 2, 0.5, 0, 25), ('Hammered silver ring', 8, 4, 0, 0, 90), ('Beaded gemstone bracelet', 14, 3, 1.5, 0, 45), ('Gold-filled hoop earrings', 22, 0, 2, 0, 40), ('Layered chain necklace', 18, 6, 2, 0, 50), ('Pearl drop pendant', 12, 5, 1, 0, 35), ('Stacking band set (3)', 15, 0, 0, 0, 120), ('Charm bracelet', 20, 9, 4, 1, 75), ('Resin statement earrings', 6, 3, 1, 0, 60), ('Engraved cuff', 11, 0, 0, 0, 55)]
rows = [list(s) for s in SAMPLE]
fm = {i: f for i, f in FM.items()}
FMT = {1: MONEY, 2: MONEY, 3: MONEY, 4: MONEY, 5: '0', 6: MONEY, 7: MONEY, 8: MONEY, 9: MONEY, 10: MONEY0, 11: MONEY, 12: MONEY, 13: PCT, 14: MONEY0, 15: MONEY, 16: MONEY, 17: MONEY, 18: MONEY}
bk.table(pz, 5, 2, HD, rows, [28, 12, 12, 12, 12, 12, 13, 12, 12, 12, 13, 13, 13, 12, 16, 12, 13, 13, 12, 36], FMT, fm, extra=30)
pz.row_dimensions[5].height = 48; bk.cf_formula(pz, 'U6:U45', 'AND(U6<>"",U6<>"OK")', 'FEF3C7', '92400E'); bk.cf_neg(pz, 'O6:O45'); dv_num(pz, 'C6:G45', 0)
ls = bk.sheet('LineSheet'); ls.column_dimensions['A'].width = 3
for k, w in zip('BCDE', [42, 20, 24, 20]): ls.column_dimensions[k].width = w
ls.cell(2, 2, '=Settings!C13&" - Wholesale line sheet"').font = Font(name=FONT, bold=True, size=20, color=bk.accent)
ls.cell(3, 2, 'Prices in $. Keystone = 50% of suggested retail with the default setting.').font = Font(name=FONT, size=10, italic=True, color='6B7280')
bk.head(ls, 5, 2, ['Piece', 'Wholesale (keystone)', 'Wholesale (triple keystone)', 'Suggested retail'])
for k in range(40):
    r = 6 + k; pr = 6 + k
    bk.calc(ls, r, 2, '=IF(Pieces!B%d="","",Pieces!B%d)' % (pr, pr)); bk.calc(ls, r, 3, '=IF(Pieces!B%d="","",Pieces!M%d)' % (pr, pr), MONEY); bk.calc(ls, r, 4, '=IF(Pieces!B%d="","",Pieces!N%d)' % (pr, pr), MONEY); bk.calc(ls, r, 5, '=IF(Pieces!B%d="","",Pieces!L%d)' % (pr, pr), MONEY0)
# hand-computed expectations for piece 1 = Sterling stud earrings? use dedicated check piece: put example piece first
# Example check piece (materials $12, 1.5 h at $30, 20% overhead, 40% margin) is row 7 (Hammered silver ring: 8+4=12, 90 min)
def ceil(x, step): return math.ceil(round(x, 6) / step - 1e-9) * step
mat, lab_, ovh = 12, 90 / 60 * 30, None
full = (mat + lab_) * 1.2; retail = ceil(full / 0.6, 1); key = retail / 2; tri = retail / 3; need = ceil(full / 0.75 * 2, 1); fees = .2 + retail * (.065 + .03 + .15 * 0) + .25; take = retail - fees
EXP = {'H7': mat, 'I7': lab_, 'J7': (mat + lab_) * .2, 'K7': full, 'L7': retail, 'M7': key, 'N7': tri, 'O7': (key - full) / key, 'P7': need, 'Q7': fees, 'R7': take, 'S7': take - full, 'T7': (take - mat - (mat + lab_) * .2) / 1.5}
for c, v in EXP.items(): bk.check('Pieces', c, round(v, 6), 0.001, 'hand-computed: materials $12, 1.5 h at $30, 20% overhead, 40% margin')
bk.check('LineSheet', 'C7', round(key, 6), 0.001, 'line sheet pulls keystone price'); bk.check('LineSheet', 'B7', 'Hammered silver ring', 0, 'line sheet name')
lock(bk); p = bk.save(OUT)
json.dump([{'id': bk.id, 'file': p, 'checks': bk.checks, 'na_ok': []}], open('meta.json', 'w'), indent=1, default=str)
print('built', bk.id)
