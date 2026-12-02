const {run,ok}=require('./lib');const path=require('path');const fs=require('fs');
const f=path.resolve(__dirname,'../products/puppy-class-cohort-and-waitlist-board/PuppyCohortBoard.html');
run(f,async(p)=>{
 const t=async s=>(await p.innerText(s)).trim();
 // date math, start 2026-08-01, last class 2026-09-05, window 8-20, lead 14 (vaccine by 2026-07-18)
 const m=await p.evaluate(()=>({last:lastClass(S.cls),vd:vaccDeadline(S.cls),
  e56:ageWeeks('2026-06-06','2026-08-01'),e55:ageWeeks('2026-06-07','2026-08-01'),
  o147:ageWeeks('2026-04-11','2026-09-05'),o146:ageWeeks('2026-04-12','2026-09-05'),
  leap:ageWeeks('2024-02-28','2024-03-06'),
  fl:Object.fromEntries(S.en.map(e=>[e.puppy,flags(e)]))}));
 ok(m.last==='2026-09-05','last class = start + 5 weeks');ok(m.vd==='2026-07-18','vaccine deadline = start - 14 days');
 ok(m.e56===8&&m.e55===7,'age edge: 56 days = 8 wks, 55 days = 7 wks');
 ok(m.o147===21&&m.o146===20,'age edge at last class: 147 days = 21 wks, 146 days = 20 wks');
 ok(m.leap===1,'leap-year date math (8 days = 1 wk)');
 ok(m.fl.Pepper.length===0,'Pepper (exactly 8 wks, vaccine ok) has no flags');
 ok(m.fl.Pickle.join()==='tooYoung','Pickle (52 days) is too young');
 ok(m.fl.Olive.join()==='ageOut','Olive will age out (21 wks at last class)');
 ok(m.fl.Juno.join()==='vacc','Juno vaccine 2026-07-25 is after deadline 07-18');
 ok(await t('#k_en')==='6 / 6'&&await t('#k_left')==='0'&&await t('#k_wl')==='4','KPI: 6/6 enrolled, 0 left, 4 waitlist');
 ok(await t('#k_age')==='1','one waitlisted puppy will age out');
 // full class -> offer refused
 await p.click('#offer');ok(/full/i.test(await t('#msg')),'offer refused when class full: '+await t('#msg'));
 // withdraw Ben (Pepper) -> offer should skip Olive(ageOut), Pickle(young), Juno(vacc) and pick Fudge (waitlist position 4)
 await p.selectOption('tr[data-id="2"] select[data-f="status"]','withdrawn');
 ok(await t('#k_left')==='1','spot freed after withdraw');
 ok(/waitlist #1/.test(await t('tr[data-id="7"]')),'Olive is waitlist #1');
 await p.click('#offer');const msg=await t('#msg');ok(/Fudge/.test(msg)&&/position 4/.test(msg)&&/Skipped 3/.test(msg),'offer picks first ELIGIBLE (Fudge, pos 4), skips 3: '+msg);
 ok(await t('#k_en')==='6 / 6','back to 6/6 enrolled');
 ok(/waitlist #1/.test(await t('tr[data-id="7"]'))&&/waitlist #3/.test(await t('tr[data-id="9"]')),'waitlist positions renumber');
 // free another spot; only ineligible left -> none offered
 await p.selectOption('tr[data-id="3"] select[data-f="status"]','withdrawn');await p.click('#offer');
 ok(/No one on the waitlist is eligible/.test(await t('#msg')),'no eligible waitlist entries message');
 // fix Juno vaccine date -> eligible -> offered
 await p.fill('tr[data-id="9"] input[data-f="vacc"]','2026-07-10');await p.press('tr[data-id="9"] input[data-f="vacc"]','Tab');
 await p.click('#offer');ok(/Juno/.test(await t('#msg')),'after fixing vaccine date Juno is offered: '+await t('#msg'));
 // setup editable: change age window max to 25 -> Olive no longer ages out
 await p.fill('#setup input[data-k="maxW"]','25');ok(!/Will age out/.test(await t('tr[data-id="7"] .fl')),'raising max age clears age-out flag');
 await p.fill('#setup input[data-k="maxW"]','20');
 // CSV
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#csv')]);await dl.saveAs('/tmp/pcb.csv');
 const csv=fs.readFileSync('/tmp/pcb.csv','utf8').split('\n');
 ok(csv[0].startsWith('id,owner,puppy')&&csv.length===11,'CSV has header + 10 rows (got '+csv.length+')');
 ok(csv.some(l=>/Olive/.test(l)&&/ageOut/.test(l)),'CSV carries flags');
 // add puppy, delete, persist, reset
 await p.click('#add');ok((await p.$$('#tbl tbody tr')).length===11,'add puppy');
 await p.click('tr[data-id="11"] [data-del]');ok((await p.$$('#tbl tbody tr')).length===10,'delete puppy');
 await p.reload();ok(await t('#k_en')==='6 / 6','state persists after reload');
 await p.click('#reset');ok(await t('#k_wl')==='4'&&await t('#k_en')==='6 / 6','reset restores sample');
 await p.emulateMedia({media:'print'});ok(await p.isVisible('#roster')&&!(await p.isVisible('#tbl')),'print shows roster only');await p.emulateMedia({media:'screen'});
 await p.setViewportSize({width:390,height:800});ok(await p.evaluate(()=>document.documentElement.scrollWidth<=400),'no page-level horizontal overflow at phone width');
});
