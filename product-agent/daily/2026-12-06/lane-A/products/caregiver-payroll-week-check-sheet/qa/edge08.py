from openpyxl import load_workbook
import datetime as dt
wb=load_workbook('A08.xlsx'); v=wb['Visits']
for r in range(5,305):
    for c in range(1,10): v.cell(r,c).value=None
wb['Settings']['B4'].value=7   # workweek starts Sunday
wb['Settings']['B5'].value=10
D=dt.date(2026,11,29)  # a Sunday
rows=[('V1',D,'Zed','C1',dt.time(8),dt.time(18),10,10),('V2',D+dt.timedelta(days=1),'Zed','C1',dt.time(8),dt.time(12),4,4),('V3',D+dt.timedelta(days=6),'Zed','C2',dt.time(22),dt.time(1),3,3),('V4',D+dt.timedelta(days=7),'Zed','C2',dt.time(8),dt.time(9),1,1)]
for i,row in enumerate(rows):
    for c,x in enumerate(row,1): v.cell(5+i,c if c<3 else c+0,x) if False else None
for i,(vid,d,cg,cl,a,b,g,h) in enumerate(rows):
    r=5+i; v.cell(r,1,vid); v.cell(r,2,d); v.cell(r,3,cg); v.cell(r,4,cl); v.cell(r,5,a); v.cell(r,6,b); v.cell(r,7,g); v.cell(r,8,h)
wb.save('edge08.xlsx')
