const {run,ok}=require('./lib');const path=require('path');const fs=require('fs');
const f=path.resolve(__dirname,'../products/enquiry-to-first-session-tracker/EnquiryTracker.html');
run(f,async(p)=>{
 const t=async s=>(await p.innerText(s)).trim();
 ok(await t('#f_enq')==='12'&&await t('#f_rep')==='11'&&await t('#f_fit')==='11','funnel: 12 enquiries, 11 replied, 11 fit screened');
 ok(await t('#f_off')==='7'&&await t('#f_book')==='7'&&await t('#f_att')==='6'&&await t('#f_start')==='6','funnel: 7 offered, 7 booked, 6 attended, 6 started');
 ok(await t('#conv')==='50%','enquiry to started 50% (got '+await t('#conv')+')');
 const src=async s=>(await t(`tr[data-src="${s}"]`)).replace(/\s+/g,' ');
 ok(/Referral 3 3 100%/.test(await src('Referral')),'Referral 3/3 100%: '+await src('Referral'));ok(/Directory 3 2 66.7%/.test(await src('Directory')),'Directory 2/3 66.7%');ok(/Website 4 1 25%/.test(await src('Website')),'Website 1/4 25%');ok(/Social media 2 0 0%/.test(await src('Social media')),'Social 0/2 0%');
 ok(await t('#median')==='2 hours','median reply 2 hours (got '+await t('#median')+')');
 const sp=async i=>(await t(i)).replace(/\s+/g,' ');
 ok(/Under 24 hours 7 4 57.1%/.test(await sp('#sp_fast')),'fast replies: 7 enquiries, 4 started, 57.1% ('+await sp('#sp_fast')+')');ok(/24 hours or more 4 2 50%/.test(await sp('#sp_slow')),'slow replies: 4, 2 started, 50%');
 ok(/M\.N\./.test(await t('#wlist li:nth-child(1)'))&&/S\.T\./.test(await t('#wlist li:nth-child(2)')),'waitlist sorted by position');
 ok(/^2$/.test((await t('tr[data-id="1"] td:nth-child(4)')))||await t('tr[data-id="1"] td:nth-child(4)')==='2','row 1 reply hours = 2');
 ok(await t('tr[data-id="2"] td:nth-child(4)')==='30','row 2 reply hours = 30');
 // n<10 hides the speed comparison: delete 2 replied rows -> 9 replied
 await p.click('tr[data-id="12"] [data-del]');await p.click('tr[data-id="11"] [data-del]');ok(await p.isVisible('#sp_hidden')&&/at least 10/.test(await t('#sp_hidden')),'comparison hidden with fewer than 10 replied (9)');
 await p.click('#reset');ok(await t('#f_enq')==='12','reset restores 12');
 // add enquiry with reply before enquiry rejected (dialog accepted by lib)
 await p.fill('#ref','Z.Z.');await p.fill('#enq','2026-11-20T10:00');await p.fill('#rep','2026-11-19T10:00');await p.click('#save');ok(await t('#f_enq')==='12','reply before enquiry is rejected');
 await p.fill('#rep','2026-11-20T10:30');await p.selectOption('#src','Referral');await p.selectOption('#out','Started');await p.click('#save');
 ok(await t('#f_enq')==='13'&&await t('#f_start')==='7','added enquiry updates funnel');ok(await t('tr[data-id="100"] td:nth-child(4)')==='0.5','new row reply 0.5 hours');
 await p.click('tr[data-id="100"] [data-edit]');await p.selectOption('#out','Lost');await p.click('#save');ok(await t('#f_start')==='6','edit outcome to Lost lowers started');
 const labels=(await p.$$eval('#f label',l=>l.map(x=>x.textContent))).join('|');ok(!/notes|reason|issue|diagnos/i.test(labels),'no notes or clinical field: '+labels);
 ok(/do not enter clinical details/i.test(await p.innerText('body')),'privacy warning visible');
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#csv')]);await dl.saveAs('/tmp/enq.csv');const csv=fs.readFileSync('/tmp/enq.csv','utf8');
 ok(/^"?ref"?,"?source"?/.test(csv)&&csv.trim().split('\n').length===14,'CSV header + 13 rows ('+csv.trim().split('\n').length+')');
 const before=[await t('#f_enq'),await t('#f_start'),await t('#median')];await p.click('#reset');await p.setInputFiles('#imp','/tmp/enq.csv');await p.waitForTimeout(300);
 ok(JSON.stringify([await t('#f_enq'),await t('#f_start'),await t('#median')])===JSON.stringify(before),'CSV roundtrip keeps funnel and median');
 fs.writeFileSync('/tmp/enqbad.csv','a,b\n1,2\n');await p.setInputFiles('#imp','/tmp/enqbad.csv');await p.waitForTimeout(200);ok(await t('#f_enq')==='13','bad CSV rejected');
 await p.reload();ok(await t('#f_enq')==='13','persists after reload');
 await p.emulateMedia({media:'print'});ok(!(await p.isVisible('#f')),'form hidden in print');await p.emulateMedia({media:'screen'});
});
