const {chromium}=require('playwright');const path=require('path');const assert=require('assert');const fs=require('fs');
(async()=>{const b=await chromium.launch();const errs=[];
for(const [name,vp] of [['phone',{width:375,height:800}],['desktop',{width:1280,height:900}]]){
 const c=await b.newContext({viewport:vp,acceptDownloads:true});const p=await c.newPage();p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});p.on('pageerror',e=>errs.push(String(e)));
 p.on('dialog',d=>d.accept());
 await p.clock.install({time:new Date('2026-06-30T10:00:00')});
 await p.goto('file://'+path.resolve(__dirname,'../index.html'));
 const tabs=async(t)=>{await p.click('[data-t='+t+']')};
 const ov=async(l)=>{const o=await p.evaluate(()=>document.documentElement.scrollWidth-document.documentElement.clientWidth);assert(o<=1,name+' overflow on '+l+': '+o)};
 const bad=async(l)=>{const t=await p.evaluate(()=>document.body.innerText);assert(!/undefined|NaN|\[object|\{[a-z]+\}/.test(t),'bad text on '+l+': '+(t.match(/.{0,20}(undefined|NaN|\[object|\{[a-z]+\}).{0,20}/)||[''])[0])};
 await ov('book');await bad('book');
 // sample numbers at the fixed clock
 let k=await p.innerText('#kpi');assert(/Expected commission\s*\$1680\.00/.test(k)&&/Received\s*\$820\.00/.test(k)&&/Outstanding\s*\$860\.00/.test(k)&&/Overdue\s*\$480\.00/.test(k)&&/2 booking/.test(k),'kpi: '+k);
 let tb=await p.innerText('#bTbl');assert(/Jordan family/.test(tb)&&/43 d overdue/.test(tb)&&/120 d overdue/.test(tb)&&/short \$80\.00/.test(tb),'table: '+tb);
 // ageing
 await tabs('age');await ov('age');await bad('age');
 const ag=await p.evaluate(()=>Object.fromEntries([...document.querySelectorAll('#ageTbl tr')].slice(1).map(r=>[r.cells[0].innerText,[r.cells[1].innerText,r.cells[2].innerText]])));
 assert.deepStrictEqual(ag['Not yet due'],['2','$380.00']);assert.deepStrictEqual(ag['31-60 days overdue'],['1','$400.00']);assert.deepStrictEqual(ag['Over 90 days overdue'],['1','$80.00']);assert.deepStrictEqual(ag['Total outstanding'],['','$860.00']);
 const sh=await p.innerText('#shortTbl');assert(/Ruiz cruise/.test(sh)&&/\$80\.00/.test(sh),'short-paid list: '+sh);
 let fu=await p.innerText('#followups');assert(/Supplier A/.test(fu)&&/SAMPLE-1001/.test(fu)&&/43 days overdue/.test(fu)&&/Supplier C/.test(fu)&&/short by \$80\.00/.test(fu)&&/Total outstanding: \$400\.00/.test(fu)&&!/Supplier B/.test(fu.split('Supplier C')[0].replace(/Hello Supplier B/,'')),'follow-ups: '+fu);
 // settings: your name flows into the message; supplier lag change flows to pay date
 await tabs('sup');await ov('sup');await bad('sup');await p.fill('#s_name','Sam Advisor');await p.fill('#s_biz','Far Horizons');
 await p.fill('[data-sl="1"]','10');   // Supplier B lag 60 -> 10: Lee honeymoon (travel end 06-07) pay date 06-17 -> overdue 13 days
 await tabs('book');tb=await p.innerText('#bTbl');assert(/13 d overdue/.test(tb),'supplier lag change: '+tb);
 await tabs('age');fu=await p.innerText('#followups');assert(/Supplier B/.test(fu)&&/SAMPLE-1002/.test(fu)&&/Sam Advisor/.test(fu)&&/Far Horizons/.test(fu),'new follow-up for B with signature');
 // edit a booking: typing digit by digit must keep focus
 await tabs('book');await p.click('#bTbl tr:has-text("Jordan family") [data-open]');await ov('editor');
 await p.locator('[data-e="value"]').fill('');await p.locator('[data-e="value"]').pressSequentially('5000');assert.strictEqual(await p.inputValue('[data-e="value"]'),'5000','typed value kept (no re-render per keystroke)');
 assert(/\$500\.00/.test(await p.innerText('#edKpi')),'expected commission updates live: 5000 x 10%');
 // received partial -> short by, then mark paid
 await p.fill('[data-e="received"]','300');assert(/Short by\s*\$200\.00/.test(await p.innerText('#edKpi')),'short by 200');
 await p.selectOption('[data-e="status"]','paid');assert(/Outstanding\s*\$0\.00/.test(await p.innerText('#edKpi')),'paid -> outstanding 0');assert(/Marked paid but received is less than expected/.test(await p.innerText('#edKpi')),'paid-with-shortfall hint');
 await p.click('#closeEd');
 // add a booking with the add form
 await p.fill('#n_client','Test Client');await p.selectOption('#n_supplier','Supplier A');await p.fill('#n_conf','TST-1');await p.fill('#n_start','2026-05-01');await p.fill('#n_end','2026-05-10');await p.fill('#n_value','2000');await p.fill('#n_pct','12.5');await p.click('#addBooking');
 assert(/Expected commission \$250\.00/.test(await p.innerText('#n_msg')),'add msg');assert(/Test Client/.test(await p.innerText('#bTbl')),'added row');
 // search / filter
 await p.fill('#f_q','tst-1');assert.strictEqual((await p.$$('#bTbl tr')).length,2,'search by confirmation');await p.fill('#f_q','');await p.selectOption('#f_status','paid');assert.strictEqual((await p.$$('#bTbl tr')).length,3,'paid filter: Kim + edited Jordan');await p.selectOption('#f_status','');
 // monthly
 await tabs('month');await ov('month');const mo=await p.innerText('#monTbl');assert(/2026-0\d/.test(mo)&&/\$/.test(mo),'monthly');await bad('month');
 // csv + persistence + sample removal
 await tabs('book');const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#expcsv')]);const csv=fs.readFileSync(await dl.path(),'utf8');assert(/^client,supplier,confirmation/.test(csv)&&/Test Client/.test(csv),'csv');
 await p.reload();assert(/Test Client/.test(await p.innerText('#bTbl')),'persist');
 await p.click('#clearSample');assert(!/\(sample\)/.test(await p.innerText('#bTbl')));await bad('end');await ov('end');
 await p.screenshot({path:path.resolve(__dirname,'shot-'+name+'.png'),fullPage:true});
 console.log('ok',name);await c.close();}
await b.close();assert.deepStrictEqual(errs,[],'console errors: '+errs.join('|'));console.log('browser tests passed');})().catch(e=>{console.error(e);process.exit(1)});
