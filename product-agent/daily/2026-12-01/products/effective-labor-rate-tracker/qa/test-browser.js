const {chromium}=require('playwright');const path=require('path');const assert=require('assert');const fs=require('fs');
(async()=>{const b=await chromium.launch();const errs=[];
for(const [name,vp] of [['phone',{width:375,height:800}],['desktop',{width:1280,height:900}]]){
 const c=await b.newContext({viewport:vp,acceptDownloads:true});const p=await c.newPage();p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});p.on('pageerror',e=>errs.push(String(e)));
 p.on('dialog',d=>d.accept());
 await p.clock.install({time:new Date('2026-06-30T10:00:00')});
 await p.goto('file://'+path.resolve(__dirname,'../index.html'));
 const tabs=async(t)=>{await p.click('#tabs [data-t='+t+']')};
 const ov=async(l)=>{const o=await p.evaluate(()=>document.documentElement.scrollWidth-document.documentElement.clientWidth);assert(o<=1,name+' overflow on '+l+': '+o)};
 const bad=async(l)=>{const t=await p.evaluate(()=>document.body.innerText);assert(!/undefined|NaN|Infinity|\[object/.test(t),'bad text on '+l+': '+(t.match(/.{0,20}(undefined|NaN|Infinity|\[object).{0,20}/)||[''])[0])};
 const kpi=()=>p.innerText('#kpi');
 await ov('dash');await bad('dash');
 let k=await kpi();
 assert(/Posted labor rate\s*\$150\.00/.test(k)&&/Effective labor rate\s*\$92\.23/.test(k)&&/Rate leak per worked hour\s*\$57\.77/.test(k)&&/Revenue gap vs posted rate\s*\$4275\.00/.test(k)&&/Efficiency \(billed \/ worked\)\s*87\.8%/.test(k)&&/Productivity \(worked \/ available\)\s*92\.5%/.test(k)&&/Realized rate per billed hour\s*\$105\.00/.test(k)&&/Labor sales\s*\$6825\.00/.test(k),'kpi: '+k);
 let tt=await p.innerText('#techTbl');assert(/Alex \(sample\)\s+5\s+\$4065\.00\s+37\s+40\s+\$109\.86\s+108\.1%\s+92\.5%/.test(tt)&&/Jordan \(sample\)\s+5\s+\$2760\.00\s+37\s+25\s+\$74\.59\s+67\.6%\s+92\.5%/.test(tt),'tech table: '+tt);
 assert.strictEqual((await p.locator('#weekTbl tr').count()),3,'header + 2 weeks');
 let lt=await p.innerText('#lostTbl');assert(/Waiting for customer authorization\s+1\.5\s+37\.5%\s+\$225\.00/.test(lt)&&/Waiting for parts\s+1\.5/.test(lt)&&/Comeback \/ rework\s+1\s+25\.0%\s+\$150\.00/.test(lt)&&/Total\s+4\s+\$600\.00/.test(lt),'lost table: '+lt);
 // periods
 await p.selectOption('#d_per','all');assert(/Labor sales\s*\$6825\.00/.test(await kpi()));
 await p.selectOption('#d_per','custom');await p.fill('#d_from','2026-06-30');await p.fill('#d_to','2026-06-30');k=await kpi();assert(/Labor sales\s*\$1230\.00/.test(k)&&/Effective labor rate\s*\$91\.11/.test(k),'custom: '+k);
 await p.selectOption('#d_per','month');k=await kpi();assert(/Labor sales\s*\$6825\.00/.test(k),'month');
 await p.selectOption('#d_per','custom');await p.fill('#d_from','2030-01-01');await p.fill('#d_to','2030-01-02');k=await kpi();assert(/Effective labor rate\s*-/.test(k)&&/No entries in this period/.test(await p.innerText('#techTbl')),'empty period: '+k);await bad('empty');
 await p.selectOption('#d_per','7');
 // setup typing
 await tabs('set');await ov('set');
 await p.locator('#s_rate').fill('');await p.locator('#s_rate').pressSequentially('175');assert.strictEqual(await p.inputValue('#s_rate'),'175','rate typed');
 await tabs('dash');k=await kpi();assert(/Posted labor rate\s*\$175\.00/.test(k)&&/Revenue gap vs posted rate\s*\$6125\.00/.test(k),'posted 175: '+k);
 await tabs('set');await p.locator('#s_rate').fill('150');
 const jh=p.locator('[data-t][data-f=hours]').nth(1);await jh.pressSequentially('6');assert.strictEqual(await jh.inputValue(),'6');
 await tabs('dash');k=await kpi();assert(/Productivity \(worked \/ available\)\s*105\.7%/.test(k),'tech default hours: '+k);
 await tabs('set');await jh.fill('');
 // entries
 await tabs('day');await ov('day');
 await p.fill('#e_date','2026-06-29');await p.selectOption('#e_tech',{label:'Alex (sample)'});await p.fill('#e_sales','300');await p.fill('#e_worked','2');await p.fill('#e_billed','3');await p.click('#addE');
 assert.strictEqual(await p.locator('#entTbl tr').count(),12,'11 entries + header');
 assert(/\$150\.00 \/ 150\.0%/.test(await p.innerText('#entTbl')),'row calc');
 const row=p.locator('#entTbl tr').nth(1);const first=row.locator('[data-f=sales]');const id=await first.getAttribute('data-e');
 const sales=p.locator('[data-e="'+id+'"][data-f=sales]');await sales.fill('');await sales.pressSequentially('1234');assert.strictEqual(await sales.inputValue(),'1234','entry typed digit by digit');
 const w=p.locator('[data-e="'+id+'"][data-f=worked]');await w.fill('');await w.pressSequentially('10');assert.strictEqual(await w.inputValue(),'10');assert(/\$123\.40/.test(await p.innerText('#ec_'+id)),'row recalculated: '+await p.innerText('#ec_'+id));
 await p.click('[data-de="'+id+'"]');assert.strictEqual(await p.locator('#entTbl tr').count(),11);
 await p.locator('#entTbl tr').filter({has:p.locator('input[value="300"]')}).locator('[data-de]').click();assert.strictEqual(await p.locator('#entTbl tr').count(),10,'added entry removed');
 // lost time + reasons
 await tabs('set');await p.fill('#r_new','Car wash queue');await p.click('#addR');assert(/Car wash queue/.test(await p.innerText('#reasonList')));
 await tabs('lost');await ov('lost');await p.fill('#l_hours','2');await p.selectOption('#l_reason','Car wash queue');await p.selectOption('#l_tech',{label:'Jordan (sample)'});await p.fill('#l_note','test');await p.click('#addL');assert(/Car wash queue/.test(await p.innerText('#lostLog')));
 await tabs('dash');lt=await p.innerText('#lostTbl');assert(/Car wash queue\s+2\s+33\.3%\s+\$300\.00/.test(lt)&&/Total\s+6\s+/.test(lt),'lost after add: '+lt);
 // print
 await p.emulateMedia({media:'print'});const v=await p.evaluate(()=>({hdr:getComputedStyle(document.querySelector('header.top')).display,kpi:getComputedStyle(document.getElementById('kpi').parentNode).display,ctl:getComputedStyle(document.getElementById('d_per').closest('.card')).display}));assert.strictEqual(v.hdr,'none');assert.strictEqual(v.ctl,'none');assert.notStrictEqual(v.kpi,'none');await p.emulateMedia({media:'screen'});
 // csv
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#expcsv')]);const csv=fs.readFileSync(await dl.path(),'utf8');assert(/^date,technician,labor_sales/.test(csv)&&/lost_time_date/.test(csv)&&/Car wash queue/.test(csv),'csv');
 // persistence, help, sample removal
 await p.reload();await tabs('set');assert(/Car wash queue/.test(await p.innerText('#reasonList')),'persisted');
 await tabs('help');await ov('help');await tabs('set');await p.click('#clearSample');assert(!/\(sample\)/.test(await p.innerText('#techSet')));
 await tabs('dash');assert(/No entries in this period/.test(await p.innerText('#techTbl')));await bad('end');await ov('end');
 // add own tech and entry
 await tabs('set');await p.fill('#t_name','Sam');await p.fill('#t_hours','9');await p.click('#addT');await tabs('day');await p.fill('#e_sales','450');await p.fill('#e_worked','5');await p.fill('#e_billed','5');await p.click('#addE');await tabs('dash');k=await kpi();assert(/Effective labor rate\s*\$90\.00/.test(k)&&/Efficiency \(billed \/ worked\)\s*100\.0%/.test(k)&&/Productivity \(worked \/ available\)\s*55\.6%/.test(k),'own data: '+k);
 await p.screenshot({path:path.resolve(__dirname,'shot-'+name+'.png'),fullPage:true});
 console.log('ok',name);await c.close();}
await b.close();assert.deepStrictEqual(errs,[],'console errors: '+errs.join('|'));console.log('browser tests passed');})().catch(e=>{console.error(e);process.exit(1)});
