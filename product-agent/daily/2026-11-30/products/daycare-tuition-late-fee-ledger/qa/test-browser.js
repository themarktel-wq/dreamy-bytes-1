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
 const balances=async()=>p.evaluate(()=>Object.fromEntries([...document.querySelectorAll('#bal tr')].slice(1).map(r=>[r.cells[0].innerText.split(' (')[0],r.cells[4].innerText])));
 await ov('dash');await bad('dash');
 let bal=await balances();assert.strictEqual(bal['Rivera family'],'$637.00','Rivera: '+JSON.stringify(bal));assert.strictEqual(bal['Chen family'],'$320.00');assert.strictEqual(bal['Okafor family'],'$315.00');
 let k=await p.innerText('#kpi');assert(/\$1272\.00/.test(k)&&/Families owing\s*3/.test(k),'kpi: '+k);
 // attendance preview and add
 await tabs('att');await ov('att');await p.selectOption('#a_fam',{label:'Okafor family (sample)'});await p.fill('#a_child','Tunde');await p.fill('#a_pick','18:00');
 assert(/30 min after closing: late fee \$25\.00/.test(await p.innerText('#a_prev')),'preview: '+await p.innerText('#a_prev'));
 await p.click('#addAtt');assert(/30 min late/.test(await p.innerText('#attTbl'))&&/\$25\.00/.test(await p.innerText('#attTbl')),'attendance row');
 await p.selectOption('#a_out','excused');assert(/Credit \$10\.00/.test(await p.innerText('#a_prev')),'excused preview');assert(!(await p.isVisible('#a_pick')),'pickup hidden for absences');
 await p.click('#addAtt');
 await tabs('dash');bal=await balances();assert.strictEqual(bal['Okafor family'],'$330.00','Okafor after fee 25 and credit 10: 315+25-10');
 // payment
 await tabs('pay');await ov('pay');await p.selectOption('#p_fam',{label:'Okafor family (sample)'});await p.fill('#p_amt','330');await p.selectOption('#p_method','Venmo');await p.click('#addPay');
 await tabs('dash');bal=await balances();assert.strictEqual(bal['Okafor family'],'$0.00','paid in full');
 // rules: per-minute fee 2 -> Rivera's 22-minute late pick-up (22-5)*2 = 34 -> +17
 await tabs('setup');await ov('setup');await bad('setup');await p.fill('#s_perMin','2');await tabs('dash');bal=await balances();assert.strictEqual(bal['Rivera family'],'$654.00','fee per minute 2');
 await tabs('setup');await p.fill('#s_perMin','1');
 // regression: typing in the family rate field digit by digit keeps focus and the value
 await p.locator('[data-rate="f3"]').fill('');await p.locator('[data-rate="f3"]').pressSequentially('250');assert.strictEqual(await p.inputValue('[data-rate="f3"]'),'250','rate typed digit by digit');await p.fill('[data-rate="f3"]','150');
 // typing in a rule field digit by digit
 await p.locator('#s_lateFee').fill('');await p.locator('#s_lateFee').pressSequentially('20');assert.strictEqual(await p.inputValue('#s_lateFee'),'20');await p.fill('#s_lateFee','15');
 // add family
 await p.fill('#f_name','Test Family');await p.fill('#f_kids','Zed');await p.fill('#f_rate','100');await p.selectOption('#f_due','4');await p.click('#addFam');assert(/Test Family/.test(await p.innerText('#famTbl')));
 // statement
 await tabs('stmt');await ov('stmt');await bad('stmt');await p.selectOption('#s_fam',{label:'Rivera family (sample)'});
 let st=await p.innerText('#stmt');assert(/Balance due: \$637\.00/.test(st)&&/Late pick-up \(Mia, 22 min after closing\)/.test(st)&&/Late-payment fee, week of 2026-06-15/.test(st)&&/Absence credit/.test(st)&&/Payment received \(Zelle\)/.test(st)&&/not legal advice/.test(st),'statement: '+st);
 await p.emulateMedia({media:'print'});const v=await p.evaluate(()=>({doc:getComputedStyle(document.getElementById('stmt')).display,hdr:getComputedStyle(document.querySelector('header.top')).display}));assert.strictEqual(v.hdr,'none');assert.notStrictEqual(v.doc,'none');await p.emulateMedia({media:'screen'});
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#expcsv')]);const csv=fs.readFileSync(await dl.path(),'utf8');assert(/^date,family,type,description,charge,credit,payment/.test(csv)&&/Late-payment fee/.test(csv),'csv');
 // persistence, sample removal
 await p.reload();await tabs('dash');bal=await balances();assert.strictEqual(bal['Okafor family'],'$0.00','persisted');
 await tabs('setup');await p.click('#clearSample');assert(!/\(sample\)/.test(await p.innerText('#famTbl')));await bad('end');await ov('end');
 await p.screenshot({path:path.resolve(__dirname,'shot-'+name+'.png'),fullPage:true});
 console.log('ok',name);await c.close();}
await b.close();assert.deepStrictEqual(errs,[],'console errors: '+errs.join('|'));console.log('browser tests passed');})().catch(e=>{console.error(e);process.exit(1)});
