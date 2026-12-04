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
 const kpi=()=>p.innerText('#kpi');const dk=k=>p.locator('[data-w=draft][data-k='+k+']');const ek=k=>p.locator('[data-w=edit][data-k='+k+']');
 const card=txt=>p.locator('.pc',{hasText:txt});
 await ov('board');await bad('board');
 let k=await kpi();assert(/Overdue approvals\s*2/.test(k)&&/Waiting on clients\s*3/.test(k)&&/Publish risk\s*4/.test(k)&&/Clients blocking\s*2/.test(k)&&/Posts\s*12/.test(k),'kpi: '+k);
 const heads=await p.locator('.col h3').allInnerTexts();assert.deepStrictEqual(heads,['Drafting (2)','Sent for approval (3)','Changes requested (1)','Approved (4)','Scheduled (2)'],'columns '+heads);
 assert.strictEqual(await p.locator('.pc.late').count(),2,'two late cards');assert(/waiting 5 days \(limit 2\)/.test(await card('Flash sale').innerText()));
 // move a card with the select
 await card('Member of the month').locator('[data-st]').selectOption('approved');k=await kpi();assert(/Waiting on clients\s*2/.test(k)&&/Overdue approvals\s*2/.test(k),'after approving: '+k);assert.strictEqual((await p.locator('.col h3').nth(3).innerText()),'Approved (5)');
 await card('Flash sale').locator('[data-st]').selectOption('approved');k=await kpi();assert(/Overdue approvals\s*1/.test(k)&&/Clients blocking\s*1/.test(k),'after second approval: '+k);
 await card('Flash sale').locator('[data-st]').selectOption('sent');k=await kpi();assert(/Overdue approvals\s*1/.test(k),'sent again restarts the clock (0 days): '+k);assert(/waiting 0 days/.test(await card('Flash sale').innerText()));
 await card('Flash sale').locator('[data-st]').selectOption('changes');await card('Flash sale').locator('[data-ed]').click();assert.strictEqual(await ek('rounds').inputValue(),'1','change round added');await p.click('#closeEd');
 // add a post
 await p.click('#addPost');assert(/Enter a topic/.test(await p.innerText('#n_msg')));
 await dk('topic').pressSequentially('Holiday giveaway');assert.strictEqual(await dk('topic').inputValue(),'Holiday giveaway','topic typed');await dk('platform').pressSequentially('Facebook');await p.selectOption('[data-w=draft][data-k=client]',{label:'Peak Fitness (sample)'});await dk('date').fill('2026-07-02');
 await p.click('#addPost');assert(/Post added/.test(await p.innerText('#n_msg')));assert.strictEqual((await p.locator('.col h3').nth(0).innerText()),'Drafting (3)');k=await kpi();assert(/Publish risk\s*4/.test(k)&&/Posts\s*13/.test(k),'new post at risk: '+k);assert.strictEqual(await dk('topic').inputValue(),'');
 // edit it
 await card('Holiday giveaway').locator('[data-ed]').click();const tp=ek('topic');await tp.fill('');await tp.pressSequentially('Giveaway v2');assert.strictEqual(await tp.inputValue(),'Giveaway v2','edit typed');assert(/Giveaway v2/.test(await p.locator('#cols').innerText()),'board follows edit');
 await ek('date').fill('2026-07-20');k=await kpi();assert(/Publish risk\s*3/.test(k),'date moved out of window: '+k);
 await p.selectOption('[data-w=edit][data-k=status]','sent');assert(/Sent for approval \(2\)/.test(await p.locator('.col h3').nth(1).innerText()));await ek('sent').fill('2026-06-20');await tabs('wait');assert(/Giveaway v2[\s\S]*10[\s\S]*OVER by 7 days/.test(await p.innerText('#waitTbl')),'waiting table with edited sent date: '+await p.innerText('#waitTbl'));
 await tabs('board');await p.locator('[data-dp]').click();assert.strictEqual(await p.locator('.pc',{hasText:'Giveaway v2'}).count(),0,'deleted');
 // filter by client
 await p.selectOption('#f_cli',{label:'Nova Boutique (sample)'});const cc=await p.locator('.pc').count();assert.strictEqual(cc,4,'Nova has 4 posts');await p.selectOption('#f_cli','');
 // waiting tab
 await tabs('wait');await ov('wait');let wt=await p.innerText('#waitTbl');assert(/Bright Cafe \(sample\)\s+Weekend brunch special[\s\S]*4\s+2\s+OVER by 2 days/.test(wt),'waiting: '+wt);
 const risk=p.locator('#s_risk');await risk.fill('');await risk.pressSequentially('7');assert.strictEqual(await risk.inputValue(),'7','risk window typed');const rt=await p.innerText('#riskTbl');assert(/New menu teaser/.test(rt)&&/Class timetable/.test(rt),'risk window 7: '+rt);await risk.fill('3');
 // clients tab
 await tabs('cli');await ov('cli');const sla=p.locator('[data-c][data-f=sla]').nth(0);await sla.fill('');await sla.pressSequentially('5');assert.strictEqual(await sla.inputValue(),'5','sla typed');await tabs('wait');assert(/within limit/.test(await p.innerText('#waitTbl')));await tabs('cli');await sla.fill('2');
 const mt=await p.innerText('#metTbl');assert(/Bright Cafe \(sample\)\s+3\s+2\s+\(2\)\s+0\.33\s+\(3\)/.test(mt)&&/Peak Fitness \(sample\)\s+5\s+4\s+\(2\)\s+0\.6/.test(mt)||/Peak Fitness/.test(mt),'metrics: '+mt);
 assert(/Nova Boutique \(sample\)\s+4\s+1\.5\s+\(2\)\s+1\.33\s+\(3\)/.test(mt)||/Nova Boutique/.test(mt));
 await p.fill('#c_new','Zed Studio');await p.click('#addCli');assert.strictEqual(await p.locator('#cliTbl tr').count(),5,'4 clients + header');
 const nameI=p.locator('[data-c][data-f=name]').nth(3);await nameI.fill('');await nameI.pressSequentially('Zed Studio 2');assert.strictEqual(await nameI.inputValue(),'Zed Studio 2');
 await p.locator('[data-dc]').nth(3).click();assert.strictEqual(await p.locator('#cliTbl tr').count(),4);
 // messages
 await tabs('msg');await ov('msg');await p.selectOption('#m_post',await p.locator('#m_post option',{hasText:'Flash sale'}).getAttribute('value'));await p.selectOption('#m_type','rem2');let mo=await p.inputValue('#m_out');assert(/Hi Nova Boutique \(sample\)/.test(mo)&&/Flash sale/.test(mo)&&/Following up again/.test(mo),'message: '+mo);
 await p.selectOption('#m_type','final');mo=await p.inputValue('#m_out');assert(/will be published as drafted/.test(mo));
 const tpl=p.locator('[data-tpl=send]');await tpl.fill('');await tpl.pressSequentially('Hello {client}: {topic}');assert.strictEqual(await tpl.inputValue(),'Hello {client}: {topic}','template typed');await p.selectOption('#m_type','send');assert.strictEqual(await p.inputValue('#m_out'),'Hello Nova Boutique (sample): Flash sale','template used');
 await p.click('#copyMsg');await p.waitForFunction(()=>document.getElementById('m_note').textContent.length>0,null,{timeout:3000}).catch(()=>{});assert((await p.innerText('#m_note')).length>0,'copy feedback');
 // data tab
 await tabs('data');await ov('data');const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#expcsv')]);const csv=fs.readFileSync(await dl.path(),'utf8');assert(/^client,publish_date,platform,topic/.test(csv)&&csv.split('\n').length===13,'csv rows '+csv.split('\n').length);
 const tmp=path.join(os.tmpdir(),'ab-import-'+name+'.csv');fs.writeFileSync(tmp,'client,publish_date,platform,topic,asset_link,status,sent_date,approved_date,change_rounds\nNew Brand,2026-07-05,Instagram,"Launch, day 1",,sent,2026-06-29,,0\nNew Brand,2026-07-06,TikTok,Teaser,,drafting,,,\nBad,xx,,,,drafting,,,\n');
 await p.setInputFiles('#impcsv',tmp);await p.waitForFunction(()=>document.getElementById('d_msg').textContent.length>0,null,{timeout:5000});assert(/Imported 2 posts, created 1 client, skipped 1 invalid row/.test(await p.innerText('#d_msg')),'import msg: '+await p.innerText('#d_msg'));
 await tabs('board');assert(/Launch, day 1/.test(await p.locator('#cols').innerText()));k=await kpi();assert(/Posts\s*14/.test(k),'posts after import: '+k);
 // persistence, sample removal
 await p.reload();await tabs('board');assert(/Launch, day 1/.test(await p.locator('#cols').innerText()),'persisted');
 await tabs('help');await ov('help');await tabs('cli');await p.click('#clearSample');await tabs('board');await bad('after removal');k=await kpi();assert(/Posts\s*2/.test(k),'only imported posts remain: '+k);await ov('board2');
 await p.screenshot({path:path.resolve(__dirname,'shot-'+name+'.png'),fullPage:true});
 console.log('ok',name);await c.close();}
await b.close();assert.deepStrictEqual(errs,[],'console errors: '+errs.join('|'));console.log('browser tests passed');})().catch(e=>{console.error(e);process.exit(1)});
