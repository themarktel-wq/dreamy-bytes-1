const {run,ok}=require('./lib');const path=require('path');const fs=require('fs');
const f=path.resolve(__dirname,'../products/retreat-alumni-rebooking-tracker/RetreatAlumniTracker.html');
run(f,async(p)=>{
 const t=async s=>(await p.innerText(s)).trim();
 // sample: 6 guests, all attended >=1; repeat (2+): A(3), B(2), F(2) = 3 -> 50.0%
 ok(await t('#k_unique')==='6','6 unique guests');ok(await t('#k_repeat')==='3','3 repeat guests');ok(await t('#k_rate')==='50%','repeat rate 50% (got '+await t('#k_rate')+')');
 ok(await t('#k_yes')==='3'&&await t('#k_maybe')==='2','rebook yes 3, maybe 2');ok(await t('#k_wait')==='1','1 on waitlist');
 // averages: A (5+5+4)/3=4.67 ; overall avg of guest avgs: A4.667,B4.5,C3,D5,E2,F4 => 23.167/6=3.861 -> 3.9
 ok(await t('#k_avg')==='3.9','average score 3.9 (got '+await t('#k_avg')+')');
 ok(/Spring Yoga Week 2026\s+4\s+4\s+4\.5/.test((await t('#ret tbody')).replace(/\n/g,' ').replace(/\t/g,' ').replace(/\s+/g,' ').replace(/(\d) (\d)/g,'$1 $2')),'retreat table: Spring 2026 has 4 guests, 4 scores, avg 4.5');
 // invites: consent Y & (yes|maybe): A,B,C,F (D no consent, E rebook no)
 ok(await t('#inv_n')==='4','invite list 4 (consent + yes/maybe)');
 await p.selectOption('#f_rebook','yes');ok(await t('#inv_n')==='3','yes only -> A,B,F = 3');
 await p.fill('#f_min','4.5');await p.dispatchEvent('#f_min','input');ok(await t('#inv_n')==='2','min score 4.5 -> A(4.67),B(4.5) = 2');
 await p.fill('#f_min','0');await p.dispatchEvent('#f_min','input');
 await p.fill('#f_month','oct');await p.dispatchEvent('#f_month','input');ok(await t('#inv_n')==='1','month contains oct -> F');
 await p.fill('#f_month','');await p.dispatchEvent('#f_month','input');
 await p.fill('#f_tag','vegan');await p.dispatchEvent('#f_tag','input');ok(await t('#inv_n')==='1','tag vegan -> B');await p.fill('#f_tag','');await p.dispatchEvent('#f_tag','input');
 await p.selectOption('#f_wait','Y');ok(await t('#inv_n')==='1','waitlist only -> B');await p.selectOption('#f_wait','N');
 await p.selectOption('#f_rebook','all');ok(await t('#inv_n')==='5','any rebook but consent only -> A,B,C,E,F = 5');await p.selectOption('#f_rebook','yes+maybe');
 // message merge
 await p.fill('#inv_ret','Autumn Silence 2027');await p.dispatchEvent('#inv_ret','input');
 await p.click('tr[data-inv="1"] [data-msg]');let m=await p.inputValue('#msg');ok(/Hi Guest A \(example\)/.test(m)&&/Autumn Silence 2027/.test(m)&&/The morning sessions/.test(m),'English message merges name, retreat, best thing');
 await p.selectOption('#lang','ur');m=await p.inputValue('#msg');ok(/Assalam o Alaikum Guest A/.test(m)&&/Autumn Silence 2027/.test(m)&&/The morning sessions/.test(m),'Roman Urdu message merges fields');
 // contacted + reminders. mocked today 2026-12-06: due = next<=today & consent Y : F (12-05) -> 1 ; A next 10-31 -> due too; C 12-20 not due
 const due=await t('#due');ok(/Guest F/.test(due)&&/Guest A/.test(due)&&!/Guest C/.test(due),'reminders list F and A (past due), not C');
 await p.click('tr[data-inv="6"] [data-contacted]');ok(!/Guest F/.test(await t('#due')),'marking F contacted clears reminder');
 ok(/2026-12-06/.test(await t('tr[data-id="6"]'))&&/2027-01-05/.test(await t('tr[data-id="6"]')),'last contacted today and next touch +30 days = 2027-01-05');
 // add guest with scores
 await p.fill('#gname','New Guest');await p.fill('#gcontact','n@example.com');await p.selectOption('#gret',['Spring Yoga Week 2025','Autumn Silence 2025']);
 await p.fill('[data-sc="Spring Yoga Week 2025"]','5');await p.fill('[data-sc="Autumn Silence 2025"]','4');await p.selectOption('#grebook','yes');await p.selectOption('#gconsent','Y');await p.click('#save');
 ok(await t('#k_unique')==='7'&&await t('#k_repeat')==='4','new repeat guest -> 7 unique, 4 repeat');ok(await t('#k_rate')==='57.1%','rate 57.1% (got '+await t('#k_rate')+')');
 // guest with no retreat is not counted as unique
 await p.fill('#gname','Prospect Only');await p.click('#save');ok(await t('#k_unique')==='7','guest with no retreats not counted as attended');
 // add retreat
 await p.fill('#rname','Winter Retreat 2027');await p.click('#addret');ok(/Winter Retreat 2027/.test(await t('#retlist')),'retreat added');
 // edit
 await p.click('tr[data-id="3"] [data-edit]');await p.fill('#gname','Guest C edited');await p.click('#save');ok(/Guest C edited/.test(await t('#t tbody')),'edit guest');
 // CSV roundtrip
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#csv')]);await dl.saveAs('/tmp/alumni.csv');const csv=fs.readFileSync('/tmp/alumni.csv','utf8');
 ok(/^"?name"?,/.test(csv)&&/Guest C edited/.test(csv)&&csv.trim().split('\n').length===9,'CSV has header + 8 guests (got '+csv.trim().split('\n').length+' lines)');
 const before=[await t('#k_unique'),await t('#k_repeat'),await t('#k_rate'),await t('#k_avg')];
 await p.click('#reset');ok(await t('#k_unique')==='6','reset');
 await p.setInputFiles('#imp','/tmp/alumni.csv');await p.waitForTimeout(300);
 const after=[await t('#k_unique'),await t('#k_repeat'),await t('#k_rate'),await t('#k_avg')];ok(JSON.stringify(before)===JSON.stringify(after),'CSV roundtrip keeps metrics '+before+' vs '+after);
 fs.writeFileSync('/tmp/alumni_bad.csv','a,b\n1,2\n');await p.setInputFiles('#imp','/tmp/alumni_bad.csv');await p.waitForTimeout(200);ok(await t('#k_unique')===after[0],'bad CSV rejected, data kept');
 await p.reload();ok(await t('#k_unique')===after[0],'persists after reload');
 await p.emulateMedia({media:'print'});ok(!(await p.isVisible('#f')),'form hidden in print');await p.emulateMedia({media:'screen'});
},"window.__TODAY='2026-12-06'");
