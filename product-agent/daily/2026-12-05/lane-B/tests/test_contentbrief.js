const {run,ok}=require('./lib');const path=require('path');const fs=require('fs');
const f=path.resolve(__dirname,'../products/seo-content-brief-builder/ContentBriefBuilder.html');
run(f,async(p)=>{
 const t=async s=>(await p.innerText(s)).trim();
 ok(await t('#mpct')==='0%','empty brief = 0% complete');
 ok((await p.$$('#miss .tag')).length===14,'14 missing items listed on an empty brief (got '+(await p.$$('#miss .tag')).length+')');
 // char counters
 await p.fill('#mt','a'.repeat(60));ok(await t('#mtc')==='60 / 60'&&!(await p.$eval('#mtc',e=>e.classList.contains('over'))),'meta title 60/60 is not over');
 await p.fill('#mt','a'.repeat(61));ok(await t('#mtc')==='61 / 60'&&await p.$eval('#mtc',e=>e.classList.contains('over')),'meta title 61/60 turns red');
 await p.fill('#md','b'.repeat(155));ok(await t('#mdc')==='155 / 155'&&!(await p.$eval('#mdc',e=>e.classList.contains('over'))),'meta description 155/155 ok');
 await p.fill('#md','b'.repeat(156));ok(await p.$eval('#mdc',e=>e.classList.contains('over')),'meta description 156/155 over');
 ok((await t('#miss')).includes('Meta title')&&(await t('#miss')).includes('Meta description'),'over-length meta counts as missing in the meter');
 await p.fill('#mt','Short title');await p.fill('#md','A short description.');
 // competitor helper: 1000,1500,2000 -> avg 1500 -> 1350..1650
 await p.fill('#comp','1000, 1500, 2000');await p.click('#avg');
 ok(await p.inputValue('#wcMin')==='1350'&&await p.inputValue('#wcMax')==='1650','competitor helper: avg 1500 -> range 1350 to 1650');
 ok(/average 1500/.test(await t('#avgOut')),'helper explains the suggestion');
 await p.fill('#comp','');await p.click('#avg');ok(/Enter competitor word counts/.test(await t('#avgOut')),'helper asks for counts when empty');
 // outline reorder
 await p.fill('#outline .ol:nth-child(1) input','First heading');
 await p.click('#addH2');await p.fill('#outline .ol:nth-child(2) input','Second heading');await p.click('#addH3');await p.fill('#outline .ol:nth-child(3) input','Third heading');
 await p.click('[data-up="2"]');
 const order=await p.$$eval('#outline .ol input',els=>els.map(e=>e.value));ok(order.join('|')==='First heading|Third heading|Second heading','Up moves heading: '+order.join('|'));
 await p.click('[data-dn="0"]');const o2=await p.$$eval('#outline .ol input',els=>els.map(e=>e.value));ok(o2.join('|')==='Third heading|First heading|Second heading','Down moves heading: '+o2.join('|'));
 await p.click('[data-up="0"]');ok((await p.$$eval('#outline .ol input',els=>els.map(e=>e.value))).join('|')==='Third heading|First heading|Second heading','Up on first item does nothing');
 await p.click('[data-dl="1"]');ok((await p.$$('#outline .ol')).length===2,'delete heading');
 // load example -> 100%
 await p.click('#sample');ok(await t('#mpct')==='100%'&&(await p.$$('#miss .tag')).length===0,'example brief is 100% complete: '+await t('#mpct'));
 ok(/Standing Desk/.test(await t('#lib option:checked')),'library lists the example');
 // make it incomplete: remove deadline
 await p.fill('#deadline','');ok(await t('#mpct')==='93%'&&/Deadline/.test(await t('#miss')),'removing deadline -> 93% (13/14) and listed as missing');
 await p.fill('#deadline','2026-12-18');
 await p.fill('#wcMax','1000');ok(/Word count range/.test(await t('#miss')),'max below min fails the word count item');await p.fill('#wcMax','1650');
 // exports
 const mdv=await p.evaluate(()=>BB.md(B()));
 ok(mdv.startsWith('# Content brief: How to Choose a Standing Desk')&&/## Outline\n- ## Who actually needs a standing desk/.test(mdv)&&/  - ### Motor noise and lift speed/.test(mdv),'Markdown has title, H2 and H3 outline');
 ok(/anchor: "ergonomic office chairs"/.test(mdv)&&/Title \(\d+\/60\)/.test(mdv)&&/misses: No height chart/.test(mdv),'Markdown has internal link anchor, meta counters, competitor gap');
 const tx=await p.evaluate(()=>BB.txt(B()));ok(!/\*\*|^#/m.test(tx)&&/Primary keyword: how to choose a standing desk/.test(tx),'plain text has no Markdown symbols');
 await p.click('#cpMd');ok(await p.evaluate(()=>window.__lastCopy===BB.md(B())),'Copy as Markdown prepared the Markdown text');
 await p.click('#cpTx');ok(await p.evaluate(()=>window.__lastCopy===BB.txt(B())),'Copy as plain text prepared plain text');
 const [d1]=await Promise.all([p.waitForEvent('download'),p.click('#dlMd')]);ok(/how-to-choose-a-standing-desk/.test(d1.suggestedFilename())&&d1.suggestedFilename().endsWith('.md'),'download .md filename: '+d1.suggestedFilename());
 await d1.saveAs('/tmp/cb.md');ok(fs.readFileSync('/tmp/cb.md','utf8').includes('## Questions to answer'),'downloaded Markdown file content');
 const [d2]=await Promise.all([p.waitForEvent('download'),p.click('#dlJson')]);await d2.saveAs('/tmp/cb.json');const j=JSON.parse(fs.readFileSync('/tmp/cb.json','utf8'));ok(j.briefs.length===2,'JSON export has both briefs');
 // library: new, duplicate, delete, import roundtrip
 await p.click('#dup');ok((await p.$$('#lib option')).length===3&&/copy/.test(await t('#lib option:checked')),'duplicate brief');
 await p.click('#delb');ok((await p.$$('#lib option')).length===2,'delete brief (confirm accepted)');
 await p.click('#new');ok(await t('#mpct')==='0%','new brief is empty');
 await p.setInputFiles('#impJ','/tmp/cb.json');await p.waitForTimeout(300);ok((await p.$$('#lib option')).length===2,'import restores library of 2');
 await p.reload();ok((await p.$$('#lib option')).length===2,'library persists after reload');
 await p.emulateMedia({media:'print'});ok(await p.isVisible('#pv')&&!(await p.isVisible('#outline')),'print shows the brief only');await p.emulateMedia({media:'screen'});
 await p.setViewportSize({width:390,height:800});ok(await p.evaluate(()=>document.documentElement.scrollWidth<=400),'no page-level horizontal overflow at phone width');
});
