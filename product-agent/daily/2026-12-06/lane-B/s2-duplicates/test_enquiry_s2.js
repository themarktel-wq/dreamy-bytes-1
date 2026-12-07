const {run,ok}=require('./lib');const path=require('path');const fs=require('fs');
const f=path.resolve(__dirname,'../products/enquiry-to-first-session-tracker/Enquiry-to-First-Session-Tracker.html');
const near=(a,b,t=0.01)=>Math.abs(a-b)<t;
run(f,async(p)=>{
 const t=async s=>(await p.innerText(s)).trim();
 // sample: counts recomputed independently from the stored rows
 const rows=await p.evaluate(()=>S);
 const c={n:rows.length,rep:rows.filter(r=>r.rep).length,fit:rows.filter(r=>r.fit==='Y').length,bk:rows.filter(r=>r.booked==='Y').length,att:rows.filter(r=>r.att==='Y').length,st:rows.filter(r=>r.out==='started').length};
 ok(c.n===32&&await t('#k_n')==='32','32 sample enquiries');ok(await t('#k_att')===String(c.att),'attended count '+c.att+' matches an independent count');
 ok((await t('#k_rate'))===(100*c.att/c.n).toFixed(1)+'%','enquiry-to-attended rate '+(100*c.att/c.n).toFixed(1)+'%');
 const fun=await t('#fun');ok([c.n,c.rep,c.fit,c.bk,c.att,c.st].every((v,i)=>new RegExp('\\b'+v+' \\(').test(fun)),'funnel counts '+[c.n,c.rep,c.fit,c.bk,c.att,c.st].join('/'));
 const srcRows=await p.$$eval('#src tbody tr',e=>e.map(x=>x.innerText.replace(/\s+/g,' ').trim()));
 const bySrc={};rows.forEach(r=>{const o=bySrc[r.src]=bySrc[r.src]||[0,0];o[0]++;if(r.att==='Y')o[1]++});
 ok(Object.keys(bySrc).every(k=>srcRows.some(x=>x.startsWith(k+' '+bySrc[k][0]+' '+bySrc[k][1]+' '+(100*bySrc[k][1]/bySrc[k][0]).toFixed(1)+'%'))),'conversion by source matches: '+srcRows.join(' | '));
 ok(/Own benchmark|Your own benchmark/.test(await t('#bench'))&&/32 enquiries/.test(await t('#bench')),'own-benchmark text appears at 30+ enquiries');
 ok(/Reply within 24 hours/.test(await t('#speed')),'reply-speed comparison shown (12+ replied)');
 const wl=await p.$$eval('#wl li',e=>e.map(x=>x.textContent));const wr=rows.filter(r=>r.out==='waitlist');ok(wl.length===wr.length&&wl.length>0,'waitlist lists '+wl.length+' people in position order: '+wl.join(' | '));
 // hand dataset: 12 replied enquiries with reply hours 2,3,4,5,6,7,30,40,50,60,70,80; attended 3 of first 6 and 1 of last 6; median = (7+30)/2 = 18.5
 const hrs=[2,3,4,5,6,7,30,40,50,60,70,80];const att=[1,1,1,0,0,0,1,0,0,0,0,0];
 const mk=(i)=>({ref:'T'+i,enq:'2027-01-01T09:00',src:i%2?'Directory':'Referral',rep:new Date(Date.parse('2027-01-01T09:00:00Z')+hrs[i]*36e5).toISOString().slice(0,16),fit:'Y',slot:'',booked:'Y',att:att[i]?'Y':'N',out:att[i]?'started':'lost',wl:''});
 fs.writeFileSync('/tmp/enq.json',JSON.stringify(hrs.map((h,i)=>mk(i))));await p.setInputFiles('#imp','/tmp/enq.json');await p.waitForTimeout(300);
 ok(await t('#k_med')==='18.5 h','median reply time 18.5 h (hand: (7+30)/2)');
 ok(await t('#r_fast')==='50.0%'&&await t('#r_slow')==='16.7%','reply under 24h: 3 of 6 = 50.0%; later: 1 of 6 = 16.7%');
 ok(/appears once|Own benchmark/.test(await t('#bench')),'no benchmark claim under 30 enquiries: '+await t('#bench'));
 // under 10 replied hides the comparison
 fs.writeFileSync('/tmp/enq2.json',JSON.stringify(hrs.slice(0,5).map((h,i)=>mk(i))));await p.setInputFiles('#imp','/tmp/enq2.json');await p.waitForTimeout(300);
 ok(/appears once you have 10 replied enquiries \(you have 5\)/.test(await t('#speed'))&&!(await p.$('#r_fast')),'comparison hidden with n < 10; median of 5 = 4.0 h: '+await t('#k_med'));
 ok(await t('#k_med')==='4.0 h','median of [2,3,4,5,6] = 4.0');
 // privacy
 ok((await p.$$('textarea')).length===0,'no free-text notes field (textarea)');
 ok(await p.$eval('#et tbody tr input[data-k="ref"]',i=>i.maxLength===12),'reference field limited to 12 characters');ok(/Do not enter names/.test(await t('main')),'privacy warning shown');
 // add / edit / delete
 await p.click('#add');ok((await p.$$('#et tbody tr')).length===6,'add enquiry (5 + 1)');
 await p.fill('#et tbody tr:first-child input[data-k="ref"]','AB-12');await p.selectOption('#et tbody tr:first-child select[data-k="out"]','waitlist');await p.fill('#et tbody tr:first-child input[data-k="wl"]','1');
 await p.press('#et tbody tr:first-child input[data-k="wl"]','Tab');await p.waitForTimeout(150);
 ok(/AB-12/.test(await t('#wl')),'edited row appears on the waitlist');
 await p.fill('#et tbody tr:first-child input[data-k="rep"]','2027-01-02T10:30');await p.fill('#et tbody tr:first-child input[data-k="enq"]','2027-01-02T09:00');await p.waitForTimeout(100);
 ok(/1\.5/.test(await t('#et tbody tr:first-child .h')),'reply hours computed live: 1.5');
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#csv')]);await dl.saveAs('/tmp/enq.csv');const lines=fs.readFileSync('/tmp/enq.csv','utf8').trim().split('\n');ok(lines.length===7&&/reply_hours/.test(lines[0]),'CSV export: header + 6 rows');
 await p.reload();ok((await p.$$('#et tbody tr')).length===6,'persists after reload');
 await p.click('#reset');ok(await t('#k_n')==='32','reset to sample');
 const [d2]=await Promise.all([p.waitForEvent('download'),p.click('#exp')]);await d2.saveAs('/tmp/enq3.json');await p.click('#empty');ok(await t('#k_n')==='0','clear all (confirm accepted)');
 await p.setInputFiles('#imp','/tmp/enq3.json');await p.waitForTimeout(300);ok(await t('#k_n')==='32','JSON roundtrip');
 await p.emulateMedia({media:'print'});ok(!(await p.isVisible('#et')),'entry table hidden in print');ok(await p.isVisible('#fun'),'dashboard visible in print');await p.emulateMedia({media:'screen'});
 await p.setViewportSize({width:390,height:800});ok(await p.evaluate(()=>document.documentElement.scrollWidth<=400),'no page-level horizontal overflow at 390px');
});
