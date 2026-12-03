const {chromium}=require('playwright');const path=require('path');const assert=require('assert');const fs=require('fs');
(async()=>{const b=await chromium.launch();const errs=[];
for(const [name,vp] of [['phone',{width:375,height:800}],['desktop',{width:1280,height:900}]]){
 const c=await b.newContext({viewport:vp,acceptDownloads:true});const p=await c.newPage();p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});p.on('pageerror',e=>errs.push(String(e)));
 p.on('dialog',d=>d.accept());
 await p.goto('file://'+path.resolve(__dirname,'../index.html'));
 const tabs=async(t)=>{await p.click('#tabs [data-t='+t+']')};
 const ov=async(l)=>{const o=await p.evaluate(()=>document.documentElement.scrollWidth-document.documentElement.clientWidth);assert(o<=1,name+' overflow on '+l+': '+o)};
 const bad=async(l)=>{const t=await p.evaluate(()=>document.body.innerText);assert(!/undefined|NaN|Infinity|\[object/.test(t),'bad text on '+l+': '+(t.match(/.{0,20}(undefined|NaN|Infinity|\[object).{0,20}/)||[''])[0])};
 const res=()=>p.innerText('#result');const pe=k=>p.locator('[data-p='+k+']');const fe=k=>p.locator('[data-f='+k+']');
 await ov('prod');await bad('prod');
 let r=await res();
 assert(/Net \$20\.70 per order \(69\.0% margin\)/.test(r)&&/If Offsite Ads applied to this order your net would be \$16\.20 \(54\.0%\)/.test(r)&&/Fees total \(11\.0% of the order\)\s+-\$3\.30/.test(r)&&/Price for your 30% target margin: \$10\.66/.test(r)&&/Meets your 30% target margin/.test(r),'candle: '+r);
 let sq=await p.innerText('#squeeze');assert(/\$10\.00\s+\$10\.00\s+\$1\.40\s+14\.0%\s+\$2\.60\s+26\.0%/.test(sq)&&/\$60\.00\s+\$60\.00\s+\$6\.15\s+10\.3%\s+\$47\.85\s+79\.8%/.test(sq),'squeeze: '+sq);
 // typing in the price field
 await pe('price').fill('');await pe('price').pressSequentially('40');assert.strictEqual(await pe('price').inputValue(),'40','price typed');r=await res();assert(/Net \$29\.75 per order \(74\.4% margin\)/.test(r),'price 40: '+r);
 await pe('price').fill('30');
 // other products
 await p.selectOption('#p_sel',{label:'Silver-plated earrings (SAMPLE)'});r=await res();assert(/Net \$5\.52 per order \(25\.1% margin\)/.test(r)&&/Below your 30% target margin/.test(r)&&/Labour\s+-\$5\.00/.test(r)&&/Refund reserve\s+-\$0\.44/.test(r),'earrings: '+r);
 await p.selectOption('#p_sel',{label:'Small art print (SAMPLE)'});r=await res();assert(/Net \$3\.68 per order \(27\.3% margin\)/.test(r),'print: '+r);
 // list sorted by margin
 await tabs('list');await ov('list');const lt=await p.innerText('#pTbl');assert(/Soy candle[\s\S]*Small art print[\s\S]*Silver-plated earrings/.test(lt),'sorted: '+lt);
 await p.locator('#pTbl tr',{hasText:'Silver-plated'}).locator('[data-open]').click();assert(/Net \$5\.52/.test(await res()),'open from list');
 // fee profile typing
 await tabs('fees');await ov('fees');
 await fe('adsQ').fill('');await fe('adsQ').pressSequentially('100');assert.strictEqual(await fe('adsQ').inputValue(),'100','ads share typed');
 await tabs('prod');await p.selectOption('#p_sel',{label:'Soy candle 8oz (SAMPLE)'});r=await res();assert(/Net \$16\.20 per order \(54\.0% margin\)/.test(r),'ads 100%: '+r);
 await tabs('fees');await fe('adsQ').fill('0');const tg=fe('target');await tg.fill('');await tg.pressSequentially('40');assert.strictEqual(await tg.inputValue(),'40');await tabs('prod');r=await res();assert(/Price for your 40% target margin: \$12\.77/.test(r),'target 40: '+r);
 await tabs('fees');await tg.fill('30');const cur=fe('cur');await cur.fill('');await cur.pressSequentially('Rs ');await tabs('prod');assert(/Rs 20\.70/.test(await res()),'currency');await tabs('fees');await cur.fill('$');
 // new product, typing
 await tabs('prod');await p.click('#addP');const nm=pe('name');await nm.fill('');await nm.pressSequentially('My mug');assert.strictEqual(await nm.inputValue(),'My mug');await bad('blank product');
 await pe('price').pressSequentially('25');await pe('mat').pressSequentially('6');await pe('mins').pressSequentially('12');r=await res();assert(/Labour\s+-\$3\.00/.test(r)&&/Materials\s+-\$6\.00/.test(r),'new product: '+r);assert.strictEqual(await p.inputValue('#p_sel')!==null,true);
 assert(/My mug/.test(await p.locator('#p_sel option:checked').innerText()),'name in selector');
 await p.click('#delP');assert(!/My mug/.test(await p.locator('#p_sel').innerText()));
 // impossible target
 await tabs('fees');await tg.fill('99');await tabs('prod');assert(/not possible/.test(await res()),'impossible target');await tabs('fees');await tg.fill('30');
 // csv, persistence, sample removal
 await tabs('list');const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#expcsv')]);const csv=fs.readFileSync(await dl.path(),'utf8');assert(/^name,item_price/.test(csv)&&csv.split('\n').length===4,'csv');
 await p.reload();await tabs('fees');assert.strictEqual(await fe('adsQ').inputValue(),'0','persisted');
 await tabs('help');await ov('help');await tabs('prod');await p.click('#clearSample');await bad('empty');assert(/Add a product/.test(await p.innerText('#editor')));await tabs('list');assert(/No products yet/.test(await p.innerText('#pTbl')));await ov('empty');
 await p.screenshot({path:path.resolve(__dirname,'shot-'+name+'.png'),fullPage:true});
 console.log('ok',name);await c.close();}
await b.close();assert.deepStrictEqual(errs,[],'console errors: '+errs.join('|'));console.log('browser tests passed');})().catch(e=>{console.error(e);process.exit(1)});
