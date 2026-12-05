const {chromium}=require('playwright');const path=require('path');let bad=0,n=0;
function ok(c,m){n++;if(!c){bad++;console.log('FAIL',m)}}
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+path.resolve('index.html'));
ok((await p.textContent('#result')).includes('n/a'),'empty state shows n/a, no NaN');ok(!(await p.textContent('body')).includes('NaN'),'no NaN when empty');
await p.click('#example');let r=(await p.textContent('#result')).replace(/\s/g,'');
ok(r.includes('USD28.50'),'loaded cost 28.50');ok(r.includes('USD40.71'),'rate 40.71 at 30%');ok(r.includes('25.0%'),'margin 25.0% at 38');ok(r.includes('USD9.50'),'profit 9.50/hour');
ok((await p.textContent('#result')).includes('below the rate that reaches your target'),'current rate below target message');
let sh=(await p.textContent('#shift')).replace(/\s/g,'');ok(sh.includes('billed4h')&&sh.includes('USD152.00')&&sh.includes('54.6%')&&sh.includes('USD76.00'),'2h shift/4h minimum: revenue 152, margin 54.6%, 76/h effective');
await p.selectOption('#payMin','1');sh=(await p.textContent('#shift')).replace(/\s/g,'');ok(sh.includes('25.0%'),'paying the minimum: margin 25.0%');
ok((await p.textContent('#prem')).replace(/\s/g,'').includes('25.7%'),'weekend margin 25.7%');
ok((await p.textContent('#table')).includes('USD 33.60')||(await p.textContent('#table')).includes('USD 28.50'),'wage table present');
await p.fill('#targetMargin','100');ok((await p.textContent('#warn')).includes('0 to 99'),'invalid margin warned');await p.fill('#targetMargin','30');
await p.fill('#avgShiftHours','0');ok((await p.textContent('#warn')).includes('shift hours'),'zero shift hours warned');await p.fill('#avgShiftHours','4');
await p.reload();ok((await p.inputValue('#wage'))==='18','values persist');
ok((await p.textContent('#sheet')).includes('No market rates are asserted'),'rate sheet disclaimer');
const sw=await p.evaluate(()=>document.documentElement.scrollWidth);ok(sw<=392,'no horizontal scroll ('+sw+')');
await p.evaluate(()=>document.getElementById('result').scrollIntoView());await p.evaluate(()=>window.scrollBy(0,-50));await p.screenshot({path:'shot-phone.png'});
await p.click('#clr');ok((await p.inputValue('#wage'))==='','clear works');ok(errs.length===0,'no page errors '+errs.join('|'));console.log(n+' UI checks, '+bad+' failed');await b.close();process.exit(bad?1:0)})();
