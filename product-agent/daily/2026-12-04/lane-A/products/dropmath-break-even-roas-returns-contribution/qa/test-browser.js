const {chromium}=require('playwright');const path=require('path');const assert=require('assert');const fs=require('fs');
(async()=>{const b=await chromium.launch();const errs=[];
for(const [name,vp] of [['phone',{width:375,height:800}],['desktop',{width:1280,height:900}]]){
 const c=await b.newContext({viewport:vp,acceptDownloads:true});const p=await c.newPage();p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});p.on('pageerror',e=>errs.push(String(e)));
 p.on('dialog',d=>d.accept());
 await p.goto('file://'+path.resolve(__dirname,'../index.html'));
 const tabs=async(t)=>{await p.click('#tabs [data-t='+t+']')};
 const ov=async(l)=>{const o=await p.evaluate(()=>document.documentElement.scrollWidth-document.documentElement.clientWidth);assert(o<=1,name+' overflow on '+l+': '+o)};
 const bad=async(l)=>{const t=await p.evaluate(()=>document.body.innerText);assert(!/undefined|NaN|Infinity|\[object/.test(t),'bad text on '+l+': '+(t.match(/.{0,20}(undefined|NaN|Infinity|\[object).{0,20}/)||[''])[0])};
 const res=()=>p.innerText('#result');const pe=k=>p.locator('[data-p='+k+']');
 await ov('prod');await bad('prod');
 let r=await res();
 assert(/Break-even ROAS 2\.02x \(target 2\.52x with a 25% buffer\)/.test(r)&&/Contribution per sale before ads: \$19\.84 \(49\.6% of the price\)\. Break-even CPA: \$19\.84/.test(r)&&/Fees per order\s*\$1\.46/.test(r)&&/Loss per return\s*\$17\.00/.test(r)&&/Simple model: \$19\.84 per sale\. Full-refund model: \$17\.04 per sale/.test(r),'plan example: '+r);
 assert(/At your ROAS of 2\.50x: profit per sale \$3\.84, so \$384\.00 per 100 sales/.test(r),'roas line: '+r);
 let rt=await p.innerText('#rtTbl');assert(/0%\s+\$21\.54/.test(rt)&&/20%\s+\$18\.14/.test(rt)&&/40%\s+\$14\.74/.test(rt),'rate table: '+rt);
 // typing digit by digit
 await pe('price').fill('');await pe('price').pressSequentially('50');assert.strictEqual(await pe('price').inputValue(),'50');r=await res();assert(/\$29\.55/.test(r),'price 50: '+r);
 await pe('ret').fill('');await pe('ret').pressSequentially('20');assert.strictEqual(await pe('ret').inputValue(),'20');r=await res();assert(/\$27\.85/.test(r),'return 20: '+r);
 await pe('price').fill('40');await pe('ret').fill('10');
 await pe('reserve').pressSequentially('3');r=await res();assert(/Contribution per sale before ads: \$18\.64/.test(r),'reserve 3%: '+r);await pe('reserve').fill('');
 await pe('roas').fill('');await pe('roas').pressSequentially('1.5');r=await res();assert(/profit per sale -\$6\.83/.test(r)&&/This loses money/.test(r),'low roas: '+r);await pe('roas').fill('2.5');
 // other products
 await p.selectOption('#p_sel',{label:'LED desk lamp (SAMPLE)'});r=await res();assert(/Contribution per sale before ads: \$20\.42 \(37\.1% of the price\)/.test(r)&&/Loss per return\s*\$24\.60/.test(r),'lamp: '+r);
 await p.selectOption('#p_sel',{label:'Phone holder, COD (SAMPLE)'});r=await res();assert(/Break-even ROAS 3\.25x/.test(r)&&/\$7\.70/.test(r)&&/profit per sale -\$0\.63/.test(r)&&/This loses money/.test(r),'cod: '+r);assert(!/Loss per return/.test(r),'no return loss for COD');assert.strictEqual(await pe('rto').inputValue(),'30');assert.strictEqual(await p.locator('[data-p=ret]').count(),0,'return fields hidden for COD');
 rt=await p.innerText('#rtTbl');assert(/RTO rate/.test(rt)&&/0%\s+\$14\.60\s+58\.4%/.test(rt)&&/40%\s+\$/.test(rt),'rto table: '+rt);
 const rto=pe('rto');await rto.fill('');await rto.pressSequentially('20');assert.strictEqual(await rto.inputValue(),'20');r=await res();assert(/Contribution per sale before ads: \$10\.00/.test(r),'rto 20: '+r);await rto.fill('30');
 // toggle type
 await p.selectOption('[data-p=cod]','0');assert.strictEqual(await p.locator('[data-p=ret]').count(),1,'return fields back');r=await res();assert(/Loss per return/.test(r));await bad('toggled');await p.selectOption('[data-p=cod]','1');
 // losing product
 await p.click('#addP');const nm=pe('name');await nm.fill('');await nm.pressSequentially('Test item');assert.strictEqual(await nm.inputValue(),'Test item');await bad('blank product');
 await pe('price').pressSequentially('20');await pe('cost').pressSequentially('16');await pe('ship').pressSequentially('5');r=await res();assert(/No ROAS breaks even: contribution is -\$1\.00 per sale/.test(r),'losing: '+r);await bad('losing');
 assert(/Test item/.test(await p.locator('#p_sel option:checked').innerText()));
 // list
 await tabs('list');await ov('list');const lt=await p.innerText('#pTbl');assert(/Posture corrector[\s\S]*Card[\s\S]*\$19\.84[\s\S]*2\.02x[\s\S]*2\.52x/.test(lt)&&/Phone holder[\s\S]*COD[\s\S]*\$7\.70/.test(lt),'list: '+lt);
 await p.locator('#pTbl tr',{hasText:'LED desk lamp'}).locator('[data-open]').click();assert(/\$20\.42/.test(await res()),'open from list');
 // settings
 await tabs('set');await ov('set');await p.selectOption('#s_model','full');await tabs('prod');await p.selectOption('#p_sel',{label:'Posture corrector (SAMPLE)'});r=await res();assert(/Contribution per sale before ads: \$17\.04/.test(r)&&/Break-even ROAS 2\.35x/.test(r),'full model: '+r);
 await tabs('set');await p.selectOption('#s_model','simple');await p.evaluate(()=>{const s=document.getElementById('s_buffer');s.value='30';s.dispatchEvent(new Event('input',{bubbles:true}))});assert.strictEqual((await p.innerText('#bufTxt')).trim(),'30');await tabs('prod');r=await res();assert(/target 2\.62x with a 30% buffer/.test(r),'buffer 30: '+r);
 await tabs('set');const cur=p.locator('#s_cur');await cur.fill('');await cur.pressSequentially('Rs ');await tabs('prod');assert(/Rs 19\.84/.test(await res()),'currency');await tabs('set');await cur.fill('$');
 const ref=p.locator('#s_ref');await ref.fill('');await ref.pressSequentially('my notes');assert.strictEqual(await ref.inputValue(),'my notes');
 // csv, persistence, sample removal
 await tabs('list');const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#expcsv')]);const csv=fs.readFileSync(await dl.path(),'utf8');assert(/^name,mode,price/.test(csv)&&csv.split('\n').length===5,'csv rows '+csv.split('\n').length);
 await p.reload();await tabs('set');assert.strictEqual(await p.inputValue('#s_ref'),'my notes','persisted');assert.strictEqual(await p.inputValue('#s_buffer'),'30');
 await tabs('help');await ov('help');await tabs('prod');await p.click('#clearSample');await bad('after sample removal');await tabs('list');await ov('list2');
 await p.click('[data-open]');await p.click('#delP');await bad('empty');assert(/Add a product/.test(await p.innerText('#editor')));await tabs('list');assert(/No products yet/.test(await p.innerText('#pTbl')));
 await p.screenshot({path:path.resolve(__dirname,'shot-'+name+'.png'),fullPage:true});
 console.log('ok',name);await c.close();}
await b.close();assert.deepStrictEqual(errs,[],'console errors: '+errs.join('|'));console.log('browser tests passed');})().catch(e=>{console.error(e);process.exit(1)});
