const {run,ok}=require('./lib');const path=require('path');const fs=require('fs');
const f=path.resolve(__dirname,'../products/janibid-commercial-cleaning-bid-calculator/JaniBid.html');
const near=(a,b,t=0.01)=>Math.abs(a-b)<t;
// independent hand model of the sample: office 5000 sf @2000, restrooms 300 @300, lobby 700 @1000, each twice a week; labour 12/h, supervision 10%, supplies 80, equipment 40, travel 20 min + 5 per visit, overhead 12%, margin 20%, setup 15 min/visit, 52/12 weeks per month
function hand(areas,margin){const w=52/12;let hw=0,vis=0;for(const a of areas){hw+=a.sf/a.rate*a.t*a.f;vis=Math.max(vis,a.f)}hw+=0.25*vis;const hm=hw*w;const lab=hm*12;const sup=lab*.1;const trav=vis*w*(20/60*12+5);const sub=lab+sup+80+40+trav;const cost=sub*1.12;return {hw,hm,cost,price:cost/(1-margin),visits:vis*w}}
const base=[{sf:5000,rate:2000,t:1,f:2},{sf:300,rate:300,t:1,f:2},{sf:700,rate:1000,t:1,f:2}];
run(f,async(p)=>{
 const t=async s=>(await p.innerText(s)).trim();const h=hand(base,.2);
 ok(near(h.hw,8.9)&&near(h.hm,38.5667,0.001),'hand: 8.4 cleaning hours + 0.5 setup = 8.9 per week = 38.57 per month');
 const b=await p.evaluate(()=>window.bid(S,S.areas));
 ok(near(b.hoursW,8.9)&&near(b.hoursM,h.hm,0.001),'tool hours match: 8.90 / week, 38.57 / month');
 ok(near(b.cost,h.cost,0.01)&&near(b.cost,791.93,0.01),'monthly cost 791.93 (labour 462.80 + supervision 46.28 + supplies 80 + equipment 40 + travel 78, plus 12% overhead)');
 ok(near(b.price,h.price,0.01)&&near(b.price,989.91,0.01),'price = cost / (1 - 20%) = 989.91');
 ok(near(b.price*(1-0.2),b.cost,0.001),'margin formula check: price x (1 - margin) = cost (not cost x 1.20)');
 ok(near(b.perMonth,989.91/6000,0.0001)&&near(b.perVisit,989.91/(2*52/12),0.01),'per sq ft per month 0.165, per visit 114.22');
 ok(/Inside the public range/.test(await t('#flag')),'0.165 is inside the editable 0.10 to 0.20 range');
 ok(/Public guide values, not a rule/.test(await t('#flag')),'range labelled as public guide values, not a rule');
 // frequency scaling: all areas once a week -> weekly hours 4.2 + 0.25 = 4.45
 const once=await p.evaluate(()=>window.bid(S,S.areas.map(a=>Object.assign({},a,{f:1}))));const h1=hand(base.map(a=>Object.assign({},a,{f:1})),.2);
 ok(near(once.hoursW,4.45)&&near(once.price,h1.price,0.01)&&once.price<b.price,'frequency 2 -> 1 per week: hours 4.45, price '+once.price.toFixed(2)+' (hand '+h1.price.toFixed(2)+')');
 await p.fill('#at tbody tr:nth-child(1) input[data-k="f"]','3');ok(near(await p.evaluate(()=>window.bid(S,S.areas).hoursW),(2.5*3+2+1.4)+0.25*3,0.001),'editing frequency in the table changes the hours');await p.fill('#at tbody tr:nth-child(1) input[data-k="f"]','2');
 // margin change
 await p.fill('#f_margin','30');ok(near(await p.evaluate(()=>window.bid(S,S.areas).price),791.93/0.7,0.01),'margin 30% -> price 1,131.33');await p.fill('#f_margin','20');
 // drop an area: untick restrooms
 await p.uncheck('#at tbody tr:nth-child(2) input[type=checkbox]');const dropHand=hand([base[0],base[2]],.2);ok(near(await p.evaluate(()=>window.bid(S,S.areas).price),dropHand.price,0.01),'drop restrooms: price '+dropHand.price.toFixed(2));
 await p.check('#at tbody tr:nth-child(2) input[type=checkbox]');
 const wi=await t('#wi tbody');ok(/Drop: Restrooms/.test(wi)&&/Margin \+5 points/.test(wi),'what-if table lists margin and drop scenarios');
 const prop=await t('#prop');ok(/Open office/.test(prop)&&/Total per month: \$ 990/.test(prop),'proposal itemised by area with total $ 990');
 // proposal allocation sums to the price
 const alloc=await p.$$eval('#prop tbody tr td:last-child',e=>e.map(x=>parseInt(x.textContent.replace(/[^0-9]/g,''))));ok(Math.abs(alloc.reduce((a,x)=>a+x,0)-990)<=2,'itemised amounts add up to the total (rounding): '+alloc.join('+'));
 // out of range flags
 await p.fill('#at tbody tr:nth-child(1) input[data-k="rate"]','400');ok(/Above the public range/.test(await t('#flag')),'slow production rate pushes the bid above the range and is flagged');
 await p.fill('#at tbody tr:nth-child(1) input[data-k="rate"]','2000');
 await p.fill('#f_blo','0.2');await p.fill('#f_bhi','0.3');ok(/Below the public range/.test(await t('#flag')),'range is editable');await p.fill('#f_blo','0.1');await p.fill('#f_bhi','0.2');
 await p.selectOption('#f_basis','visit');ok(/Below the public range/.test(await t('#flag')),'range basis can be switched to per visit');await p.selectOption('#f_basis','month');
 ok(!/NaN|undefined|Infinity/.test(await t('main')),'no NaN/undefined');
 await p.uncheck('#at tbody tr:nth-child(1) input[type=checkbox]');await p.uncheck('#at tbody tr:nth-child(2) input[type=checkbox]');await p.uncheck('#at tbody tr:nth-child(3) input[type=checkbox]');ok(/Add an area/.test(await t('#flag')),'no areas selected shows a message, no crash');
 await p.click('#reset');await p.click('#add');ok((await p.$$('#at tbody tr')).length===4,'add area');await p.reload();ok((await p.$$('#at tbody tr')).length===4,'persists after reload');
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#exp')]);await dl.saveAs('/tmp/jb.json');await p.click('#reset');ok((await p.$$('#at tbody tr')).length===3,'reset');
 await p.setInputFiles('#imp','/tmp/jb.json');await p.waitForTimeout(300);ok((await p.$$('#at tbody tr')).length===4,'JSON roundtrip');
 await p.emulateMedia({media:'print'});ok(!(await p.isVisible('#at')),'area table hidden in print');ok(await p.isVisible('#prop'),'proposal visible in print');await p.emulateMedia({media:'screen'});
 await p.setViewportSize({width:390,height:800});ok(await p.evaluate(()=>document.documentElement.scrollWidth<=400),'no page-level horizontal overflow at 390px');
});
