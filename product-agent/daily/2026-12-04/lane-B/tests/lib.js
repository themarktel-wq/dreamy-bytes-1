const {chromium}=require('playwright');
let pass=0,fail=0;
exports.ok=(c,m)=>{if(c){pass++;console.log('PASS',m)}else{fail++;console.log('FAIL',m)}};
exports.run=async(file,fn,init)=>{
 const b=await chromium.launch();
 const ctx=await b.newContext({viewport:{width:1200,height:900},acceptDownloads:true});
 const p=await ctx.newPage();const errs=[];
 p.on('pageerror',e=>errs.push(String(e)));
 p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 p.on('dialog',d=>d.accept(d.defaultValue()));
 if(init)await p.addInitScript(init);
 await p.goto('file://'+file);
 await fn(p,ctx);
 exports.ok(errs.length===0,'no console/page errors '+errs.join(';'));
 await b.close();
 console.log('RESULT pass='+pass+' fail='+fail);
 process.exit(fail?1:0);
};
