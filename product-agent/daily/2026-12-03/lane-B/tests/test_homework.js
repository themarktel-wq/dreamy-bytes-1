const {run,ok}=require('./lib');const path=require('path');const fs=require('fs');
const f=path.resolve(__dirname,'../products/homeworkstreak-client-practice-tracker-for-dog-trainers/HomeworkStreak.html');
run(f,async(p)=>{
 const t=async s=>(await p.innerText(s)).trim();
 // hand values for the sample (last 7 days to the mocked today): Pepper 100, Jon 78, Willow 58, Bruno 56, Scout 40, Lena 0
 const comp=await p.evaluate(()=>S.cl.map(c=>[c.dog,window.compliance(c,'2026-12-03')]));
 const m=Object.fromEntries(comp);
 ok(m.Pepper===100,'Pepper 100% (13/13)');ok(m.Tilly===78,'Jon 78% (7/9)');ok(m.Willow===58,'Willow 58% (7/12)');ok(m.Bruno===56,'Bruno 56% (5/9)');ok(m.Scout===40,'Scout 40% (4/10)');ok(m.Biscuit===0,'Lena 0%');
 ok(await t('#n_g')==='2'&&await t('#n_a')==='3'&&await t('#n_r')==='1','traffic lights: 2 green, 3 amber, 1 red (70/40 defaults)');
 const first=await t('#dash tbody tr:first-child');ok(/Lena/.test(first)&&/Red/.test(first),'lowest compliance listed first');
 const call=await t('#call');ok(/Lena/.test(call)&&/Omar/.test(call)&&!/Dana/.test(call),'reach-out list = clients under 50% (Lena, Omar)');
 ok((await p.$$('#dash tbody svg polyline')).length===6,'6 sparklines drawn');
 const sp=await p.innerText('#dash tbody tr:last-child .note');ok(/100/.test(sp),'trend text present for Pepper: '+sp);
 // select Lena, tap today's first drill -> 1/9 = 11%
 await p.selectOption('#sel','4');
 const cells=await p.$$('#grid tbody tr:first-child .cell');ok(cells.length===7,'7-day grid');
 await cells[6].click();
 ok((await p.evaluate(()=>window.compliance(S.cl[4],'2026-12-03')))===11,'one tap -> 1/9 = 11%');
 ok(/11%/.test(await t('#dash tbody')),'dashboard shows 11%');
 await (await p.$$('#grid tbody tr:first-child .cell'))[6].click();
 ok((await p.evaluate(()=>window.compliance(S.cl[4],'2026-12-03')))===0,'tap again undoes (toggle)');
 // thresholds editable
 await p.fill('#g','50');ok(await t('#n_g')==='4','green threshold 50 -> 4 green');await p.fill('#g','70');
 // add drill / client
 await p.selectOption('#sel','0');await p.click('#addd');ok((await p.$$('#ed tbody tr')).length===4,'add drill');
 await p.click('#addc');ok((await p.$$('#sel option')).length===7,'add client');
 await p.click('#delc');ok((await p.$$('#sel option')).length===6,'delete client (confirm accepted)');
 // print sheet
 await p.selectOption('#sel','0');
 const boxes=await p.$$eval('#sheet .box',b=>b.length);ok(boxes===28,'owner sheet has checkbox grid: 4 drills x 7 days = 28 boxes (got '+boxes+')');
 await p.emulateMedia({media:'print'});ok(await p.isVisible('#sheet'),'sheet visible in print');ok(!(await p.isVisible('#dash')),'dashboard hidden in print');await p.emulateMedia({media:'screen'});
 ok(!/fail|lazy|bad owner|non-complian/i.test(await p.innerHTML('#sheet')),'sheet wording positive');
 // export / import / persistence
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#exp')]);await dl.saveAs('/tmp/hs.json');
 await p.click('#reset');ok((await p.$$('#sel option')).length===6,'reset');
 await p.setInputFiles('#imp','/tmp/hs.json');await p.waitForTimeout(300);
 ok((await p.evaluate(()=>S.cl[0].drills.length))===4,'import roundtrip restores added drill');
 await p.reload();ok((await p.evaluate(()=>S.cl[0].drills.length))===4,'persists after reload');
 await p.setViewportSize({width:390,height:800});ok(await p.evaluate(()=>document.documentElement.scrollWidth<=400),'no page-level horizontal overflow at phone width');
},"window.__TODAY='2026-12-03'");
