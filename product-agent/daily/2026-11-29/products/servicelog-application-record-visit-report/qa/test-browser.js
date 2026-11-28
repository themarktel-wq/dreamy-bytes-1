const {chromium}=require('playwright');const path=require('path');const assert=require('assert');const fs=require('fs');
(async()=>{const b=await chromium.launch();const errs=[];
for(const [name,vp] of [['phone',{width:375,height:800}],['desktop',{width:1280,height:900}]]){
 const c=await b.newContext({viewport:vp,acceptDownloads:true});const p=await c.newPage();p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});p.on('pageerror',e=>errs.push(String(e)));
 p.on('dialog',d=>d.accept());
 await p.goto('file://'+path.resolve(__dirname,'../index.html'));
 const tabs=async(t)=>{await p.click('[data-t='+t+']')};
 const ov=async(l)=>{const o=await p.evaluate(()=>document.documentElement.scrollWidth-document.documentElement.clientWidth);assert(o<=1,name+' overflow on '+l+': '+o)};
 const bad=async(l)=>{const t=await p.evaluate(()=>document.body.innerText);assert(!/undefined|NaN|\[object/.test(t),'bad text on '+l+': '+(t.match(/.{0,20}(undefined|NaN|\[object).{0,20}/)||[''])[0])};
 await ov('visit');await bad('visit');
 // saving an empty form lists what is missing
 await p.click('#saveVisit');let msg=await p.innerText('#v_msg');assert(/Not saved/.test(msg)&&/Technician/.test(msg)&&/Product 1|At least one product/.test(msg),'missing msg: '+msg);
 // fill in a valid visit
 await p.fill('#v_tech','Pat Tech');await p.fill('#v_pests','Wasps');await p.fill('#v_areas','Garage eaves');
 await p.fill('[data-p="name"][data-i="0"]','Test spray');await p.fill('[data-p="epa"][data-i="0"]','FAKE-0000-9');await p.fill('[data-p="qty"][data-i="0"]','3');await p.selectOption('[data-p="unit"][data-i="0"]','oz');
 await p.click('#addProd');await p.fill('[data-p="name"][data-i="1"]','Test dust');await p.fill('[data-p="epa"][data-i="1"]','FAKE-0000-8');await p.fill('[data-p="qty"][data-i="1"]','1.5');await p.selectOption('[data-p="unit"][data-i="1"]','lb');
 await p.fill('#v_notes','Nest removed, re-check in 2 weeks');await p.fill('#v_next','2026-12-20');
 await p.click('#saveVisit');msg=await p.innerText('#v_msg');assert(/Saved/.test(msg),'saved: '+msg);
 // history + search
 await tabs('history');await ov('history');await bad('history');
 let h=await p.innerText('#hTbl');assert(/Wasps/.test(h)&&/Test spray \(FAKE-0000-9\)/.test(h)&&/Test dust/.test(h),'history row: '+h);
 await p.fill('#h_q','fake-0000-8');let rows=await p.$$('#hTbl tr');assert.strictEqual(rows.length,2,'EPA search finds one visit');
 await p.fill('#h_q','nothing matches');assert(/No visits found/.test(await p.innerText('#hTbl')));await p.fill('#h_q','wasps');
 // report
 await p.click('#hTbl [data-rep]');await ov('report');const rep=await p.innerText('#report');assert(/Service report/.test(rep)&&/Pat Tech/.test(rep)&&/Wasps/.test(rep)&&/FAKE-0000-9/.test(rep)&&/3 oz/.test(rep)&&/1\.5 lb/.test(rep)&&/Nest removed/.test(rep)&&/2026-12-20/.test(rep)&&/Technician signature/.test(rep),'report: '+rep);
 await p.emulateMedia({media:'print'});const v=await p.evaluate(()=>({doc:getComputedStyle(document.getElementById('report')).display,hdr:getComputedStyle(document.querySelector('header.top')).display,tbl:getComputedStyle(document.getElementById('hTbl').closest('.card')).display}));assert.strictEqual(v.hdr,'none');assert.strictEqual(v.tbl,'none');assert.notStrictEqual(v.doc,'none');await p.emulateMedia({media:'screen'});
 // settings: business name, required fields: make "Areas treated" required and add extra required field
 await tabs('settings');await ov('settings');await bad('settings');await p.fill('#s_biz','Green Shield Pest');await p.check('[data-req="areas"]');await p.click('#addExtra');await p.fill('[data-en="0"]','Applicator licence no.');await p.check('[data-er="0"]');
 await tabs('visit');assert(/Applicator licence no\. \*/.test(await p.innerText('#extraBox')),'extra field input shown as required');
 await p.fill('#v_tech','Pat');await p.fill('[data-p="name"][data-i="0"]','X');await p.fill('[data-p="epa"][data-i="0"]','Y');await p.fill('[data-p="qty"][data-i="0"]','1');await p.click('#saveVisit');msg=await p.innerText('#v_msg');assert(/Areas treated/.test(msg)&&/Applicator licence no\./.test(msg),'new required fields enforced: '+msg);
 await p.fill('#v_areas','Yard');await p.fill('[data-ex]','LIC-77');await p.click('#saveVisit');assert(/Saved/.test(await p.innerText('#v_msg')),'saved with extra field');
 // add customer
 await tabs('cust');await ov('cust');await p.fill('#c_name','Test Customer');await p.fill('#c_addr','1 Test Road');await p.click('#addCust');assert(/Test Customer/.test(await p.innerText('#cTbl')));
 // csv
 await tabs('history');const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#expcsv')]);const csv=fs.readFileSync(await dl.path(),'utf8');assert(/^date,customer,address,technician,target_pests,areas_treated,product,epa_reg_no,quantity,unit,Applicator licence no\./.test(csv)&&/FAKE-0000-9/.test(csv)&&/LIC-77/.test(csv),'csv: '+csv.slice(0,300));
 // logo upload
 const png=Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==','base64');fs.writeFileSync(path.resolve(__dirname,'tmp-logo.png'),png);
 await tabs('settings');await p.setInputFiles('#logoFile',path.resolve(__dirname,'tmp-logo.png'));await p.waitForTimeout(400);assert(await p.isVisible('#logoPrev'),'logo preview');fs.unlinkSync(path.resolve(__dirname,'tmp-logo.png'));
 // persistence + sample removal
 await p.reload();await tabs('history');assert(/Wasps/.test(await p.innerText('#hTbl')),'persist');
 await p.click('#clearSample');assert(!/\(sample\)/.test(await p.innerText('#hTbl')));await bad('end');await ov('end');
 await p.screenshot({path:path.resolve(__dirname,'shot-'+name+'.png'),fullPage:true});
 console.log('ok',name);await c.close();}
await b.close();assert.deepStrictEqual(errs,[],'console errors: '+errs.join('|'));console.log('browser tests passed');})().catch(e=>{console.error(e);process.exit(1)});
