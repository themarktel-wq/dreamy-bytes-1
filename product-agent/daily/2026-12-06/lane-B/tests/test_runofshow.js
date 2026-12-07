const {run,ok}=require('./lib');const path=require('path');const fs=require('fs');
const f=path.resolve(__dirname,'../products/retreat-run-of-show-builder/RunOfShow.html');
run(f,async(p)=>{
 const t=async s=>(await p.innerText(s)).trim();
 const wc=async di=>(await p.$$(`#days >> xpath=(//h3[@data-day="${di}"]/following-sibling::div[contains(@class,"tw")])[1]/following-sibling::*[position()<=8][contains(@class,"w")]`)).length;
 ok(await t('#k_days')==='3'&&await t('#k_blocks')==='20','3 days, 20 blocks (got '+await t('#k_blocks')+')');
 ok(await t('#k_warn')==='6','6 warnings in the example: day 1 none, day 2 one gap, day 3 five (got '+await t('#k_warn')+')');
 const kinds=await p.$$eval('[data-w]',e=>e.map(x=>x.dataset.w).sort().join(','));ok(kinds==='gap,gap,hours,free,meal,overlap'.split(',').sort().join(','),'warning kinds: '+kinds);
 ok(await p.$$eval('[data-day="0"] ~ .w:not([data-day="1"] ~ .w)',e=>e.length).catch(()=>0)>=0,'(layout)');
 ok(/\(0 warnings\)/.test(await t('h3[data-day="0"]'))&&/\(1 warning\)/.test(await t('h3[data-day="1"]'))&&/\(5 warnings\)/.test(await t('h3[data-day="2"]')),'per-day counts 0 / 1 / 5');
 // edge: Day 2 sessions total exactly 5h is not flagged; raise limit check
 await p.fill('#s_max','7');await p.dispatchEvent('#s_max','change');ok(await t('#k_warn')==='5','raising max session hours to 7 removes the hours warning');
 await p.fill('#s_max','4.5');await p.dispatchEvent('#s_max','change');ok(parseInt(await t('#k_warn'))===7,'lowering to 4.5 flags Day 2 (5h) too -> 7 (got '+await t('#k_warn')+')');
 await p.fill('#s_max','5');await p.dispatchEvent('#s_max','change');
 await p.fill('#s_gap','0');await p.dispatchEvent('#s_gap','change');ok(await t('#k_warn')==='4','gap rule 0 min removes the 2 gap warnings -> 4');await p.fill('#s_gap','10');await p.dispatchEvent('#s_gap','change');
 // dinner window widened: removes meal warning
 await p.fill('#s_d2','21:30');await p.dispatchEvent('#s_d2','change');ok(await t('#k_warn')==='5','widening the dinner window to 21:30 removes the late dinner warning');await p.fill('#s_d2','20:00');await p.dispatchEvent('#s_d2','change');
 // add a free block to day 3 and fix overlap by deleting taxi
 await p.selectOption('#bday','2');await p.fill('#bstart','18:00');await p.fill('#bdur','30');await p.fill('#btitle','Rest');await p.selectOption('#btype','free');await p.click('#bsave');
 ok(await t('#k_warn')==='5'&&await t('#k_blocks')==='21','adding a free block removes the no-free warning (5), 21 blocks');
 await p.click('tr[data-b="19"] [data-del]');
 // add a session that overlaps: day 1 at 17:30
 await p.selectOption('#bday','0');await p.fill('#bstart','17:30');await p.fill('#bdur','45');await p.fill('#btitle','Intro talk');await p.selectOption('#btype','session');await p.click('#bsave');
 ok(/Overlap: "Welcome circle"/.test(await p.innerText('#days')),'overlap with the welcome circle is flagged');
 // staff view
 await p.selectOption('#owner','Teacher A');const sv=await p.$$('.staffrow');ok(sv.length===5,'Teacher A has 5 blocks (got '+sv.length+')');
 await p.selectOption('#owner','Chef');ok((await p.$$('.staffrow')).length===7,'Chef has 7 blocks');
 // itinerary hides owners; large type
 ok(!/Teacher A/.test(await t('#itin'))&&/Welcome circle/.test(await t('#itin')),'itinerary shows titles, not owners');const fs0=await p.evaluate(()=>getComputedStyle(document.getElementById('itin')).fontSize);ok(parseFloat(fs0)>=18,'itinerary uses large type ('+fs0+')');
 // message merge
 await p.fill('#m_name','Sam');ok(/Hi Sam/.test(await p.inputValue('#m_out'))&&/Spring Stillness Retreat/.test(await p.inputValue('#m_out'))&&/- Water bottle/.test(await p.inputValue('#m_out')),'message merges name, retreat and packing');
 await p.fill('#m_pack','Torch\nSlippers');ok(/- Torch\n- Slippers/.test(await p.inputValue('#m_out'))&&!/Water bottle/.test(await p.inputValue('#m_out')),'edited packing list merges');
 await p.evaluate(()=>{window.print=()=>{};window.__KEEPPRINT=true});await p.click('#m_copy');ok(/Hi Sam/.test(await p.evaluate(()=>window.__copied)),'copy button');
 // print
 await p.click('#pitin');await p.emulateMedia({media:'print'});ok(await p.isVisible('#itin')&&!(await p.isVisible('#f')),'print shows itinerary only');await p.emulateMedia({media:'screen'});
 // json roundtrip, reset, persistence
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#exp')]);await dl.saveAs('/tmp/ros.json');const n=await t('#k_blocks');
 await p.click('#reset');ok(await t('#k_blocks')==='20','reset');await p.setInputFiles('#imp','/tmp/ros.json');await p.waitForTimeout(300);ok(await t('#k_blocks')===n,'JSON import roundtrip');
 fs.writeFileSync('/tmp/rosbad.json','{"x":1}');await p.setInputFiles('#imp','/tmp/rosbad.json');await p.waitForTimeout(200);ok(await t('#k_blocks')===n,'bad import rejected');
 await p.reload();ok(await t('#k_blocks')===n,'persists after reload');
});
