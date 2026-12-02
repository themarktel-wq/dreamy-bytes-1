const {chromium}=require('playwright');const path=require('path');let bad=0,n=0;
function ok(c,m){n++;if(!c){bad++;console.log('FAIL',m)}}
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('dialog',d=>d.accept());
await p.goto('file://'+path.resolve('index.html'));
ok((await p.textContent('#orders')).includes('Add a rider'),'empty state');
await p.click('[data-tab="riders"]');await p.fill('#rName','Test Rider');await p.selectOption('#rMode','day');await p.fill('#rBase','1000');await p.fill('#rBonus','20');await p.click('#addRider');
await p.fill('#date','2026-12-03');await p.dispatchEvent('#date','change');
await p.fill('#bulk','A1,1000\nA2,2000\nbad\nA3 3,000');await p.fill('#bulkMer','Shop X');await p.click('#addBulk');
ok((await p.textContent('#bulkMsg')).includes('3 added')&&(await p.textContent('#bulkMsg')).includes('1 line'),'bulk paste: 3 added, 1 bad line reported');
ok((await p.inputValue('#bulk'))==='bad','bad line left in box');
let st=await p.textContent('#stats');ok(st.includes('3orders')&&st.includes('0delivered'),'3 orders, none delivered yet');ok((await p.textContent('#statNote')).includes('3 order'),'warns about orders still out');
const sels=await p.$$('select[data-st]');await sels[0].selectOption('delivered');await (await p.$$('select[data-st]'))[1].selectOption('delivered');await (await p.$$('select[data-st]'))[2].selectOption('failed');
st=await p.textContent('#stats');ok(st.includes('PKR 3,000'+'cash due')||st.replace(/\s/g,'').includes('PKR3,000cashdue'),'cash due 3,000 (A1 + A2)');
await p.fill('#pAmt','2500');await p.fill('#pMeth','cash');await p.click('#addPay');
st=(await p.textContent('#stats')).replace(/\s/g,'');ok(st.includes('PKR500shortagetoday'),'shortage 500');ok(st.includes('PKR500owedbyrider'),'balance 500 owed by rider');
let slip=await p.textContent('#slip');ok(slip.includes('Shortage today: PKR 500')&&slip.includes('1,040'),'slip shows shortage and pay 1,040 (1000 + 2x20)');
await p.fill('#dAmt','100');await p.fill('#dWhy','agreed advance');await p.click('#addDed');ok((await p.textContent('#slip')).includes('940'),'deduction reduces pay to 940');
// next day carry forward
await p.fill('#date','2026-12-04');await p.dispatchEvent('#date','change');
st=(await p.textContent('#stats')).replace(/\s/g,'');ok(st.includes('PKR500broughtforward'),'carry-forward 500 shown next day');
// merchants
await p.fill('#date','2026-12-03');await p.dispatchEvent('#date','change');await p.click('[data-tab="merch"]');ok((await p.textContent('#merch')).includes('Shop X')&&(await p.textContent('#merch')).includes('3,000'),'merchant totals');
// persistence
await p.reload();ok((await p.inputValue('#cur'))==='PKR','reloaded');await p.click('[data-tab="day"]');
const sw=await p.evaluate(()=>document.documentElement.scrollWidth);ok(sw<=392,'no horizontal scroll ('+sw+')');
// text safety
await p.fill('#oRef','<b>x</b>');await p.fill('#oAmt','50');await p.click('#addOrder');ok(!(await p.innerHTML('#orders')).includes('<b>x</b>'),'html escaped');
await p.click('[data-tab="data"]');await p.click('#sample');st=(await p.textContent('#stats')).replace(/\s/g,'');ok(st.includes('PKR17,500cashdue')&&st.includes('PKR500shortagetoday'),'sample data: 17,500 due, shortage 500');
await p.evaluate(()=>window.scrollTo(0,0));await p.screenshot({path:'shot-phone.png'});
await p.click('[data-tab="data"]');await p.click('#clr');ok((await p.textContent('#orders')).includes('Add a rider'),'clear all');
ok(errs.length===0,'no page errors '+errs.join('|'));console.log(n+' UI checks, '+bad+' failed');await b.close();process.exit(bad?1:0)})();
