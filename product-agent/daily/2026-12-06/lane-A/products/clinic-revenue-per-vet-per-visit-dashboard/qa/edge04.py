from openpyxl import load_workbook
import datetime as dt
wb = load_workbook('A04.xlsx'); i = wb['Inputs']
for r in range(5, 65):
    for c in range(1, 10): i.cell(r, c).value = None
wb.save('edge04a.xlsx')
wb = load_workbook('edge04a.xlsx'); i = wb['Inputs']
for c, v in enumerate([dt.date(2026, 10, 1), 100000, 800, 700, 30, 2.0, 4, 2500, 200], 1): i.cell(5, c, v)
for c, v in enumerate([dt.date(2026, 11, 1), 120000, 0, 0, 40, 0, 4, 0, 0], 1): i.cell(6, c, v)   # zero denominators
wb['Targets']['B4'].value = dt.date(2026, 10, 1)
wb.save('edge04b.xlsx')
