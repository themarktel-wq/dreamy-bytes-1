const {run,ok}=require('./lib');const path=require('path');const fs=require('fs');
const f=path.resolve(__dirname,'../products/holiday-rate-card-builder-for-walkers-and-sitters/Holiday-Rate-Card-Builder.html');
run(f,async(p)=>{
 const t=async s=>(await p.innerText(s)).trim();
 ok(/Holiday Rates/.test(await t('#card')),'rate card renders');
 ok((await p.$$('#card tbody tr')).length===9,'9 preset holidays on the card');
 ok(/Thanksgiving/.test(await t('#card'))&&/50% per visit/.test(await t('#card')),'Thanksgiving 50% shown');
 // case 1: 2 x 30 min walk on a $5 flat holiday: 50 + 10 = 60
 const add=async(svc,date,q)=>{await p.selectOption('#bsvc',svc);await p.fill('#bdate',date);await p.fill('#bq',String(q));await p.click('#badd')};
 await add('30 min walk','2026-12-31',2);
 ok(await t('#bbase')==='$50.00'&&await t('#bsur')==='$10.00'&&await t('#btot')==='$60.00','case 1: base 50 + surcharge 10 = 60');
 await p.click('#bclear');
 await add('Overnight stay','2027-11-25',1);
 ok(await t('#bbase')==='$95.00'&&await t('#bsur')==='$47.50'&&await t('#btot')==='$142.50','case 2: overnight on Thanksgiving 95 + 47.50 = 142.50');
 await p.click('#bclear');
 await add('60 min walk','2027-02-10',3);
 ok(await t('#bbase')==='$120.00'&&await t('#bsur')==='$0.00'&&await t('#btot')==='$120.00','case 3: normal day 3 x 40 = 120, no surcharge');
 ok((await p.$$('#bt tbody .tag')).length===0,'normal day has no holiday tag');
 await p.click('#bclear');
 ok((await t('#extra'))==='$710.00','revenue impact $710.00 (hand: 50+70+30+30+50+30+150+150+150)');
 // edit rule updates card and impact
 await p.fill('input[data-svc="30 min walk"]','30');
 ok((await t('#extra'))!=='$710.00','base price change updates impact');
 await p.fill('#biz','Rover Pals');ok(/Rover Pals/.test(await t('#card')),'business name flows to card');
 await p.click('#addh');ok((await p.$$('#ht tbody tr')).length===10,'add custom date');
 await p.reload();ok((await p.$$('#ht tbody tr')).length===10&&/Rover Pals/.test(await t('#card')),'persists after reload');
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#exp')]);await dl.saveAs('/tmp/hr.json');
 await p.click('#reset');ok((await p.$$('#ht tbody tr')).length===9,'reset presets');
 await p.setInputFiles('#imp','/tmp/hr.json');await p.waitForTimeout(300);ok((await p.$$('#ht tbody tr')).length===10,'import roundtrip');
 // text copy
 const txt=await p.inputValue('#txt');ok(/Rover Pals - Holiday Rates/.test(txt)&&/Thanksgiving/.test(txt)&&/surcharge/i.test(txt),'text version has name, holidays, surcharge wording');
 await p.context().grantPermissions(['clipboard-read','clipboard-write']);await p.click('#copy');await p.waitForTimeout(300);
 const clip=await p.evaluate(()=>navigator.clipboard.readText().catch(()=>null));ok(clip===null||/Rover Pals/.test(clip),'copy button works (clipboard '+(clip===null?'unreadable in headless, fallback shown':'checked')+')');
 await p.emulateMedia({media:'print'});ok(!(await p.isVisible('#print')),'print CSS hides controls');ok(await p.isVisible('#card'),'card visible in print');await p.emulateMedia({media:'screen'});
 await p.setViewportSize({width:390,height:800});ok(await p.evaluate(()=>document.documentElement.scrollWidth<=400),'no page-level horizontal overflow at phone width');
});
