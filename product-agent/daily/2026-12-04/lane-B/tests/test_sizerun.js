const {run,ok}=require('./lib');const path=require('path');const fs=require('fs');
const f=path.resolve(__dirname,'../products/sizerun-broken-size-and-markdown-tracker/SizeRun.html');
run(f,async(p)=>{
 const t=async s=>(await p.innerText(s)).trim();
 const rowOf=name=>`#st tbody tr:has(.lnk:text-is("${name}"))`;
 const get=async(name,c)=>t(rowOf(name)+' '+c);
 // Hand computation (as-of 2026-12-04):
 // Wrap Dress: bought 30, sold 25 -> ST 83.3%; received 2026-10-01 = 64 days = 9.1 wks; stock by size XS0 S0 M0 L3 XL2; core S,M,L in stock: L only = 33%
 //   margin 25*(60-20)=1000; avg inv cost = 20*(30+5)/2 = 350; GMROI 2.86; leftover value 5*20=100; action: broken & >8wks -> MARK DOWN LEFTOVERS
 ok(await get('EXAMPLE Wrap Dress','.st')==='83.3%','Wrap Dress sell-through 25/30 = 83.3%');
 ok(await get('EXAMPLE Wrap Dress','.wk')==='9.1','Wrap Dress 64 days = 9.1 weeks');
 ok(await get('EXAMPLE Wrap Dress','.hl')==='33%','Wrap Dress run health 1/3 core sizes = 33%');
 ok(await get('EXAMPLE Wrap Dress','.gm')==='2.86','Wrap Dress GMROI 1000/350 = 2.86');
 ok(/MARK DOWN LEFTOVERS/.test(await t(rowOf('EXAMPLE Wrap Dress'))),'Wrap Dress action = MARK DOWN LEFTOVERS');
 ok(await get('EXAMPLE Wrap Dress','.lo')==='L:3 XL:2','Wrap Dress leftover sizes L:3 XL:2');
 // Linen Shirt: bought 30 sold 24 -> 80.0%; 24 days = 3.4 wks; stock S1 M2 L2 XL1 -> 3/3 core = 100%; margin 24*30=720; avg inv 15*(30+6)/2=270 -> 2.67; rate 24/3.4286=7/wk; cover 6/7=0.9
 ok(await get('EXAMPLE Linen Shirt','.st')==='80.0%'&&await get('EXAMPLE Linen Shirt','.wk')==='3.4','Linen Shirt ST 80.0% at 3.4 weeks');
 ok(await get('EXAMPLE Linen Shirt','.hl')==='100%'&&await get('EXAMPLE Linen Shirt','.gm')==='2.67'&&await get('EXAMPLE Linen Shirt','.cv')==='0.9','Linen Shirt health 100%, GMROI 2.67, cover 0.9 weeks');
 ok(/REORDER/.test(await t(rowOf('EXAMPLE Linen Shirt'))),'Linen Shirt action = REORDER');
 // other rule outputs
 ok(/CLEAR/.test(await t(rowOf('EXAMPLE Printed Scarf'))),'Scarf ST 20% at 13.4 wks -> CLEAR');
 ok(/CLEAR/.test(await t(rowOf('EXAMPLE Winter Shawl'))),'Shawl ST 25% at 15.1 wks -> CLEAR');
 ok(/HOLD/.test(await t(rowOf('EXAMPLE Denim Jacket'))),'Jacket ST 29% at 6.4 wks -> HOLD (too young to clear)');
 ok(/HOLD/.test(await t(rowOf('EXAMPLE Cotton Kurta')))&&await get('EXAMPLE Cotton Kurta','.wk')==='7.9','Kurta broken run but 7.9 wks (<=8) -> HOLD (edge)');
 ok(/MARK DOWN/.test(await t(rowOf('EXAMPLE Maxi Dress'))),'Maxi Dress broken, 10 wks -> MARK DOWN LEFTOVERS');
 ok(/REORDER/.test(await t(rowOf('EXAMPLE Crop Top'))),'Crop Top 79% at 0.9 wks, intact -> REORDER');
 // summary: broken-run stock at cost: Wrap 100 + Kurta (L1+XL2)*12=36 + Maxi (L3+XL2)*25=125 = 261
 ok(await t('#k_brk')==='261','stock at cost on broken runs = 261 (100+36+125): '+await t('#k_brk'));
 ok(await t('#k_md')==='2'&&await t('#k_re')==='2'&&await t('#k_cl')==='2','counts: 2 mark down, 2 reorder, 2 clear');
 ok(/MARK DOWN/.test(await t('#st tbody tr:first-child')),'mark-down styles listed first');
 // editing: sell out leftover L on Wrap Dress -> sizes S,M,L all 0 -> health 0 ... then edit rules: core to XS,S -> health recalculated
 await p.fill('[data-r="core"]','L,XL');await p.press('[data-r="core"]','Tab');
 ok(await get('EXAMPLE Wrap Dress','.hl')==='100%','changing core sizes to L,XL -> Wrap Dress health 100%');
 ok(/HOLD/.test(await t(rowOf('EXAMPLE Wrap Dress'))),'run intact -> Wrap Dress no longer marked down');
 await p.fill('[data-r="core"]','S,M,L');await p.press('[data-r="core"]','Tab');
 // edit a line via editor: select Wrap Dress, set Black L sold to 6 -> L stock 2 (still broken); ST 26/30
 await p.click('.lnk:text-is("EXAMPLE Wrap Dress")');
 await p.fill('#lt tr[data-l="3"] [data-lf="sold"]','6');await p.press('#lt tr[data-l="3"] [data-lf="sold"]','Tab');
 ok(await get('EXAMPLE Wrap Dress','.st')==='86.7%'&&await get('EXAMPLE Wrap Dress','.lo')==='L:2 XL:2','edit line: ST 26/30 = 86.7%, leftovers L:2 XL:2');
 // zero-sales style cover
 await p.click('#addS');ok(await get('New style','.cv')==='no sales'||(await get('New style','.cv'))!=='NaN','new style has no NaN cover');
 ok(!/NaN|undefined|Infinity/.test(await t('#st')),'no NaN/undefined/Infinity in the table');
 // CSV roundtrip
 await p.click('#reset');
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#exp')]);await dl.saveAs('/tmp/sr.csv');const csv=fs.readFileSync('/tmp/sr.csv','utf8').split('\n');
 ok(csv[0]==='style,cost,price,received,colour,size,bought,sold'&&csv.length===1+ (8+7+3+4+3+7+4+3+5+6),'CSV: header + 50 lines ('+csv.length+')');
 fs.writeFileSync('/tmp/sr_edit.csv',csv.join('\n').replace('EXAMPLE Wrap Dress,20,60,2026-10-01,Black,L,6,5','EXAMPLE Wrap Dress,20,60,2026-10-01,Black,L,6,6'));
 await p.setInputFiles('#imp','/tmp/sr_edit.csv');await p.waitForTimeout(300);
 ok(await get('EXAMPLE Wrap Dress','.st')==='86.7%','import roundtrip: edited CSV applied (86.7%)');
 ok((await p.$$('#st tbody tr')).length===10,'10 styles after import');
 await p.setInputFiles('#imp','/tmp/sr.csv');await p.waitForTimeout(300);
 ok(await get('EXAMPLE Wrap Dress','.st')==='83.3%'&&await get('EXAMPLE Wrap Dress','.gm')==='2.86','re-import original: values restored');
 ok(await t('#sampleNote')==='','sample note disappears after import');
 await p.reload();ok(await get('EXAMPLE Wrap Dress','.st')==='83.3%','persists after reload');
 await p.setViewportSize({width:390,height:800});ok(await p.evaluate(()=>document.documentElement.scrollWidth<=400),'no page-level horizontal overflow at phone width');
});
