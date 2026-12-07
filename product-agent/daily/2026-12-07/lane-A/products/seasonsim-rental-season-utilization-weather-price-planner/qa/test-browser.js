const {chromium}=require('playwright');const path=require('path');const assert=require('assert');const fs=require('fs');const os=require('os');
(async()=>{const b=await chromium.launch();const errs=[];
for(const [name,vp] of [['phone',{width:375,height:800}],['desktop',{width:1280,height:900}]]){
 const c=await b.newContext({viewport:vp,acceptDownloads:true});const p=await c.newPage();p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});p.on('pageerror',e=>errs.push(String(e)));p.on('dialog',d=>d.accept());
 await p.goto('file://'+path.resolve(__dirname,'../index.html'));
 const tabs=t=>p.click('#tabs [data-t='+t+']');
 const ov=async l=>{const o=await p.evaluate(()=>document.documentElement.scrollWidth-document.documentElement.clientWidth);assert(o<=1,name+' overflow on '+l+': '+o)};
 const bad=async l=>{const t=await p.evaluate(()=>document.body.innerText);assert(!/undefined|NaN|Infinity|\[object/.test(t),'bad text on '+l+': '+(t.match(/.{0,20}(undefined|NaN|Infinity|\[object).{0,20}/)||[''])[0])};
 const typeIn=async(sel,v)=>{const e=p.locator(sel);await e.fill('');await e.pressSequentially(String(v));assert.strictEqual(await e.inputValue(),String(v),'typed '+sel);assert.strictEqual(await p.evaluate(()=>document.activeElement.id||document.activeElement.dataset.f),(await e.getAttribute('id'))||(await e.getAttribute('data-f')),'focus kept in '+sel)};
 await ov('res');await bad('res');let k=await p.innerText('#kpi');assert(/Revenue/.test(k)&&/Break-even utilization/.test(k),'kpi: '+k);
 assert(/Kayak \(EXAMPLE\)[\s\S]*Paddleboard \(EXAMPLE\)[\s\S]*Pontoon boat \(EXAMPLE\)[\s\S]*Total/.test(await p.innerText('#typeTbl')),'example types');
 // fleet: reduce to the hand-checked kayak case
 await tabs('fleet');await ov('fleet');await p.locator('#fleetTbl [data-del]').nth(2).click();await p.locator('#fleetTbl [data-del]').nth(1).click();assert.strictEqual(await p.locator('#fleetTbl [data-del]').count(),1,'two types removed');
 await tabs('ass');await ov('ass');
 await typeIn('#u_wd',55);await typeIn('#u_we',55);await typeIn('#u_hol',55);await typeIn('#a_loss',10);await typeIn('#x_h',50);await typeIn('#x_hf',30);await typeIn('#x_d',20);await typeIn('#a_hours',2);await typeIn('#a_staff',80);await typeIn('#a_fm',4);
 await p.fill('#a_hol','');assert(/120 days/.test(await p.innerText('#dayCounts')),'season length');
 await tabs('res');k=await p.innerText('#kpi');assert(/Revenue\s*\$28,215/.test(k)&&/Profit\s*\$13,793/.test(k)&&/Profit margin\s*48\.9%/.test(k)&&/Average utilization \(open days\)\s*55%/.test(k)&&/Break-even utilization\s*26\.3%/.test(k)&&/Days lost to weather\s*12 of 120/.test(k),'hand-checked kpi: '+k);
 let tt=await p.innerText('#typeTbl');assert(/Kayak[\s\S]*10[\s\S]*594[\s\S]*\$48[\s\S]*\$28,215[\s\S]*\$1,782[\s\S]*\$4,000[\s\S]*\$26,433/.test(tt),'type table: '+tt);assert(/28\.6 points above break-even|29\.\d points above break-even|28\.\d points above/.test(await p.innerText('#resNote')),'note: '+await p.innerText('#resNote'));
 // what-if
 await tabs('wi');await ov('wi');const r30=await p.locator('#sensTbl tr').nth(1).innerText(),r50=await p.locator('#sensTbl tr').nth(3).innerText();assert(/^30%\s*\$2,420/.test(r30),'30% / 0% cell is $2,420 (hand-checked): '+r30);assert(/^50%[\s\S]*\$11,390/.test(r50),'50% / 10% cell is $11,390 (hand-checked): '+r50);
 await typeIn('#p_pct',10);let pk=await p.innerText('#priceKpi');assert(/Profit now\s*\$13,793/.test(pk)&&/Change in profit\s*\+\$1,188/.test(pk),'price what-if hourly +10%: '+pk);
 await p.selectOption('#p_tier','day');await typeIn('#p_vol',-20);pk=await p.innerText('#priceKpi');assert(/Change in profit\s*-\$/.test(pk),'rentals drop outweighs: '+pk);
 await p.fill('#p_vol','0');await p.fill('#p_pct','0');
 await tabs('ass');await p.fill('#a_staff','200');await tabs('wi');assert(await p.locator('#sensTbl td.neg').count()>0,'losses shown in red when staff cost is high');await tabs('ass');await p.fill('#a_staff','80');
 // month override
 await tabs('ass');await p.locator('[data-lm="7"]').fill('50');await tabs('res');assert(/Days lost to weather\s*24\.4 of 120/.test(await p.innerText('#kpi')),'july override: '+await p.innerText('#kpi'));await tabs('ass');await p.locator('[data-lm="7"]').fill('');
 // invalid dates
 await p.fill('#a_end','');await tabs('res');assert(/Enter a valid season start and end/.test(await p.innerText('#resNote')),'invalid dates message');await bad('invalid');await tabs('ass');await p.fill('#a_end','2026-09-28');
 // holidays
 await p.fill('#a_hol','2026-07-04, 2026-09-07');assert(/2 holidays/.test(await p.innerText('#dayCounts')),'holidays counted: '+await p.innerText('#dayCounts'));
 // add type + typing in fleet
 await tabs('fleet');await p.click('#addType');const nm=p.locator('#fleetTbl [data-f=name]').last();await nm.fill('');await nm.pressSequentially('SUP board');assert.strictEqual(await nm.inputValue(),'SUP board');assert.strictEqual(await p.evaluate(()=>document.activeElement.dataset.f),'name','focus kept in name');
 const cnt=p.locator('#fleetTbl [data-f=count]').last();await cnt.fill('');await cnt.pressSequentially('12');assert.strictEqual(await cnt.inputValue(),'12');const hr=p.locator('#fleetTbl [data-f=hourly]').last();await hr.fill('');await hr.pressSequentially('25');assert.strictEqual(await hr.inputValue(),'25');
 await tabs('res');assert(/SUP board[\s\S]*12/.test(await p.innerText('#typeTbl')),'new type in results');await bad('res2');
 // data
 await tabs('data');await ov('data');const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#expcsv')]);const fp=path.join(os.tmpdir(),'ss-'+name+'.csv');await dl.saveAs(fp);const csv=fs.readFileSync(fp,'utf8');assert(/^craft_type,count/.test(csv)&&/Kayak \(EXAMPLE\),10,/.test(csv)&&/\nprofit,/.test(csv),'csv: '+csv.slice(0,200));
 const [dj]=await Promise.all([p.waitForEvent('download'),p.click('#expjson')]);const jp=path.join(os.tmpdir(),'ss-'+name+'.json');await dj.saveAs(jp);const js=JSON.parse(fs.readFileSync(jp,'utf8'));assert(js.types.length===2&&js.util.wd===55,'json backup');
 await p.reload();await tabs('fleet');assert(/SUP board/.test(await p.evaluate(()=>[...document.querySelectorAll('#fleetTbl input')].map(i=>i.value).join('|'))),'persisted after reload');
 await tabs('data');await p.click('#resetEx');await tabs('res');assert(/Pontoon boat \(EXAMPLE\)/.test(await p.innerText('#typeTbl')),'reset to example');
 await tabs('data');await p.setInputFiles('#impjson',jp);await p.waitForFunction(()=>/Backup restored/.test(document.getElementById('d_msg').innerText));await tabs('res');assert(/SUP board/.test(await p.innerText('#typeTbl'))&&!/Pontoon/.test(await p.innerText('#typeTbl')),'restored backup');
 fs.writeFileSync(jp+'.bad','{"x":1}');await tabs('data');await p.setInputFiles('#impjson',jp+'.bad');await p.waitForFunction(()=>/not a SeasonSim backup/.test(document.getElementById('d_msg').innerText));
 await p.emulateMedia({media:'print'});assert.strictEqual(await p.evaluate(()=>getComputedStyle(document.querySelector('header.top')).display),'none','header hidden in print');await p.emulateMedia({media:'screen'});
 for(const t of ['help','res','fleet','ass','wi']){await tabs(t);await ov(t);await bad(t);}
 await p.close();
}
assert.deepStrictEqual(errs,[],'console errors: '+errs.join(' | '));
console.log('browser tests passed (375px and 1280px)');await b.close();})().catch(e=>{console.error(e);process.exit(1)});
