const {run,ok}=require('./lib');const path=require('path');const fs=require('fs');
const f=path.resolve(__dirname,'../products/rto-reason-log-and-courier-scorecard/RTO-Reason-Log.html');
run(f,async(p)=>{
 const t=async s=>(await p.innerText(s)).trim();
 // expected values counted independently from the sample rule: i=0..59, courier i%3, failure when i%20 in {3,8,13,17}
 const fail=i=>[3,8,13,17].includes(i%20);const cn=['SwiftEx','QuickPost','CityRider'];
 const exp={};cn.forEach((c,k)=>{let n=0,f=0;for(let i=0;i<60;i++)if(i%3===k){n++;if(fail(i))f++}exp[c]={n,f}});
 ok(await t('#k_n')==='60','60 sample parcels');ok(await t('#k_f')==='20.0%','20.0% failed overall (12 of 60)');
 for(const c of cn){const row=await t('#cs tbody tr:has-text("'+c+'")');const pc=(100*exp[c].f/exp[c].n).toFixed(1)+'%';ok(row.includes(String(exp[c].n))&&row.includes(pc),c+': '+exp[c].n+' parcels, '+pc+' failed (independent count)')}
 const total=await p.evaluate(()=>Object.values(window.stats(rows)).reduce((a,o)=>a+o.fail,0));ok(total===12,'12 failures in stats()');
 // reasons: 3 each
 const reas=await t('#reasons');ok((reas.match(/\b3\b/g)||[]).length>=4,'each of the four reasons has 3 parcels');
 // cost of failures: failed rows ship (200+(i%3)*20) + return 200
 let cost=0;for(let i=0;i<60;i++)if(fail(i))cost+=200+(i%3)*20+200;
 ok((await t('#kpi')).replace(/,/g,'').includes('Rs '+cost),'cost of failures Rs '+cost+' (hand)');
 ok(/main reason is/.test(await t('#rules')),'rule box suggests actions');
 ok((await p.$$('#ct tbody tr')).length===6,'6 cities');ok((await p.$$('#worst li')).length>=1,'worst cities list');
 ok((await p.$$('#trend .bw')).length>=8,'weekly trend rows');
 // date filter: Oct 5 to Oct 14 = rows i=0..9 -> failures at 3 and 8 = 2 of 10 = 20%
 await p.fill('#from','2026-10-05');await p.fill('#to','2026-10-14');ok(await t('#k_n')==='10'&&await t('#k_f')==='20.0%','date filter 10 parcels, 20.0% failed');
 await p.click('#clr');ok(await t('#k_n')==='60','clear dates');
 // add parcel
 await p.fill('#d','2026-12-01');await p.fill('#o','T-1');await p.fill('#c','NewCourier');await p.fill('#y','Karachi');await p.selectOption('#u','refused');await p.fill('#s','220');await p.fill('#r','220');
 await p.click('#f button[type=submit]');ok(await t('#k_n')==='61','add parcel -> 61');ok(/NewCourier/.test(await t('#cs tbody')),'new courier in scorecard');
 // CSV import
 fs.writeFileSync('/tmp/in.csv','date,order_id,courier,city,order_value,outcome,attempts,shipping_cost,return_cost\n2026-12-02,A1,CsvCo,Lahore,"2,500",delivered,1,200,0\n2026-12-02,A2,CsvCo,"Lahore, DHA",1800,wrong address,2,200,200\n2026-12-03,A3,CsvCo,Lahore,900,bogus,1,200,0\n');
 await p.setInputFiles('#imp','/tmp/in.csv');await p.waitForTimeout(300);
 ok(await t('#k_n')==='63','CSV import added 2 valid rows (61 -> 63)');ok(/skipped 1/.test(await t('#msg')),'bad outcome row skipped and reported: '+await t('#msg'));
 const csvRow=await t('#cs tbody tr:has-text("CsvCo")');ok(/CsvCo\s+2\s+50\.0%/.test(csvRow),'CsvCo 2 parcels 50.0% delivered');
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#exp')]);await dl.saveAs('/tmp/parcels.csv');
 const out=fs.readFileSync('/tmp/parcels.csv','utf8').trim().split('\n');ok(out.length===64&&/"Lahore, DHA"/.test(out.join('\n')),'CSV export 63 rows + header, quoted comma preserved');
 const [d2]=await Promise.all([p.waitForEvent('download'),p.click('#tpl')]);await d2.saveAs('/tmp/tpl.csv');ok(/order_id/.test(fs.readFileSync('/tmp/tpl.csv','utf8')),'template download');
 await p.reload();ok(await t('#k_n')==='63','persists after reload');
 await p.click('#reset');ok(await t('#k_n')==='60','reset');
 await p.emulateMedia({media:'print'});ok(!(await p.isVisible('#f')),'print hides entry form');await p.emulateMedia({media:'screen'});
 await p.setViewportSize({width:390,height:800});ok(await p.evaluate(()=>document.documentElement.scrollWidth<=400),'no page-level horizontal overflow at 390px');
});
