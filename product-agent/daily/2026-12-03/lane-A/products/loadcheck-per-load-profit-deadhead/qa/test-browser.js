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
 const f=k=>p.locator('[data-k='+k+']');const pf=k=>p.locator('[data-p='+k+']');
 const res=()=>p.innerText('#result');
 await ov('check');await bad('check');
 assert(/\$1\.700 per total mile \(\$0\.500 fixed \+ \$1\.200 variable\)\. Dispatch fee 8%/.test(await p.innerText('#profLine')),'profile line: '+await p.innerText('#profLine'));
 assert(/Enter the miles and the offered rate/.test(await res()));
 // plan example, typed digit by digit
 await f('label').pressSequentially('Dallas to Atlanta');await f('loaded').pressSequentially('800');assert.strictEqual(await f('loaded').inputValue(),'800');await f('dh1').pressSequentially('100');await f('rate').pressSequentially('2000');
 let r=await res();assert(/TAKE IT/.test(r)&&/Net \$310\.00 on a gross of \$2000\.00 \(15\.5% margin\)/.test(r)&&/Rate per total mile \$2\.222 vs break-even \$1\.700/.test(r)&&/Cost of the load\s*\$1530\.00/.test(r)&&/Dispatch fee\s*\$160\.00/.test(r)&&/Total miles\s*900/.test(r)&&/Deadhead\s*100 mi \(11\.1%\)/.test(r),'plan example: '+r);
 assert(/Break-even line-haul\s*\$1663\.04/.test(r)&&/Counter-offer line-haul \(target margin 10%\)\s*\$1865\.85/.test(r)&&/\$2\.332 per loaded mile/.test(r),'asks: '+r);
 assert(/\(\$2\.336\), this load pays \$0\.114 per total mile less/.test(r),'reference: '+r);
 // thin and losing
 await f('rate').fill('');await f('rate').pressSequentially('1700');r=await res();assert(/THIN/.test(r)&&/Net \$34\.00/.test(r),'thin: '+r);
 await f('rate').fill('1500');r=await res();assert(/PASS: you lose money/.test(r)&&/Net -\$150\.00/.test(r),'losing: '+r);
 await p.selectOption('[data-k=rateMode]','permile');await f('rate').fill('1.5');r=await res();assert(/Gross \s*\$1200\.00|gross of \$1200\.00/.test(r),'per mile rate: '+r);
 await f('tolls').pressSequentially('45');assert(/Cost of the load\s*\$1575\.00/.test(await res()),'tolls');
 // validation + save + history
 await p.click('#newLoad');assert.strictEqual(await f('loaded').inputValue(),'');await p.click('#saveLoad');assert(/Enter the loaded miles/.test(await p.innerText('#l_msg')));
 await f('label').fill('Test load');await f('loaded').fill('300');await f('dh1').fill('50');await f('rate').fill('900');await p.click('#saveLoad');assert(/Saved to history/.test(await p.innerText('#l_msg')));
 await tabs('hist');await ov('hist');assert.strictEqual(await p.locator('#histTbl tr').count(),7,'5 samples + 1 + header');
 const ht=await p.innerText('#histTbl');assert((ht.match(/Take it/g)||[]).length===3&&(ht.match(/Thin/g)||[]).length===2&&(ht.match(/Pass/g)||[]).length===1,'history statuses: '+ht);
 assert(/Houston TX to Phoenix AZ \(sample\)\s+1200\s+16\.7%\s+\$1750\.00\s+-\$490\.00\s+\$1\.458\s+Pass/.test(ht),'losing sample row: '+ht);
 assert(/Dallas TX to Atlanta GA \(sample\)\s+900\s+11\.1%\s+\$2000\.00\s+\$310\.00\s+\$2\.222\s+Take it/.test(ht),'plan sample row');
 // open saved load and edit
 await p.locator('#histTbl tr',{hasText:'Test load'}).locator('[data-ed]').click();assert.strictEqual(await f('rate').inputValue(),'900');assert(/Edit saved load/.test(await p.innerText('#formTitle')));await f('rate').fill('1200');await p.click('#saveLoad');await tabs('hist');assert(/Test load[\s\S]*\$1200\.00/.test(await p.innerText('#histTbl')));
 await p.locator('#histTbl tr',{hasText:'Test load'}).locator('[data-del]').click();assert.strictEqual(await p.locator('#histTbl tr').count(),6);
 // profile typing and effect
 await tabs('prof');await ov('prof');
 await pf('weeklyMiles').fill('');await pf('weeklyMiles').pressSequentially('2000');assert.strictEqual(await pf('weeklyMiles').inputValue(),'2000','weekly miles typed');
 await tabs('check');assert(/\$1\.950 per total mile \(\$0\.750 fixed \+ \$1\.200 variable\)/.test(await p.innerText('#profLine')),'line after miles: '+await p.innerText('#profLine'));
 await tabs('prof');await p.selectOption('[data-p=varMode]','built');await tabs('check');assert(/\$0\.733 variable/.test(await p.innerText('#profLine')),'built variable: '+await p.innerText('#profLine'));
 await tabs('prof');await p.selectOption('[data-p=driverMode]','percent');await pf('driverRate').fill('');await pf('driverRate').pressSequentially('20');await pf('targetMargin').fill('');await tabs('hist');assert(/Take it|Thin|Pass/.test(await p.innerText('#histTbl')));await bad('hist after profile');
 await tabs('prof');await pf('weeklyMiles').fill('');await tabs('check');assert(/Set your planned weekly miles/.test(await p.innerText('#profLine'))&&/Enter your planned weekly miles/.test(await res()),'no weekly miles');await bad('no miles');await tabs('hist');await bad('hist no miles');
 await tabs('prof');await pf('weeklyMiles').fill('3000');
 // csv, persistence, sample removal, help
 await tabs('hist');const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#expcsv')]);const csv=fs.readFileSync(await dl.path(),'utf8');assert(/^label,date,loaded_miles/.test(csv)&&csv.split('\n').length===6,'csv');
 await p.reload();await tabs('prof');assert.strictEqual(await pf('weeklyMiles').inputValue(),'3000','persisted');
 await tabs('help');await ov('help');await tabs('hist');await p.click('#clearSample');assert(/No saved loads yet/.test(await p.innerText('#histTbl')));await bad('end');await ov('end');
 await tabs('check');await p.screenshot({path:path.resolve(__dirname,'shot-'+name+'.png'),fullPage:true});
 console.log('ok',name);await c.close();}
await b.close();assert.deepStrictEqual(errs,[],'console errors: '+errs.join('|'));console.log('browser tests passed');})().catch(e=>{console.error(e);process.exit(1)});
