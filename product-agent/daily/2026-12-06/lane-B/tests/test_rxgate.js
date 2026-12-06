const {run,ok}=require('./lib');const path=require('path');const fs=require('fs');
const f=path.resolve(__dirname,'../products/rx-completeness-gate-and-remake-log/RxGate.html');
run(f,async(p)=>{
 const t=async s=>(await p.innerText(s)).trim();const row=async d=>(await t(`tr[data-doc="${d}"]`)).replace(/\s+/g,' ');
 ok(await t('#k_cases')==='10'&&await t('#k_rem')==='3','10 cases, 3 remakes');
 ok(await t('#k_rate')==='30','overall 30 remakes per 100 cases (got '+await t('#k_rate')+')');ok(await t('#k_cost')==='$300','extra cost $300');
 ok(/Dr\. Adams Dental 5 1 20 /.test(await row(1)),'Adams 1/5 = 20 per 100: '+await row(1));ok(/Bright Smile Clinic 3 2 66\.7 /.test(await row(2)),'Bright 2/3 = 66.7: '+await row(2));ok(/Cedar Family Dentistry 2 0 0 /.test(await row(3)),'Cedar 0 per 100');
 // completeness: A-102 missing 1 of 12 required = 91.7; A-103 2/12 = 83.3 ; avg of Adams = (100+91.7+83.3+100+100)/5 = 95
 ok(/ 95% /.test(await row(1)),'Adams average completeness 95%: '+await row(1));
 ok(await t('#k_inc')==='4','4 cases arrived incomplete (A-102, A-103, B-202, C-302)');
 ok(/Rx incomplete 1 \$85/.test((await t('tr[data-k="Rx incomplete"]')).replace(/\s+/g,' ')),'cause breakdown');ok(/Lab-side 1 \$95/.test((await t('tr[data-k="Lab-side"]')).replace(/\s+/g,' ')),'responsibility breakdown');
 // intake gate
 await p.fill('#icase','A-106');await p.selectOption('#idoc','1');await p.click('#all');ok(await t('#pct')==='100%'&&/Complete/.test(await t('#gate')),'all ticked: 100% complete');ok(/is complete and we have started/.test(await p.inputValue('#msg')),'complete message');
 await p.uncheck('[data-f="Shade"]');await p.uncheck('[data-f="Enclosure: bite"]');ok(await t('#pct')==='83.3%','two of 12 missing -> 83.3% (got '+await t('#pct')+')');
 const m=await p.inputValue('#msg');ok(/Hello Maria,/.test(m)&&/- Shade/.test(m)&&/- Enclosure: bite/.test(m)&&/case A-106/.test(m),'message addressed to designated contact (first name) and lists missing items');
 await p.selectOption('#idoc','2');ok(/Hello Tom,/.test(await p.inputValue('#msg')),'message switches to Bright Smile contact');await p.selectOption('#idoc','1');
 // optional field does not count
 await p.uncheck('[data-f="Special instructions"]');ok(await t('#pct')==='83.3%','optional item unticked does not change completeness');
 // make special instructions required -> 3 of 13 missing = 76.9
 await p.check('[data-req="12"]');await p.uncheck('[data-f="Special instructions"]');ok(await t('#pct')==='76.9%','making it required: 3 of 13 missing -> 76.9% (got '+await t('#pct')+')');await p.uncheck('[data-req="12"]');
 await p.click('#saveintake');ok(await t('#k_cases')==='11'&&/Dr\. Adams Dental 6 /.test(await row(1)),'saved case increments Adams to 6');ok(await t('#k_inc')==='5','incomplete count 5 (got '+await t('#k_inc')+')');
 // add account + new required item
 await p.fill('#ndoc','Dr. Evans');await p.fill('#ncon','Priya (office)');await p.click('#adddoc');ok(/Dr\. Evans/.test(await t('#docs')),'account added');
 await p.fill('#newfield','Opposing arch info');await p.click('#addfield');ok(/Opposing arch info/.test(await t('#checks')),'new required item added to gate');
 // remake log
 await p.fill('#rcase','A-106');await p.selectOption('#rdoc','1');await p.fill('#rprod','Zirconia crown');await p.selectOption('#rcause','Shade information');await p.selectOption('#rresp','Dentist-side');await p.fill('#rcost','60');await p.fill('#rdate','2026-12-02');await p.click('#rsave');
 ok(await t('#k_rem')==='4'&&await t('#k_cost')==='$360','remake added: 4 remakes, $360');ok(/Dr\. Adams Dental 6 2 33\.3 /.test(await row(1)),'Adams 2/6 = 33.3: '+await row(1));
 await p.fill('#ncause','Impression distortion');await p.click('#addcause');ok((await p.$$eval('#rcause option',o=>o.map(x=>x.textContent))).includes('Impression distortion'),'cause category added');
 // delete remake
 await p.click('#rlog tbody tr:first-child [data-delr]');ok(await t('#k_rem')==='3','remake deleted');
 // CSV
 const [d1]=await Promise.all([p.waitForEvent('download'),p.click('#csvr')]);await d1.saveAs('/tmp/rx_rem.csv');const c1=fs.readFileSync('/tmp/rx_rem.csv','utf8');ok(/^date,case,dentist/.test(c1)&&c1.trim().split('\n').length===4,'remakes CSV header + 3 rows');
 const [d2]=await Promise.all([p.waitForEvent('download'),p.click('#csvi')]);await d2.saveAs('/tmp/rx_cases.csv');const c2=fs.readFileSync('/tmp/rx_cases.csv','utf8');ok(/completeness_pct/.test(c2)&&/A-103/.test(c2)&&/83\.3/.test(c2)&&c2.trim().split('\n').length===12,'cases CSV 11 rows (got '+c2.trim().split('\n').length+') '+JSON.stringify(c2.split('\n').slice(-3)));
 await p.reload();ok(await t('#k_cases')==='11','persists after reload');
 await p.click('#reset');ok(await t('#k_cases')==='10','reset');
 ok(!/patient name/i.test(await p.innerText('#checks')),'no patient name field');ok(/not patient names/i.test(await p.innerText('body')),'privacy note visible');
 await p.emulateMedia({media:'print'});ok(!(await p.isVisible('#rf')),'forms hidden in print');await p.emulateMedia({media:'screen'});
});
