const {chromium}=require('playwright');const path=require('path');const assert=require('assert');const fs=require('fs');const SAMPLE=require('./sample.js');
const mins=s=>+s.split(':')[0]*60+ +s.split(':')[1];
// independent expectations
const perHour=SAMPLE.map(x=>{let d=mins(x[3])-mins(x[2]);if(d<0)d+=1440;const h=d/60;return (x[4]-x[5]-x[6]/15*3.5-x[6]*0.1)/h}).sort((a,b)=>a-b);
(async()=>{const b=await chromium.launch();const errs=[];
for(const [name,vp] of [['phone',{width:375,height:800}],['desktop',{width:1280,height:900}]]){
 const c=await b.newContext({viewport:vp,acceptDownloads:true});const p=await c.newPage();p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});p.on('pageerror',e=>errs.push(String(e)));
 p.on('dialog',d=>d.accept());
 await p.clock.install({time:new Date('2026-06-30T10:00:00')});
 await p.goto('file://'+path.resolve(__dirname,'../index.html'));
 const tabs=async(t)=>{await p.click('#tabs [data-t='+t+']')};
 const ov=async(l)=>{const o=await p.evaluate(()=>document.documentElement.scrollWidth-document.documentElement.clientWidth);assert(o<=1,name+' overflow on '+l+': '+o)};
 const bad=async(l)=>{const t=await p.evaluate(()=>document.body.innerText);assert(!/undefined|NaN|Infinity|\[object/.test(t),'bad text on '+l+': '+(t.match(/.{0,20}(undefined|NaN|Infinity|\[object).{0,20}/)||[''])[0])};
 const f=k=>p.locator('[data-k='+k+']');
 await ov('shifts');await bad('shifts');
 let k=await p.innerText('#kpi');
 assert(/Shifts\s*12/.test(k)&&/Hours\s*48\.5/.test(k)&&/Gross\s*\$578\.00/.test(k)&&/Net after costs\s*\$287\.00/.test(k)&&/Net per hour\s*\$5\.92/.test(k)&&/Net per km\s*\$0\.435/.test(k)&&/Net per delivery\s*\$2\.84/.test(k),'kpi: '+k);
 assert.strictEqual(await p.locator('#shTbl tr').count(),13);
 assert(/\$26\.00\s+\$6\.50\s+\$0\.433/.test(await p.innerText('#shTbl')),'spec-example row');
 // typing a new shift digit by digit; preview
 await f('platform').pressSequentially('App Alpha (sample)');await f('start').fill('18:00');await f('end').fill('22:00');
 await f('gross').pressSequentially('52');assert.strictEqual(await f('gross').inputValue(),'52');await f('fees').pressSequentially('6');await f('dist').pressSequentially('60');await f('del').pressSequentially('9');
 assert(/Preview: 4 h, fuel \$14\.00, vehicle \$6\.00, net \$26\.00, \$6\.50 per hour/.test(await p.innerText('#f_prev')),'preview: '+await p.innerText('#f_prev'));
 await p.click('#saveShift');assert.strictEqual(await p.locator('#shTbl tr').count(),14);k=await p.innerText('#kpi');assert(/Shifts\s*13/.test(k)&&/Net after costs\s*\$313\.00/.test(k),'after add: '+k);
 assert.strictEqual(await f('gross').inputValue(),'','form reset');
 // validation
 await p.click('#saveShift');assert(/Enter at least the gross pay or the distance/.test(await p.innerText('#f_msg')));
 // edit: change fees, then save
 await p.locator('#shTbl tr',{hasText:'$26.00'}).first().locator('[data-ed]').click();assert.strictEqual(await f('gross').inputValue(),'52');assert(/Edit shift/.test(await p.innerText('#formTitle')));
 await f('fees').fill('');await f('fees').pressSequentially('10');await p.click('#saveShift');k=await p.innerText('#kpi');assert(/Shifts\s*13/.test(k)&&/Net after costs\s*\$309\.00/.test(k),'after edit: '+k);
 // delete it again
 await p.locator('#shTbl tr',{hasText:'$22.00'}).first().locator('[data-del]').click();k=await p.innerText('#kpi');assert(/Shifts\s*12/.test(k)&&/Net after costs\s*\$287\.00/.test(k),'after delete: '+k);
 // summary
 await tabs('sum');await ov('sum');await bad('sum');
 let sm=await p.innerText('#kpi2');assert(/Net per hour\s*\$5\.92/.test(sm));
 assert(/Break-even fuel price: with everything else unchanged, your recorded shifts would net zero at a fuel price of \$10\.02 per litre \(current setting: \$3\.50\)/.test((await p.innerText('#beTxt')).replace(/\s+/g,' ')),'break-even: '+await p.innerText('#beTxt'));
 let bp=await p.innerText('#byPlat');assert(/App Alpha \(sample\)\s+5\s/.test(bp)&&/App Beta \(sample\)\s+4\s/.test(bp)&&/Direct client \(sample\)\s+3\s/.test(bp),'by platform: '+bp);
 assert.strictEqual(await p.locator('#byDay tr').count()>=2,true);assert.strictEqual(await p.locator('#byWeek tr').count(),4,'header + 3 weeks (06-15, 06-22, 06-29)');
 const wr=await p.locator('#worst tr').count();assert.strictEqual(wr,6,'5 worst + header');
 const first=await p.locator('#worst tr').nth(1).innerText();const low=perHour[0];assert(first.includes((low<0?'-':'')+'$'+Math.abs(low).toFixed(2)),'worst first '+first+' expected '+low);
 // settings typing and effect
 await tabs('set');await ov('set');
 const fuel=p.locator('#s_fuel');await fuel.fill('');await fuel.pressSequentially('4.5');assert.strictEqual(await fuel.inputValue(),'4.5','fuel typed');
 await tabs('shifts');k=await p.innerText('#kpi');const net2=578-71-660/15*4.5-66;assert(new RegExp('Net after costs\\s*\\$'+net2.toFixed(2).replace('.','\\.')).test(k),'fuel 4.5 -> '+net2+' got '+k);
 await tabs('set');await fuel.fill('3.5');await p.selectOption('#s_unit','mi');assert(/Fuel price per gallon/.test(await p.innerText('#l_fuel'))&&/miles per gallon/.test(await p.innerText('#l_eco')),'unit labels');await tabs('shifts');assert(/Distance \(mi\)/.test(await p.innerText('#shForm')),'form unit');
 await tabs('set');await p.selectOption('#s_unit','km');
 const cur=p.locator('#s_cur');await cur.fill('');await cur.pressSequentially('Rs ');await tabs('shifts');assert(/Gross\s*Rs 578\.00/.test(await p.innerText('#kpi')),'currency symbol: '+await p.innerText('#kpi'));await tabs('set');await cur.fill('$');
 await p.fill('#s_ref','0.5');await tabs('sum');assert(/reference rate is \$0\.500/.test(await p.innerText('#beTxt')),'ref: '+await p.innerText('#beTxt'));
 // zero-economy guard
 await tabs('set');await p.fill('#s_eco','');await tabs('sum');assert(/needs distance and a fuel economy/.test(await p.innerText('#beTxt')));await bad('no economy');await tabs('set');await p.fill('#s_eco','15');
 // csv, persistence, sample removal
 await tabs('shifts');const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#expcsv')]);const csv=fs.readFileSync(await dl.path(),'utf8');assert(/^date,platform,start,end,hours/.test(csv)&&csv.split('\n').length===13,'csv');
 await p.reload();await tabs('set');assert.strictEqual(await p.inputValue('#s_ref'),'0.5','persisted');
 await tabs('help');await ov('help');await tabs('set');await p.click('#clearSample');await tabs('shifts');assert(/No shifts yet/.test(await p.innerText('#shTbl')));k=await p.innerText('#kpi');assert(/Net per hour\s*-/.test(k),'empty kpi');await bad('empty');await ov('empty');
 await tabs('sum');await bad('empty sum');
 await p.screenshot({path:path.resolve(__dirname,'shot-'+name+'.png'),fullPage:true});
 console.log('ok',name);await c.close();}
await b.close();assert.deepStrictEqual(errs,[],'console errors: '+errs.join('|'));console.log('browser tests passed');})().catch(e=>{console.error(e);process.exit(1)});
