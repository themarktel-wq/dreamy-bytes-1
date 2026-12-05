const {run,ok}=require('./lib');const path=require('path');
const f=path.resolve(__dirname,'../products/no-show-policy-builder-and-cost-calculator/NoShowPolicyBuilder.html');
run(f,async(p)=>{
 const t=async s=>(await p.innerText(s)).trim();
 const set=async(id,v)=>{await p.fill('#'+id,String(v));await p.dispatchEvent('#'+id,'input')};
 // example: 20 spw * 46 wks * 8% = 73.6 missed; loss = 73.6*90 = 6624; fee 50% of 90 = 45; recovered = 73.6*45*0.6 = 1987.2; net = 4636.8
 ok(await t('#k_missed')==='73.6','missed sessions 73.6');ok(await t('#k_loss')==='$6,624','yearly loss $6,624 (got '+await t('#k_loss')+')');
 ok(await t('#k_fee')==='$45','fee per missed session $45');ok(await t('#k_rec')==='$1,987.2','recovered $1,987.2 (got '+await t('#k_rec')+')');ok(await t('#k_net')==='$4,636.8','net lost $4,636.8 (got '+await t('#k_net')+')');
 let pol=await t('#policy');
 ok(/at least 24 hours/.test(pol)&&/50% of the session fee \(\$45\)/.test(pol),'policy mentions 24h and 50% fee');ok(/Insurance\./.test(pol)&&/Online and phone/.test(pol),'insurance and telehealth lines present');
 ok(/Example Counselling Practice/.test(await t('#ack'))&&/24 hours/.test(await t('#ack')),'acknowledgement names practice and notice');
 // variants
 await p.selectOption('#ftype','full');ok(/the full session fee \(\$90\)/.test(await t('#policy')),'full fee text');ok(await t('#k_fee')==='$90','full fee 90');
 ok(await t('#k_rec')==='$3,974.4','recovered with full fee 73.6*90*0.6=3974.4 (got '+await t('#k_rec')+')');
 await p.selectOption('#ftype','flat');await set('famt',30);ok(/a flat fee of \$30/.test(await t('#policy')),'flat fee text');ok(await t('#k_fee')==='$30','flat fee 30');
 await set('famt',500);ok(await t('#k_fee')==='$90','flat fee capped at session fee');
 await set('notice',48);ok(/at least 48 hours/.test(await t('#policy')),'notice 48');
 await p.uncheck('#tele');await p.uncheck('#ins');pol=await t('#policy');ok(!/Online and phone/.test(pol)&&!/Insurance\./.test(pol),'toggles remove telehealth and insurance');
 await p.uncheck('#x_ill');await p.uncheck('#x_emg');await p.uncheck('#x_tech');await p.uncheck('#x_first');ok(!/Exceptions/.test(await t('#policy')),'no exceptions section when none chosen');
 await p.check('#x_first');ok(/first late cancellation is waived/.test(await t('#policy')),'only first-waived exception');
 await p.selectOption('#collect','card');ok(/card you have given us on file/.test(await t('#policy')),'card on file collection');
 await set('notice',0);ok(/as early as you can/.test(await t('#policy')),'zero notice wording');
 // zero rate
 await set('nsr',0);ok(await t('#k_loss')==='$0'&&await t('#k_net')==='$0','0% no-show rate -> $0');
 await p.reload();ok(await p.inputValue('#notice')==='0','settings persist after reload');
 await p.click('#c_policy');ok((await p.evaluate(()=>window.__copied)).startsWith('Cancellation and missed-session policy'),'copy button copies policy');
 await p.click('#reset');ok(await p.inputValue('#notice')==='24'&&await t('#k_loss')==='$6,624','reset restores example');
 await p.emulateMedia({media:'print'});ok(!(await p.isVisible('#reset')),'inputs hidden in print');await p.emulateMedia({media:'screen'});
 ok(/not legal advice/i.test(await p.innerText('body')),'disclaimer visible');
});
