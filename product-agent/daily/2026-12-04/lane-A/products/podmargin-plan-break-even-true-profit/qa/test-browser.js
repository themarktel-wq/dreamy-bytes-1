const {chromium}=require('playwright');const path=require('path');const assert=require('assert');const fs=require('fs');
// independent model of the shipped sample
const F={trans:6.5,proc:3,fixed:0.25,ads:15,q:0};
const plans={A:{name:'Provider A, free plan (example)',fee:0,ship:4.5},B:{name:'Provider A, paid plan (example)',fee:39,ship:4.5},C:{name:'Provider B, no membership (example)',fee:0,ship:4.75}};
const prods={tee:{price:24.99,free:false,base:{A:8.11,B:6.04,C:7.25},cpa:2,rem:3,design:15,orders:60},mug:{price:16.99,free:false,base:{A:5.8,B:5.1,C:5.4},cpa:1.5,rem:3,design:10,orders:25},poster:{price:19.99,free:true,base:{A:6.4,B:5.6,C:6.9},cpa:1.5,rem:2,design:10,orders:15}};
const net=(p,k,pf=plans)=>{const pl=pf[k],ship=pl.ship,T=p.price+(p.free?0:ship),fees=(F.trans+F.proc)/100*T+F.fixed+F.ads/100*T*F.q;return T-p.base[k]-ship-fees-p.cpa-p.rem/100*(p.base[k]+ship)};
const m=(p,k,o,pf=plans)=>o*net(p,k,pf)-pf[k].fee-p.design;
const $=x=>'$'+Math.abs(x).toFixed(2);const mm=x=>(x<0?'-':'')+$(x);
(async()=>{const b=await chromium.launch();const errs=[];
for(const [name,vp] of [['phone',{width:375,height:800}],['desktop',{width:1280,height:900}]]){
 const c=await b.newContext({viewport:vp,acceptDownloads:true});const p=await c.newPage();p.on('console',m_=>{if(m_.type()==='error')errs.push(m_.text())});p.on('pageerror',e=>errs.push(String(e)));
 p.on('dialog',d=>d.accept());
 await p.goto('file://'+path.resolve(__dirname,'../index.html'));
 const tabs=async(t)=>{await p.click('#tabs [data-t='+t+']')};
 const ov=async(l)=>{const o=await p.evaluate(()=>document.documentElement.scrollWidth-document.documentElement.clientWidth);assert(o<=1,name+' overflow on '+l+': '+o)};
 const bad=async(l)=>{const t=await p.evaluate(()=>document.body.innerText);assert(!/undefined|NaN|Infinity|\[object/.test(t),'bad text on '+l+': '+(t.match(/.{0,20}(undefined|NaN|Infinity|\[object).{0,20}/)||[''])[0])};
 const cmp=()=>p.innerText('#cmp');const pe=k=>p.locator('[data-p='+k+']');
 await ov('prod');await bad('prod');
 let t=await cmp();
 assert.strictEqual((await p.locator('#cmp tr').count()),4);
 for(const k of ['A','B','C']){const re=new RegExp(plans[k].name.replace(/[()]/g,'\\$&')+'[\\s\\S]*?'+$(net(prods.tee,k)).replace('$','\\$')+'\\s');assert(re.test(t),'tee net on plan '+k+' expected '+net(prods.tee,k)+': '+t)}
 assert(new RegExp('Profit / month[\\s\\S]*'+mm(m(prods.tee,'B',60)).replace('$','\\$')).test(t)||t.includes(mm(m(prods.tee,'B',60))),'tee paid monthly '+m(prods.tee,'B',60)+' in '+t);
 let v=await p.innerText('#verdict');assert(/Best plan at 60 orders a month: Provider A, paid plan \(example\)/.test(v),'best at 60: '+v);
 assert(/wins below|19 orders a month/.test(t)&&/19 orders a month/.test(t),'break-even 19: '+t);assert(/baseline/.test(t));
 // orders typing and slider
 const no=p.locator('#n_orders');await no.fill('');await no.pressSequentially('10');assert.strictEqual(await no.inputValue(),'10','orders typed');
 const best10=Object.keys(plans).sort((x,y)=>m(prods.tee,y,10)-m(prods.tee,x,10))[0];v=await p.innerText('#verdict');assert(v.includes(plans[best10].name)&&v.includes(mm(m(prods.tee,best10,10))),'best at 10: '+v+' expected '+best10);
 await p.evaluate(()=>{const r=document.getElementById('n_range');r.value='300';r.dispatchEvent(new Event('input',{bubbles:true}))});assert.strictEqual(await no.inputValue(),'300');v=await p.innerText('#verdict');assert(v.includes(mm(m(prods.tee,'B',300))),'slider: '+v);
 assert.strictEqual(await pe('orders').inputValue(),'300','editor orders follows');
 await no.fill('60');
 // switch product
 await p.selectOption('#p_sel',{label:'Poster 18x24 (SAMPLE)'});t=await cmp();assert(t.includes($(net(prods.poster,'A'))+'\t')||t.includes($(net(prods.poster,'A'))),'poster net A '+net(prods.poster,'A')+': '+t);
 assert((await p.locator('#cmp tr').nth(1).innerText()).includes($(plans.A.ship)),'poster shipping column');
 // typing base cost digit by digit
 const bc=p.locator('[data-b]').nth(1);await bc.fill('');await bc.pressSequentially('5.2');assert.strictEqual(await bc.inputValue(),'5.2','base typed');
 const posterB={...prods.poster,base:{...prods.poster.base,B:5.2}};t=await cmp();assert(t.includes($(net(posterB,'B'))),'poster after base edit '+net(posterB,'B')+': '+t);prods.poster=posterB;
 await p.selectOption('#p_sel',{label:'Unisex tee (SAMPLE)'});
 // baseline select
 await p.selectOption('#s_base',{label:plans.B.name});t=await cmp();assert(/wins below \d+ orders a month/.test(t),'baseline paid: '+t);await p.selectOption('#s_base',{label:plans.A.name});
 // store tab
 await tabs('st');await ov('st');await bad('st');const st=await p.innerText('#storeTbl');
 for(const k of ['A','B','C']){const tot=Object.keys(prods).reduce((a,x)=>a+prods[x].orders*net(prods[x],k),0)-plans[k].fee-35;assert(st.includes(mm(tot)),'store total '+k+' expected '+tot+': '+st)}
 assert(/highest/.test(st));
 // plans: typing fee
 await tabs('set');await ov('set');
 const fee=p.locator('[data-pl][data-k=fee]').nth(1);await fee.fill('');await fee.pressSequentially('29');assert.strictEqual(await fee.inputValue(),'29','fee typed');
 const pl2={...plans,B:{...plans.B,fee:29}};await tabs('prod');t=await cmp();const sv=(8.11-6.04)*(1+0.03);assert(t.includes(Math.ceil(29/sv-1e-9)+' orders a month'),'break-even after fee 29: '+t);
 // add plan with no base costs
 await tabs('set');await p.click('#addPl');await tabs('prod');assert.strictEqual(await p.locator('[data-b]').count(),4,'4 base inputs');t=await cmp();assert(/New provider \/ plan[\s\S]*-/.test(t));await bad('new plan');await tabs('st');assert(/missing base cost for/.test(await p.innerText('#storeTbl')),'missing note');
 await tabs('set');await p.locator('[data-dpl]').nth(3).click();assert.strictEqual(await p.locator('#plTbl tr').count(),4);
 // fee profile typing
 const adsq=p.locator('[data-f=adsQ]');await adsq.fill('');await adsq.pressSequentially('100');assert.strictEqual(await adsq.inputValue(),'100');await tabs('prod');const F2={...F,q:1};const net2=(pk,k)=>{const pl=plans[k],T=pk.price+(pk.free?0:pl.ship),fees=(F.trans+F.proc)/100*T+F.fixed+F.ads/100*T*1;return T-pk.base[k]-pl.ship-fees-pk.cpa-pk.rem/100*(pk.base[k]+pl.ship)};t=await cmp();assert(t.includes($(net2(prods.tee,'A'))),'offsite ads 100%: expected '+net2(prods.tee,'A')+' '+t);
 await tabs('set');await adsq.fill('0');
 // reference notes typing
 const ref=p.locator('#s_ref');await ref.fill('');await ref.pressSequentially('my note');assert.strictEqual(await ref.inputValue(),'my note');
 // new product
 await tabs('prod');await p.click('#addP');const nm=pe('name');await nm.fill('');await nm.pressSequentially('Hoodie');assert.strictEqual(await nm.inputValue(),'Hoodie');await bad('new product');assert(/Hoodie/.test(await p.locator('#p_sel option:checked').innerText()));await p.click('#delP');assert(!/Hoodie/.test(await p.locator('#p_sel').innerText()));
 // csv, persistence, sample removal
 await tabs('st');const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#expcsv')]);const csv=fs.readFileSync(await dl.path(),'utf8');assert(/^product,plan,plan_fee_per_month/.test(csv)&&csv.split('\n').length===10,'csv rows '+csv.split('\n').length);
 await p.reload();await tabs('set');assert.strictEqual(await p.inputValue('#s_ref'),'my note','persisted');
 await tabs('help');await ov('help');await tabs('prod');await p.click('#clearSample');await bad('empty');assert(/Add a product/.test(await p.innerText('#editor')));await tabs('st');await bad('empty store');await ov('empty');
 await p.screenshot({path:path.resolve(__dirname,'shot-'+name+'.png'),fullPage:true});
 console.log('ok',name);await c.close();}
await b.close();assert.deepStrictEqual(errs,[],'console errors: '+errs.join('|'));console.log('browser tests passed');})().catch(e=>{console.error(e);process.exit(1)});
