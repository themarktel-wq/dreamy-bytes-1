const {chromium}=require('playwright');const path=require('path');const assert=require('assert');const fs=require('fs');
(async()=>{const b=await chromium.launch();const errs=[];
for(const [name,vp] of [['phone',{width:375,height:800}],['desktop',{width:1280,height:900}]]){
 const c=await b.newContext({viewport:vp,acceptDownloads:true});const p=await c.newPage();p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});p.on('pageerror',e=>errs.push(String(e)));
 p.on('dialog',d=>d.accept());
 await p.clock.install({time:new Date('2026-06-30T10:00:00')});
 await p.goto('file://'+path.resolve(__dirname,'../index.html'));
 const tabs=async(t)=>{await p.click('#tabs [data-t='+t+']')};
 const ov=async(l)=>{const o=await p.evaluate(()=>document.documentElement.scrollWidth-document.documentElement.clientWidth);assert(o<=1,name+' overflow on '+l+': '+o)};
 const bad=async(l)=>{const t=await p.evaluate(()=>document.body.innerText);assert(!/undefined|NaN|\[object/.test(t),'bad text on '+l+': '+(t.match(/.{0,20}(undefined|NaN|\[object).{0,20}/)||[''])[0])};
 const rows=()=>p.locator('#tkTbl tr').count();
 await ov('tickets');await bad('tickets');
 let k=await p.innerText('#kpi');assert(/Open \(received \/ in process\)\s*2/.test(k)&&/Past due\s*1/.test(k)&&/Ready\s*3/.test(k)&&/Near the limit\s*1/.test(k)&&/At \/ past the limit\s*1/.test(k),'kpi: '+k);
 assert.strictEqual(await rows(),6,'5 active + header');
 let tt=await p.innerText('#tkTbl');assert(/AT\/PAST LIMIT: 35 days/.test(tt)&&/NEAR LIMIT: 26 days, 4 left/.test(tt)&&/5 days waiting, 25 left/.test(tt)&&/PAST DUE 1 day/.test(tt)&&/stain\/damage/.test(tt),'list: '+tt);
 // unclaimed tab
 await tabs('unc');await ov('unc');let ut=await p.innerText('#uncTbl');assert(/#1[\s\S]*35[\s\S]*#2[\s\S]*26[\s\S]*#3[\s\S]*5/.test(ut),'order: '+ut);assert(/Holding period set in Setup: 30 days/.test(await p.innerText('#uncInfo')));
 await p.locator('[data-pk]').first().click();assert(!/#1\b/.test(await p.innerText('#uncTbl')),'picked up leaves the list');
 // new ticket, typing digit by digit
 await tabs('counter');
 await p.click('#addTicket');assert(/Enter the customer name/.test(await p.innerText('#n_msg')),'validation');
 await p.locator('[data-w=draft][data-k=customer]').pressSequentially('Riley Park');assert.strictEqual(await p.inputValue('[data-w=draft][data-k=customer]'),'Riley Park');
 await p.click('#addTicket');assert(/Enter at least one item/.test(await p.innerText('#n_msg')),'item validation');
 await p.locator('[data-w=draft][data-k=phone]').pressSequentially('555-0199');
 await p.locator('[data-w=draft][data-k=items]').pressSequentially('3 shirts\n1 coat');assert.strictEqual(await p.inputValue('[data-w=draft][data-k=items]'),'3 shirts\n1 coat');
 await p.check('[data-w=draft][data-k=stain]');await p.fill('[data-w=draft][data-k=due]','2026-07-05');
 await p.click('#addTicket');assert(/Ticket #7 created/.test(await p.innerText('#n_msg')),'created: '+await p.innerText('#n_msg'));
 tt=await p.innerText('#tkTbl');assert(/#7\s+Riley Park/.test(tt)&&/4 items/.test(tt),'new row: '+tt);
 assert.strictEqual(await p.inputValue('[data-w=draft][data-k=customer]'),'','draft reset');
 // search typing digit by digit
 await p.locator('#q').pressSequentially('555-0199');assert.strictEqual(await p.inputValue('#q'),'555-0199');assert.strictEqual(await rows(),2,'search result');
 await p.fill('#q','#2');assert(/Sam Ortiz/.test(await p.innerText('#tkTbl')));await p.fill('#q','nobody');assert(/No tickets match/.test(await p.innerText('#tkTbl')));await p.fill('#q','');
 // status via list: Alex (#4) received -> ready
 await p.locator('[data-st]').filter({has:p.locator('option')}).nth(0).evaluate(()=>{});
 const sel4=p.locator('#tkTbl tr',{hasText:'Alex Reed'}).locator('[data-st]');await sel4.selectOption('ready');k=await p.innerText('#kpi');assert(/Ready\s*3/.test(k)&&/Open \(received \/ in process\)\s*2/.test(k),'after ready: '+k);assert(/0 days waiting, 30 left/.test(await p.innerText('#tkTbl')),'today ready date');
 // edit ticket: typing keeps focus
 await p.locator('#tkTbl tr',{hasText:'Kim Duarte'}).locator('[data-ed]').click();
 const cust=p.locator('[data-w=edit][data-k=customer]');await cust.fill('');await cust.pressSequentially('Kim Duarte-Ruiz');assert.strictEqual(await cust.inputValue(),'Kim Duarte-Ruiz','edit typed');assert(/Kim Duarte-Ruiz/.test(await p.innerText('#tkTbl')),'list follows edit');
 const rd=p.locator('[data-w=edit][data-k=ready]');await rd.fill('2026-06-03');k=await p.innerText('#kpi');assert(/Near the limit\s*2/.test(k),'ready date edit moves to near: '+k);
 await p.click('#closeEd');assert(!(await p.isVisible('#editCard')));
 // settings typing
 await tabs('set');await ov('set');
 await p.locator('#s_hold').fill('');await p.locator('#s_hold').pressSequentially('20');assert.strictEqual(await p.inputValue('#s_hold'),'20');
 await tabs('counter');k=await p.innerText('#kpi');assert(/At \/ past the limit\s*2/.test(k),'hold 20: '+k);
 await tabs('set');await p.locator('#s_warn').fill('');await p.locator('#s_warn').pressSequentially('15');await p.fill('#s_shop','Clean Co');await p.fill('#s_terms','Ask us about claims.');
 await tabs('counter');k=await p.innerText('#kpi');assert(/Near the limit\s*\d/.test(k));
 // slip + print
 await tabs('unc');assert(/Holding period set in Setup: 20 days/.test(await p.innerText('#uncInfo')));
 await tabs('slip');await ov('slip');await p.selectOption('#sl_t',{label:'#7 Riley Park'});let sl=await p.innerText('#slip');assert(/Clean Co/.test(sl)&&/Ticket #7/.test(sl)&&/3 x shirts/.test(sl)&&/1 x coat/.test(sl)&&/Stains or damage noted/.test(sl)&&/Ask us about claims\./.test(sl)&&/Please keep this slip/.test(sl),'slip: '+sl);
 await p.emulateMedia({media:'print'});const v=await p.evaluate(()=>({hdr:getComputedStyle(document.querySelector('header.top')).display,slip:getComputedStyle(document.getElementById('slip')).display,ctl:getComputedStyle(document.getElementById('printSlip').closest('.card')).display}));assert.strictEqual(v.hdr,'none');assert.strictEqual(v.ctl,'none');assert.notStrictEqual(v.slip,'none');await p.emulateMedia({media:'screen'});
 // csv
 await tabs('counter');const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#expcsv')]);const csv=fs.readFileSync(await dl.path(),'utf8');assert(/^ticket,customer,phone,status/.test(csv)&&/Riley Park/.test(csv),'csv');
 // delete ticket
 await p.locator('#tkTbl tr',{hasText:'Riley Park'}).locator('[data-ed]').click();await p.click('[data-del]');assert(!/Riley Park/.test(await p.innerText('#tkTbl')),'deleted');
 // persistence
 await p.reload();await tabs('set');assert.strictEqual(await p.inputValue('#s_shop'),'Clean Co','persisted');
 await tabs('help');await ov('help');await tabs('set');await p.click('#clearSample');await tabs('counter');assert(/No tickets match/.test(await p.innerText('#tkTbl')),'sample removed');await bad('end');await ov('end');
 await tabs('unc');assert(/Nothing is waiting/.test(await p.innerText('#uncTbl')));
 await p.screenshot({path:path.resolve(__dirname,'shot-'+name+'.png'),fullPage:true});
 console.log('ok',name);await c.close();}
await b.close();assert.deepStrictEqual(errs,[],'console errors: '+errs.join('|'));console.log('browser tests passed');})().catch(e=>{console.error(e);process.exit(1)});
