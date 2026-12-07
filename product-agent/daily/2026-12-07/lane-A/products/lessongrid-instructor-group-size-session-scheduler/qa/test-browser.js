const {chromium}=require('playwright');const path=require('path');const assert=require('assert');const fs=require('fs');const os=require('os');const {mk}=require('./fixture.js');
(async()=>{const b=await chromium.launch();const errs=[];
const open=async(vp,fixture)=>{const c=await b.newContext({viewport:vp,acceptDownloads:true});const p=await c.newPage();p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});p.on('pageerror',e=>errs.push(String(e)));p.on('dialog',d=>d.accept());
 await p.clock.install({time:new Date('2026-07-03T10:00:00')});const url='file://'+path.resolve(__dirname,'../index.html');await p.goto(url);if(fixture){await p.evaluate(f=>localStorage.setItem('lessongrid.v1',JSON.stringify(f)),mk());await p.reload();}return p;};
const ov=async(p,n,l)=>{const o=await p.evaluate(()=>document.documentElement.scrollWidth-document.documentElement.clientWidth);assert(o<=1,n+' overflow on '+l+': '+o)};
const bad=async(p,l)=>{const t=await p.evaluate(()=>document.body.innerText);assert(!/undefined|NaN|Infinity|\[object/.test(t),'bad text on '+l+': '+(t.match(/.{0,20}(undefined|NaN|Infinity|\[object).{0,20}/)||[''])[0])};
const sess=(p,time,level)=>p.locator('.sess',{has:p.locator('h3',{hasText:time+(level?'':'')}),hasText:level});
for(const [name,vp] of [['phone',{width:375,height:800}],['desktop',{width:1280,height:900}]]){
 const p=await open(vp,true);const tabs=t=>p.click('#tabs [data-t='+t+']');const kpi=()=>p.innerText('#dayKpi');
 await ov(p,name,'day');await bad(p,'day');let k=await kpi();assert(/Sessions\s*5/.test(k)&&/People booked\s*14/.test(k)&&/Fill rate\s*61%/.test(k)&&/Over capacity\s*1/.test(k)&&/Under minimum\s*2/.test(k)&&/With conflicts\s*4/.test(k),'day kpi: '+k);
 assert.strictEqual(await p.locator('.sess').count(),6,'six session cards incl. cancelled');assert(/1 session cancelled for weather/.test(await p.innerText('#dayNote'))&&/Friday/.test(await p.innerText('#dayNote')),'day note');
 const s1=p.locator('.sess[data-sess=s1]'),s2=p.locator('.sess[data-sess=s2]'),s3=p.locator('.sess[data-sess=s3]'),s4=p.locator('.sess[data-sess=s4]'),s5=p.locator('.sess[data-sess=s5]');
 let t1=await s1.innerText();assert(/5 booked, capacity 4 \(4 x 1 instructor\)/.test(t1)&&/fill 125%/.test(t1)&&/Over capacity by 1/.test(t1)&&/A is also in the 10:00 Improver session/.test(t1)&&/7\.5 h of sessions today, daily maximum 6 h/.test(t1)&&/2 unpaid/.test(t1),'s1: '+t1);
 let t2=await s2.innerText();assert(/B is not available on Fridays/.test(t2)&&/Under minimum \(3\)/.test(t2)&&/capacity 12 \(6 x 2 instructors\)/.test(t2),'s2: '+t2);
 assert(/No instructor assigned/.test(await s5.innerText())&&/2 booked, capacity 0/.test(await s5.innerText()),'s5');
 assert(/4 booked, capacity 4/.test(await s3.innerText())&&!/Over capacity/.test(await s3.innerText()),'s3 at capacity');
 // typing into max group keeps focus and updates the summary
 const mx=s1.locator('[data-f=max]');await mx.fill('');await mx.pressSequentially('5');assert.strictEqual(await mx.inputValue(),'5');assert.strictEqual(await p.evaluate(()=>document.activeElement.dataset.f),'max','focus kept in max group');
 assert(!/Over capacity/.test(await s1.innerText()),'over capacity cleared when max group is 5');k=await kpi();assert(/Over capacity\s*0/.test(k),'kpi updated: '+k);
 await mx.fill('');await mx.pressSequentially('4');assert(/Over capacity by 1/.test(await s1.innerText()),'over capacity again');
 // booking party edit
 const pt=s3.locator('input[data-f=party][data-b]').first();await pt.fill('');await pt.pressSequentially('5');assert.strictEqual(await pt.inputValue(),'5');assert(/Over capacity by 1/.test(await s3.innerText()),'s3 over after party 5');await pt.fill('');await pt.pressSequentially('4');
 const cust=s3.locator('input[data-f=customer][data-b]').first();await cust.fill('');await cust.pressSequentially('Renamed party');assert.strictEqual(await cust.inputValue(),'Renamed party');
 await s1.locator('input[type=checkbox][data-b]').nth(1).check();assert(!/unpaid/.test(await s1.innerText()),'all paid after ticking');
 // assign an instructor to s5
 await s5.locator('select[data-addinst]').selectOption({label:'C'});assert(!/No instructor assigned/.test(await s5.innerText())&&/capacity 5 \(5 x 1 instructor\)/.test(await s5.innerText()),'s5 after assigning C: '+await s5.innerText());
 assert(/With conflicts\s*4/.test(await kpi()),'conflicts unchanged: '+await kpi());
 // add a booking to s4
 await s4.locator('[data-nb][data-f=customer]').pressSequentially('Walk-in');await s4.locator('input[data-nb][data-f=party]').pressSequentially('2');await s4.locator('[data-addb]').click();
 let t4=await p.locator('.sess[data-sess=s4]').innerText();assert(/3 booked, capacity 3/.test(t4)&&!/Under minimum/.test(t4),'s4 after booking: '+t4);assert(/People booked\s*16/.test(await kpi()),'people 16: '+await kpi());
 // remove an instructor from s1 -> no instructor
 await p.locator('.sess[data-sess=s1] [data-rminst]').click();assert(/No instructor assigned/.test(await p.locator('.sess[data-sess=s1]').innerText()),'s1 without instructor');
 // weekly hours
 await tabs('week');await ov(p,name,'week');await bad(p,'week');assert(/week of 2026-06-29/.test(await p.innerText('#weekTitle')));let wt=await p.innerText('#weekTbl');const wrow=async n=>p.evaluate(n=>{const r=[...document.querySelectorAll('#weekTbl tr')].filter(r=>r.cells[0]&&r.cells[0].innerText===n)[0];return r?[...r.cells].map(c=>c.innerText):null},n);const wa=await wrow('A'),wc_=await wrow('C');assert.strictEqual(wa[wa.length-1],'5.5','A total hours after removing s1: '+wa);assert.strictEqual(wc_[wc_.length-1],'5','C total hours incl. s5: '+wc_);
 const [dh]=await Promise.all([p.waitForEvent('download'),p.click('#expHours')]);const hp=path.join(os.tmpdir(),'lg-h-'+name+'.csv');await dh.saveAs(hp);const hc=fs.readFileSync(hp,'utf8');assert(/^instructor,certification,week_start,sessions,hours/.test(hc)&&/\nB,,2026-06-29,3,5\.5/.test(hc),'hours csv: '+hc);
 await tabs('day');
 // next day
 await p.click('#d_next');assert.strictEqual(await p.inputValue('#d_date'),'2026-07-04');assert.strictEqual(await p.locator('.sess').count(),2,'two sessions on the 4th');assert(/C has 2026-07-04 off/.test(await p.locator('.sess[data-sess=s6]').innerText()),'day off flagged');assert(/Under minimum/.test(await p.locator('.sess[data-sess=s7]').innerText()),'s7 under minimum');
 await p.fill('#d_date','2026-07-03');assert.strictEqual(await p.locator('.sess').count(),6,'back to the 3rd');
 // add from template
 await p.click('#d_add');assert.strictEqual(await p.locator('.sess').count(),7,'session added from template');await p.locator('.sess[data-sess^=x] [data-dels]').click();assert.strictEqual(await p.locator('.sess').count(),6,'session deleted');
 // weather
 const [dw]=await Promise.all([p.waitForEvent('download'),p.click('#wxBtn')]);const wp=path.join(os.tmpdir(),'lg-w-'+name+'.csv');await dw.saveAs(wp);const wc=fs.readFileSync(wp,'utf8').trim().split('\n');assert.strictEqual(wc.length,1+7,'weather csv rows: '+wc.join(' || '));assert(/^date,time,level,customer,party,paid,notes/.test(wc[0]));
 k=await kpi();assert(/Sessions\s*0/.test(k),'no active sessions after weather: '+k);assert(/6 sessions cancelled for weather/.test(await p.innerText('#dayNote')),'weather note');assert(/booking.*affected/.test(await p.innerText('#wxMsg')));
 await tabs('week');assert(/\b0\b/.test(await p.innerText('#weekTbl')));await tabs('day');await p.click('#wxUndo');assert(/Sessions\s*6/.test(await kpi()),'restored: '+await kpi());
 // instructors
 await tabs('inst');await ov(p,name,'inst');await bad(p,'inst');const nmI=p.locator('#instTbl [data-f=name]').first();await nmI.fill('');await nmI.pressSequentially('Alexandra');assert.strictEqual(await nmI.inputValue(),'Alexandra');assert.strictEqual(await p.evaluate(()=>document.activeElement.dataset.f),'name');
 await p.fill('#i_new','Pat');await p.click('#addInst');assert(/Pat/.test(await p.evaluate(()=>[...document.querySelectorAll('#instTbl input')].map(i=>i.value).join('|'))),'instructor added');
 await p.locator('#instTbl [data-iday="B|5"]').check();await tabs('day');assert(!/B is not available on Fridays/.test(await p.locator('.sess[data-sess=s2]').innerText()),'availability change clears the flag');
 await tabs('inst');await p.locator('#instTbl [data-deli]').nth(2).click();await tabs('day');assert(!/(^|\s)C(\s|$)/.test(await p.locator('.sess[data-sess=s5] .chip').allInnerTexts().then(a=>a.join(' '))),'removed instructor leaves sessions');
 // templates
 await tabs('tpl');await ov(p,name,'tpl');const tn=p.locator('#tplTbl [data-f=name]').first();await tn.fill('');await tn.pressSequentially('Renamed template');assert.strictEqual(await tn.inputValue(),'Renamed template');await p.click('#addTpl');assert.strictEqual(await p.locator('#tplTbl [data-delp]').count(),2);
 // wait-list
 await tabs('wait');await p.locator('[data-w=customer]').pressSequentially('Waiter');await p.locator('[data-w=party]').pressSequentially('3');await p.click('#addWait');assert(/Waiter[\s\S]*3/.test(await p.innerText('#waitTbl')),'wait-list added');await p.locator('#waitTbl [data-delw]').click();assert(/empty/.test(await p.innerText('#waitTbl')));
 // data
 await tabs('data');const [da]=await Promise.all([p.waitForEvent('download'),p.click('#expAll')]);const ap=path.join(os.tmpdir(),'lg-a-'+name+'.csv');await da.saveAs(ap);const ac=fs.readFileSync(ap,'utf8');assert(/^date,time,level,customer,party,paid,notes/.test(ac)&&/Walk-in,2,/.test(ac),'all bookings csv: '+ac.slice(0,150));
 fs.writeFileSync(ap+'.in.csv','date,time,level,customer,party,paid,notes\n2026-07-04,10:00,Beginner,Imported Person,2,yes,hi\n2026-07-09,10:00,Beginner,Nowhere,1,no,\n');await p.setInputFiles('#impcsv',ap+'.in.csv');await p.waitForFunction(()=>/Added 1/.test(document.getElementById('d_msg').innerText));assert(/skipped 1 row/.test(await p.innerText('#d_msg')));
 await tabs('day');await p.fill('#d_date','2026-07-04');assert(/Imported Person/.test(await p.evaluate(()=>[...document.querySelectorAll('.sess input')].map(i=>i.value).join('|'))),'imported booking in the session');
 const [dj]=await Promise.all([p.waitForEvent('download'),(async()=>{await tabs('data');await p.click('#expjson')})()]);const jp=path.join(os.tmpdir(),'lg-j-'+name+'.json');await dj.saveAs(jp);const js=JSON.parse(fs.readFileSync(jp,'utf8'));assert(js.sessions.length===11&&js.instructors.length===3,'json backup: '+js.sessions.length+'/'+js.instructors.length);
 await p.reload();assert(/Imported Person/.test(await p.evaluate(()=>localStorage.getItem('lessongrid.v1'))),'persisted after reload');
 fs.writeFileSync(jp+'.2',JSON.stringify(mk()));await tabs('data');await p.setInputFiles('#impjson',jp+'.2');await p.waitForFunction(()=>/Backup restored/.test(document.getElementById('d_msg').innerText));await tabs('day');assert(/Sessions\s*5/.test(await kpi()),'restored fixture: '+await kpi());
 fs.writeFileSync(jp+'.bad','{"x":1}');await tabs('data');await p.setInputFiles('#impjson',jp+'.bad');await p.waitForFunction(()=>/not a LessonGrid backup/.test(document.getElementById('d_msg').innerText));
 await p.emulateMedia({media:'print'});assert.strictEqual(await p.evaluate(()=>getComputedStyle(document.querySelector('header.top')).display),'none','header hidden in print');await p.emulateMedia({media:'screen'});
 for(const t of ['help','day','inst','tpl','week','wait','data']){await tabs(t);await ov(p,name,t);await bad(p,t);}
 await p.close();
}
for(const [name,vp] of [['phone',{width:375,height:800}],['desktop',{width:1280,height:900}]]){
 const p=await open(vp,false);const tabs=t=>p.click('#tabs [data-t='+t+']');
 await ov(p,name,'sample');await bad(p,'sample');let k=await p.innerText('#dayKpi');assert(/Sessions\s*3/.test(k)&&/People booked\s*11/.test(k)&&/Over capacity\s*1/.test(k),'sample kpi: '+k);
 for(const t of ['inst','tpl','week','wait','data','help']){await tabs(t);await ov(p,name,t);await bad(p,t);}
 await tabs('data');await p.click('#clearSample');await tabs('day');assert(/Sessions\s*0/.test(await p.innerText('#dayKpi')),'sample removed');assert(/No sessions on this day/.test(await p.innerText('#sessions')));await bad(p,'empty');await tabs('week');await bad(p,'empty week');await tabs('inst');await bad(p,'empty inst');await tabs('wait');await bad(p,'empty wait');
 await p.close();
}
assert.deepStrictEqual(errs,[],'console errors: '+errs.join(' | '));
console.log('browser tests passed (375px and 1280px, fixture + sample + empty)');await b.close();})().catch(e=>{console.error(e);process.exit(1)});
