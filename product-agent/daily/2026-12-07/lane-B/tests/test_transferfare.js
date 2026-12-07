const {run,ok}=require('./lib');const path=require('path');const fs=require('fs');
const f=path.resolve(__dirname,'../products/transferfare-minimum-fare-and-margin-calculator/TransferFare.html');
const near=(a,b,t=0.01)=>Math.abs(a-b)<t;
run(f,async(p)=>{
 const t=async s=>(await p.innerText(s)).trim();
 // hand: cost per km = 280/11 + 12 + 60000/5000 = 49.4545; route 1: 18 km, 100% empty return -> 36 km -> 1780.36 + 800 driver + 300 fees = 2880.36
 ok(near(await p.evaluate(()=>window.costKm(S)),49.4545,0.001),'cost per km 49.45 (fuel 25.45 + maintenance 12 + fixed 12)');
 const r=await p.evaluate(()=>window.route(S,S.routes[0]));
 ok(near(r.kmd,36)&&near(r.cost,2880.3636,0.01),'route 1: 36 km driven, cost per trip 2,880.36');
 ok(near(r.be,3200.404,0.01),'break-even fare after 10% commission = 3,200.40');
 ok(near(r.minFare,4431.33,0.01),'minimum fare at 25% margin = 2880.36 / (0.90 - 0.25) = 4,431.33');
 ok(near(r.margin,0.17991,0.0001),'margin at the current fare 4,000 = 17.99%');
 ok(near(r.pp,4431.33/3,0.01),'per-person price for 3 passengers');
 // plug the minimum fare back: margin must equal the 25% target
 const back=await p.evaluate(()=>{const o=window.route(S,S.routes[0]);const comm=S.comm/100;return (o.minFare*(1-comm)-o.cost)/o.minFare});ok(near(back,0.25,1e-9),'plugging the minimum fare back gives exactly the 25% target margin');
 // deadhead effect: 0% empty return -> 18 km -> 890.18 + 1100 = 1990.18
 await p.fill('input[data-i="0"][data-k="dh"]','0');ok(near(await p.evaluate(()=>window.route(S,S.routes[0]).cost),1990.1818,0.01),'0% empty return: cost falls to 1,990.18');
 await p.fill('input[data-i="0"][data-k="dh"]','100');
 // commission effect: 20% -> minimum fare = 2880.36 / (0.80 - 0.25) = 5,236.98
 await p.fill('#f_comm','20');ok(near(await p.evaluate(()=>window.route(S,S.routes[0]).minFare),5237.0248,0.01),'commission 20%: minimum fare 5,237.02');
 await p.fill('#f_comm','80');ok(await p.evaluate(()=>window.route(S,S.routes[0]).minFare)===null&&/n\/a/.test(await t('#res tbody tr:first-child')),'commission 80% + 25% margin is impossible: shown as n/a, no crash');
 await p.fill('#f_comm','10');
 // waiting: route 2 waits 35 min, 30 free -> 5 min extra -> 5/15 x 500 = 166.67 ; route 1 waits 20 -> 0
 ok(near(await p.evaluate(()=>window.route(S,S.routes[1]).waitCharge),166.6667,0.01)&&await p.evaluate(()=>window.route(S,S.routes[0]).waitCharge)===0,'wait charge: 5 extra minutes = 166.67; within free wait = 0');
 // hourly driver: 100/hour, 30 min x (1 + 100%) = 1.0 h -> driver 100 -> cost 1780.36 + 100 + 300 = 2180.36
 await p.selectOption('#f_drv','hour');await p.fill('#f_drvv','100');ok(near(await p.evaluate(()=>window.route(S,S.routes[0]).cost),2180.3636,0.01),'hourly driver pay 100/h x 1 h: cost 2,180.36');
 await p.selectOption('#f_drv','trip');await p.fill('#f_drvv','800');
 // fixed vs meter: meter 70/km x 18 = 1,260 -> far below cost
 ok(/Fixed fare earns more/.test(await t('#res tbody tr:first-child')),'fixed fare vs meter comparison shown');
 const tbl=await t('#res tbody');ok(!/NaN|undefined|Infinity/.test(tbl),'no NaN/undefined');
 ok(/UK private-hire examples of GBP 0\.21 to 0\.34 per mile/.test(await t('main'))&&/UK only|apply to the UK only/.test(await t('main')),'UK reference box labelled UK only, not a default');
 ok((await p.$$eval('#inp input[type=number]',e=>e.filter(i=>/0\.7|0\.21|0\.34/.test(i.value)).length))===0,'no UK figures used as defaults');
 await p.selectOption('#qr','1');await p.fill('#qn','Mr Example');const q=await t('#quote');ok(/Mr Example/.test(q)&&/Airport to suburb/.test(q)&&/30 minutes/.test(q)&&/per 15 minutes/.test(q),'quote shows route, customer and wait terms');
 await p.click('#add');ok((await p.$$('#rt tbody tr')).length===5,'add route');await p.reload();ok((await p.$$('#rt tbody tr')).length===5,'persists after reload');
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#exp')]);await dl.saveAs('/tmp/tf.json');await p.click('#reset');ok((await p.$$('#rt tbody tr')).length===4,'reset');
 await p.setInputFiles('#imp','/tmp/tf.json');await p.waitForTimeout(300);ok((await p.$$('#rt tbody tr')).length===5,'JSON roundtrip');
 await p.emulateMedia({media:'print'});ok(!(await p.isVisible('#rt')),'route table hidden in print');ok(await p.isVisible('#quote'),'quote visible in print');await p.emulateMedia({media:'screen'});
 await p.setViewportSize({width:390,height:800});ok(await p.evaluate(()=>document.documentElement.scrollWidth<=400),'no page-level horizontal overflow at 390px');
});
