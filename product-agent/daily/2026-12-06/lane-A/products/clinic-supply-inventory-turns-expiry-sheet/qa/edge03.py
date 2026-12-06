import subprocess, datetime as dt
from openpyxl import load_workbook
wb = load_workbook('A03.xlsx'); it = wb['Items']; wb['Settings']['B4'].value = None
for r in range(5, 205):
    for c in range(1, 11): it.cell(r, c).value = None
T = dt.date.today()
rows = [('E1', 'Edge A', 'Pharmacy', 10, 15, 40, 20, 10, 40, T + dt.timedelta(days=100)),   # value 400, cogs 2400, turns 6, doh 60
        ('E2', 'Edge B no usage', 'Retail food', 5, 0, 10, 0, 2, 5, None),                   # no usage -> no days on hand; zero price -> no margin
        ('E3', 'Edge C expired today-1', 'Supplies', 2, 4, 3, 1, 5, 10, T - dt.timedelta(days=1)),
        ('E4', 'Edge D expires today', 'Supplies', 2, 4, 50, 1, 5, 10, T),
        ('E5', 'Edge E at window', 'Pharmacy', 1, 2, 5, 5, 2, 5, T + dt.timedelta(days=90))]
for i, row in enumerate(rows):
    for c, v in enumerate(row, 1):
        if v is not None: it.cell(5 + i, c, v)
wb.save('edge03.xlsx')
