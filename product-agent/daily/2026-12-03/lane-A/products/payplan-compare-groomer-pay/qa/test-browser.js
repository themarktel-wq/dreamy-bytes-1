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
 const sam=()=>p.locator('#groomers .card').nth(0).innerText();const alex=()=>p.locator('#groomers .card').nth(1).innerText();
 await ov('cmp');await bad('cmp');
 assert.strictEqual(await p.innerText('#wkTitle'),'Week of 2026-06-22 to 2026-06-28');
 let s=await p.innerText('#salon');
 assert(/Service revenue\s*\$1940\.00/.test(s)&&/Dogs\s*25/.test(s)&&/Paid hours\s*54/.test(s)&&/Revenue per hour\s*\$35\.93/.test(s),'salon kpi: '+s);
 assert(/A: Hourly\s+\$909\.00/.test(s)&&/B: Commission\s+\$923\.00\s+\+\$14\.00\s+\$1017\.00\s+47\.6%/.test(s)&&/C: Greater of hourly floor and commission\s+\$948\.00\s+\+\$39\.00/.test(s)&&/D: Hourly plus production bonus\s+\$938\.00\s+\+\$29\.00\s+\$1002\.00\s+48\.4%/.test(s),'salon plans: '+s);
 let a=await sam();assert(/Sam \(sample\)/.test(a)&&/30 paid hours, 14 dogs, revenue \$1000\.00, tips \$25\.00/.test(a)&&/Dogs per hour 0\.47/.test(a)&&/A: Hourly[\s\S]*current\s+\$525\.00/.test(a)&&/B: Commission\s+\$500\.00\s+-\$25\.00\s+\$500\.00\s+50\.0%/.test(a)&&/D: Hourly plus production bonus\s+\$545\.00\s+\+\$20\.00/.test(a),'sam: '+a);
 assert((await p.locator('#groomers .card').nth(0).locator('.neg').count())===1,'one red row for Sam');
 let al=await alex();assert(/A: Hourly[\s\S]*current\s+\$384\.00/.test(al)&&/B: Commission\s+\$423\.00\s+\+\$39\.00/.test(al)&&/D: Hourly plus production bonus\s+\$393\.00\s+\+\$9\.00/.test(al),'alex: '+al);
 assert(/Examples from public sources/.test(await p.innerText('#refBox')));
 // week navigation
 await p.click('#prevW');assert.strictEqual(await p.innerText('#wkTitle'),'Week of 2026-06-15 to 2026-06-21');s=await p.innerText('#salon');assert(/Service revenue\s*\$0\.00/.test(s)&&/A: Hourly\s+\$909\.00/.test(s),'empty week keeps hourly pay: '+s);await bad('prev week');
 await p.click('#nextW');await p.click('#nextW');assert.strictEqual(await p.innerText('#wkTitle'),'Week of 2026-06-29 to 2026-07-05');await bad('next week');
 await p.fill('#w_date','2026-06-25');assert.strictEqual(await p.innerText('#wkTitle'),'Week of 2026-06-22 to 2026-06-28');
 // tickets
 await tabs('tix');await ov('tix');assert.strictEqual(await p.locator('#tkTbl tr').count(),26,'25 tickets + header');
 await p.click('#addTk');assert(/Enter the service price/.test(await p.innerText('#tk_msg')));
 await p.selectOption('[data-k=g]',{label:'Sam (sample)'});await p.fill('[data-k=date]','2026-06-23');await p.locator('[data-k=label]').pressSequentially('Dog X');assert.strictEqual(await p.inputValue('[data-k=label]'),'Dog X');await p.locator('[data-k=price]').pressSequentially('40');await p.click('#addTk');
 assert.strictEqual(await p.locator('#tkTbl tr').count(),27);await tabs('cmp');a=await sam();assert(/15 dogs, revenue \$1040\.00/.test(a)&&/B: Commission\s+\$520\.00/.test(a)&&/D: Hourly plus production bonus\s+\$549\.00/.test(a),'after new ticket: '+a);
 await tabs('tix');await p.locator('#tkTbl tr',{hasText:'Dog X'}).locator('[data-dt]').click();assert.strictEqual(await p.locator('#tkTbl tr').count(),26);
 // groomers: typing digit by digit
 await tabs('grm');await ov('grm');
 const comm=p.locator('[data-f=pct]').nth(0);await comm.fill('');await comm.pressSequentially('55');assert.strictEqual(await comm.inputValue(),'55','commission typed');
 await tabs('cmp');a=await sam();assert(/B: Commission\s+\$550\.00\s+\+\$25\.00/.test(a)&&/C: Greater of hourly floor and commission\s+\$550\.00/.test(a),'after 55%: '+a);
 await tabs('grm');await p.locator('[data-f=pct]').nth(0).fill('50');await p.locator('[data-f=current]').nth(0).selectOption('B');await tabs('cmp');a=await sam();assert(/A: Hourly\s+\$525\.00\s+\+\$25\.00/.test(a)&&/B: Commission[\s\S]*current\s+\$500\.00/.test(a),'current plan B: '+a);
 await tabs('grm');await p.locator('[data-f=current]').nth(0).selectOption('A');
 const nm=p.locator('[data-f=name]').nth(0);await nm.fill('');await nm.pressSequentially('Samira');assert.strictEqual(await nm.inputValue(),'Samira');await nm.fill('Sam (sample)');
 // new groomer with blanks
 await p.fill('#g_new','Pat');await p.click('#addG');await tabs('cmp');await bad('new groomer');assert(/Pat/.test(await p.locator('#groomers').innerText()));assert(/0 paid hours, 0 dogs/.test(await p.locator('#groomers .card').nth(2).innerText()));
 await tabs('grm');await p.locator('#grTbl tr').nth(3).locator('[data-dg]').click();assert.strictEqual(await p.locator('#grTbl tr').count(),3,'Pat removed');
 // settings
 await tabs('set');await ov('set');await p.selectOption('#s_tips','1');await tabs('cmp');a=await sam();assert(/B: Commission\s+\$512\.50/.test(a),'tips in base: '+a);
 await tabs('set');await p.selectOption('#s_tips','0');await p.selectOption('#s_mode','day');await tabs('cmp');a=await sam();assert(/C: Greater of hourly floor and commission\s+\$587\.50/.test(a),'day mode: '+a);
 await tabs('set');await p.selectOption('#s_mode','week');
 const cur=p.locator('#s_cur');await cur.fill('');await cur.pressSequentially('Rs ');await tabs('cmp');assert(/Rs 525\.00/.test(await sam()),'currency symbol');await tabs('set');await cur.fill('$');
 const ref=p.locator('#s_ref');await ref.fill('');await ref.pressSequentially('My own note');await tabs('cmp');assert.strictEqual((await p.innerText('#refBox')).trim(),'My own note');
 // print
 await p.emulateMedia({media:'print'});const v=await p.evaluate(()=>({hdr:getComputedStyle(document.querySelector('header.top')).display,ctl:getComputedStyle(document.getElementById('w_date').closest('.card')).display,card:getComputedStyle(document.querySelector('#groomers .card')).display}));assert.strictEqual(v.hdr,'none');assert.strictEqual(v.ctl,'none');assert.notStrictEqual(v.card,'none');await p.emulateMedia({media:'screen'});
 // csv, persistence, sample removal
 await tabs('tix');const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#expcsv')]);const csv=fs.readFileSync(await dl.path(),'utf8');assert(/^week_start,groomer,plan/.test(csv)&&csv.split('\n').length===9,'csv rows '+csv.split('\n').length);
 await p.reload();await tabs('set');assert.strictEqual(await p.inputValue('#s_ref'),'My own note','persisted');
 await tabs('help');await ov('help');await tabs('grm');await p.click('#clearSample');await tabs('cmp');assert(/Add groomers on the Groomers tab/.test(await p.innerText('#salon')));await bad('end');await ov('end');
 await tabs('tix');await p.click('#addTk');assert(/Add a groomer first/.test(await p.innerText('#tk_msg')));
 await tabs('cmp');await p.screenshot({path:path.resolve(__dirname,'shot-'+name+'.png'),fullPage:true});
 console.log('ok',name);await c.close();}
await b.close();assert.deepStrictEqual(errs,[],'console errors: '+errs.join('|'));console.log('browser tests passed');})().catch(e=>{console.error(e);process.exit(1)});
