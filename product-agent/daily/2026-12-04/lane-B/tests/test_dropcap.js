const {run,ok}=require('./lib');const path=require('path');const fs=require('fs');
const f=path.resolve(__dirname,'../products/drop-cap-instagram-drop-and-preorder-size-manager/DropCap.html');
run(f,async(p)=>{
 const t=async s=>(await p.innerText(s)).trim();
 const row=id=>`#vt tr[data-id="${id}"]`;
 // sample: v1 Kurta S cap 5, reserved 2+3=5 (paid 2, reserved 3), waitlist Zainab 1; v5 Wrap S cap 3 reserved 3, waitlist Mehwish 1
 ok(await t(row(1)+' .cap')==='5'&&await t(row(1)+' .res')==='5'&&await t(row(1)+' .left')==='0','sample Kurta S: cap 5 (3+2), reserved 5, left 0');
 ok(await t(row(2)+' .left')==='5','Kurta M: cap 7 - 2 reserved = 5 left');
 ok(await t(row(1)+' .wlc')==='1','waitlist count 1 for Kurta S');
 // oversell blocked
 await p.selectOption('#ovar','1');await p.fill('#oqty','1');await p.fill('#ocust','Late Buyer');await p.click('#reserve');
 ok(/Only 0 left/.test(await t('#msg')),'reserve blocked at cap: '+await t('#msg'));
 ok(await t(row(1)+' .res')==='5','reserved unchanged after blocked order');
 ok(!(await t('#ot tbody')).includes('Late Buyer'),'blocked order not created');
 // reserve to cap on variant 2 (5 left): 5 ok, then 1 blocked
 await p.selectOption('#ovar','2');await p.fill('#oqty','5');await p.fill('#ocust','Buyer A');await p.click('#reserve');
 ok(/Reserved/.test(await t('#msg'))&&await t(row(2)+' .left')==='0','reserve 5 -> left 0');
 await p.fill('#oqty','1');await p.fill('#ocust','Buyer B');await p.click('#reserve');ok(/Only 0 left/.test(await t('#msg')),'one more blocked');
 // add to waitlist
 await p.click('#wl');ok(await t(row(2)+' .wlc')==='1'&&await t(row(2)+' .left')==='0','explicit waitlist add: waitlist 1, left unchanged');
 ok(await t('#k_wl')==='3','3 waitlisted orders in KPI');
 // cancel Maria's reserved 3 on Kurta S -> promotes Zainab (qty 1), left 2
 await p.selectOption('#ot tr[data-oid="2"] [data-st]','cancelled');
 ok(await t(row(1)+' .res')==='3'&&await t(row(1)+' .left')==='2','cancel 3 -> promote Zainab(1): reserved 3, left 2');
 ok(/Promoted from waitlist: Zainab A/.test(await t('#msg')),'promotion message');
 ok(/reserved/.test(await p.$eval('#ot tr[data-oid="6"] [data-st]',e=>e.value)),'Zainab order is now reserved');
 // waitlist promote skips an order that does not fit and takes the next that fits
 await p.evaluate(()=>{S.o.push({id:50,cust:'Big Qty',contact:'',vid:3,qty:5,status:'waitlist'});S.o.push({id:51,cust:'Small Qty',contact:'',vid:3,qty:1,status:'waitlist'});save();draw()});
 // Kurta L cap 4, reserved 1 (Iqra), left 3: cancel Iqra -> left 4; Big Qty (5) doesn't fit, Small Qty fits
 await p.selectOption('#ot tr[data-oid="8"] [data-st]','cancelled');
 ok(await p.$eval('#ot tr[data-oid="51"] [data-st]',e=>e.value)==='reserved'&&await p.$eval('#ot tr[data-oid="50"] [data-st]',e=>e.value)==='waitlist','promotion skips order that does not fit (5) and promotes the next that fits (1)');
 // oversell check after reducing stock
 await p.fill(row(5)+' [data-f="stock"]','0');await p.press(row(5)+' [data-f="stock"]','Tab');
 ok(/Oversold/.test(await t('#over'))&&/Wrap Dress/.test(await t('#over')),'oversell check flags Wrap Dress S after stock cut: '+await t('#over'));
 await p.fill(row(5)+' [data-f="stock"]','1');await p.press(row(5)+' [data-f="stock"]','Tab');ok(/No oversold/.test(await t('#over')),'oversell clears when stock restored');
 // COD toggle: heading and packing list
 ok(/COD cash to collect/.test(await t('#payH')),'COD on in sample: heading COD cash to collect');
 await p.selectOption('#cod','0');ok(/Payment pending/.test(await t('#payH')),'prepaid mode: Payment pending list');
 const pend=await t('#pay');ok(/Maria|Hina|Noor/.test(pend)&&!/Ayesha/.test(pend),'payment pending lists reserved-unpaid only (not paid Ayesha)');
 ok(/Ayesha/.test(await t('#pack'))&&!/Hina/.test(await t('#pack')),'packing list shows paid orders in prepaid mode');
 // CSV
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#csv')]);await dl.saveAs('/tmp/dc.csv');const csv=fs.readFileSync('/tmp/dc.csv','utf8').split('\n');
 ok(csv[0]==='order,customer,contact,style,colour,size,qty,status,amount'&&csv.length>=9,'CSV header + order rows ('+csv.length+' lines)');
 ok(csv.some(l=>/^1,Ayesha K,@ayesha.k,Linen Kurta,Sand,S,2,paid,9000$/.test(l)),'CSV row: amount = price x qty = 9000');
 // persistence, reset, print, overflow
 await p.reload();ok(await t('#payH')==='Payment pending','state persists (prepaid mode kept)');
 await p.click('#reset');ok(await t(row(1)+' .left')==='0','reset restores sample');
 await p.emulateMedia({media:'print'});ok(await p.isVisible('#pack')&&!(await p.isVisible('#vt')),'print shows packing list only');await p.emulateMedia({media:'screen'});
 await p.setViewportSize({width:390,height:800});ok(await p.evaluate(()=>document.documentElement.scrollWidth<=400),'no page-level horizontal overflow at phone width');
});
