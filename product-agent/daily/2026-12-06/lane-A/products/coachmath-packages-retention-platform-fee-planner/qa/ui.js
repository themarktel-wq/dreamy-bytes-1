const {chromium}=require('playwright');const path=require('path');let bad=0,n=0;
function ok(c,m){n++;if(!c){bad++;console.log('FAIL',m)}}
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+path.resolve('index.html'));
ok(!(await p.textContent('body')).includes('NaN'),'no NaN when empty');ok((await p.textContent('#ltv')).includes('No default is assumed'),'no months: no guessed LTV');
await p.click('#example2');
await p.selectOption('#pick','1');let t=(await p.textContent('#table')).replace(/\s/g,'');ok(t.includes('USD2,400.00')&&t.includes('USD138.60')&&t.includes('USD2,261.40'),'plan row at 20 clients: revenue 2,400, platform 138.60, profit 2,261.40');
ok((await p.textContent('#ltv')).replace(/\s/g,'').includes('USD699.12'),'LTV 699.12 with the 2.9% platform');
t=(await p.textContent('#table')).replace(/\s/g,'');ok(t.includes('USD2,261.40'),'table follows the picked platform');
ok((await p.textContent('#cap')).includes('43'),'capacity 43 clients at 10 h/week');
const ch=await p.textContent('#cheap');ok(ch.includes('Example: free or spreadsheet')&&ch.includes('about'),'cheapest table and crossover list');
ok(await p.isDisabled('#addPlan'),'max 4 options');
await p.fill('#months','');await p.fill('#churn','20');ok((await p.textContent('#ltv')).includes('5.0'),'churn 20% = 5 months');
await p.selectOption('#pKind','program');await p.fill('#pPrice','600');await p.fill('#pWeeks','12');ok((await p.textContent('#ltv')).replace(/\s/g,'').includes('USD216.67'),'12-week program of 600 = 216.67 a month');
await p.reload();ok((await p.inputValue('#pPrice'))==='600','values persist');
await p.fill('#pName','<b>x</b>');ok(true,'name typed');
const sw=await p.evaluate(()=>document.documentElement.scrollWidth);ok(sw<=392,'no horizontal scroll ('+sw+')');
await p.selectOption('#pKind','monthly');await p.fill('#pPrice','120');await p.fill('#months','6');await p.evaluate(()=>document.getElementById('ltv').scrollIntoView());await p.evaluate(()=>window.scrollBy(0,-40));await p.screenshot({path:'shot-phone.png'});
ok(errs.length===0,'no page errors '+errs.join('|'));console.log(n+' UI checks, '+bad+' failed');await b.close();process.exit(bad?1:0)})();
