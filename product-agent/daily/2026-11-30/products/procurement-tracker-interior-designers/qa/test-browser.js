const {chromium}=require('playwright');const path=require('path');const assert=require('assert');const fs=require('fs');
(async()=>{const b=await chromium.launch();const errs=[];
for(const [name,vp] of [['phone',{width:375,height:800}],['desktop',{width:1280,height:900}]]){
 const c=await b.newContext({viewport:vp,acceptDownloads:true});const p=await c.newPage();p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});p.on('pageerror',e=>errs.push(String(e)));
 p.on('dialog',d=>d.accept());
 await p.clock.install({time:new Date('2026-06-30T10:00:00')});
 await p.goto('file://'+path.resolve(__dirname,'../index.html'));
 const tabs=async(t)=>{await p.click('[data-t='+t+']')};
 const ov=async(l)=>{const o=await p.evaluate(()=>document.documentElement.scrollWidth-document.documentElement.clientWidth);assert(o<=1,name+' overflow on '+l+': '+o)};
 const bad=async(l)=>{const t=await p.evaluate(()=>document.body.innerText);assert(!/undefined|NaN|\[object/.test(t),'bad text on '+l+': '+(t.match(/.{0,20}(undefined|NaN|\[object).{0,20}/)||[''])[0])};
 const card=i=>p.locator('.ord').nth(i);
 await ov('board');await bad('board');
 let k=await p.innerText('#kpi');
 assert(/Not ordered\s*1/.test(k)&&/On order\s*3/.test(k)&&/Received\s*1/.test(k)&&/Overdue\s*2/.test(k)&&/Next ETA\s*2026-07-22/.test(k)&&/Placed \(total\)\s*\$5720\.00/.test(k)&&/Outstanding\s*\$2150\.00/.test(k),'kpi: '+k);
 assert.strictEqual(await p.locator('.ord').count(),5);
 assert(/OVERDUE 14 days \(ETA 2026-06-16\)/.test(await card(0).innerText()),'sofa badge: '+await card(0).innerText());
 assert(/OVERDUE 3 days \(ETA 2026-06-27\)/.test(await card(1).innerText()),'rug promised eta badge');
 assert(/On track: ETA 2026-07-22 \(22 days left\)/.test(await card(2).innerText()),'lamp badge');
 assert(/Received/.test(await card(3).innerText())&&/Not ordered yet/.test(await card(4).innerText()));
 // typing digit by digit keeps focus (soft updates)
 const tr=card(0).locator('[data-f=tracking]');await tr.pressSequentially('ABC123');assert.strictEqual(await tr.inputValue(),'ABC123','tracking typed');
 const it=card(0).locator('[data-f=item]');await it.fill('');await it.pressSequentially('Sofa XL');assert.strictEqual(await it.inputValue(),'Sofa XL','item typed');
 const ld=card(2).locator('[data-f=lead]');await ld.fill('');await ld.pressSequentially('10');assert.strictEqual(await ld.inputValue(),'10');assert(/ETA 2026-08-19 \(50 days left\)/.test(await card(2).innerText()),'lead change: '+await card(2).innerText());
 // status change + deposit flags
 await card(0).locator('[data-f=status]').selectOption('received');k=await p.innerText('#kpi');assert(/Overdue\s*1/.test(k)&&/Received\s*2/.test(k),'after receive: '+k);assert(/Received/.test(await card(0).innerText()));
 await card(0).locator('[data-f=balPaid]').selectOption('1');k=await p.innerText('#kpi');assert(/Outstanding\s*\$550\.00/.test(k),'after balance paid: '+k);
 // overdue tab
 await tabs('late');await ov('late');await bad('late');let lt=await p.innerText('#lateTbl');assert(/Area rug/.test(lt)&&/Loomwork/.test(lt)&&!/Sofa/.test(lt),'overdue table: '+lt);
 await p.click('[data-vm]');let vm=await p.inputValue('#vmsg');assert(/PO PO-1002 for Area rug 8x10/.test(vm)&&/Jun 27, 2026, which was 3 days ago/.test(vm)&&/send the tracking number/.test(vm),'vendor msg: '+vm);
 await p.click('#copyV');await p.waitForFunction(()=>document.getElementById('v_msg').textContent.length>0,null,{timeout:3000}).catch(()=>{});assert((await p.innerText('#v_msg')).length>0,'copy feedback');
 // client update
 await tabs('upd');await ov('upd');await p.locator('#u_me').pressSequentially('Kim');assert.strictEqual(await p.inputValue('#u_me'),'Kim','sign-off typed');
 let um=await p.inputValue('#u_txt');assert(/^Hi Sam Rivera \(sample\),/.test(um)&&/Arrived\n- Sofa XL\n- Side tables/.test(um)&&/On the way\n- Floor lamp pair: expected Aug 19, 2026 \(tracking: 1Z999AA10123456784\)/.test(um)&&/Running late\n- Area rug 8x10: was expected Jun 27, 2026/.test(um)&&/Not ordered yet\n- Drapery fabric/.test(um)&&/Kim$/.test(um)&&!/\$/.test(um),'client update: '+um);
 await p.locator('#u_txt').pressSequentially(' EXTRA');await p.locator('#u_me').press('End');await p.locator('#u_me').pressSequentially('y');assert(/EXTRA/.test(await p.inputValue('#u_txt')),'manual edit kept when sign-off changes');await p.click('#regen');{const x=await p.inputValue('#u_txt');assert(!/EXTRA/.test(x)&&/Kimy$/.test(x),'rebuild: '+JSON.stringify(x.slice(-60)))};await p.locator('#u_me').press('Backspace');
 await p.click('#copyU');await p.waitForFunction(()=>document.getElementById('u_msg').textContent.length>0,null,{timeout:3000}).catch(()=>{});assert((await p.innerText('#u_msg')).length>0,'copy feedback U');
 // add an order
 await tabs('board');await p.fill('#a_item','Dining chairs');await p.fill('#a_vendor','Oak & Co');await p.fill('#a_po','PO-2001');await p.fill('#a_lead','3');await p.fill('#a_ord','2026-06-01');await p.selectOption('#a_status','ordered');await p.click('#addOrd');
 assert.strictEqual(await p.locator('.ord').count(),6);assert(/OVERDUE 8 days \(ETA 2026-06-22\)/.test(await card(5).innerText()),'new order: '+await card(5).innerText());
 await p.selectOption('#b_show','late');assert.strictEqual(await p.locator('.ord').count(),2,'late filter');await p.selectOption('#b_show','received');assert.strictEqual(await p.locator('.ord').count(),2,'received filter');await p.selectOption('#b_show','open');assert.strictEqual(await p.locator('.ord').count(),4,'open filter');await p.selectOption('#b_show','all');
 await card(5).locator('[data-del]').click();assert.strictEqual(await p.locator('.ord').count(),5);
 // csv
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#expcsv')]);const csv=fs.readFileSync(await dl.path(),'utf8');assert(/^project,client,item/.test(csv)&&/Sofa XL/.test(csv)&&/overdue/.test(csv),'csv');
 // persistence
 await p.reload();assert.strictEqual(await card(0).locator('[data-f=tracking]').inputValue(),'ABC123','persisted');
 // projects
 await tabs('proj');await ov('proj');await p.locator('[data-p=name]').fill('');await p.locator('[data-p=name]').pressSequentially('Maple St');assert.strictEqual(await p.inputValue('[data-p=name]'),'Maple St');
 await p.click('#clearSample');assert(!/\(sample\)/.test(await p.innerText('#t-proj')));await p.fill('#n_name','Fresh');await p.fill('#n_client','Acme');await p.click('#addProj');
 await tabs('board');assert.strictEqual(await p.locator('.ord').count(),0);assert(/No order lines/.test(await p.innerText('#ords')));
 await tabs('help');await ov('help');await bad('end');
 await tabs('board');await p.screenshot({path:path.resolve(__dirname,'shot-'+name+'.png'),fullPage:true});
 console.log('ok',name);await c.close();}
await b.close();assert.deepStrictEqual(errs,[],'console errors: '+errs.join('|'));console.log('browser tests passed');})().catch(e=>{console.error(e);process.exit(1)});
