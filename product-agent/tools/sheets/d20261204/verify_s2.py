import openpyxl,datetime
D=datetime.date
def v(f): return openpyxl.load_workbook('/tmp/b04/out/'+f,data_only=True)
ok=lambda c,m:print('PASS' if c else 'FAIL',m)
near=lambda a,b,t=0.01:abs(a-b)<t
# ---- B03 independent simulation
wb=v('COD-Cash-Stuck-Planner.xlsx'); wd=wb['Daily']
cour=[(3,7,0,.25,.02),(3,4,5,.30,.02),(4,14,0,.20,.015)]
start=D(2026,12,7);N=98
disp=[[60000+(i%7)*5000,40000+((i*3)%7)*4000,25000+((i*5)%7)*3000] for i in range(N)]
cashin={};stuck=0;
for i in range(N):
    for k,(tr,lag,wdy,rto,fee) in enumerate(cour):
        d=start+datetime.timedelta(days=i+tr+lag)
        if wdy: d+=datetime.timedelta(days=(wdy-d.isoweekday())%7)
        cashin[d]=cashin.get(d,0)+disp[i][k]*(1-rto)*(1-fee)
sup={D(2026,12,17):250000,D(2027,1,7):300000,D(2027,1,21):300000,D(2027,2,4):350000,D(2027,2,18):350000,D(2027,3,4):400000}
bal=150000;bals=[];stk=[];tot=0
for i in range(N):
    d=start+datetime.timedelta(days=i); ci=cashin.get(d,0); bal+=ci-sup.get(d,0); bals.append(bal)
    tot+=sum(disp[i][k]*(1-cour[k][3])*(1-cour[k][4]) for k in range(3)); stk.append(tot-sum(cashin.get(start+datetime.timedelta(days=j),0) for j in range(i+1)))
for i in (20,40,80):
    ok(near(wd.cell(6+i,12).value,cashin.get(start+datetime.timedelta(days=i),0),0.5),'B03 cash in on day %d = %.2f'%(i,cashin.get(start+datetime.timedelta(days=i),0)))
    ok(near(wd.cell(6+i,15).value,bals[i],0.5),'B03 closing balance day %d = %.2f'%(i,bals[i]))
c=wb['Cash']; ok(near(c['C9'].value,min(bals),0.5),'B03 lowest balance %.2f'%min(bals)); ok(c['C12'].value==sum(1 for b in bals if b<0),'B03 days negative %d'%c['C12'].value)
ok(near(c['C13'].value,max(stk),0.5),'B03 peak cash stuck %.2f'%max(stk)); print('  first shortfall',c['C11'].value,'lowest',min(bals),'neg days',c['C12'].value)
# ---- B04 hand values
wb=v('Accessory-Margin-and-Bundle-Pricer.xlsx'); it=wb['Items']
ok(near(it['G6'].value,.75),'B04 silicone case margin 75%'); ok(near(it['J6'].value,27000),'B04 case gross profit 27,000'); ok(it['L6'].value==300,'B04 price for 50% margin = 300')
bn=wb['Bundles']; ok(near(bn['G6'].value,2550) and near(bn['H6'].value,870),'B04 starter pack sum 2550 cost 870')
ok(near(bn['J6'].value,1-2200/2550,1e-6) and near(bn['K6'].value,(2200-870)/2200,1e-6),'B04 starter discount 13.73% margin 60.45%')
ok(bn['M6'].value==1740 and near(bn['N6'].value,1-1740/2550,1e-6) and near(bn['O6'].value,1-870/2550,1e-6),'B04 lowest safe 1740, max discount 31.76%, break-even 65.88%')
ok(bn['P9'].value=='Below target margin' and bn['M9'].value==5020,'B04 full kit below target (49.8%), lowest safe 5020')
ct=wb['Categories']; ok(near(ct['C12'].value,sum(i[0]*i[1] for i in [(600,60),(1200,25),(500,40),(450,90),(800,20),(600,15),(450,50),(900,20),(700,18),(1500,30),(3200,8),(900,12),(600,35),(3300,14),(2800,6),(500,22),(3600,9),(1100,10)])),'B04 total monthly revenue matches')
w=wb['What-if']; rev=w['C5'].value;cost=w['C6'].value
ok(near(w['D11'].value,(rev*.95-cost*1.05)/(rev*.95),1e-9),'B04 what-if 5% discount, 5% cost rise')
# ---- B05
wb=v('Open-to-Buy-Season-Planner.xlsx'); pl=wb['Plan']; ot=wb['OTB']
eom=lambda nxt:nxt/4.33*10
jan_p=900000+180000+eom(850000)-2000000; feb_p=850000+212500+eom(1100000)-eom(850000)
ok(near(pl['I6'].value,jan_p,0.5) and near(pl['I7'].value,feb_p,0.5),'B05 planned purchases Jan %.1f Feb %.1f'%(jan_p,feb_p))
jan_otb=jan_p-(180000+210000)*2.2-100000*2.2; feb_otb=feb_p-160000*2.2-170000*2.2
ok(near(ot['F6'].value,jan_otb,0.5) and ot['G6'].value=='OVER-COMMITTED','B05 Jan OTB %.1f OVER-COMMITTED'%jan_otb)
ok(near(ot['F7'].value,feb_otb,0.5) and ot['G7'].value=='OK','B05 Feb OTB %.1f OK'%feb_otb)
ac=wb['Actuals']; ok(ac['G6'].value is not None and ac['G8'].value in (None,''),'B05 actuals check present for months with data, blank otherwise: '+str([ac['G6'].value,ac['G7'].value,ac['G8'].value]))
m=wb['Margin']; ok(near(m['C6'].value,1-1/2.2,1e-9),'B05 initial markup 54.5%'); 
tm=sum([900000,850000,1100000,1500000,1300000,1000000,950000,1100000,1250000,1400000,1800000,2100000]);mdv=sum(s*x for s,x in zip([900000,850000,1100000,1500000,1300000,1000000,950000,1100000,1250000,1400000,1800000,2100000],[.2,.25,.15,.10,.12,.2,.25,.15,.10,.12,.2,.3]))
ok(near(m['C8'].value,1-(1/2.2)/(1-mdv/tm),1e-9),'B05 maintained margin %.4f'%m['C8'].value)
print([ (ot.cell(r,2).value, round(ot.cell(r,6).value), ot.cell(r,7).value) for r in range(6,18)])
