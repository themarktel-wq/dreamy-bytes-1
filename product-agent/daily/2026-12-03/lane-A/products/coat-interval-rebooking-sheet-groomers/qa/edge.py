import subprocess, datetime as dt
from openpyxl import load_workbook
subprocess.run(['python3','build.py','edge.xlsx','blank'],check=True,capture_output=True)
wb=load_workbook('edge.xlsx'); c=wb['Clients']
for r in range(5,305):
    for col in range(1,9): c.cell(r,col).value=None
for r in range(5,505):
    for col in range(1,5): wb['Rebooking'].cell(r,col).value=None
today=dt.date.today(); D=lambda n: today+dt.timedelta(days=n)
rows=[('A','a','Poodle','Continuously growing (poodle, doodle types)','1',D(-(7*5+3)),None,None),
      ('B','b','','','2',D(-100),None,None),
      ('C','c','','Short smooth coat','3',D(-140),None,None),
      ('D','d','','Short smooth coat','4',D(-140),D(-2),None),
      ('E','e','','Short smooth coat','5',D(-140),D(9),None),
      ('F','f','','Short smooth coat','6',D(-42),None,3),
      ('G','g','','Short smooth coat','7',D(-(7*8-4)),None,None),
      ('H','h','','Short smooth coat','8',D(-7),None,None)]
for i,row in enumerate(rows):
    for col,v in enumerate(row,1):
        if v is not None: c.cell(5+i,col,v)
rb=wb['Rebooking']; rb['A5']=today; rb['C5']='Y'; rb['A6']=today; rb['C6']='N'; rb['A7']=today; rb['C7']='Y'; rb['A8']=today-dt.timedelta(days=70)  # visit with no Y/N -> not counted
wb.save('edge.xlsx')
