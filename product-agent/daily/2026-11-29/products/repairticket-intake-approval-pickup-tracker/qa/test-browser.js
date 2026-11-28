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
 await ov('new');await bad('new');
 // create a ticket with pre-existing damage
 await p.fill('#n_name','Pat Counter');await p.fill('#n_phone','555-0100');await p.fill('#n_device','Phone, test model');await p.fill('#n_serial','TEST-IMEI-1');await p.selectOption('#n_pass','provided');await p.fill('#n_issue','Cracked screen');await p.fill('#n_acc','Case');
 await p.check('[data-nd="0"]');await p.check('[data-nd="2"]');await p.fill('#n_dnote','Corner dent');await p.fill('#n_est','150');await p.click('#addTicket');
 await ov('board');await bad('board');
 // landed on the board with the detail open
 let det=await p.innerText('#detail');assert(/Ticket #104/.test(det)&&/Pat Counter/.test(det)&&/no complete approval record|Estimate has no complete approval/.test(det),'detail: '+det);
 let slip=await p.innerText('#slip');assert(/Intake slip - ticket #104/.test(slip)&&/Cracked screen \/ glass, Dents or deep scratches/.test(slip)&&/Corner dent/.test(slip)&&/Provided to technician/.test(slip)&&/\$150\.00/.test(slip)&&/Customer signature/.test(slip)&&/Enter your shop terms here/.test(slip)&&!/TEST-IMEI-1x/.test(slip),'slip: '+slip);
 assert(!/passcode:\s*\d/i.test(slip),'no passcode is ever stored or printed');
 // approval record
 await p.fill('[data-a="by"]','Pat Counter');await p.selectOption('[data-a="how"]','phone');await p.click('[data-stampnow]');await p.fill('[data-a="amount"]','150');
 det=await p.innerText('#detail');assert(!/no complete approval/.test(det)&&!/higher than the approved/.test(det),'approval complete: '+det);
 assert(/2026-06-30 10:00/.test(await p.inputValue('[data-a="when"]')),'when stamped with the (fixed) clock');
 // final price above approved -> warning
 await p.fill('[data-f="finalPrice"]','185');assert(/Final price \$185\.00 is higher than the approved \$150\.00/.test(await p.innerText('#detail')),'re-approval warning');
 await p.fill('[data-f="finalPrice"]','150');assert(!/higher than the approved/.test(await p.innerText('#detail')),'warning cleared');
 // regression: typing digit by digit must keep focus (the panel must not re-render on every keystroke)
 await p.fill('[data-f="finalPrice"]','');await p.locator('[data-f="finalPrice"]').pressSequentially('1450');assert.strictEqual(await p.inputValue('[data-f="finalPrice"]'),'1450','typed value kept');await p.fill('[data-f="finalPrice"]','150');
 // status -> ready sets ready date today (0 days waiting)
 await p.selectOption('[data-f="status"]','ready');det=await p.innerText('#detail');assert(/Ready since 2026-06-30: 0 days waiting, storage fee \$0\.00/.test(det),'ready: '+det);
 // board KPIs for samples: diagnosing 1 (sample) , ready 3 now, abandoned 1; fees: sample1 (34-3)*10=310 + sample2 (6-3)*10=30
 const kpi=await p.innerText('#kpi');assert(/On abandoned list\s*1/.test(kpi)&&/\$340\.00/.test(kpi),'kpi: '+kpi);
 // search
 await p.fill('#b_q','sample model A');assert.strictEqual((await p.$$('#board tr')).length,2,'search by device');await p.fill('#b_q','');
 // pickup tab
 await tabs('pickup');await ov('pickup');await bad('pickup');
 const pk=await p.evaluate(()=>[...document.querySelectorAll('#pickTbl tr')].slice(1).map(r=>[...r.cells].map(c=>c.innerText)));
 const s1=pk.find(r=>/#101/.test(r[0]));assert.deepStrictEqual([s1[3],s1[4],s1[5],s1[6],s1[7]],['34','0','$310.00','due','3'],'sample 1 row: '+s1);
 const s2=pk.find(r=>/#102/.test(r[0]));assert.deepStrictEqual([s2[3],s2[5],s2[6],s2[7]],['6','$30.00','24','1'],'sample 2 row: '+s2);
 let ab=await p.innerText('#abTbl');assert(/#101/.test(ab)&&!/#102/.test(ab),'abandoned list: '+ab);
 // log contact attempts on #102: 2 attempts, still 6 days -> not abandoned; change abandon days to 5 -> abandoned
 await p.click('#pickTbl tr:has-text("#102") [data-attempt]');assert(/#102/.test(await p.innerText('#pickTbl')));
 await tabs('settings');await ov('settings');await bad('settings');await p.fill('#s_abandonDays','5');await tabs('pickup');ab=await p.innerText('#abTbl');assert(/#102/.test(ab),'102 abandoned with 2 attempts and 5-day rule: '+ab);
 await tabs('settings');await p.fill('#s_abandonDays','30');await p.fill('#s_dailyFee','20');await tabs('pickup');assert(/\$620\.00/.test(await p.innerText('#pickTbl')),'fee recomputed with $20/day: (34-3)*20');
 await tabs('settings');await p.fill('#s_dailyFee','10');await p.fill('#s_feeCap','100');await tabs('pickup');assert(/\$100\.00/.test(await p.innerText('#pickTbl')),'fee cap');await tabs('settings');await p.fill('#s_feeCap','0');
 // shop terms + policy numbers on slip
 await p.fill('#s_shop','Fix-It Counter');await p.fill('#s_terms','My own terms text.');await p.check('#s_printPolicy');
 await tabs('board');slip=await p.innerText('#slip');assert(/Fix-It Counter/.test(slip)&&/My own terms text\./.test(slip)&&/3 free days after the repair is ready, then \$10\.00 per day/.test(slip)&&/30 days after the ready date/.test(slip),'slip policy: '+slip);
 // print media
 await p.emulateMedia({media:'print'});const v=await p.evaluate(()=>({sl:getComputedStyle(document.getElementById('slip')).display,hdr:getComputedStyle(document.querySelector('header.top')).display,det:getComputedStyle(document.getElementById('detail')).display}));assert.strictEqual(v.hdr,'none');assert.strictEqual(v.det,'none');assert.notStrictEqual(v.sl,'none');await p.emulateMedia({media:'screen'});
 // collect from pickup tab
 await tabs('pickup');await p.click('#pickTbl tr:has-text("#102") [data-collect]');assert(!/#102/.test(await p.innerText('#pickTbl')),'collected leaves pickup list');
 // csv + persistence
 await tabs('board');const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#expcsv')]);const csv=fs.readFileSync(await dl.path(),'utf8');assert(/^ticket,created,customer/.test(csv)&&/Pat Counter/.test(csv)&&/TEST-IMEI-1/.test(csv),'csv');
 await p.reload();await tabs('board');assert(/Pat Counter/.test(await p.innerText('#board')),'persist');
 await p.click('#clearSample');assert(!/\(sample\)/.test(await p.innerText('#board')));await bad('end');await ov('end');
 await p.screenshot({path:path.resolve(__dirname,'shot-'+name+'.png'),fullPage:true});
 console.log('ok',name);await c.close();}
await b.close();assert.deepStrictEqual(errs,[],'console errors: '+errs.join('|'));console.log('browser tests passed');})().catch(e=>{console.error(e);process.exit(1)});
