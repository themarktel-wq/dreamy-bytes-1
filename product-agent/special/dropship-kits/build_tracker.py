"""python3 build_tracker.py -> dist/roadmap/30-day-launch-tracker.xlsx + 30-day-launch-roadmap.docx"""
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule
from docx import Document
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = f'{HERE}/dist/roadmap'; os.makedirs(OUT, exist_ok=True)
# (day, phase, task, deliverable, minutes)
T = [
 (1, 'Pick', 'Choose one niche and one customer', 'One-sentence customer + problem', 60), (2, 'Pick', 'List 10 candidate products from the 60-listing CSV', 'Shortlist of 10', 60),
 (3, 'Pick', 'Check each on 3 marketplaces for price range and complaints', 'Notes per product', 90), (4, 'Pick', 'Pick 3 test products', 'Final 3', 45),
 (5, 'Suppliers', 'Message 3 suppliers per product with the questions list (sheet Suppliers)', 'Sent messages', 90), (6, 'Suppliers', 'Order samples of the 3 products', 'Sample order receipts', 60),
 (7, 'Suppliers', 'Fill the Suppliers sheet: price, shipping days, MOQ, refund terms', 'Compared suppliers', 60), (8, 'Store', 'Open the chosen ready store and edit brand, colours, tagline', 'Branded store', 90),
 (9, 'Store', 'Replace illustrations with real photos when samples arrive; edit products', 'Real product pages', 120), (10, 'Store', 'Paste policies from the Policies Pack and fill brackets', 'Policies live', 60),
 (11, 'Store', 'Set up payments, shipping settings and a support email', 'Test order works', 90), (12, 'Store', 'Place a test order and refund it', 'Checkout checked', 45),
 (13, 'Automation', 'Import workflows 01 and 02 into n8n, add credentials, test', 'Order alert + tracking email', 120), (14, 'Automation', 'Add workflows 05, 06, 07 (reviews, late watch, digest)', 'Three more running', 90),
 (15, 'Content', 'Film real photos and a 20-second video of each sample', 'Raw footage', 120), (16, 'Content', 'Pick 6 ads from the ready pack per product and edit with real photos', 'Ad set v1', 90),
 (17, 'Content', 'Write captions from captions.csv, check claims are true', 'Approved copy', 60), (18, 'Launch', 'Set a small test budget and 3 ad sets in the Ad log sheet', 'Campaigns created', 90),
 (19, 'Launch', 'Publish ads; do not edit for 48 hours', 'Ads running', 45), (20, 'Launch', 'Answer every message within 24 hours using the macros', 'Inbox empty daily', 30),
 (21, 'Learn', 'Record spend, clicks, orders in Ad log; compute cost per order', 'Updated Ad log', 45), (22, 'Learn', 'Stop ad sets that spent 2x your target order cost with no sale', 'Losers paused', 30),
 (23, 'Learn', 'Read every customer question; fix the product page where people got confused', 'Page fixes', 60), (24, 'Scale', 'Duplicate the best ad set with a new hook', 'Two new tests', 60),
 (25, 'Scale', 'Add workflow 03 (abandoned cart) after reading AI emails', 'Recovery on', 60), (26, 'Scale', 'Ask happy buyers for honest reviews (workflow 05)', 'First reviews', 30),
 (27, 'Scale', 'Check supplier delivery times vs promised; update the store if needed', 'Honest delivery window', 45), (28, 'Review', 'Fill KPI sheet for weeks 1 to 4', 'KPI snapshot', 60),
 (29, 'Review', 'Decide per product: keep, change or drop', 'Decision log', 45), (30, 'Review', 'Plan next 30 days from what the numbers say', 'Next plan', 60)]
H = Font(bold=True, color='FFFFFF'); HF = PatternFill('solid', fgColor='4F46E5'); INP = PatternFill('solid', fgColor='FFF7D6')
def head(ws, cols, widths):
    ws.append(cols)
    for i, c in enumerate(ws[1], 1): c.font = H; c.fill = HF; c.alignment = Alignment(wrap_text=True, vertical='center'); ws.column_dimensions[chr(64 + i)].width = widths[i - 1]
    ws.freeze_panes = 'A2'
wb = Workbook()
ws = wb.active; ws.title = 'Roadmap'
head(ws, ['Day', 'Phase', 'Task', 'Deliverable', 'Minutes', 'Status', 'Notes'], [6, 12, 60, 28, 9, 12, 30])
for r in T: ws.append(list(r) + ['Not started', ''])
n = len(T) + 1
dv = DataValidation(type='list', formula1='"Not started,In progress,Done"', allow_blank=False); ws.add_data_validation(dv); dv.add(f'F2:F{n}')
ws.conditional_formatting.add(f'F2:F{n}', CellIsRule(operator='equal', formula=['"Done"'], fill=PatternFill('solid', bgColor='C6EFCE')))
for c in ws[f'F2:F{n}']: c[0].fill = INP
ws['I1'] = 'Done'; ws['J1'] = f'=COUNTIF(F2:F{n},"Done")'; ws['I2'] = 'Total'; ws['J2'] = f'=COUNTA(C2:C{n})'; ws['I3'] = 'Progress'; ws['J3'] = '=J1/J2'; ws['J3'].number_format = '0%'; ws['I4'] = 'Hours planned'; ws['J4'] = f'=ROUND(SUM(E2:E{n})/60,1)'
ws.column_dimensions['I'].width = 14
# budget
b = wb.create_sheet('Budget'); head(b, ['Item', 'Planned', 'Actual', 'Difference'], [34, 14, 14, 14])
for i, (k, v) in enumerate([('Samples (3 products)', 60), ('Store plan / domain', 40), ('Ad test budget', 150), ('Apps and tools', 30), ('Packaging / photos', 30), ('Buffer for refunds', 50)], 2):
    b.append([k, v, None, f'=IF(C{i}="","",C{i}-B{i})'])
    for col in 'BC': b[f'{col}{i}'].fill = INP; b[f'{col}{i}'].number_format = '#,##0.00'
b.append(['TOTAL', '=SUM(B2:B7)', '=SUM(C2:C7)', '=C8-B8']);
for c in b[8]: c.font = Font(bold=True)
b['A10'] = 'Yellow cells are for you. Currency: use one currency everywhere.'
# suppliers
s = wb.create_sheet('Suppliers'); head(s, ['Product', 'Supplier', 'Unit cost', 'Shipping cost', 'Landed cost', 'Delivery days', 'MOQ', 'Refund / return terms', 'Reply speed (1-5)', 'Sample quality (1-5)', 'Score'], [24, 22, 11, 12, 12, 12, 8, 30, 12, 12, 8])
for i in range(2, 22):
    s.append([None] * 4 + [f'=IF(C{i}="","",C{i}+D{i})'] + [None] * 5 + [f'=IF(OR(I{i}="",J{i}=""),"",ROUND((I{i}+J{i})/2,1))'])
    for col in 'ABCDFGHIJ': s[f'{col}{i}'].fill = INP
s['A23'] = 'Questions to ask: real photos/video of the exact item? unit and shipping price at your quantity? days to dispatch and to deliver? tracking included? defect and return policy? can you pack neutral/no-brand?'
# ad log
a = wb.create_sheet('Ad log'); head(a, ['Date', 'Product', 'Ad / hook', 'Spend', 'Clicks', 'Orders', 'Revenue', 'Cost per click', 'Cost per order', 'Conversion', 'Profit before costs', 'Decision'], [11, 22, 28, 10, 9, 9, 11, 12, 12, 11, 14, 14])
for i in range(2, 62):
    a.append([None] * 7 + [f'=IF(OR(D{i}="",E{i}=""),"",IF(E{i}=0,"",D{i}/E{i}))', f'=IF(OR(D{i}="",F{i}=""),"",IF(F{i}=0,"",D{i}/F{i}))', f'=IF(OR(E{i}="",F{i}=""),"",IF(E{i}=0,"",F{i}/E{i}))', f'=IF(OR(G{i}="",D{i}=""),"",G{i}-D{i})', None])
    for col in 'ABCDEFGL': a[f'{col}{i}'].fill = INP
    for col in 'HIK': a[f'{col}{i}'].number_format = '#,##0.00'
    a[f'J{i}'].number_format = '0.0%'
# KPI
k = wb.create_sheet('KPI'); head(k, ['Metric', 'Week 1', 'Week 2', 'Week 3', 'Week 4', 'Total / average'], [30, 12, 12, 12, 12, 16])
rows = [('Visitors', 'sum'), ('Orders', 'sum'), ('Revenue', 'sum'), ('Product + shipping cost', 'sum'), ('Ad spend', 'sum'), ('Refunds', 'sum')]
for i, (m, _) in enumerate(rows, 2):
    k.append([m, None, None, None, None, f'=SUM(B{i}:E{i})'])
    for col in 'BCDE': k[f'{col}{i}'].fill = INP
k.append(['Conversion rate', *[f'=IF(B2=0,"",B3/B2)'.replace('B', c) for c in 'BCDE'], '=IF(F2=0,"",F3/F2)'])
k.append(['Average order value', *[f'=IF(B3=0,"",B4/B3)'.replace('B', c) for c in 'BCDE'], '=IF(F3=0,"",F4/F3)'])
k.append(['Net profit', *[f'=B4-B5-B6-B7'.replace('B', c) for c in 'BCDE'], '=F4-F5-F6-F7'])
k.append(['Return on ad spend', *[f'=IF(B6=0,"",B4/B6)'.replace('B', c) for c in 'BCDE'], '=IF(F6=0,"",F4/F6)'])
for r in (8, 10, 11):
    for col in 'BCDEF': k[f'{col}{r}'].number_format = '0.0%' if r == 8 else '#,##0.00'
k['A13'] = 'Net profit here ignores platform fees and your time; add them in Budget if they matter.'
wb.save(f'{OUT}/30-day-launch-tracker.xlsx')
# roadmap doc
d = Document(); d.add_heading('30-Day Dropship Launch Roadmap', 0)
d.add_paragraph('One small task a day. No promises about sales: results depend on product, price, ads and effort. Use the Excel tracker alongside this plan.')
ph = ''
for day, phase, task, dl, mins in T:
    if phase != ph: ph = phase; d.add_heading(phase, 1)
    d.add_paragraph(f'Day {day}: {task}  ->  {dl} (about {mins} min)', style='List Bullet')
d.add_heading('Rules that save money', 1)
for t in ['Never run ads before you have handled a sample yourself.', 'Do not promise delivery faster than your supplier proves.', 'Stop a test when it has spent twice your target order cost without a sale.', 'Reply to customers within 24 hours.', 'Write down what you changed, so you know what worked.']: d.add_paragraph(t, style='List Bullet')
d.save(f'{OUT}/30-day-launch-roadmap.docx'); print('ok', len(T), 'days')
