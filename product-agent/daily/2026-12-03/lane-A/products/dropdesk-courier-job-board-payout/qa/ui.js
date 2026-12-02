const {chromium}=require('playwright');const path=require('path');let bad=0,n=0;
function ok(c,m){n++;if(!c){bad++;console.log('FAIL',m)}}
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844}});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('dialog',d=>d.accept());
await p.goto('file://'+path.resolve('index.html'));
ok((await p.textContent('#board')).includes('No jobs'),'empty board');
await p.click('[data-tab="setup"]');await p.fill('#cName','Acme');await p.click('#addClient');
await p.fill('#dName','Pat');await p.selectOption('#dRule','percent');await p.fill('#dVal','30');await p.click('#addDrv');
await p.fill('#dName','Km Kim');await p.selectOption('#dRule','km');await p.fill('#dVal','0.5');await p.click('#addDrv');
ok((await p.textContent('#drvList')).includes('30% of fee')&&(await p.textContent('#drvList')).includes('per km'),'drivers listed with rules');
await p.click('[data-tab="board"]');await p.fill('#jDate','2026-12-01');await p.fill('#jPick','A');await p.fill('#jDrop','B');await p.fill('#jFee','40');await p.fill('#jKm','14');await p.click('#addJob');
ok((await p.textContent('#board')).includes('new (1)'),'job starts as new without a driver');
ok(await p.isDisabled('[data-adv]'),'cannot advance without a driver');
const drvOpts=await p.$$eval('select[data-drv] option',o=>o.map(x=>[x.value,x.textContent]));const pat=drvOpts.find(o=>o[1]==='Pat')[0];
await p.selectOption('select[data-drv]',pat);ok((await p.textContent('#board')).includes('assigned (1)'),'assigning a driver moves job to assigned');
await p.click('[data-adv]');ok((await p.textContent('#board')).includes('picked up (1)'),'advance to picked up');
await p.fill('[data-pod]','Sam, 10:40');await p.dispatchEvent('[data-pod]','change');
await p.click('[data-adv]');ok((await p.textContent('#board')).includes('delivered (1)'),'advance to delivered');
await p.click('[data-tab="pay"]');await p.fill('#pFrom','2026-12-01');await p.fill('#pTo','2026-12-07');await p.dispatchEvent('#pTo','change');
let pt=(await p.textContent('#payTable')).replace(/\s/g,'');ok(pt.includes('PKR12'),'30% of 40 = 12 shown');ok(pt.includes('PKR40'),'fees 40');
await p.click('[data-tab="stmt"]');await p.fill('#sFrom','2026-12-01');await p.fill('#sTo','2026-12-07');await p.dispatchEvent('#sTo','change');
let tx=await p.textContent('#stmt');ok(tx.includes('STATEMENT: Acme')&&tx.includes('Due: PKR 40.00')&&tx.includes('POD: Sam, 10:40'),'statement with POD note');
await p.click('[data-tab="unpaid"]');ok((await p.textContent('#unpaid')).includes('owes PKR 40'),'unpaid list');await p.click('[data-paid]');ok((await p.textContent('#unpaid')).includes('Nothing unpaid'),'mark paid clears it');
// failed
await p.click('[data-tab="board"]');await p.fill('#jFee','10');await p.click('#addJob');await p.click('[data-fail]');ok((await p.textContent('#board')).includes('failed (1)'),'mark failed');
// html escape
await p.fill('#jPick','<i>x</i>');await p.fill('#jFee','5');await p.click('#addJob');ok(!(await p.innerHTML('#board')).includes('<i>x</i>'),'html escaped');
// backup roundtrip
await p.click('[data-tab="data"]');const js=await p.evaluate(()=>JSON.stringify(S));await p.click('#clr');await p.fill('#imp',js);await p.click('#impBtn');ok((await p.textContent('#impMsg')).includes('Imported 3 jobs'),'JSON import restores jobs');
await p.fill('#imp','junk');await p.click('#impBtn');ok((await p.textContent('#impMsg')).includes('Could not read'),'bad import rejected');
await p.reload();await p.click('[data-tab="setup"]');ok((await p.textContent('#clientList')).includes('Acme'),'persists after reload');
const sw=await p.evaluate(()=>document.documentElement.scrollWidth);ok(sw<=392,'no horizontal scroll ('+sw+')');
await p.click('[data-tab="data"]');await p.click('#sample');await p.evaluate(()=>window.scrollTo(0,150));await p.screenshot({path:'shot-phone.png'});
ok((await p.textContent('#board')).includes('delivered (2)'),'sample board');
ok(errs.length===0,'no page errors '+errs.join('|'));console.log(n+' UI checks, '+bad+' failed');await b.close();process.exit(bad?1:0)})();
