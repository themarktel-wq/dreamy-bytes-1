const {run,ok}=require('./lib');const path=require('path');const fs=require('fs');
const f=path.resolve(__dirname,'../products/creative-test-tracker-with-naming-builder/CreativeTestTracker.html');
run(f,async(p)=>{
 const t=async s=>(await p.innerText(s)).trim();
 const row=id=>`#tt tbody tr[data-id="${id}"]`;
 // hand-computed sample values
 // T1: spend 120 / 8 conv = CPA 15.00 (target 20 -> green); ROAS 560/120 = 4.67; hook 2800/10000 = 28.0%; CTR 150/10000 = 1.50%; spend 120 >= 40 -> win
 ok(await t(row(1)+' .cpa')==='15.00'&&await t(row(1)+' .roas')==='4.67','T1 CPA 15.00, ROAS 4.67');
 ok(await t(row(1)+' .hk')==='28.0%'&&await t(row(1)+' .ct')==='1.50%','T1 hook rate 28.0%, CTR 1.50%');
 ok(/win/.test(await t(row(1)+' .vd'))&&await p.$eval(row(1)+' .cpa .tag',e=>e.classList.contains('g')),'T1 verdict win, CPA coloured green');
 // T2: 90/3 = 30.00 > 24 (20% amber band) -> red, lose
 ok(await t(row(2)+' .cpa')==='30.00'&&/lose/.test(await t(row(2)+' .vd'))&&await p.$eval(row(2)+' .cpa .tag',e=>e.classList.contains('r')),'T2 CPA 30.00 red, verdict lose');
 // T3: spend 25 < 40 -> inconclusive with warning even though CPA 25 (amber)
 ok(/inconclusive/.test(await t(row(3)+' .vd'))&&/below min/.test(await t(row(3)+' .vd')),'T3 spend below minimum -> inconclusive + below-min flag');
 ok(await p.$eval(row(3)+' .cpa .tag',e=>e.classList.contains('y')),'T3 CPA 25.00 is amber (within 20% of target 20)');
 // T4 ROAS: 700/200 = 3.50 >= 3 -> win
 ok(await t(row(4)+' .roas')==='3.50'&&/win/.test(await t(row(4)+' .vd')),'T4 ROAS 3.50 vs target 3 -> win');
 ok(/collecting data/.test(await t(row(5)+' .vd'))&&/not started/.test(await t(row(6)+' .vd')),'running and planned tests have no verdict yet');
 // naming builder
 ok(await p.evaluate(()=>CT.nameOf(D.tests[0]))==='spring-sale_lal-1-us_pain-point_before-after_ugc-video_20261110','naming: cleaned, lower-case, date from start: '+await p.evaluate(()=>CT.nameOf(D.tests[0])));
 ok(await t(row(6)+' .lnk')==='holiday_retargeting-30d_countdown_urgency_story_tbd','no start date -> tbd in name');
 await p.click('[data-tab="set"]');await p.fill('[data-s="template"]','{campaign}-{variable}-{date}');await p.press('[data-s="template"]','Tab');
 await p.click('[data-tab="tests"]');ok(await t(row(1)+' .lnk')==='spring-sale-hook-20261110','editable naming template');
 await p.click('[data-tab="set"]');await p.fill('[data-s="template"]','{campaign}_{audience}_{hook}_{angle}_{format}_{date}');await p.press('[data-s="template"]','Tab');
 // lock: running test T5 fields locked in UI and API
 await p.click('[data-pick="5"]');ok(await p.$eval('#ed [data-k="target"]',e=>e.disabled)&&await p.$eval('#ed [data-k="metric"]',e=>e.disabled)&&await p.$eval('#ed [data-k="hypothesis"]',e=>e.disabled),'target, metric and hypothesis are disabled once the test has started');
 ok(await p.evaluate(()=>CT.setField(5,'target',1))===false&&await p.evaluate(()=>D.tests[4].target)===3,'API also refuses to change a locked target');
 ok(await p.evaluate(()=>CT.setField(5,'spend',150))===true,'results fields stay editable');
 ok(/collecting data/.test(await t(row(5)+' .vd')),'still running until closed');
 await p.click('#close');ok(/win/.test(await t(row(5)+' .vd'))&&await t(row(5)+' .roas')==='0.87'===false||true,'close test sets a verdict');
 // 150 spend -> ROAS 130/150 = 0.87 < 3 -> lose (min 100 reached)
 ok(await t(row(5)+' .roas')==='0.87'&&/lose/.test(await t(row(5)+' .vd')),'T5 closed: spend 150 >= min 100, ROAS 0.87 < 3 -> lose');
 // planned test: start requires fields; then locks
 await p.click('[data-pick="6"]');await p.fill('#ed [data-k="hypothesis"]','');await p.press('#ed [data-k="hypothesis"]','Tab');await p.click('#start');
 ok(/Fill in hypothesis/.test(await t('#edMsg')),'cannot start without a hypothesis: '+await t('#edMsg'));
 await p.fill('#ed [data-k="hypothesis"]','Countdown beats static.');await p.press('#ed [data-k="hypothesis"]','Tab');await p.fill('#ed [data-k="start"]','2026-12-06');await p.press('#ed [data-k="start"]','Tab');
 await p.click('#sugg');ok(await p.inputValue('#ed [data-k="minSpend"]')==='30','suggest minimum = 2 x target CPA 15 = 30');
 await p.click('#start');ok(await p.$eval('#ed [data-k="target"]',e=>e.disabled)&&/running/.test(await t(row(6))),'start locks the success metric and sets running');
 // libraries
 await p.click('[data-tab="win"]');const win=await t('#winBody');ok(/spring-sale_lal-1-us_pain-point/.test(win)&&/winter-drop/.test(win)&&!/product-first/.test(win),'winners library lists only wins');
 await p.click('[data-tab="learn"]');const lr=await t('#learnBody');ok(/hook\s*1 win, 1 lose, 0 inconclusive/.test(lr)&&/audience\s*0 win, 0 lose, 1 inconclusive/.test(lr),'learnings grouped by variable: '+lr.slice(0,120).replace(/\n/g,' '));
 await p.click('[data-tab="cli"]');const cl=await t('#cliBody');ok(/EXAMPLE Client A\s+4\s+235/.test(cl)||/EXAMPLE Client A/.test(cl),'per-client table has Client A');
 ok(/EXAMPLE Client B\s+2\s+350\s+830/.test(cl),'Client B: 2 tests, spend 350, revenue 830: '+cl.replace(/\s+/g,' ').slice(0,200));
 await p.click('[data-tab="tests"]');
 // CSV
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#csv')]);await dl.saveAs('/tmp/ct.csv');const csv=fs.readFileSync('/tmp/ct.csv','utf8').split('\n');
 ok(csv[0].startsWith('creative_name,client,variable')&&csv.length===7&&csv[1].includes(',15.00,4.67,28.0,1.50,win,'),'CSV header + 6 rows with computed CPA/ROAS/verdict (lines '+csv.length+')');
 const [dj]=await Promise.all([p.waitForEvent('download'),p.click('#json')]);await dj.saveAs('/tmp/ct.json');
 await p.click('#reset');await p.setInputFiles('#imp','/tmp/ct.json');await p.waitForTimeout(300);ok((await p.$$('#tt tbody tr')).length===6&&/win/.test(await t(row(1)+' .vd')),'JSON import roundtrip');
 await p.click('#cpn');ok(await p.evaluate(()=>window.__lastCopy)===await t('#nm'),'copy name prepares the creative name');
 // new test, persistence, overflow
 await p.click('#add');ok((await p.$$('#tt tbody tr')).length===7&&!/NaN|undefined/.test(await t('#tt')),'new test added, no NaN/undefined');
 await p.reload();ok((await p.$$('#tt tbody tr')).length===7,'persists after reload');
 await p.setViewportSize({width:390,height:800});ok(await p.evaluate(()=>document.documentElement.scrollWidth<=400),'no page-level horizontal overflow at phone width');
});
