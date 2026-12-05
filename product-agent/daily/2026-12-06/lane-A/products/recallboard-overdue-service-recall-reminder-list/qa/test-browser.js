const {chromium}=require('playwright');const path=require('path');const assert=require('assert');const fs=require('fs');const os=require('os');
(async()=>{const b=await chromium.launch();const errs=[];
for(const [name,vp] of [['phone',{width:375,height:800}],['desktop',{width:1280,height:900}]]){
 const c=await b.newContext({viewport:vp,acceptDownloads:true});const p=await c.newPage();p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});p.on('pageerror',e=>errs.push(String(e)));
 p.on('dialog',d=>d.accept());
 await p.clock.install({time:new Date('2026-06-30T10:00:00')});
 await p.goto('file://'+path.resolve(__dirname,'../index.html'));
 const tabs=async(t)=>{await p.click('#tabs [data-t='+t+']')};
 const ov=async(l)=>{const o=await p.evaluate(()=>document.documentElement.scrollWidth-document.documentElement.clientWidth);assert(o<=1,name+' overflow on '+l+': '+o)};
 const bad=async(l)=>{const t=await p.evaluate(()=>document.body.innerText);assert(!/undefined|NaN|Infinity|\[object/.test(t),'bad text on '+l+': '+(t.match(/.{0,20}(undefined|NaN|Infinity|\[object).{0,20}/)||[''])[0])};
 const kpi=()=>p.innerText('#kpi');const dk=k=>p.locator('[data-w=draft][data-k='+k+']');const rowOf=(tbl,txt)=>p.locator(tbl+' tr',{hasText:txt});
 await ov('today');await bad('today');
 let k=await kpi();assert(/Overdue\s*5/.test(k)&&/Due in 14 days\s*2/.test(k)&&/Contacted\s*38%/.test(k)&&/Booked\s*13%/.test(k)&&/Declined\s*13%/.test(k)&&/Unreachable\s*13%/.test(k),'kpi: '+k);
 let ot=await p.innerText('#overTbl');assert(/Rex[\s\S]*Mia[\s\S]*Bo[\s\S]*Oscar[\s\S]*Coco/.test(ot)&&/Overdue 60 d/.test(ot)&&/Overdue 12 d/.test(ot)&&!/Luna|Max|Daisy/.test(ot),'overdue table: '+ot);
 assert(/Mia[\s\S]*\(3 d ago\)/.test(await rowOf('#overTbl','Mia').innerText()),'last contact shown');
 let dt=await p.innerText('#dueTbl');assert(/Rocky[\s\S]*in 3 d/.test(dt)&&/Milo[\s\S]*in 9 d/.test(dt)&&!/Zoe|Ruby/.test(dt),'due soon: '+dt);
 let dn=await p.innerText('#doneTbl');assert(/Luna/.test(dn)&&/Max/.test(dn)&&/Daisy/.test(dn),'done list: '+dn);
 // outreach
 await tabs('out');await ov('out');let o=await p.innerText('#outTbl');assert(/This week's outreach list \(5 of 5 contacts\)/.test(await p.innerText('#outTitle')),'title');assert(/1\s+Alex Kim[\s\S]*Rex[\s\S]*2\s+Sam Ortiz[\s\S]*Bo[\s\S]*3\s+Lee Chan[\s\S]*Oscar[\s\S]*4\s+Jo Nguyen[\s\S]*Coco[\s\S]*5\s+Ravi Patel[\s\S]*Rocky/.test(o)&&!/Mia/.test(o),'outreach: '+o);
 await rowOf('#outTbl','Rex').locator('[data-cn$=":contacted"]').click();o=await p.innerText('#outTbl');assert(!/Rex/.test(o)&&/Milo/.test(o),'contacted drops out and the next one rotates in: '+o);
 await tabs('today');k=await kpi();assert(/Contacted\s*50%/.test(k)&&/Overdue\s*5/.test(k),'after contact: '+k);assert(/Rex[\s\S]*\(0 d ago\)/.test(await rowOf('#overTbl','Rex').innerText()));
 await rowOf('#overTbl','Mia').locator('[data-cn$=":booked"]').click();k=await kpi();assert(/Overdue\s*4/.test(k)&&/Booked\s*25%/.test(k),'after booking: '+k);assert(/Mia/.test(await p.innerText('#doneTbl')));
 await rowOf('#doneTbl','Daisy').locator('[data-reopen]').click();assert(/Daisy/.test(await p.innerText('#overTbl')),'reopened unreachable item is overdue again');
 await rowOf('#overTbl','Daisy').locator('[data-cn$=":unreachable"]').click();
 // settings typing
 await tabs('set');await ov('set');const cap=p.locator('#s_cap');await cap.fill('');await cap.pressSequentially('2');assert.strictEqual(await cap.inputValue(),'2','capacity typed');await tabs('out');assert(/\(2 of 2 contacts\)/.test(await p.innerText('#outTitle')),'capacity applied');
 await tabs('set');await cap.fill('');await cap.pressSequentially('10');await tabs('out');assert(/of 10 contacts/.test(await p.innerText('#outTitle')));
 await tabs('set');await cap.fill('5');
 const win=p.locator('#s_win');await win.fill('');await win.pressSequentially('60');assert.strictEqual(await win.inputValue(),'60');await tabs('today');assert(/Zoe/.test(await p.innerText('#dueTbl'))&&/Due in the next 60 days/.test(await p.innerText('#dueTitle')),'window 60');await tabs('set');await win.fill('14');
 const iv=p.locator('[data-s][data-f=interval]').first();await iv.fill('');await iv.pressSequentially('400');assert.strictEqual(await iv.inputValue(),'400','interval typed');await tabs('today');ot=await p.innerText('#overTbl');assert(/Overdue 25 d/.test(ot)&&!/Overdue 60 d/.test(ot),'interval 400 moves the next due dates: '+ot);await tabs('set');await iv.fill('365');
 await p.fill('#s_clinic','Test Clinic');
 // add a recall item
 await tabs('rec');await ov('rec');await p.click('#addItem');assert(/Enter the client and pet names/.test(await p.innerText('#n_msg')));
 await dk('client').pressSequentially('Zed Owner');assert.strictEqual(await dk('client').inputValue(),'Zed Owner','client typed');await dk('phone').pressSequentially('555-9999');await dk('pet').pressSequentially('Pip');await dk('species').pressSequentially('rabbit');await dk('lastDone').fill('2025-03-01');
 await p.click('#addItem');assert(/Recall item added/.test(await p.innerText('#n_msg')));await tabs('today');k=await kpi();assert(/Overdue\s*5/.test(k),'new overdue item: '+k);assert(/Zed Owner[\s\S]*Pip[\s\S]*2026-03-01/.test(await p.innerText('#overTbl')),'new item in overdue table');
 await tabs('set');assert(/Zed Owner/.test(await p.locator('#cliTbl').innerText()+(await p.locator('#cliTbl input[data-f=name]').evaluateAll(a=>a.map(x=>x.value).join(' ')))));
 const pn=p.locator('[data-c][data-f=phone]').last();await pn.fill('');await pn.pressSequentially('555-1234');assert.strictEqual(await pn.inputValue(),'555-1234');
 // all items, search, open, edit
 await tabs('rec');await p.fill('#q','pip');assert.strictEqual(await p.locator('#allTbl tr').count(),2);await p.locator('#allTbl [data-ed]').click();assert(/Zed Owner - Pip/.test(await p.innerText('#editCard')));
 await p.locator('[data-e=lastDone]').fill('2026-06-01');await tabs('today');assert(!/Pip/.test(await p.innerText('#overTbl')),'new last done moves it out of overdue');await tabs('rec');
 await p.selectOption('[data-e=status]','declined');await tabs('today');assert(/Pip/.test(await p.innerText('#doneTbl')),'status from the edit panel');await tabs('rec');
 await p.click('#editCard [data-done]');await tabs('today');assert(!/Pip/.test(await p.innerText('#doneTbl')),'visit done reopens');await tabs('rec');await p.locator('#allTbl [data-ed]').click();await p.click('#editCard [data-delitem]');await p.fill('#q','');
 // messages
 await tabs('msg');await ov('msg');await p.selectOption('#m_item',await p.locator('#m_item option',{hasText:'Alex Kim'}).getAttribute('value'));let mo=await p.inputValue('#m_out');assert(/Hi Alex Kim \(sample\)/.test(mo)&&/Rex is due for Annual visit \(EXAMPLE\)/.test(mo)&&/Test Clinic/.test(mo),'message: '+mo);
 await p.selectOption('#m_type','cost');assert(/cost or timing is a concern/.test(await p.inputValue('#m_out')));
 const tpl=p.locator('[data-tpl=rem1]');await tpl.fill('');await tpl.pressSequentially('Hello {client} about {pet}');assert.strictEqual(await tpl.inputValue(),'Hello {client} about {pet}','template typed');await p.selectOption('#m_type','rem1');assert.strictEqual(await p.inputValue('#m_out'),'Hello Alex Kim (sample) about Rex');
 await p.click('#copyMsg');await p.waitForFunction(()=>document.getElementById('m_note').textContent.length>0,null,{timeout:3000}).catch(()=>{});assert((await p.innerText('#m_note')).length>0);
 // data
 await tabs('data');await ov('data');const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#expcsv')]);const csv=fs.readFileSync(await dl.path(),'utf8');assert(/^client,phone,email,channel,pet,species,service,interval_days,last_done,status/.test(csv)&&csv.split('\n').length===13,'csv rows '+csv.split('\n').length);
 const tmp=path.join(os.tmpdir(),'rb-import-'+name+'.csv');fs.writeFileSync(tmp,'client,phone,email,channel,pet,species,service,interval_days,last_done,status\nNew Owner,555,a@b.c,email,Mia,cat,Dental check,200,2025-10-01,open\nSecond Owner,,,,Bo,dog,Dental check,,2026-05-01,open\nBad,,,,P,dog,Dental check,,xx,open\n');
 await p.setInputFiles('#impcsv',tmp);await p.waitForFunction(()=>document.getElementById('d_msg').textContent.length>0,null,{timeout:5000});assert(/Imported 2 items, skipped 1 invalid row/.test(await p.innerText('#d_msg')),'import msg: '+await p.innerText('#d_msg'));
 await tabs('today');assert(/New Owner[\s\S]*Mia/.test(await p.innerText('#overTbl')),'imported item overdue');
 // persistence and sample removal
 await p.reload();await tabs('set');assert.strictEqual(await p.inputValue('#s_clinic'),'Test Clinic','persisted');
 await tabs('help');await ov('help');await tabs('set');await p.click('#clearSample');await tabs('today');await bad('after removal');k=await kpi();assert(/Overdue\s*1/.test(k),'only the imported overdue item remains: '+k);await ov('today2');
 await p.screenshot({path:path.resolve(__dirname,'shot-'+name+'.png'),fullPage:true});
 console.log('ok',name);await c.close();}
await b.close();assert.deepStrictEqual(errs,[],'console errors: '+errs.join('|'));console.log('browser tests passed');})().catch(e=>{console.error(e);process.exit(1)});
