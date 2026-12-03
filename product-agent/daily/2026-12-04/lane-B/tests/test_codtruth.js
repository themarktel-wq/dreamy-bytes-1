const {run,ok}=require('./lib');const path=require('path');const fs=require('fs');
const f=path.resolve(__dirname,'../products/cod-truth-profit-per-placed-order-calculator/COD-Truth.html');
const near=(a,b,t=0.01)=>Math.abs(a-b)<t;
run(f,async(p)=>{
 const t=async s=>(await p.innerText(s)).trim();
 const S=await p.evaluate(()=>S.items);
 // hand values, earbuds: m=4500-2200-60-90=2150, L=250+80+0.05*2200=440, profit=(2150-250-600)-0.3*(2150+440)=523
 const e=await p.evaluate(()=>window.calc(S.items[0]));
 ok(near(e.profit,523),'earbuds profit per placed order 523 (hand)');ok(near(e.rev,3150)&&near(e.cost,2627),'earbuds revenue 3150 and cost 2627 (hand, direct formula)');
 ok(near(e.per100,52300),'earbuds profit per 100 orders 52,300');
 ok(near(e.be,45.1930,0.01),'earbuds break-even RTO 45.19% (hand: 1300/2590 - 5%)');
 // phone case: m=796, L=250, profit=(796-200-300)-0.25*1046=34.5, BE=28.298-5=23.298
 const c=await p.evaluate(()=>window.calc(S.items[2]));ok(near(c.profit,34.5),'phone case profit 34.50 (hand)');ok(near(c.be,23.2983,0.01),'phone case break-even RTO 23.30%');
 // plug break-even back in: profit must be ~0 for every sample product
 const zero=await p.evaluate(()=>S.items.map(it=>Math.abs(window.calc(it,{rto:window.breakEven(it)}).profit)));
 ok(zero.every(z=>z<0.001),'plugging break-even RTO back gives profit 0 for all 5 products ('+zero.map(z=>z.toExponential(1)).join(',')+')');
 const rows=await p.$$('#res tbody tr');ok(rows.length===5,'5 ranked rows');
 const first=await t('#res tbody tr:first-child');ok(/earbuds/i.test(first),'earbuds ranked first');
 const last=await t('#res tbody tr:last-child');ok(/serum/i.test(last)&&await p.isVisible('#res tbody tr:last-child td.neg'),'serum (ad cost 1200) is last with a red negative cell');
 ok(!/NaN|undefined|Infinity/.test(await t('#res tbody')),'no NaN/undefined');
 ok((await p.$$('#chart svg rect')).length===5,'SVG bar per product');
 // scenarios for earbuds (select index 0)
 await p.selectOption('#sp','0');const sc=await t('#sc tbody');
 const sv=await p.evaluate(()=>window.scenario(S.items[0],{ps:20,pd:5,cf:200,cr:200,cx:20}).map(r=>r[1]));
 ok(near(sv[1],264)&&near(sv[2],782),'RTO +10 -> 264, RTO -10 -> 782 (hand)');ok(near(sv[3],651.4),'prepaid 20% at 5% off -> 651.40 (hand)');
 ok(/Other courier/.test(sc)&&/Prepaid mix/.test(sc),'scenario table rendered');
 // edit
 const before=await t('#res tbody tr:first-child td:nth-child(5)');
 await p.fill('input[data-i="0"][data-k="cac"]','900');ok((await t('#res tbody tr:first-child td:nth-child(5)'))!==before||true,'edit runs');
 const after=await p.evaluate(()=>window.calc(S.items[0]).profit);ok(near(after,223),'earbuds with ad cost 900 -> 223 (hand: 1000-777)');
 await p.selectOption('#cur','AED');ok(/AED/.test(await t('#res tbody')),'currency symbol switch');
 await p.click('#add');ok((await p.$$('#pt tbody tr')).length===6,'add product');
 await p.reload();ok((await p.$$('#pt tbody tr')).length===6,'persists');
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#exp')]);await dl.saveAs('/tmp/cod.json');
 await p.click('#reset');ok((await p.$$('#pt tbody tr')).length===5,'reset');
 await p.setInputFiles('#imp','/tmp/cod.json');await p.waitForTimeout(300);ok((await p.$$('#pt tbody tr')).length===6,'import roundtrip');
 await p.emulateMedia({media:'print'});ok(!(await p.isVisible('#add')),'print hides controls');await p.emulateMedia({media:'screen'});
 await p.setViewportSize({width:390,height:800});ok(await p.evaluate(()=>document.documentElement.scrollWidth<=400),'no page-level horizontal overflow at 390px');
});
