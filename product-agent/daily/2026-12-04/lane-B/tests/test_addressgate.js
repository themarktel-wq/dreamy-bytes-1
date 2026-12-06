const {run,ok}=require('./lib');const path=require('path');const fs=require('fs');
const f=path.resolve(__dirname,'../products/address-gate-cod-address-quality-checker/AddressGate.html');
run(f,async(p)=>{
 const t=async s=>(await p.innerText(s)).trim();
 const sc=(r,seen)=>p.evaluate(([r,seen])=>scoreAddress(r,seen),[r,seen||null]);
 const good={name:'Ali Raza',phone:'0300-1234567',address:'House 12, Street 5, Block C, Gulshan-e-Iqbal, near Al-Noor Masjid',city:'Karachi'};
 let r=await sc(good);ok(r.score===100&&r.missing.length===0&&r.grade==='Good','1 complete address scores 100: '+JSON.stringify(r));
 r=await sc({...good,phone:'+92 321 7654321'});ok(r.score===100,'2 +92 phone format accepted');
 r=await sc({...good,phone:'0092-300-1234567'});ok(r.score===100,'2b 0092 format accepted');
 r=await sc({...good,phone:'0211234567'});ok(r.missing.join()==='phone'&&r.score===80,'3 landline rejected, score 80');
 r=await sc({...good,phone:'0300-12345'});ok(r.missing.includes('phone'),'3b short phone rejected');
 r=await sc({name:'Z',phone:'03001234567',address:'Lahore',city:''});ok(r.missing.includes('length')&&r.missing.includes('number')&&r.missing.includes('street')&&r.missing.includes('landmark')&&r.score===35,'4 city-only address: missing length/number/street/landmark, score 35 (city and phone ok): '+r.score);
 r=await sc({...good,address:'Gulshan-e-Iqbal block C near Al-Noor Masjid main road'});ok(r.missing.join()==='number'&&r.score===80,'5 no digit -> missing number only');
 r=await sc({...good,address:'House 12, Street 5, Block C, Gulshan-e-Iqbal Karachi'});ok(r.missing.join()==='landmark'&&r.score===85,'6 no landmark -> 85');
 r=await sc({...good,city:'Narnia',address:'House 12, Street 5, Block C near Al-Noor Masjid'});ok(r.missing.join()==='city','7 unknown city flagged');
 r=await sc({...good,city:'',address:'House 12, Street 5, Block C near masjid, Lahore'});ok(!r.missing.includes('city'),'7b city taken from address text when field blank');
 r=await sc({name:'Hamza',phone:'0300-1111111',address:'Ghar number 45, Gali 3, Mohalla Shah Din, opposite Jamia Masjid',city:'Multan'});ok(r.score===100,'8 Roman Urdu address (gali, mohalla, opposite) scores 100');
 r=await p.evaluate((g)=>{const s={};scoreAddress(g,s);return scoreAddress(Object.assign({},g,{name:'Other'}),s)},good);ok(r.warnings.includes('duplicate')&&r.score===100,'duplicate phone is a warning, score unchanged');
 // UI single
 await p.fill('#name','Sana');await p.fill('#phone','0321 7654321');await p.fill('#city','Lahore');await p.fill('#addr','Shop 4 main market');await p.click('#check');
 ok(await t('#score')==='75','UI score 75 for short address (phone 20 + number 20 + street 20 + city 15): '+await t('#score'));
 const en=await t('#msgEn'),ur=await t('#msgUr');
 ok(/Hello Sana/.test(en)&&/complete delivery address/i.test(en)&&/landmark/i.test(en)&&!/house \/ shop/i.test(en),'English message asks the missing questions');
 ok(/Assalam o alaikum Sana/.test(ur)&&/nishani/.test(ur)&&/poora delivery address/.test(ur),'Roman Urdu message asks the missing questions');
 ok(!/YES/.test(en),'incomplete address message does not ask for YES');
 await p.fill('#addr',good.address);await p.fill('#name','Ali');await p.fill('#phone','0300-1234567');await p.fill('#city','Karachi');await p.click('#check');
 ok(await t('#score')==='100'&&/reply YES/.test(await t('#msgEn'))&&/YES likh/.test(await t('#msgUr')),'complete address -> confirm-with-YES messages');
 await p.click('[data-copy="msgEn"]');await p.waitForTimeout(300);ok((await p.evaluate(()=>window.__lastCopy))===(await t('#msgEn')),'Copy button prepares the English message text');ok(/Copied|Select and copy manually/.test(await t('[data-copy="msgEn"]')),'Copy button shows an honest result');
 // batch with quoted comma
 await p.click('#runBatch');const rows=await p.$$('#bt tbody tr');ok(rows.length===3,'batch default has 3 rows (got '+rows.length+')');
 const txt=await t('#bt tbody');ok(/100/.test(await t('#bt tbody tr:nth-child(1)')),'row1 (quoted commas) scores 100');
 ok(/Incomplete/.test(await t('#bt tbody tr:nth-child(3)')),'row3 incomplete');
 await p.fill('#batch','a,0300-1234567,"House 1, Street 2, near masjid",Karachi\nb,03001234567,"House 2, Street 2, near masjid",Karachi');await p.click('#runBatch');
 ok(/duplicate/.test(await t('#bt tbody tr:nth-child(2)')),'batch duplicate phone flagged on 2nd row (0300-1234567 vs 03001234567)');
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#exp')]);await dl.saveAs('/tmp/ag.csv');const csv=fs.readFileSync('/tmp/ag.csv','utf8').split('\n');
 ok(csv[0].startsWith('name,phone,address,city,score')&&csv.length===3&&/"House 1, Street 2, near masjid"/.test(csv[1]),'CSV export: header + 2 rows, commas quoted');
 // settings
 await p.fill('#settings [data-k="cities"]','karachi');await p.fill('#addr','House 1 Street 2 near masjid');await p.fill('#city','Lahore');await p.click('#check');ok(/City missing/.test(await t('#issues')),'editing the city list takes effect');
 await p.reload();ok((await p.inputValue('#settings [data-k="cities"]'))==='karachi','settings persist after reload');
 await p.click('#resetSet');ok((await p.inputValue('#settings [data-k="cities"]')).includes('lahore'),'reset lists');
 await p.setViewportSize({width:390,height:800});ok(await p.evaluate(()=>document.documentElement.scrollWidth<=400),'no page-level horizontal overflow at phone width');
});
