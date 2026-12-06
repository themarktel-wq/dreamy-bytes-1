const {chromium}=require('playwright');const path=require('path');const assert=require('assert');const fs=require('fs');const os=require('os');const {D:FX}=require('./fixture.js');
(async()=>{const b=await chromium.launch();const errs=[];
const open=async(vp,fixture)=>{const c=await b.newContext({viewport:vp,acceptDownloads:true});const p=await c.newPage();p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});p.on('pageerror',e=>errs.push(String(e)));p.on('dialog',d=>d.accept());
 await p.clock.install({time:new Date('2026-06-30T10:00:00')});const url='file://'+path.resolve(__dirname,'../index.html');await p.goto(url);if(fixture){await p.evaluate(f=>localStorage.setItem('first90.v1',JSON.stringify(f)),FX);await p.reload();}return p;};
const ov=async(p,n,l)=>{const o=await p.evaluate(()=>document.documentElement.scrollWidth-document.documentElement.clientWidth);assert(o<=1,n+' overflow on '+l+': '+o)};
const bad=async(p,l)=>{const t=await p.evaluate(()=>document.body.innerText);assert(!/undefined|NaN|Infinity|\[object/.test(t),'bad text on '+l+': '+(t.match(/.{0,20}(undefined|NaN|Infinity|\[object).{0,20}/)||[''])[0])};
const rowOf=(p,tbl,txt)=>p.locator(tbl+' tr',{hasText:txt});
for(const [name,vp] of [['phone',{width:375,height:800}],['desktop',{width:1280,height:900}]]){
 const p=await open(vp,true);const tabs=t=>p.click('#tabs [data-t='+t+']');
 await ov(p,name,'dash');await bad(p,'dash');
 let k=await p.innerText('#kpi');assert(/Active caregivers\s*7/.test(k)&&/With a stalled step\s*3/.test(k)&&/No recent contact\s*2/.test(k)&&/Overdue steps\s*5/.test(k),'kpi: '+k);
 let f=await p.innerText('#flagTbl');assert(/C2[\s\S]*2 stalled[\s\S]*C5[\s\S]*1 stalled[\s\S]*No contact 121 d[\s\S]*C4[\s\S]*No contact 20 d/.test(f)&&!/C1|C3|C6|C7|C11/.test(f.replace(/C\d+\n?555/g,'')),'flag table: '+f);
 assert(/Paperwork[\s\S]*2026-06-22/.test(await rowOf(p,'#flagTbl','C2').innerText()),'next step of C2');
 let a=await p.innerText('#actTbl');assert(/C7[\s\S]*3[\s\S]*0 \/ 3[\s\S]*1 overdue/.test(a)&&/C6[\s\S]*3 \/ 3[\s\S]*On track/.test(a)&&!/C8|C9|C10|C11|C12/.test(a),'active table: '+a);
 // contacted today clears the flag
 await rowOf(p,'#flagTbl','C4').locator('[data-ctoday]').click();f=await p.innerText('#flagTbl');assert(!/No contact 20/.test(f),'contacted today clears no-contact: '+f);
 k=await p.innerText('#kpi');assert(/No recent contact\s*1/.test(k)&&/With a stalled step\s*3/.test(k),'kpi after contact: '+k);
 // report tab
 await tabs('rep');await ov(p,name,'rep');await bad(p,'rep');k=await p.innerText('#repKpi');assert(/Separations\s*4/.test(k)&&/Average headcount\s*5\.5/.test(k)&&/Turnover rate\s*72\.7%/.test(k)&&/Early exits in period\s*3/.test(k)&&/Cost per departure\s*2300/.test(k)&&/Total departure cost\s*9200/.test(k),'report: '+k);
 assert(/4 on the first day|Headcount: 4 on the first day, 7 still/.test(await p.innerText('#repNote')),'headcount note');
 let e=await p.innerText('#earlyTbl');assert(/Week 1\s*1[\s\S]*Week 2\s*1[\s\S]*Week 3\s*1[\s\S]*Week 6\s*1/.test(e)&&/4 in total/.test(await p.innerText('#earlyTitle')),'early table: '+e);
 // typing digit by digit keeps focus
 const rec=p.locator('#s_rec');await rec.fill('');await rec.pressSequentially('1500');assert.strictEqual(await rec.inputValue(),'1500','typed recruiting');assert.strictEqual(await p.evaluate(()=>document.activeElement.id),'s_rec','focus kept');
 k=await p.innerText('#repKpi');assert(/Cost per departure\s*2600/.test(k)&&/Total departure cost\s*10400/.test(k),'cost recalculated: '+k);
 const pe=p.locator('#s_pe');await pe.fill('2026-04-30');k=await p.innerText('#repKpi');assert(/Separations\s*1/.test(k)&&/Cost per departure\s*2600/.test(k),'period change: '+k);await pe.fill('2026-03-01');assert(/Choose a valid period/.test(await p.innerText('#repNote')),'reversed period message');await pe.fill('2026-06-30');
 await bad(p,'rep after edits');
 // steps tab
 await tabs('ms');await ov(p,name,'ms');const st=p.locator('#s_stall');await st.fill('');await st.pressSequentially('10');assert.strictEqual(await st.inputValue(),'10');assert.strictEqual(await p.evaluate(()=>document.activeElement.id),'s_stall');
 await tabs('dash');k=await p.innerText('#kpi');assert(/With a stalled step\s*2/.test(k),'grace 10 => C2 (8 and 5 days) and C4 (15 days) differ: '+k);
 await tabs('ms');await st.fill('3');
 const mn=p.locator('#msTbl input[data-f=name]').first();await mn.fill('');await mn.pressSequentially('Docs in');assert.strictEqual(await mn.inputValue(),'Docs in','step name typed');assert.strictEqual(await p.evaluate(()=>document.activeElement.dataset.f),'name','focus kept in step name');
 await p.fill('#ms_new','Uniform issued');await p.fill('#ms_days','4');await p.click('#addMs');assert(/Uniform issued/.test(await p.inputValue('#msTbl tr:last-child input[data-f=name]')),'step added');
 await rowOf(p,'#msTbl','x').first();await p.locator('#msTbl [data-dm]').last().click();assert(!/Uniform/.test(await p.evaluate(()=>[...document.querySelectorAll('#msTbl input')].map(i=>i.value).join('|'))),'step removed');
 // caregivers tab: add, edit, checklist, contact log
 await tabs('cg');await ov(p,name,'cg');
 const nm=p.locator('[data-w=draft][data-k=name]');await nm.pressSequentially('Newcomer Ng');assert.strictEqual(await nm.inputValue(),'Newcomer Ng','draft typing');
 await p.click('#addCg');assert(/Caregiver added/.test(await p.innerText('#n_msg')));assert(/Newcomer Ng/.test(await p.innerText('#allTbl')));
 await p.click('#addCg');assert(/Enter the caregiver name/.test(await p.innerText('#n_msg')),'validation');
 await rowOf(p,'#allTbl','C2').locator('[data-ed]').click();await ov(p,name,'edit');
 let ck=await p.innerText('#ed_steps');assert(/Paperwork[\s\S]*Stalled 8 d[\s\S]*Orientation[\s\S]*Stalled 5 d[\s\S]*Check-in day 30[\s\S]*Pending/.test(ck)||/Docs in[\s\S]*Stalled 8 d/.test(ck),'checklist: '+ck);
 const dn=p.locator('#editCard [data-done]').first();await dn.fill('2026-06-24');assert(/Done/.test(await p.locator('#ed_steps [data-st]').first().innerText()),'step marked done by date');
 assert.strictEqual(await dn.inputValue(),'2026-06-24','date field not wiped by re-render');
 await p.locator('#editCard [data-today]').nth(1).click();assert.strictEqual(await p.locator('#editCard [data-done]').nth(1).inputValue(),'2026-06-30','done today sets date');
 const en=p.locator('#editCard [data-e=notes]');await en.pressSequentially('call back Tuesday');assert.strictEqual(await en.inputValue(),'call back Tuesday','notes typing keeps focus');
 const ename=p.locator('#editCard [data-e=name]');await ename.fill('');await ename.pressSequentially('C2 Renamed');assert.strictEqual(await ename.inputValue(),'C2 Renamed','name typing keeps focus');
 await p.fill('#cl_note','left voicemail');await p.click('#cl_add');assert(/left voicemail/.test(await p.innerText('#ed_log')),'contact logged');
 await tabs('dash');f=await p.innerText('#flagTbl');assert(!/C2 Renamed/.test(f),'C2 no longer flagged after steps done: '+f);
 await tabs('cg');await p.selectOption('#f_st','separated');let al=await p.innerText('#allTbl');assert(/C9[\s\S]*3 d/.test(al)&&/C11[\s\S]*151 d/.test(al)&&!/C1\b/.test(al.replace(/C1\d/g,'')),'separated list: '+al);await p.selectOption('#f_st','all');
 // separate a caregiver
 await rowOf(p,'#allTbl','C6').locator('[data-ed]').click();await p.selectOption('#editCard [data-e=status]','separated');await p.fill('#editCard [data-e=end]','2026-06-20');
 await tabs('rep');k=await p.innerText('#repKpi');assert(/Separations\s*5/.test(k)&&/Early exits in period\s*3/.test(k),'after separating C6 (tenure 111 days): '+k);
 // messages
 await tabs('msg');await ov(p,name,'msg');await p.selectOption('#m_cg',{label:'C7'});assert(/Hi C7[\s\S]*Test Agency/.test(await p.inputValue('#m_out')),'message');await p.selectOption('#m_type','step');assert(/"Docs in" \(it was due 2026-06-29\)/.test(await p.inputValue('#m_out')),'step message');
 const tp=p.locator('#tplForm textarea').first();await tp.focus();await p.keyboard.press('Control+End');await p.keyboard.type(' Thanks!');assert(/Thanks!$/.test(await tp.inputValue()),'template typing');
 await p.click('#copyMsg');await p.waitForFunction(()=>document.getElementById('m_note').innerText!=='');assert(/Copied|Select the text/.test(await p.innerText('#m_note')),'copy feedback');
 // data
 await tabs('data');const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#expcsv')]);const fp=path.join(os.tmpdir(),'f90-'+name+'.csv');await dl.saveAs(fp);const csv=fs.readFileSync(fp,'utf8');assert(/^name,phone,start,status,end_date,notes/.test(csv)&&/Newcomer Ng/.test(csv)&&/C9,9,2026-04-01,separated,2026-04-04/.test(csv),'csv: '+csv.slice(0,200));
 fs.writeFileSync(fp+'.in.csv','name,phone,start,status,end_date\nImported One,1,2026-06-01,active,\nBad,1,not-a-date,active,\n');await p.setInputFiles('#impcsv',fp+'.in.csv');await p.waitForFunction(()=>/Imported 1/.test(document.getElementById('d_msg').innerText));assert(/skipped 1 invalid row/.test(await p.innerText('#d_msg')));assert(/Imported One/.test(await p.evaluate(()=>document.getElementById('allTbl').innerText)||await p.innerText('#allTbl')),'imported row in list');
 const [dj]=await Promise.all([p.waitForEvent('download'),p.click('#expjson')]);const jp=path.join(os.tmpdir(),'f90-'+name+'.json');await dj.saveAs(jp);const js=JSON.parse(fs.readFileSync(jp,'utf8'));assert(js.caregivers.length===14&&js.milestones.length===3,'json backup');
 // persistence
 const pre=await p.evaluate(()=>JSON.parse(localStorage.getItem('first90.v1')).caregivers.length+'/'+sessionStorage.getItem('seeded'));await p.reload();const nmz=await p.evaluate(()=>JSON.parse(localStorage.getItem('first90.v1')).caregivers.map(c=>c.name).join());assert(/Imported One/.test(nmz),'persisted after reload: pre='+pre+' now='+nmz+' seededAfter='+await p.evaluate(()=>sessionStorage.getItem('seeded')));await tabs('cg');assert(/Newcomer Ng/.test(await p.innerText('#allTbl')));
 // restore backup
 await tabs('data');fs.writeFileSync(jp+'.2',JSON.stringify(FX));await p.setInputFiles('#impjson',jp+'.2');await p.waitForFunction(()=>/Backup restored/.test(document.getElementById('d_msg').innerText));await tabs('dash');assert(/Active caregivers\s*7/.test(await p.innerText('#kpi')),'restored fixture');
 // print
 await p.emulateMedia({media:'print'});const vis=await p.evaluate(()=>getComputedStyle(document.querySelector('header.top')).display);assert.strictEqual(vis,'none','header hidden in print');await p.emulateMedia({media:'screen'});
 await p.close();
}
// sample data run
for(const [name,vp] of [['phone',{width:375,height:800}],['desktop',{width:1280,height:900}]]){
 const p=await open(vp,false);const tabs=t=>p.click('#tabs [data-t='+t+']');
 await ov(p,name,'sample');await bad(p,'sample');assert(/sample/i.test(await p.innerText('#sampleNote')),'sample note');let k=await p.innerText('#kpi');assert(/Active caregivers\s*7/.test(k),'sample kpi: '+k);
 for(const t of ['cg','ms','rep','msg','data','help']){await tabs(t);await ov(p,name,t);await bad(p,t);}
 await tabs('rep');k=await p.innerText('#repKpi');assert(/Separations\s*4/.test(k)&&/Turnover rate\s*72\.7%/.test(k),'sample report matches fixture: '+k);
 await tabs('data');await p.click('#clearSample');await tabs('dash');assert(/Active caregivers\s*0/.test(await p.innerText('#kpi')));assert(/Nobody is flagged/.test(await p.innerText('#flagTbl')));await tabs('rep');assert(/Turnover rate\s*-/.test(await p.innerText('#repKpi')),'empty report');await bad(p,'empty');await tabs('ms');assert(/No steps/.test(await p.innerText('#msTbl')));await tabs('msg');await bad(p,'empty msg');
 await p.close();
}
assert.deepStrictEqual(errs,[],'console errors: '+errs.join(' | '));
console.log('browser tests passed (375px and 1280px, fixture + sample + empty)');await b.close();})().catch(e=>{console.error(e);process.exit(1)});
