const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const files=fs.readFileSync(process.argv[2],'utf8').trim().split('\n');let bad=0;
for(const f of files){const p=await b.newPage();const errs=[];p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});p.on('pageerror',e=>errs.push(String(e)));
await p.goto('file://'+f);await p.waitForTimeout(200);
const cb=await p.$('input[type=checkbox]');if(cb)await cb.click();const bt=await p.$('#go');if(bt){await bt.click();await p.waitForTimeout(1100);}
const len=(await p.innerText('body')).length;if(errs.length||len<100){bad++;console.log('BAD',f,errs,len)}
if(files.indexOf(f)<2)await p.screenshot({path:process.argv[3]+'/h'+files.indexOf(f)+'.png'});await p.close()}
console.log('html',files.length,'bad',bad);await b.close()})()
