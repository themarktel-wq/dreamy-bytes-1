const {run,ok}=require('./lib');const path=require('path');const fs=require('fs');
const f=path.resolve(__dirname,'../products/roundboard-daily-feeding-medication-and-incident-board/RoundBoard.html');
run(f,async(p)=>{
 const t=async s=>(await p.innerText(s)).trim();
 ok(await t('#c_dogs')==='5','5 dogs in residence today (Pepper arrives later)');
 ok(await t('#c_tasks')==='16','16 tasks: 10 feeds + 6 med doses');
 ok(await t('#c_over')==='7','7 overdue at mocked 13:30 (AM tasks 6 + Milo midday 1)');
 const first='.task:has-text("Rex") >> nth=0';
 const cb='input[data-chk="2026-12-03|1|F|AM"]';
 await p.click(cb);ok(await p.isChecked(cb)===false,'check-off without initials is refused');
 ok(await t('#c_done')==='0','still 0 done');
 await p.fill('#who','jd');await p.check(cb);
 ok(await t('#c_done')==='1'&&await t('#c_over')==='6','with initials: done 1, overdue 6');
 ok(/done JD 13:30/.test(await t('.task[data-k="2026-12-03|1|F|AM"]')),'timestamp and initials recorded');
 await p.reload();ok(await t('#c_done')==='1','check-off persists after reload');
 await p.fill('#who','jd');
 // PM tasks not overdue at 13:30; midday med for Milo overdue
 ok(!/OVERDUE/.test(await t('.task[data-k="2026-12-03|1|F|PM"]')),'PM feed not overdue at 13:30');
 ok(/OVERDUE/.test(await t('.task[data-k="2026-12-03|3|M0|MID"]')),'Milo midday eye drops overdue');
 await p.check('input[data-chk="2026-12-03|3|M0|MID"]');ok(await t('#c_over')==='5','med done clears overdue');
 await p.uncheck('input[data-chk="2026-12-03|3|M0|MID"]');ok(await t('#c_over')==='6','uncheck restores overdue');
 // grace edit
 await p.fill('#grace','240');await p.dispatchEvent('#grace','change'); const overG=await t('#c_over');ok(overG==='5','grace 240: AM tasks still overdue (08:00+4h=12:00), midday not: got '+overG);
 await p.fill('#grace','60');await p.dispatchEvent('#grace','change');
 // handoff
 await p.fill('#hand','Bruno ate slowly, watch him');await p.reload();ok(await p.inputValue('#hand')==='Bruno ate slowly, watch him','handoff note persists');
 // add dog + med
 await p.fill('#run','D1');await p.fill('#dn','Zed');await p.fill('#da','2026-12-03');await p.fill('#dl','2026-12-05');await p.fill('#food','Kibble 1 cup');await p.click('#dsave');
 ok(await t('#c_dogs')==='6','add dog -> 6 in residence');
 await p.selectOption('#mdog',{label:'D1 Zed'});await p.fill('#mn','Prednisone');await p.fill('#ms','5 mg tablet');await p.fill('#md','half tablet');await p.fill('#m1','2026-12-03');await p.fill('#m2','2026-12-05');await p.click('#msave');
 const nt=await t('#c_tasks');ok(nt==='19','tasks 16 + 2 feeds + 1 med = 19, got '+nt);
 // incident
 await p.fill('#idt','2026-12-03T10:30');await p.fill('#iwhat','Dog vomited after breakfast');await p.fill('#iact','Monitored, owner called');await p.click('#isave');
 ok(await t('#c_inc')==='2','incident added -> 2');ok(/vomited/.test(await t('#inc tbody')),'incident row shown');
 // other days
 await p.fill('#day','2026-12-02');await p.dispatchEvent('#day','change');
 ok(await t('#c_tasks')==='12'&&await t('#c_over')==='12','yesterday: 12 tasks, all overdue (past day)');
 await p.fill('#day','2026-12-04');await p.dispatchEvent('#day','change');ok(await t('#c_over')==='0','future day: nothing overdue');
 await p.fill('#day','2026-12-03');await p.dispatchEvent('#day','change');
 // medication record contains administered
 ok(/Prednisone/.test(await p.evaluate(()=>document.querySelector('#mr_t tbody').textContent)),'medication record lists Prednisone');
 // print
 await p.evaluate(()=>{window.print=()=>{};window.__KEEPPRINT=true});
 await p.click('#pshift');await p.emulateMedia({media:'print'});
 ok(await p.isVisible('#shiftSheet'),'shift sheet visible in print');ok(!(await p.isVisible('#medRecord')),'med record hidden in shift print');ok(!(await p.isVisible('#df')),'forms hidden in print');
 await p.emulateMedia({media:'screen'});await p.click('#pmeds');await p.emulateMedia({media:'print'});
 ok(await p.isVisible('#medRecord')&&!(await p.isVisible('#shiftSheet')),'medication record print view');await p.emulateMedia({media:'screen'});
 // JSON roundtrip + reset + bad import
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#exp')]);await dl.saveAs('/tmp/rb.json');
 await p.click('#reset');ok(await t('#c_dogs')==='5','reset');
 await p.setInputFiles('#imp','/tmp/rb.json');await p.waitForTimeout(300);ok(await t('#c_dogs')==='6','JSON import roundtrip');
 fs.writeFileSync('/tmp/rbbad.json','{"x":1}');await p.setInputFiles('#imp','/tmp/rbbad.json');await p.waitForTimeout(200);ok(await t('#c_dogs')==='6','bad import rejected');
},"window.__TODAY='2026-12-03';window.__NOW='13:30'");
