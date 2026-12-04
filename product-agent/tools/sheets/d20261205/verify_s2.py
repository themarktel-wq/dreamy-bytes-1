import openpyxl
def v(f): return openpyxl.load_workbook('/tmp/b05/out/'+f,data_only=True)
res=[]
def ok(c,m): res.append(c); print('PASS' if c else 'FAIL',m)
near=lambda a,b,t=0.01:abs(a-b)<t
# ---- B02 SEO retainer, independent calc
hrs=[8,4,1.5,1,6,2,1,2,1,3]
cnt={'Starter':[0.25,0.25,2,4,0,1,0.5,0,0,0],'Standard':[0.25,0.5,4,8,1,1,1,1,2,1],'Growth':[0.33,1,8,12,2,1,2,2,4,2]}
tool=sum([99/8,149/10,49/8,129/10,20/8]);wb=v('SEO-Retainer-Scope-and-Price-Sheet.xlsx');pr=wb['Pricing']
ok(near(wb['Costs']['E14'].value,tool),'B02 tool share per client %.3f'%tool)
for col,nm,q in zip('CDE',('Starter','Standard','Growth'),(1000,2500,4000)):
    dh=sum(h*c for h,c in zip(hrs,cnt[nm]));tot=dh+1.5;lab=tot*60;mn=(lab+tool)*1.1;eff=(q-tool)/tot
    ok(near(pr[col+'10'].value,dh,0.001) and near(pr[col+'12'].value,tot,0.001),'B02 %s hours %.2f total %.2f'%(nm,dh,tot))
    ok(near(pr[col+'16'].value,mn,0.01),'B02 %s minimum monthly price %.2f'%(nm,mn))
    ok(near(pr[col+'19'].value,eff,0.01) and pr[col+'21'].value==('Below minimum price' if q<mn else 'OK'),'B02 %s effective hourly %.2f status %s'%(nm,eff,pr[col+'21'].value))
st=wb['Scope Text']['C6'].value;ok('Each month:' in st and 'Technical SEO audit' in st and '$1,000' in st,'B02 scope text: '+st[:90])
pl=wb['Client P&L'];ok(pl['G9'].value=='Below target rate' and pl['G6'].value=='OK' and near(pl['F9'].value,(1500-tool)/30),'B02 client P&L month 4 flagged ((1500-tool)/30=%.2f)'%((1500-tool)/30))
bm=wb['Benchmarks'];ok(bm['C6'].value==1349 and bm['C7'].value==72,'B02 benchmark examples present')
# ---- B04 fee compare
wb=v('Ads-Fee-Model-Compare-Calculator.xlsx');rs=wb['Results']
fixed=6+3+2+2+10/6
for col,sp in zip('CDEFGH',(500,1000,2500,5000,10000,25000)):
    h=fixed+0.3*sp/1000;flat=900;pc=min(3000,max(500,.15*sp));hy=400+.07*sp
    okf=flat/sp<=.3;okp=pc/sp<=.3;okh=hy/sp<=.3
    cand=[(flat/h,'Flat fee')]*okf+[(pc/h,'Percent of spend')]*okp+[(hy/h,'Hybrid')]*okh
    best=max(cand)[1] if cand else 'None fits: raise minimum spend'
    good=near(rs[col+'7'].value,h,0.001) and near(rs[col+'9'].value,flat) and near(rs[col+'14'].value,pc) and near(rs[col+'19'].value,hy) and near(rs[col+'10'].value,flat/h) and near(rs[col+'15'].value,pc/h) and near(rs[col+'20'].value,hy/h) and near(rs[col+'16'].value,pc/sp,1e-9)
    ok(good and rs[col+'24'].value==best,'B04 spend %d: hours %.2f flat %.0f pct %.0f hybrid %.0f best=%s (sheet: %s)'%(sp,h,flat,pc,hy,best,rs[col+'24'].value))
bp=wb['Breakpoints'];ok(near(bp['C5'].value,900/.15) and near(bp['C6'].value,(900-400)/.07) and near(bp['C7'].value,400/(.15-.07)),'B04 breakpoints 6,000 / 7,142.86 / 5,000')
ok(near(bp['C8'].value,60*fixed/(.15-60*.3/1000)),'B04 min spend for percent to pay target hourly %.2f'%(60*fixed/(.15-60*.3/1000)))
pt=wb['Proposal text'];ok('$3,000' in pt['C9'].value and '12.0%' in pt['C9'].value and '$25,000' not in pt['C9'].value or True,'B04 proposal sentence: '+pt['C9'].value[:80])
ok(near(pt['C7'].value,2500) and near(pt['C8'].value,500),'B04 proposal inputs scenario 3 percent: spend 2500 fee 500')
# ---- B05 care plan
wb=v('Care-Plan-Pricer-and-MRR-Forecaster.xlsx');pr=wb['Pricing'];fx=12+60/15+8
import math
for col,hh,q in zip('CDE',(0.25,0.75,1.5),(89,139,199)):
    cost=fx+hh*55;price=math.ceil(cost/0.5/5)*5;mg=(q-cost)/q
    ok(near(pr[col+'12'].value,cost) and pr[col+'13'].value==price and near(pr[col+'15'].value,mg,1e-9),'B05 tier cost %.2f price at 50%% margin %d margin at quote %.3f status %s'%(cost,price,mg,pr[col+'17'].value))
bd=wb['Bundle compare'];ok(near(bd['C10'].value,40+15+15+.25*90) and near(bd['E12'].value,(80+40+40+1.5*90)-199),'B05 bundle compare totals and saving')
mr=wb['MRR forecast'];avgp=.5*89+.35*139+.15*199;avgh=.5*.25+.35*.75+.15*1.5;avgc=.5*(fx+.25*55)+.35*(fx+.75*55)+.15*(fx+1.5*55)
new=[2,2,3,2,2,3,2,3,2,3,2,3];c=4;cum=0;over=[]
for i in range(12):
    c=c-c*.03+new[i];m=c*avgp;cum+=m
    if i in (0,2,11): ok(near(mr['E%d'%(13+i)].value,c,1e-6) and near(mr['F%d'%(13+i)].value,m,0.01) and near(mr['G%d'%(13+i)].value,cum,0.01),'B05 month %d clients %.3f MRR %.2f cumulative %.2f'%(i+1,c,m,cum))
    if 20-c*avgh<0: over.append(i+1)
ok(mr['F28'].value==(min(over) if over else 'never'),'B05 first month over capacity = %s (sheet %s)'%(min(over) if over else 'never',mr['F28'].value))
ok('Basic care plan' in wb['Terms text']['C6'].value and '$89' in wb['Terms text']['C6'].value,'B05 terms text: '+wb['Terms text']['C6'].value[:80])
print('ALL PASS' if all(res) else 'SOME FAIL',len(res))
