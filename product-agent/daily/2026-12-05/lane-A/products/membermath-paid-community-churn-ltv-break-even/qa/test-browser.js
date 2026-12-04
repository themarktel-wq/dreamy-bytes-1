const {chromium}=require('playwright');const path=require('path');const assert=require('assert');const fs=require('fs');
(async()=>{const b=await chromium.launch();const errs=[];
for(const [name,vp] of [['phone',{width:375,height:800}],['desktop',{width:1280,height:900}]]){
 const c=await b.newContext({viewport:vp,acceptDownloads:true});const p=await c.newPage();p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});p.on('pageerror',e=>errs.push(String(e)));
 p.on('dialog',d=>d.accept());
 await p.goto('file://'+path.resolve(__dirname,'../index.html'));
 const tabs=async(t)=>{await p.click('#tabs [data-t='+t+']')};
 const ov=async(l)=>{const o=await p.evaluate(()=>document.documentElement.scrollWidth-document.documentElement.clientWidth);assert(o<=1,name+' overflow on '+l+': '+o)};
 const bad=async(l)=>{const t=await p.evaluate(()=>document.body.innerText);assert(!/undefined|NaN|Infinity|\[object/.test(t),'bad text on '+l+': '+(t.match(/.{0,20}(undefined|NaN|Infinity|\[object).{0,20}/)||[''])[0])};
 const f=k=>p.locator('[data-k='+k+']');const kpi=()=>p.innerText('#kpi');
 await ov('calc');await bad('calc');
 let k=await kpi();
 assert(/Revenue per member per month\s*\$49\.00/.test(k)&&/Monthly churn\s*5\.0%/.test(k)&&/Expected lifetime\s*20 months/.test(k)&&/Lifetime value after fees\s*\$931\.00/.test(k)&&/Members it settles near\s*400/.test(k)&&/Break-even members\s*32\.2/.test(k)&&/Fixed costs per month\s*\$1500\.00/.test(k)&&/Members now vs break-even\s*above/.test(k),'kpi: '+k);
 let pj=await p.innerText('#projTbl');assert(/1\s+210\s+\$10290\.00\s+\$514\.50\s+\$1500\.00\s+\$8275\.50\s+\$8275\.50/.test(pj)&&/3\s+228\.5\s+\$11197\.7\d/.test(pj),'projection: '+pj);assert.strictEqual(await p.locator('#projTbl tr').count(),13);
 const m12=400-200*Math.pow(0.95,12);assert(new RegExp('12\\s+'+(Math.round(m12*10)/10)).test(pj),'month 12 '+m12);
 // typing churn digit by digit
 await f('churn').fill('');await f('churn').pressSequentially('4');assert.strictEqual(await f('churn').inputValue(),'4','churn typed');k=await kpi();assert(/Expected lifetime\s*25 months/.test(k)&&/Lifetime value after fees\s*\$1163\.75/.test(k)&&/Members it settles near\s*500/.test(k),'churn 4: '+k);
 await f('churn').fill('');await f('churn').pressSequentially('5');
 await f('price').fill('');await f('price').pressSequentially('60');assert.strictEqual(await f('price').inputValue(),'60');assert(/Lifetime value after fees\s*\$1140\.00/.test(await kpi()),'price 60');await f('price').fill('49');
 // computed churn
 await f('churn').fill('');k=await kpi();assert(/Enter a monthly churn above zero/.test(k),'no churn: '+k);await bad('no churn');
 await f('startMembers').pressSequentially('240');await f('cancels').pressSequentially('12');assert(/Computed churn: 5\.0%/.test(await p.innerText('#compNote')),'computed note: '+await p.innerText('#compNote'));assert(/Lifetime value after fees\s*\$931\.00/.test(await kpi()),'ltv from computed churn');
 await p.click('#useComputed');assert.strictEqual(await f('churn').inputValue(),'5','use computed fills churn');
 // fixed costs and break-even
 await f('fixManager').fill('');await f('fixManager').pressSequentially('3000');k=await kpi();assert(/Fixed costs per month\s*\$3400\.00/.test(k)&&/Members now vs break-even\s*above/.test(k)&&/Break-even members\s*73\b/.test(k),'fixed 3400: '+k);await f('fixManager').fill('9000');k=await kpi();assert(/Members now vs break-even\s*BELOW/.test(k),'below break-even: '+k);await f('fixManager').fill('1100');
 // annual blend
 await f('annualPrice').pressSequentially('480');await f('annualShare').pressSequentially('30');assert(/Revenue per member per month\s*\$46\.30/.test(await kpi()),'annual blend: '+await kpi());await f('annualPrice').fill('');await f('annualShare').fill('');
 // retention tab
 await tabs('ret');await ov('ret');await bad('ret');
 const up=await p.innerText('#upTbl');const m1=500-300*Math.pow(0.96,12),m2=20/0.03-(20/0.03-200)*Math.pow(0.97,12);
 assert(up.includes('-1 point (4.0%)')&&up.includes('-2 points (3.0%)')&&up.includes(String(Math.round(m1*10)/10))&&up.includes(String(Math.round(m2*10)/10)),'uplift: '+up);
 let ch=await p.innerText('#cohTbl');assert(/No early-cancel numbers entered: the cohort follows 5\.0% monthly churn/.test(await p.innerText('#cohortNote'))&&/2\s+95\s+95\.0%\s+\$4422\.25/.test(ch),'cohort: '+ch);
 await tabs('calc');await f('early1').pressSequentially('15');await f('early2').pressSequentially('8');await f('early3').pressSequentially('5');await tabs('ret');ch=await p.innerText('#cohTbl');assert(/2\s+85\s+85\.0%/.test(ch)&&/3\s+77\s+77\.0%/.test(ch)&&/4\s+72\s+72\.0%/.test(ch)&&/5\s+68\.4\s+68\.4%/.test(ch),'cohort with early cancels: '+ch);assert(/Using your early-cancel numbers/.test(await p.innerText('#cohortNote')));
 const ref=p.locator('#s_ref');await ref.fill('');await ref.pressSequentially('own notes');assert.strictEqual(await ref.inputValue(),'own notes');
 // csv + persistence
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#expcsv')]);const csv=fs.readFileSync(await dl.path(),'utf8');assert(/^month,members,mrr/.test(csv)&&csv.split('\n').length===13,'csv');
 await p.reload();await tabs('ret');assert.strictEqual(await p.inputValue('#s_ref'),'own notes','persisted');await tabs('calc');assert.strictEqual(await f('early1').inputValue(),'15');
 await tabs('help');await ov('help');await tabs('calc');await p.click('#clearSample');await bad('cleared');assert(/Enter a monthly churn above zero/.test(await kpi()));assert.strictEqual(await f('price').inputValue(),'');await tabs('ret');await bad('cleared ret');await ov('cleared');
 await tabs('calc');await p.click('#useComputed');assert(/Enter the starting members/.test(await p.innerText('#compNote')));
 await p.screenshot({path:path.resolve(__dirname,'shot-'+name+'.png'),fullPage:true});
 console.log('ok',name);await c.close();}
await b.close();assert.deepStrictEqual(errs,[],'console errors: '+errs.join('|'));console.log('browser tests passed');})().catch(e=>{console.error(e);process.exit(1)});
