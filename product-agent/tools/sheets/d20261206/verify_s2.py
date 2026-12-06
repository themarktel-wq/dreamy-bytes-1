import openpyxl,math
def v(f): return openpyxl.load_workbook('/tmp/b06/out/'+f,data_only=True)
res=[]
def ok(c,m): res.append(c); print('PASS' if c else 'FAIL',m)
near=lambda a,b,t=0.01:abs(a-b)<t
for f in ('Retreat-Pricing-and-Fill-Scenario-Planner.xlsx','Counselling-Practice-Fee-and-Break-Even-Calculator.xlsx','Lab-Unit-Cost-and-Margin-Sheet.xlsx'):
    wb=v(f);a=openpyxl.load_workbook('/tmp/b06/out/'+f)
    bad=[(w.title,c.coordinate,c.value) for w in wb for r in w.iter_rows() for c in r if isinstance(c.value,str) and c.value.startswith(('#','Err:'))]
    nf=sum(1 for w in a for r in w.iter_rows() for c in r if isinstance(c.value,str) and c.value.startswith('='))
    ok(not bad,'%s: %d formulas, errors %s'%(f,nf,bad[:3]))
# ---- B01 retreat
wb=v('Retreat-Pricing-and-Fill-Scenario-Planner.xlsx');pr=wb['Price'];sc=wb['Scenarios'];co=wb['Costs']
F=3000+3000+600+300+1200+2500;V=40*5+50*6+30;Fc=F*1.1;Vc=V*1.1;price=((Fc+3000)/8+Vc)/0.97;pu=math.ceil(price/10)*10
ok(near(co['C12'].value,F) and near(co['C18'].value,V) and near(co['C20'].value,Fc) and near(co['C21'].value,Vc),'B01 fixed %d per-guest %d with contingency %.1f / %.1f'%(F,V,Fc,Vc))
ok(near(pr['C7'].value,price,0.001) and pr['C9'].value==pu,'B01 price needed %.2f rounded %d'%(price,pu))
def scen(g,canc=0):
    rev=pu*g+pu*.3*canc;cd=rev*.03;vc=Vc*g;p=rev-cd-vc-Fc;return rev,p
for col,g,c in (('C',12,0),('D',8,0),('E',6,0),('F',8,0),('G',11,1)):
    rev,p=scen(g,c);ok(near(sc[col+'8'].value,rev) and near(sc[col+'12'].value,p),'B01 scenario guests %d (cancelled %d): revenue %.0f profit %.2f'%(g,c,rev,p))
be=math.ceil(Fc/(pu*.97-Vc));ok(sc['C16'].value==be,'B01 break-even guests %d'%be)
# at minimum guests profit should equal desired profit when price unrounded; with rounded price >= desired
ok(sc['F12'].value>=3000-0.01,'B01 profit at minimum guests (%.2f) >= desired profit 3000'%sc['F12'].value)
ok(wb['Market check']['C8'].value=='Inside the range','B01 market check: '+wb['Market check']['C8'].value)
# ---- B02 counselling
wb=v('Counselling-Practice-Fee-and-Break-Even-Calculator.xlsx');fe=wb['Fees']
costs=12*1160;pre=48000/.75;sess=44*20;mn=(pre+costs)/(sess*.92);fac=.85+.15*.7;std=mn/fac
ok(near(fe['C6'].value,costs) and near(fe['C7'].value,pre) and near(fe['C10'].value,mn,0.001),'B02 minimum average fee %.2f (costs %d, pre-tax %.0f)'%(mn,costs,pre))
ok(near(fe['C11'].value,fac,1e-9) and near(fe['C12'].value,std,0.001),'B02 standard fee to list %.2f (average-fee share %.3f)'%(std,fac))
mn2=(pre+costs)/(sess*(1-.08*.5));ok(near(fe['C13'].value,mn2,0.001) and near(fe['C14'].value,mn2/fac,0.001),'B02 with late-cancel fee collected: minimum %.2f standard %.2f'%(mn2,mn2/fac))
ss=wb['Sliding scale'];ok(near(ss['C8'].value,std*.3,0.001) and near(ss['C11'].value,std*.3*20*.15*44,0.01) and near(ss['C12'].value,1/fac-1,1e-9),'B02 sliding scale: cost per discounted slot %.2f, per year %.0f, uplift %.1f%%'%(std*.3,std*.3*20*.15*44,(1/fac-1)*100))
cl=wb['Caseload']
for col,s in zip('CDEF',(15,20,25,30)):
    paid=s*44*.92;rev=paid*std*fac;pt=rev-costs;th=pt-max(0,pt)*.25;hrs=s*1*1.35
    ok(near(cl[col+'13'].value,th,0.01) and near(cl[col+'15'].value,hrs,1e-6),'B02 %d sessions/week: take-home %.0f hours %.2f check %s'%(s,th,hrs,cl[col+'18'].value))
ok(near(cl['D13'].value,48000,0.01) and cl['D18'].value=='OK','B02 scenario 20 sessions reaches the 48,000 target exactly')
ok(cl['C18'].value=='Below income target' and cl['F18'].value=='Heavy week: over 35 hours','B02 flags: 15/week below target, 30/week heavy (%s / %s)'%(cl['C18'].value,cl['F18'].value))
cp=wb['Cancellation policy'];ok(near(cp['C8'].value,.04) and near(cp['C12'].value,std-mn2/fac,0.001),'B02 cancellation policy unpaid share 4%%, fee lower by %.2f'%(std-mn2/fac))
# ---- B03 lab
wb=v('Lab-Unit-Cost-and-Margin-Sheet.xlsx');lb=wb['Labour'];pd=wb['Products']
oh=3700;hrs=260;ohh=oh/hrs
ok(near(wb['Overheads']['C12'].value,oh) and near(lb['C9'].value,hrs) and near(lb['C10'].value,ohh,1e-6),'B03 overheads %d, productive hours %d, overhead per hour %.4f'%(oh,hrs,ohh))
def prod(mat,t,fin,ship,rem,price):
    h=(t+fin)/60;lab=h*28;ov=h*ohh;cost=(mat+lab+ov+ship)*(1+rem);return lab,ov,cost,price-cost,(price-cost)/price,(price-cost)/h
for r,args in ((6,(12,35,15,3,.05,95)),(7,(22,45,20,3,.06,150)),(9,(40,120,40,6,.08,320))):
    lab,ov,cost,m,mp,mh=prod(*args);ok(near(pd['K%d'%r].value,cost,0.001) and near(pd['L%d'%r].value,m,0.001) and near(pd['M%d'%r].value,mp,1e-6) and near(pd['N%d'%r].value,mh,0.001),'B03 product row %d: cost %.2f margin %.2f (%.1f%%) per tech hour %.2f'%(r,cost,m,mp*100,mh))
ok(pd['Q6'].value=='Inside reference' and pd['Q7'].value=='Inside reference' and pd['Q8'].value in (None,''),'B03 price vs reference: '+str((pd['Q6'].value,pd['Q7'].value,pd['Q8'].value)))
ru=wb['Rush'];lab,ov,cost,m,mp,mh=prod(12,35,15,3,.05,95);extra=lab*.5*1.05;ok(near(ru['D9'].value,extra,0.001) and near(ru['E9'].value,95*.25) and near(ru['F9'].value,95*.25-extra,0.001),'B03 rush zirconia: overtime %.2f fee %.2f net %.2f (%s)'%(extra,95*.25,95*.25-extra,ru['G9'].value))
vo=wb['Volume'];units=[60,25,20,4,30];P=[(12,35,15,3,.05,95),(22,45,20,3,.06,150),(18,40,15,3,.05,80),(40,120,40,6,.08,320),(8,20,10,3,.03,55)]
rev=sum(u*p[5] for u,p in zip(units,P));var=sum(u*(p[0]+(p[1]+p[2])/60*28+p[3])*(1+p[4]) for u,p in zip(units,P));contrib=rev-var
ok(near(vo['D16'].value,rev) and near(vo['E16'].value,var,0.01) and near(vo['F16'].value,contrib,0.01),'B03 volume revenue %.0f variable %.2f contribution %.2f'%(rev,var,contrib))
avg=contrib/sum(units);be=math.ceil(3700/avg);ok(vo['C23'].value==be and near(vo['C19'].value,contrib-3700,0.01),'B03 break-even %d units (avg contribution %.2f), profit after overheads %.2f, draw check: %s'%(be,avg,contrib-3700,vo['C21'].value))
print('ALL PASS' if all(res) else 'SOME FAIL',len(res))
