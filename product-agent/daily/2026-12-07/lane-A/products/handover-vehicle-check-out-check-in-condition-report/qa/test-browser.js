const {chromium}=require('playwright');const path=require('path');const assert=require('assert');const fs=require('fs');const os=require('os');
(async()=>{const b=await chromium.launch();const errs=[];
for(const [name,vp] of [['phone',{width:375,height:800}],['desktop',{width:1280,height:900}]]){
 const c=await b.newContext({viewport:vp,acceptDownloads:true});const p=await c.newPage();p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});p.on('pageerror',e=>errs.push(String(e)));p.on('dialog',d=>d.accept());
 await p.clock.install({time:new Date('2026-07-03T10:00:00')});await p.goto('file://'+path.resolve(__dirname,'../index.html'));
 const tabs=t=>p.click('#tabs [data-t='+t+']');
 const ov=async l=>{const o=await p.evaluate(()=>document.documentElement.scrollWidth-document.documentElement.clientWidth);assert(o<=1,name+' overflow on '+l+': '+o)};
 const bad=async l=>{const t=await p.evaluate(()=>document.body.innerText);assert(!/undefined|NaN|Infinity|\[object/.test(t),'bad text on '+l+': '+(t.match(/.{0,20}(undefined|NaN|Infinity|\[object).{0,20}/)||[''])[0])};
 const typeIn=async(sel,v)=>{const e=p.locator(sel);await e.fill('');await e.pressSequentially(String(v));assert.strictEqual(await e.inputValue(),String(v),'typed '+sel);assert.notStrictEqual(await p.evaluate(()=>document.activeElement.tagName),'BODY','focus kept in '+sel)};
 const tap=async(sel,fx,fy)=>{await p.locator(sel).scrollIntoViewIfNeeded();const bb=await p.locator(sel).boundingBox();await p.mouse.click(bb.x+bb.width*fx,bb.y+bb.height*fy)};
 await ov('rentals');await bad('rentals');assert(/SAMPLE-1[\s\S]*Pat Example/.test(await p.innerText('#rentTbl')),'sample rental listed');
 // sample rental: 3 days, 700 km, 200 free/day -> 100 extra x 0.25; fuel 8->5 = 3 x 5
 await p.click('[data-open=r1]');await ov('record');await bad('record');let k=await p.innerText('#chKpi');
 assert(/Rental days\s*3/.test(k)&&/Distance \(km\)\s*700/.test(k)&&/Extra distance\s*100/.test(k)&&/Mileage charge\s*\$25\.00/.test(k)&&/Fuel \(missing eighths\)\s*3/.test(k)&&/Fuel charge\s*\$15\.00/.test(k)&&/Total \(mileage \+ fuel\)\s*\$40\.00/.test(k)&&/New damage marks\s*1/.test(k),'sample charges: '+k);
 assert(/Not returned: Child seat/.test(await p.innerText('#chNote')),'missing accessory');let rp=await p.innerText('#report');assert(/NEW/.test(rp)&&/Same as check-out #1/.test(rp)&&/VIN|SAMPLEVIN00000001/.test(rp)&&/\$40\.00/.test(rp),'report content');
 // policy typing: raise free distance to 250 -> extra 0
 await tabs('pol');await ov('policy');await typeIn('#p_allow','250');await tabs('rec');k=await p.innerText('#chKpi');assert(/Extra distance\s*0/.test(k)&&/Mileage charge\s*\$0\.00/.test(k),'allowance 250: '+k);
 await tabs('pol');await typeIn('#p_allow','200');await p.selectOption('#p_fpol','full');await tabs('rec');k=await p.innerText('#chKpi');assert(/Fuel \(missing eighths\)\s*3/.test(k),'full-to-full 8-5: '+k);await tabs('pol');await p.selectOption('#p_fpol','same');
 // new rental through the interface
 await tabs('rent');await p.selectOption('[data-n=vehicle]',{label:'SAMPLE-2 - SUV (SAMPLE)'});await p.locator('[data-n=renter]').pressSequentially('Test Renter');await p.locator('[data-n=licence]').pressSequentially('LIC-1');await p.fill('[data-n=outDate]','2026-07-03');await p.fill('[data-n=inDate]','2026-07-06');
 assert.strictEqual(await p.inputValue('[data-n=renter]'),'Test Renter','typing kept');await p.click('#addRental');assert(/SAMPLE-2/.test(await p.innerText('#recHead')),'new rental opened');
 await typeIn('[data-phase=out] [data-f=odo]','1000');await p.selectOption('[data-phase=out] [data-f=fuel]','8');await p.selectOption('[data-phase=out] [data-f=clean]','Clean');
 await p.selectOption('#recBody [data-phase=out] #md_type','Scratch').catch(()=>{});
 // marks: out front + left; type and note drafts
 await p.locator('#md_type').first().selectOption('Scratch');await p.locator('#md_note').first().pressSequentially('bumper');await tap('[data-phase=out] svg[data-view=front]',.3,.5);await p.locator('#md_type').first().selectOption('Dent');await tap('[data-phase=out] svg[data-view=left]',.6,.5);
 assert.strictEqual(await p.locator('[data-phase=out] .mk').count(),2,'two out marks');assert(/#1[\s\S]*Front[\s\S]*#2[\s\S]*Left side/.test(await p.innerText('#ml-out')),'mark list: '+await p.innerText('#ml-out'));assert.strictEqual(await p.locator('[data-phase=out] [data-mk$="|1"][data-f=note]').inputValue(),'bumper','note saved with the mark');
 const mnote=p.locator('[data-phase=out] [data-mk$="|2"][data-f=note]');await mnote.fill('');await mnote.pressSequentially('left door');assert.strictEqual(await mnote.inputValue(),'left door','mark note typing keeps focus');
 await p.locator('[data-phase=out] [data-acc]').first().check();
 // check-in
 await typeIn('[data-phase=in] [data-f=odo]','1650');await p.selectOption('[data-phase=in] [data-f=fuel]','5');
 k=await p.innerText('#chKpi');assert(/Rental days\s*3/.test(k)&&/Distance \(km\)\s*650/.test(k)&&/Extra distance\s*50/.test(k)&&/Mileage charge\s*\$12\.50/.test(k)&&/Fuel charge\s*\$15\.00/.test(k)&&/Total \(mileage \+ fuel\)\s*\$27\.50/.test(k)&&/New damage marks\s*0/.test(k),'new rental charges: '+k);
 await p.locator('#md_type').nth(1).selectOption('Scratch');await tap('[data-phase=in] svg[data-view=front]',.32,.52);
 assert(/Same as check-out #1/.test(await p.locator('[data-phase=in] .mk select[data-f=ref]').first().evaluate(s=>s.options[s.selectedIndex].text)),'auto-linked to the check-out mark');assert(/New damage marks\s*0/.test(await p.innerText('#chKpi')),'known damage is not new');
 await tap('[data-phase=in] svg[data-view=right]',.5,.4);assert(/New damage marks\s*1/.test(await p.innerText('#chKpi')),'new damage counted: '+await p.innerText('#chKpi'));
 await p.locator('[data-phase=in] .mk select[data-f=ref]').first().selectOption('');assert(/New damage marks\s*2/.test(await p.innerText('#chKpi')),'unlinking makes it new');
 await p.locator('[data-phase=in] .mk select[data-f=ref]').first().selectOption({index:2});assert(/New damage marks\s*1/.test(await p.innerText('#chKpi')),'linking to check-out #2 clears it');
 await p.locator('[data-phase=out] [data-delmk$="|2"]').click();assert(/New damage marks\s*2/.test(await p.innerText('#chKpi')),'deleting the check-out mark unlinks the check-in mark');
 // odometer warning
 await typeIn('[data-phase=in] [data-f=odo]','900');assert(/check-in odometer is lower/.test(await p.innerText('#chNote')),'odometer warning');await typeIn('[data-phase=in] [data-f=odo]','1650');
 // signatures
 const cv=p.locator('canvas[data-sig="out|sigStaff"]');await cv.scrollIntoViewIfNeeded();const bb=await cv.boundingBox();await p.mouse.move(bb.x+20,bb.y+30);await p.mouse.down();await p.mouse.move(bb.x+80,bb.y+70,{steps:5});await p.mouse.move(bb.x+140,bb.y+30,{steps:5});await p.mouse.up();
 assert(/<img class="sigimg"/.test(await p.innerHTML('#report')),'signature in the report');await p.locator('[data-clr="out|sigStaff"]').click();assert(!/<img class="sigimg"/.test(await p.innerHTML('#report')),'signature cleared');
 await p.locator('#recHead [data-r=renter]').fill('');await p.locator('#recHead [data-r=renter]').pressSequentially('Renamed Renter');assert.strictEqual(await p.inputValue('#recHead [data-r=renter]'),'Renamed Renter','renter typing keeps focus');assert(/Renamed Renter/.test(await p.innerText('#report')),'report follows the header');
 await p.click('#nowIn');assert(/^2026-07-03T10:00/.test(await p.inputValue('[data-phase=in] [data-f=time]')),'now button fills the time');
 await ov('record2');await bad('record2');
 // print
 await p.emulateMedia({media:'print'});assert.strictEqual(await p.evaluate(()=>getComputedStyle(document.querySelector('header.top')).display),'none');assert.strictEqual(await p.evaluate(()=>getComputedStyle(document.getElementById('recHead')).display),'none','form cards hidden in print');assert.notStrictEqual(await p.evaluate(()=>getComputedStyle(document.getElementById('report')).display),'none','report shown in print');await p.emulateMedia({media:'screen'});
 // vehicles and accessories
 await tabs('veh');await ov('veh');await p.fill('#v_plate','NEW-9');await p.fill('#v_model','Van');await p.click('#addVeh');assert(/NEW-9/.test(await p.innerText('#vehTbl')));await p.locator('#vehTbl tr',{hasText:'NEW-9'}).locator('[data-delv]').click();assert(!/NEW-9/.test(await p.innerText('#vehTbl')));
 await tabs('pol');await p.fill('#a_new','Roof box');await p.click('#addAcc');assert(/Roof box/.test(await p.evaluate(()=>[...document.querySelectorAll('#accTbl input')].map(i=>i.value).join('|'))),'accessory added');
 // data
 await tabs('data');const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#expcsv')]);const fp=path.join(os.tmpdir(),'ho-'+name+'.csv');await dl.saveAs(fp);const csv=fs.readFileSync(fp,'utf8');assert(/^plate,renter/.test(csv)&&/SAMPLE-2,Renamed Renter,LIC-1,2026-07-03,2026-07-06,1000,1650,650,8,5,12\.5,15,2/.test(csv),'csv: '+csv);
 const [dj]=await Promise.all([p.waitForEvent('download'),p.click('#expjson')]);const jp=path.join(os.tmpdir(),'ho-'+name+'.json');await dj.saveAs(jp);const js=JSON.parse(fs.readFileSync(jp,'utf8'));assert(js.rentals.length===2&&js.rentals[1].out.marks.length===1,'json backup');
 await p.reload();await tabs('rent');assert(/Renamed Renter/.test(await p.innerText('#rentTbl')),'persisted after reload');
 await p.locator('#rentTbl tr',{hasText:'Renamed Renter'}).locator('[data-delr]').click();assert(!/Renamed Renter/.test(await p.innerText('#rentTbl')),'rental deleted');
 await tabs('data');await p.setInputFiles('#impjson',jp);await p.waitForFunction(()=>/Backup restored/.test(document.getElementById('d_msg').innerText));await tabs('rent');assert(/Renamed Renter/.test(await p.innerText('#rentTbl')),'restored');
 fs.writeFileSync(jp+'.bad','{"x":1}');await tabs('data');await p.setInputFiles('#impjson',jp+'.bad');await p.waitForFunction(()=>/not a Handover backup/.test(document.getElementById('d_msg').innerText));
 await tabs('data');await p.click('#clearSample');await tabs('rent');assert(!/Pat Example/.test(await p.innerText('#rentTbl')),'sample removed');
 for(const t of ['help','rec','veh','pol','data','rent']){await tabs(t);await ov(t);await bad(t);}
 await p.close();
}
assert.deepStrictEqual(errs,[],'console errors: '+errs.join(' | '));
console.log('browser tests passed (375px and 1280px)');await b.close();})().catch(e=>{console.error(e);process.exit(1)});
