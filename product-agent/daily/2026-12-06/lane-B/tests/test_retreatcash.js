const {run,ok}=require('./lib');const path=require('path');const fs=require('fs');
const f=path.resolve(__dirname,'../products/retreat-cash-flow-and-instalment-planner/Retreat-Cash-Flow-Planner.html');
const near=(a,b,t=0.01)=>Math.abs(a-b)<t;
run(f,async(p)=>{
 const t=async s=>(await p.innerText(s)).trim();
 // hand schedule: price 1800, deposit 25% = 450 at booking, 3 instalments of 450 at 90, 60, 30 days before the 2027-05-10 start
 const s1=await p.evaluate(()=>window.sched({b:'2026-12-01',plan:'inst'}));
 ok(JSON.stringify(s1.map(x=>[x.d,x.a]))===JSON.stringify([['2026-12-01',450],['2027-02-09',450],['2027-03-11',450],['2027-04-10',450]]),'instalment schedule by hand: 450 at booking, then 2027-02-09, 03-11, 04-10');
 const s2=await p.evaluate(()=>window.sched({b:'2027-02-02',plan:'full'}));ok(s2.length===1&&s2[0].a===1800,'pay-in-full guest = 1800 at booking');
 const odd=await p.evaluate(()=>{const s=JSON.parse(JSON.stringify(S));s.price=1000;s.dep=33.33;s.n=3;return window.sched({b:'2026-12-01',plan:'inst'},s).reduce((a,x)=>a+x.a,0)});ok(near(odd,1000,0.0001),'uneven instalments still add up exactly to the price');
 // hand monthly cash: in 2250/1800/9450/4050/4050, out 2700/1500/4500/400/4200/2000, balance -450,-150,4800,8450,8300,6300
 const rows=await p.evaluate(()=>window.monthly(window.events(S),S.open));
 const exp=[['2026-12',2250,2700,-450],['2027-01',1800,1500,-150],['2027-02',9450,4500,4800],['2027-03',4050,400,8450],['2027-04',4050,4200,8300],['2027-05',0,2000,6300]];
 ok(rows.length===6&&exp.every((e,i)=>rows[i].k===e[0]&&near(rows[i].i,e[1])&&near(rows[i].o,e[2])&&near(rows[i].cum,e[3])),'monthly cash curve matches the hand calculation (6 months)');
 ok(near(rows.reduce((a,r)=>a+r.i,0),21600),'total cash in = 12 guests x 1800 = 21,600');
 ok(/-\$450 in 2026-12/.test(await t('#k_low')),'lowest cash -450 in 2026-12 shown: '+await t('#k_low'));
 ok((await p.$$('#mt tbody tr')).length===6&&(await p.$$('#chart rect')).length===12,'6 month rows, 12 SVG bars');
 // late payers 20% by 30 days: Dec balance -810 (hand)
 const sc=await t('#sc tbody');ok(/Late payers\s+2026-12\s+-\$810/.test(sc),'late-payer scenario: lowest -810 in 2026-12');
 // cancellation: last 2 (pay in full) cancel 75 days before start (>= 60 window): refund 1800-450=1350 each -> end cash 6300-2700=3600
 ok(/Cancellations\s+2026-12\s+-\$450\s+\$3,600/.test(sc),'cancellation scenario: ends at 3,600 (two refunds of 1,350)');
 await p.fill('#cd','45');ok(/Cancellations[^\n]*\$6,300/.test(await t('#sc tbody')),'cancelling inside the refund window: no refund, ends at 6,300');await p.fill('#cd','75');
 await p.fill('#latep','0');ok(/Late payers\s+2026-12\s+-\$450/.test(await t('#sc tbody')),'0% late = same as base');await p.fill('#latep','20');
 // ledger at mocked today 2027-01-15
 const st=await p.$$eval('#gt tbody tr .st',e=>e.map(x=>x.textContent.trim()));
 ok(st.filter(x=>/Overdue \$450/.test(x)).length===4,'4 guests overdue by 450 (G04 to G07): '+st.join(' | '));ok(st.filter(x=>/Paid in full/.test(x)).length===1,'1 guest paid in full');
 ok(/\$450 on 2027-02-09/.test(await t('#gt tbody tr:first-child')),'G01 next payment 450 on 2027-02-09');
 await p.click('#rem');const rem=await p.inputValue('#remtxt');ok((rem.match(/friendly reminder/g)||[]).length===4&&/G04/.test(rem)&&!/G01/.test(rem),'reminder text for the 4 overdue guests only');
 // edit paid -> overdue clears
 await p.fill('tr[data-i="3"] input[data-k="paid"]','450');await p.press('tr[data-i="3"] input[data-k="paid"]','Tab');
 ok((await p.$$eval('#gt tbody tr .st',e=>e.filter(x=>/Overdue/.test(x.textContent)).length))===3,'recording a payment removes that overdue flag');
 // venue amount change flows to cash
 await p.fill('#vt','12000');await p.waitForTimeout(100);ok(near((await p.evaluate(()=>window.monthly(window.events(S),S.open)[0].cum)),2250-3600,0.01),'venue total 12,000 -> Dec balance -1,350');await p.fill('#vt','9000');
 // add/remove
 await p.click('#addg');ok((await p.$$('#gt tbody tr')).length===13,'add guest');await p.click('#gt tbody tr:last-child .del');ok((await p.$$('#gt tbody tr')).length===12,'remove guest');
 await p.click('#addv');ok((await p.$$('#vs tbody tr')).length===4,'add venue payment');await p.click('#vs tbody tr:last-child .del');
 await p.fill('#f_start','2027-06-10');ok((await p.evaluate(()=>window.monthly(window.events(S),S.open)[0].k))==='2026-12'&&/2027-06-10|2027-03-12/.test(await t('#vs tbody')),'moving the start date moves the venue due dates');await p.fill('#f_start','2027-05-10');
 await p.reload();ok((await p.$$('#gt tbody tr')).length===12,'persists after reload');
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#exp')]);await dl.saveAs('/tmp/rc.json');
 const [d2]=await Promise.all([p.waitForEvent('download'),p.click('#csv')]);await d2.saveAs('/tmp/rc.csv');ok(fs.readFileSync('/tmp/rc.csv','utf8').trim().split('\n').length===13,'guest CSV: header + 12 rows');
 await p.click('#reset');await p.setInputFiles('#imp','/tmp/rc.json');await p.waitForTimeout(300);ok((await p.$$('#gt tbody tr')).length===12,'JSON roundtrip');
 await p.emulateMedia({media:'print'});ok(!(await p.isVisible('#gt')),'guest table hidden in print');ok(await p.isVisible('#mt'),'cash table visible in print');await p.emulateMedia({media:'screen'});
 await p.setViewportSize({width:390,height:800});ok(await p.evaluate(()=>document.documentElement.scrollWidth<=400),'no page-level horizontal overflow at 390px');
},"window.__TODAY='2027-01-15'");
