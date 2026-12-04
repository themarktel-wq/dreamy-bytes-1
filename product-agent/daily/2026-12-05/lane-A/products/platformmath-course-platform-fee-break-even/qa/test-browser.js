const {chromium}=require('playwright');const path=require('path');const assert=require('assert');const fs=require('fs');
(async()=>{const b=await chromium.launch();const errs=[];
for(const [name,vp] of [['phone',{width:375,height:800}],['desktop',{width:1280,height:900}]]){
 const c=await b.newContext({viewport:vp,acceptDownloads:true});const p=await c.newPage();p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});p.on('pageerror',e=>errs.push(String(e)));
 let dialogs=0;p.on('dialog',d=>{dialogs++;d.accept()});
 await p.goto('file://'+path.resolve(__dirname,'../index.html'));
 const tabs=async(t)=>{await p.click('#tabs [data-t='+t+']')};
 const ov=async(l)=>{const o=await p.evaluate(()=>document.documentElement.scrollWidth-document.documentElement.clientWidth);assert(o<=1,name+' overflow on '+l+': '+o)};
 const bad=async(l)=>{const t=await p.evaluate(()=>document.body.innerText);assert(!/undefined|NaN|Infinity|\[object/.test(t),'bad text on '+l+': '+(t.match(/.{0,20}(undefined|NaN|Infinity|\[object).{0,20}/)||[''])[0])};
 const rev=p.locator('#i_rev');
 await ov('cmp');await bad('cmp');
 let v=await p.innerText('#verdict');assert(/Cheapest: Platform C \(example\) - Own payments \(example\) at \$97\.00 a month \(6\.5% of revenue\)\. The most expensive costs \$227\.00/.test(v),'verdict: '+v);
 let ct=await p.innerText('#cmpTbl');assert(/Platform A \(example\) - Starter \(example\)\s+\$39\.00\s+\$112\.50\s+\$48\.00\s+\$199\.50\s+13\.3%\s+\$1300\.50\s+\$2394\.00/.test(ct),'table: '+ct);assert.strictEqual(await p.locator('#cmpTbl tr.best').count(),1);
 let rt=await p.innerText('#rangeTbl');assert(/\$0 to \$120\s+Platform A \(example\) - Starter/.test(rt)&&/\$120 to \$140\s+Platform B \(example\) - Mover/.test(rt)&&/\$140 and above\s+Platform C \(example\) - Own payments/.test(rt),'ranges: '+rt);
 let xt=await p.innerText('#xTbl');assert(/\$1066\.67/.test(xt),'crossover 1066.67: '+xt);
 // typing revenue digit by digit
 await rev.fill('');await rev.pressSequentially('100');assert.strictEqual(await rev.inputValue(),'100','revenue typed');v=await p.innerText('#verdict');assert(/Cheapest: Platform A \(example\) - Starter \(example\) at \$49\.70/.test(v),'rev 100: '+v);
 await rev.fill('');await rev.pressSequentially('5000');v=await p.innerText('#verdict');assert(/Platform C \(example\) - Own payments \(example\) at \$209\.00/.test(v),'rev 5000: '+v);
 await p.evaluate(()=>{const r=document.getElementById('i_range');r.value='20000';r.dispatchEvent(new Event('input',{bubbles:true}))});assert.strictEqual(await rev.inputValue(),'20000','slider updates number');assert(/\$20,000 a month/.test(await p.innerText('#cmpTitle')));
 await rev.fill('1500');
 // average price and months typing
 const avg=p.locator('#i_avg');await avg.fill('');await avg.pressSequentially('50');assert.strictEqual(await avg.inputValue(),'50');ct=await p.innerText('#cmpTbl');assert(/\$199\.50|\$259\.50|\$/.test(ct));assert(/Platform A \(example\) - Starter \(example\)\s+\$39\.00\s+\$112\.50\s+\$48\.00\s+\$199\.50/.test(ct)===false,'avg price changes processing: '+ct);await avg.fill('100');
 const mo=p.locator('#i_months');await mo.fill('');await mo.pressSequentially('6');assert(/Over 6 months/.test(await p.innerText('#cmpTbl')));await mo.fill('12');
 // annual billing
 await p.selectOption('#i_bill','annual');await rev.fill('');await rev.pressSequentially('100');v=await p.innerText('#verdict');assert(/Starter \(example\) at \$39\.70/.test(v),'annual: '+v);assert(/annual billing/.test(await p.innerText('#cmpTitle')));await p.selectOption('#i_bill','monthly');await rev.fill('1500');
 // levels
 const lv=p.locator('#i_levels');await lv.fill('');await lv.pressSequentially('300, 3000');assert.strictEqual(await lv.inputValue(),'300, 3000');const lt=await p.innerText('#lvlTbl');assert.strictEqual(await p.locator('#lvlTbl tr').count(),3,'levels rows');assert(/\$300\s/.test(lt)&&/\$3,000\s/.test(lt),'levels: '+lt);
 // platforms tab typing
 await tabs('plat');await ov('plat');
 const fee=p.locator('[data-pl][data-k=fee]').nth(0);await fee.fill('');await fee.pressSequentially('45');assert.strictEqual(await fee.inputValue(),'45','fee typed');
 await tabs('cmp');ct=await p.innerText('#cmpTbl');assert(/Starter \(example\)\s+\$45\.00/.test(ct),'fee 45 applied: '+ct);
 await tabs('plat');await fee.fill('39');
 const nmI=p.locator('[data-pl][data-k=name]').nth(0);await nmI.fill('');await nmI.pressSequentially('My platform');assert.strictEqual(await nmI.inputValue(),'My platform');await nmI.fill('Platform A (example)');
 for(let i=0;i<3;i++)await p.click('#addPl');assert.strictEqual(await p.locator('#plTbl tr').count(),9,'8 plans + header');const before=dialogs;await p.click('#addPl');assert.strictEqual(dialogs,before+1,'limit alert');assert.strictEqual(await p.locator('#plTbl tr').count(),9);
 await tabs('cmp');await bad('blank plans');
 await tabs('plat');for(let i=0;i<3;i++)await p.locator('[data-dpl]').last().click();assert.strictEqual(await p.locator('#plTbl tr').count(),6);
 // decision sheet and print
 await tabs('sheet');await ov('sheet');const sh=await p.innerText('#sheet');assert(/Expected sales: \$1,500 a month, average price \$100\.00, monthly billing, costed over 12 months/.test(sh)&&/Cheapest plan by monthly revenue/.test(sh)&&/\$0 to \$120: Platform A/.test(sh),'sheet: '+sh);
 await p.emulateMedia({media:'print'});const v2=await p.evaluate(()=>({hdr:getComputedStyle(document.querySelector('header.top')).display,card:getComputedStyle(document.getElementById('sheetCard')).display,btn:getComputedStyle(document.getElementById('printSheet').closest('.card')).display}));assert.strictEqual(v2.hdr,'none');assert.strictEqual(v2.btn,'none');assert.notStrictEqual(v2.card,'none');await p.emulateMedia({media:'screen'});
 // csv, persistence, sample removal
 await tabs('plat');const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#expcsv')]);const csv=fs.readFileSync(await dl.path(),'utf8');assert(/^platform,plan,monthly_fee/.test(csv)&&csv.split('\n').length===6,'csv rows '+csv.split('\n').length);
 await p.reload();assert.strictEqual(await p.inputValue('#i_rev'),'1500','persisted');
 await tabs('help');await ov('help');await tabs('plat');await p.click('#clearSample');await tabs('cmp');await bad('empty');assert(/Add plans first/.test(await p.innerText('#verdict')));await ov('empty');await tabs('sheet');await bad('empty sheet');
 await p.screenshot({path:path.resolve(__dirname,'shot-'+name+'.png'),fullPage:true});
 console.log('ok',name);await c.close();}
await b.close();assert.deepStrictEqual(errs,[],'console errors: '+errs.join('|'));console.log('browser tests passed');})().catch(e=>{console.error(e);process.exit(1)});
