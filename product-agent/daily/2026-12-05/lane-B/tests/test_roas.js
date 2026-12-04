const {run,ok}=require('./lib');const path=require('path');const fs=require('fs');
const f=path.resolve(__dirname,'../products/break-even-roas-pitch-sheet-for-ad-freelancers/Break-Even-ROAS-Pitch-Sheet.html');
const near=(a,b,t=0.0005)=>Math.abs(a-b)<t;
run(f,async(p)=>{
 const t=async s=>(await p.innerText(s)).trim();
 const c=await p.evaluate(()=>S.items.map(i=>window.calc(i)));
 // 1: price 100, COGS 60, other 8% -> margin 0.32 -> break-even ROAS 3.125, CPA 32; target 10% -> 4.5455, CPA 22 (40% gross margin minus 8% other = 3.125x)
 ok(near(c[0].margin,0.32)&&near(c[0].beRoas,3.125)&&near(c[0].beCpa,32)&&near(c[0].tRoas,1/0.22)&&near(c[0].tCpa,22),'public-example check: 40% GM, 8% other -> break-even ROAS 3.125x, CPA 32, target 4.5455x, CPA 22');
 // 2: (50-12-5-1.45)/50=0.631, minus 8% = 0.551 -> 1.8149; target 15% -> 0.401 -> 2.4938; CPA 27.55 / 20.05
 ok(near(c[1].margin,0.551)&&near(c[1].beRoas,1/0.551)&&near(c[1].tRoas,1/0.401)&&near(c[1].beCpa,27.55,0.001)&&near(c[1].tCpa,20.05,0.001),'skin cream: margin 55.1%, ROAS 1.815x, target 2.494x, CPA 27.55 / 20.05');
 // 3: (40-30-8-1.2)/40=0.02 - 10% = -0.08 -> no
 ok(near(c[2].margin,-0.08)&&c[2].status==='no'&&c[2].beRoas===undefined,'negative margin -> not advertisable, no ROAS');
 // 4: course (200-10-6)/200=0.92-0.13=0.79 -> 1.2658
 ok(near(c[3].margin,0.79)&&near(c[3].beRoas,1/0.79),'course margin 79%');
 // 5: (80-40-6-2.4)/80=0.395-0.15=0.245 ; target 30% unreachable
 ok(near(c[4].margin,0.245)&&c[4].status==='notarget'&&near(c[4].beRoas,1/0.245)&&c[4].tRoas===undefined,'target not reachable but break-even still shown');
 const z=await p.evaluate(()=>[window.calc({price:0,cogs:0}).status,window.calc({price:100,cogs:100,ship:0,fee:0,ret:0,oth:0,tp:5}).status]);ok(z[0]==='invalid'&&z[1]==='no','zero price invalid, zero margin not advertisable');
 const tbl=await t('#res tbody');
 ok(/3\.13x/.test(tbl)&&/\$32\.00/.test(tbl)&&/Not advertisable at this price/.test(tbl)&&/Target profit not reachable/.test(tbl),'results table shows 3.13x, $32.00, and both warning verdicts');
 ok(!/NaN|undefined|Infinity/.test(tbl),'no NaN/undefined');
 const one=await t('#onepager');
 // budget 3000: 3000/32=93.75 -> 94 orders (9,400 revenue); target 3000/22=136.4 -> 137 orders (13,700)
 ok(/94/.test(one)&&/\$9,400\.00/.test(one)&&/137/.test(one)&&/\$13,700\.00/.test(one),'one-pager orders needed 94 / 137 and revenue by hand');
 ok(/14 days/.test(one)&&/30 conversions/.test(one)&&/not a guarantee/.test(one),'learning-phase wording with editable N and no-guarantee line');
 ok(/2026-12-21/.test(one)&&/2026-12-28/.test(one)&&/2027-01-13/.test(one),'review dates computed from start date (day 7, 14, 30)');
 ok(/Access to the ad account/.test(one),'client provides list');
 await p.selectOption('#sp','2');ok(/Not advertisable at this price/.test(await t('#onepager'))&&/no ROAS can make this profitable/.test(await t('#onepager')),'negative-margin product shows the not-advertisable explanation');
 await p.selectOption('#sp','4');ok(/not reachable/.test(await t('#onepager')),'unreachable target explained');
 await p.selectOption('#sp','0');await p.fill('#nd','21');await p.fill('#nc','50');ok(/21 days/.test(await t('#onepager'))&&/50 conversions/.test(await t('#onepager')),'editing N days / N conversions updates the brief');
 await p.fill('#bud','5000');ok(/157/.test(await t('#onepager')),'budget 5000 -> 157 break-even orders (5000/32=156.25)');
 await p.fill('input[data-i="0"][data-k="oth"]','70');ok(/Not advertisable/.test(await t('#res tbody tr:first-child')),'raising other costs to 70% makes product 1 not advertisable');
 await p.selectOption('#cur','Rs');ok(/Rs/.test(await t('#res tbody')),'currency switch');
 await p.click('#add');ok((await p.$$('#pt tbody tr')).length===6,'add product');
 await p.reload();ok((await p.$$('#pt tbody tr')).length===6,'persists after reload');
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#exp')]);await dl.saveAs('/tmp/roas.json');
 await p.click('#reset');ok((await p.$$('#pt tbody tr')).length===5,'reset');
 await p.setInputFiles('#imp','/tmp/roas.json');await p.waitForTimeout(300);ok((await p.$$('#pt tbody tr')).length===6,'import roundtrip');
 await p.emulateMedia({media:'print'});ok(!(await p.isVisible('#edit')),'editor hidden in print');ok(await p.isVisible('#onepager'),'one-pager visible in print');
 const pdf=await p.pdf({format:'A4'});const pages=(pdf.toString('latin1').match(/\/Type\s*\/Page[^s]/g)||[]).length;ok(pages===1,'one-pager prints on '+pages+' A4 page');await p.emulateMedia({media:'screen'});
 await p.setViewportSize({width:390,height:800});ok(await p.evaluate(()=>document.documentElement.scrollWidth<=400),'no page-level horizontal overflow at 390px');
});
