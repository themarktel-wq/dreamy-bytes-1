import openpyxl,math
def v(f): return openpyxl.load_workbook('/tmp/b07/out/'+f,data_only=True)
res=[]
def ok(c,m): res.append(c); print('PASS' if c else 'FAIL',m)
near=lambda a,b,t=0.01:abs(a-b)<t
for f in ('GuardRate-Contract-Pricing-Sheet.xlsx','Cleaning-Contract-Profit-and-Churn-Warning-Sheet.xlsx'):
    wb=v(f);a=openpyxl.load_workbook('/tmp/b07/out/'+f)
    bad=[(w.title,c.coordinate,c.value) for w in wb for r in w.iter_rows() for c in r if isinstance(c.value,str) and c.value.startswith(('#','Err:'))]
    nf=sum(1 for w in a for r in w.iter_rows() for c in r if isinstance(c.value,str) and c.value.startswith('='))
    ok(not bad,'%s: %d formulas, errors %s'%(f,nf,bad[:3]))
# ---- GuardRate
wb=v('GuardRate-Contract-Pricing-Sheet.xlsx');wi=wb['Inputs'];pc=wb['Post cost'];br=wb['Bill rate']
wage=40000/208;loaded=wage*(1+.08+.02+.08);eq=(1500+12000/12)/208;gh=(loaded+eq)*1.10
ok(near(wi['C21'].value,wage,1e-6),'GR wage per hour %.4f'%wage)
posts=[('gate',168,1),('night',84,1),('office',40,1)];tot_rev=0;tot_cost=0
for i,(n,h,g) in enumerate(posts):
    ghm=h*52/12*g;cost=ghm*gh+60000/10+150000/3;rate=cost/ghm/(1-.2);r=6+i
    ok(near(pc['E%d'%r].value,ghm,1e-6) and near(pc['I%d'%r].value,cost,0.01) and near(pc['K%d'%r].value,rate,0.001),'GR post %s: guard-hours %.1f cost %.0f cost/h %.2f bill rate %.2f'%(n,ghm,cost,cost/ghm,rate))
    ok(near(pc['M%d'%r].value,rate/(cost/ghm)-1,1e-9) and near(pc['M%d'%r].value,0.25,1e-9),'GR post %s: price at 20%% margin = 25%% markup'%n)
    tot_rev+=rate*ghm;tot_cost+=cost
ok(near(pc['L16'].value,tot_rev,0.05) and near(pc['I16'].value,tot_cost,0.05),'GR totals revenue %.0f cost %.0f'%(tot_rev,tot_cost))
ok(near(br['C7'].value,33.35,0.001) and near(br['C8'].value,1-29/33.35,1e-9) and near(br['C9'].value,34.1176,0.001),'GR worked example: 29 + 15%% markup = 33.35 -> margin %.2f%%; 15%% margin needs %.2f'%((1-29/33.35)*100,29/.85))
ot=wb['Overtime'];otc=wage*1.5*1.10;oc=120*otc;m1=(tot_rev-tot_cost)/tot_rev;m2=(tot_rev-tot_cost-oc)/tot_rev
ok(near(ot['C6'].value,otc,1e-6) and near(ot['C7'].value,oc,0.01) and near(ot['C11'].value,m1,1e-6) and near(ot['C12'].value,m2,1e-6),'GR overtime 120 h costs %.0f: margin %.2f%% -> %.2f%% (%s)'%(oc,m1*100,m2*100,ot['C15'].value))
pl=wb['Contract P&L'];ok(pl['G6'].value=='OK' and near(pl['F6'].value,0.2,1e-9),'GR contract P&L margin 20 percent per post')
rf=wb['Reference'];ok(rf['C8'].value=='At or above' and rf['C9'].value=='Below reference: verify','GR reference checks: '+str((rf['C8'].value,rf['C9'].value)))
# ---- Cleaning
wb=v('Cleaning-Contract-Profit-and-Churn-Warning-Sheet.xlsx');d=wb['Dashboard']
data={'Harbour Offices':(3200,220,221,118,0,5,94,35,0,1),'Greenfield School':(5200,380,452,290,4,30,76,75,2,2),'Metro Clinic':(2800,150,149,105,0,3,96,30,0,0),'Sunrise Mall (food court)':(4600,300,360,200,5,36,74,70,3,5),
 'Delta Warehouse':(2400,160,165,95,1,10,83,50,0,1),'Civic Library':(1900,130,128,58,1,20,82,65,1,1),'Park View Gym':(2100,140,146,80,1,26,85,55,2,1),'Elm Street Dental':(1500,90,91,42,0,2,98,25,0,0)}
prevc={'Harbour Offices':1,'Greenfield School':2,'Metro Clinic':0,'Sunrise Mall (food court)':3,'Delta Warehouse':0,'Civic Library':1,'Park View Gym':2,'Elm Street Dental':0}
exp_rag={}
for i,(site,(rev,bid,hrs,sup,comp,resp,score,days,_,_)) in enumerate(data.items()):
    r=6+i;cost=hrs*10+sup;mg=(rev-cost)/rev;over=hrs/bid-1
    fl=(mg<.25)+(over>.15)+(resp>24)+(score<80)+(days>60);rag='RED' if (mg<0 or fl>=3) else 'AMBER' if fl>=1 else 'GREEN';exp_rag[site]=rag
    ok(d['B%d'%r].value==site and near(d['E%d'%r].value,rev/hrs,1e-6) and near(d['G%d'%r].value,mg,1e-9) and near(d['H%d'%r].value,over,1e-9) and d['N%d'%r].value==fl and d['O%d'%r].value==rag and d['J%d'%r].value==comp-prevc[site],'CL %s: rev/h %.2f margin %.1f%% overrun %.1f%% flags %d -> %s'%(site,rev/hrs,mg*100,over*100,fl,rag))
reds=sum(1 for x in exp_rag.values() if x=='RED');ambers=sum(1 for x in exp_rag.values() if x=='AMBER')
ok(d['C27'].value==reds and d['C28'].value==ambers,'CL counts RED %d AMBER %d'%(reds,ambers))
ac=wb['Actions'];lst=[(ac['C%d'%r].value,ac['D%d'%r].value) for r in range(6,26) if ac['C%d'%r].value]
want=[(s,g) for s,g in exp_rag.items() if g in('RED','AMBER')]
ok(lst==want,'CL actions list in dashboard order: '+str(lst))
ok('margin' in str(d['P6'].value) or d['O6'].value=='GREEN','CL why text present')
print('ALL PASS' if all(res) else 'SOME FAIL',len(res))
