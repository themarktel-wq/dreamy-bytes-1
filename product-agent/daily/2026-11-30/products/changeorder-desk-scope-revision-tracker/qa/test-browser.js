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
 await ov('proj');await bad('proj');
 let k=await p.innerText('#sumKpi');assert(/Revision rounds used\s*3 of 2/.test(k)&&/Extra work logged\s*\$860\.00/.test(k)&&/Not yet quoted\s*\$860\.00/.test(k)&&/Contract\s*\$4500\.00/.test(k),'kpi: '+k);
 // requests
 await tabs('req');await ov('req');await bad('req');
 let rt=await p.innerText('#reqTbl');assert(/in scope/.test(rt)&&/\$200\.00/.test(rt)&&/\$480\.00/.test(rt)&&/\$180\.00/.test(rt)&&/revision #3/.test(rt),'req table: '+rt);
 // preview
 await p.selectOption('#r_type','revision');assert(/Included rounds are used up: this revision would cost/.test(await p.innerText('#r_prev')),'preview '+await p.innerText('#r_prev'));
 await p.selectOption('#r_type','extra');await p.fill('#r_hours','2');assert(/Extra work: \$160\.00/.test(await p.innerText('#r_prev')));
 await p.fill('#r_by','Dana');await p.locator('#r_desc').pressSequentially('Add a gallery page');assert.strictEqual(await p.inputValue('#r_desc'),'Add a gallery page');await p.click('#addReq');
 assert(/Add a gallery page/.test(await p.innerText('#reqTbl'))&&/\$160\.00/.test(await p.innerText('#reqTbl')),'new request');
 // tick the three originals + gallery, create CO
 const ticks=p.locator('[data-tick]');assert.strictEqual(await ticks.count(),4,'4 tickable');for(let i=0;i<4;i++)await ticks.nth(i).check();
 await p.click('#makeCo');
 let doc=await p.innerText('#coDoc');assert(/CO-1/.test(doc)&&/\$1020\.00/.test(doc)&&/\$5520\.00/.test(doc)&&/Client approval/.test(doc),'doc: '+doc);await ov('co');await bad('co');
 // note typing keeps focus; approve
 await p.locator('[data-c=note]').pressSequentially('Thanks for the quick decision');assert.strictEqual(await p.inputValue('[data-c=note]'),'Thanks for the quick decision','note typed');assert(/Thanks for the quick decision/.test(await p.innerText('#coDoc')));
 await p.locator('[data-c=days]').fill('');await p.locator('[data-c=days]').pressSequentially('12');assert.strictEqual(await p.inputValue('[data-c=days]'),'12');assert(/12 day/.test(await p.innerText('#coDoc')));
 await p.selectOption('[data-c=status]','approved');await p.locator('[data-c=approvedBy]').pressSequentially('Dana Cole');assert.strictEqual(await p.inputValue('[data-c=approvedBy]'),'Dana Cole');assert(/Approved by Dana Cole/.test(await p.innerText('#coDoc')));
 // print check
 await p.emulateMedia({media:'print'});const v=await p.evaluate(()=>({doc:getComputedStyle(document.getElementById('coDoc')).display,hdr:getComputedStyle(document.querySelector('header.top')).display,ed:getComputedStyle(document.getElementById('coEdit')).display}));assert.strictEqual(v.hdr,'none');assert.strictEqual(v.ed,'none');assert.notStrictEqual(v.doc,'none');await p.emulateMedia({media:'screen'});
 // summary reflects approval, then billed
 await tabs('proj');k=await p.innerText('#sumKpi');assert(/Approved changes\s*\$1020\.00/.test(k)&&/Not yet quoted\s*\$0\.00/.test(k)&&/Approved, not billed\s*\$1020\.00/.test(k)&&/Contract if approved\s*\$5520\.00/.test(k),'kpi2: '+k);
 await tabs('co');await p.selectOption('[data-c=billed]','1');await tabs('proj');k=await p.innerText('#sumKpi');assert(/Approved, not billed\s*\$0\.00/.test(k),'billed '+k);
 // typing in project fields keeps focus
 await p.locator('[data-p=name]').fill('');await p.locator('[data-p=name]').pressSequentially('Site v2');assert.strictEqual(await p.inputValue('[data-p=name]'),'Site v2');
 await p.locator('[data-p=rate]').fill('');await p.locator('[data-p=rate]').pressSequentially('100');assert.strictEqual(await p.inputValue('[data-p=rate]'),'100');
 await p.locator('[data-p=scope]').pressSequentially('Extra line');assert(/Extra line/.test(await p.inputValue('[data-p=scope]')));
 // csv
 await tabs('set');await ov('set');const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#expcsv')]);const csv=fs.readFileSync(await dl.path(),'utf8');assert(/^project,client,date/.test(csv)&&/CO-1,approved/.test(csv),'csv');
 await tabs('help');await ov('help');
 // persistence + sample removal + new project
 await p.reload();await tabs('co');assert(/CO-1/.test(await p.innerText('#coTbl')),'persisted');
 await tabs('proj');await p.click('#clearSample');assert(!/\(sample\)/.test(await p.innerText('#t-proj')),'sample removed');
 await p.fill('#n_name','Fresh');await p.fill('#n_client','Acme');await p.fill('#n_amount','2000');await p.fill('#n_rate','60');await p.click('#addProj');k=await p.innerText('#sumKpi');assert(/Contract\s*\$2000\.00/.test(k),'new project '+k);
 await bad('end');await ov('end');
 await p.screenshot({path:path.resolve(__dirname,'shot-'+name+'.png'),fullPage:true});
 console.log('ok',name);await c.close();}
await b.close();assert.deepStrictEqual(errs,[],'console errors: '+errs.join('|'));console.log('browser tests passed');})().catch(e=>{console.error(e);process.exit(1)});
