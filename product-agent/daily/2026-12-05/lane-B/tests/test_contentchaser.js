const {run,ok}=require('./lib');const path=require('path');const fs=require('fs');
const f=path.resolve(__dirname,'../products/content-chaser-client-asset-tracker-with-auto-shifting-launch-date/ContentChaser.html');
run(f,async(p)=>{
 const t=async s=>(await p.innerText(s)).trim();
 const row=id=>`#at tr[data-id="${id}"]`;
 // as-of 2026-12-10, planned launch 2026-12-29, build 18 days.
 // Required client items: unreceived ones are expected at max(due, as-of): competitors 12-10, home 12-10, contact 12-12, photos 12-15, domain 12-10.
 // Received: 12-03, 12-06, 12-06, 12-09. Last = 12-15 (photos). 12-15 + 18 = 2027-01-02. Shift = 4 days (Dec 29 -> Jan 2).
 const c=await p.evaluate(()=>CC.calc());
 ok(c.contentDone==='2026-12-15'&&c.projected==='2027-01-02'&&c.shift===4,'launch = 15 Dec + 18 build days = 2 Jan 2027, shift 4: '+JSON.stringify([c.contentDone,c.projected,c.shift]));
 ok(c.cause.join()==='Photos and images','launch is moved by Photos and images');
 ok(await t('#k_shift')==='+4 days'&&/Photos and images/.test(await t('#why')),'UI shows +4 days and the cause');
 ok(c.overdue.map(x=>x.name).sort().join('|')==='3 competitor websites|Domain and hosting login|Home page copy'&&await t('#k_ov')==='3','overdue list: competitors, domain login, home copy (3)');
 ok(await t(row(4)+' .late')==='6'||await t(row(4)+' .late')==='4','competitors days late shown: '+await t(row(4)+' .late'));
 // due 12-06, as-of 12-10 => 4 days
 ok(await t(row(4)+' .late')==='4','competitors due 12-06 -> 4 days late');
 ok(await t(row(5)+' .late')==='2'&&await t(row(9)+' .late')==='2','home copy and domain login 2 days late');
 ok(await t(row(2)+' .late')==='2'&&await t(row(6)+' .late')==='1'&&await t(row(1)+' .late')==='','received late: brand guide 2 days, about copy 1 day; logo on time');
 ok(/received/.test(await t(row(1)+' .st'))&&/overdue/.test(await t(row(5)+' .st'))&&/waiting/.test(await t(row(7)+' .st')),'status tags received / overdue / waiting');
 // optional and my items do not move the launch
 ok(await p.evaluate(()=>CC.calc().cause.indexOf('Legal pages (privacy, terms)')<0&&CC.calc().cause.indexOf('Wireframes for approval')<0),'non-required and designer-owned items never move the launch');
 // receive Photos on 12-10 -> latest is Contact copy 12-12 -> +18 = 12-30 -> shift 1
 await p.fill(row(8)+' [data-k="rec"]','2026-12-10');await p.press(row(8)+' [data-k="rec"]','Tab');
 ok(await t('#k_launch')==='30 Dec 2026'&&await t('#k_shift')==='+1 days','after receiving photos: launch 30 Dec, +1 day (contact copy 12-12): '+await t('#k_launch')+' '+await t('#k_shift'));
 // receive contact copy early -> latest expected is as-of 12-10 (unreceived others) -> 12-10+18 = 12-28 < 12-29 -> on time
 await p.fill(row(7)+' [data-k="rec"]','2026-12-10');await p.press(row(7)+' [data-k="rec"]','Tab');
 ok(await t('#k_shift')==='on time'&&await t('#k_launch')==='29 Dec 2026','buffer absorbs it: 10 Dec + 18 = 28 Dec <= 29 Dec -> on time');
 // un-require the other open items: all required received -> contentDone = last received
 await p.evaluate(()=>{D.items.forEach(i=>{if(!i.rec&&i.owner==='client')i.req=false});save();draw()});
 ok((await p.evaluate(()=>CC.calc().contentDone))==='2026-12-10','all required received: content done on last received date 12-10');
 // chase messages
 await p.evaluate(()=>{D.items.forEach(i=>{if(i.id===4||i.id===5||i.id===9)i.req=true});save();draw()});
 await p.selectOption('#mi','4');await p.selectOption('#mt','polite');await p.selectOption('#ml','en');
 let m=await p.inputValue('#mout');ok(/Hi EXAMPLE Studio/.test(m)&&/3 competitor websites/.test(m)&&/due on 6 Dec 2026/.test(m)&&/4 days ago/.test(m),'polite English message names item, due date and days late: '+m.slice(0,120));
 await p.selectOption('#mt','firm');m=await p.inputValue('#mout');ok(/is now 4 days overdue/.test(m)&&/on hold/.test(m)&&/by 12 Dec 2026/.test(m),'firm message: overdue count, on hold, deadline 2 days from as-of');
 await p.selectOption('#ml','ur');m=await p.inputValue('#mout');ok(/Assalam o alaikum EXAMPLE Studio/.test(m)&&/4 din late/.test(m)&&/launch/.test(m),'firm Roman Urdu message');
 await p.selectOption('#mt','polite');m=await p.inputValue('#mout');ok(/intezar/.test(m)&&/4 din ho gaye/.test(m),'polite Roman Urdu message');
 const shifted=await p.evaluate(()=>CC.message(4,'polite','en'));ok(!/NaN|undefined/.test(shifted),'no NaN/undefined in message');
 await p.evaluate(()=>{D.p.build=40;save();draw()});await p.selectOption('#mi','4');await p.selectOption('#ml','en');m=await p.inputValue('#mout');ok(/later than planned/.test(m)&&/day/.test(m),'message mentions the shifted launch when shift > 0: '+m.slice(-170));
 await p.evaluate(()=>{D.p.build=18;save();draw()});
 // not-yet-due item message uses "is due on"
 await p.evaluate(()=>{D.items.push({id:99,name:'Test item',owner:'client',req:true,due:'2026-12-20',rec:''});save();draw()});await p.selectOption('#mi','99');m=await p.inputValue('#mout');ok(/which is due on 20 Dec 2026/.test(m),'not-yet-due item uses "is due on"');
 // client status page and print
 const sp=await t('#sp');ok(/Project status: EXAMPLE Studio/.test(sp)&&/Wireframes for approval/.test(sp)&&/Designer/.test(sp),'client status page lists required items incl. designer-owned');
 await p.emulateMedia({media:'print'});ok(await p.isVisible('#sp')&&!(await p.isVisible('#at')),'print shows only the status page');await p.emulateMedia({media:'screen'});
 // template adds items relative to planned start
 await p.click('#tpl');ok((await p.$$('#at tbody tr')).length>=12+12,'template adds 12 standard items');
 ok(await p.evaluate(()=>D.items[D.items.length-1].due)==='2026-12-11','template due date = planned start + 10 days for legal pages');
 // export/import roundtrip + persistence
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#exp')]);await dl.saveAs('/tmp/cc.json');
 await p.click('#reset');ok((await p.$$('#at tbody tr')).length===12,'reset to 12 sample items');
 await p.setInputFiles('#imp','/tmp/cc.json');await p.waitForTimeout(300);ok((await p.$$('#at tbody tr')).length>=24,'import restores exported project');
 await p.reload();ok((await p.$$('#at tbody tr')).length>=24,'persists after reload');
 await p.click('#cm');ok((await p.evaluate(()=>window.__lastCopy))===(await p.inputValue('#mout')),'copy prepares the message');
 await p.setViewportSize({width:390,height:800});ok(await p.evaluate(()=>document.documentElement.scrollWidth<=400),'no page-level horizontal overflow at phone width');
});
