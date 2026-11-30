const {chromium}=require('playwright');const path=require('path');let bad=0,n=0;
function ok(c,m){n++;if(!c){bad++;console.log('FAIL',m)}}
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('dialog',d=>d.accept());
await p.goto('file://'+path.resolve('index.html'));
ok((await p.textContent('#allClear')).includes('Nothing overdue'),'empty state');
await p.click('#sample');
let od=await p.textContent('#odList');ok(od.includes('Sample Candidate 1')&&od.includes('4 days 3 h'),'cand1 client-silent 99h flagged');ok(!od.includes('Client silent 21 h'),'no false flag for 21 h');
ok(od.includes('Candidate not updated 6 days 4 h')&&od.includes('Sample Candidate 2'),'cand2 candidate-update flagged');
ok((await p.textContent('#stats')).includes('14,400'),'offer fee 18% of 80000 = 14,400 (open req s2 has one offer)');
await p.click('[data-chase="c:k1"]');let t=await p.inputValue('#draftText');ok(/^Hi Sam,/.test(t)&&t.includes('Sample Engineer'),'chase draft to client');
await p.click('[data-chase="k:k2"]');t=await p.inputValue('#draftText');ok(/^Hi Sample Candidate 2,/.test(t)&&t.includes('[DATE]'),'candidate draft');
await p.click('[data-got="k1"]');od=await p.textContent('#odList');ok(!od.includes('Client silent'),'reset clock clears client flag');
await p.fill('#limC','10');await p.dispatchEvent('#limC','change');ok((await p.textContent('#odList')).includes('Client silent'),'lower limit flags again');
await p.reload();ok((await p.inputValue('#limC'))==='10','persisted after reload');
await p.fill('#rClient','=HYPERLINK("x")');await p.fill('#rTitle','Role');await p.click('#addReq');ok((await p.textContent('#reqList')).includes('HYPERLINK'),'added req (escaped text)');
const sw=await p.evaluate(()=>document.documentElement.scrollWidth);ok(sw<=392,'no horizontal scroll at 390 ('+sw+')');
await p.screenshot({path:'shot-phone.png',fullPage:false});
await p.click('#clr');ok((await p.textContent('#candList')).includes('No candidates'),'clear all');
ok(errs.length===0,'no page errors '+errs.join('|'));console.log(n+' UI checks, '+bad+' failed');await b.close();process.exit(bad?1:0)})();
