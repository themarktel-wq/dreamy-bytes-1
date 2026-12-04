const {run,ok}=require('./lib');const path=require('path');const fs=require('fs');
const f=path.resolve(__dirname,'../products/seo-report-builder-with-ai-visibility-section/SEO-Report-Builder.html');
const near=(a,b,t=0.01)=>Math.abs(a-b)<t;
run(f,async(p)=>{
 const t=async s=>(await p.innerText(s)).trim();
 // hand deltas, 2026-11 vs 2026-10: clicks 1420 vs 1580 = -10.13%, impressions 52000 vs 47000 = +10.64%, leads 28 vs 25 = +12%, position 8.4 vs 9.0 = -6.67% (lower is better)
 const d=await p.evaluate(()=>[window.delta(1420,1580),window.delta(52000,47000),window.delta(28,25),window.delta(8.4,9.0,true),window.delta(1420,1180),window.delta(5,0)]);
 ok(near(d[0].p,-10.126,0.01)&&d[0].drop===true&&d[0].good===false,'clicks MoM -10.13% flagged as a drop over 10%');
 ok(near(d[1].p,10.638,0.01),'impressions MoM +10.64%');ok(near(d[2].p,12,0.001),'leads MoM +12%');
 ok(near(d[3].p,-6.667,0.01)&&d[3].good===true,'position 8.4 vs 9.0 = -6.67% and counted as an improvement');
 ok(near(d[4].p,20.339,0.01),'clicks YoY 2026-11 vs 2025-11 = +20.34%');ok(d[5]===null,'zero reference gives no delta');
 const rep=await t('#report');
 ok(await t('#headline')==='Organic leads up 12% even though clicks fell 10%','headline: '+await t('#headline'));
 for(const s of ['1. Summary','2. Visibility','3. Traffic','4. Conversions','5. Links','6. Local','7. AI visibility','8. Next steps'])ok(rep.includes(s),'section present: '+s);
 ok(/Impressions rose 11% while clicks fell 10%/.test(rep)&&/possibility, not a confirmed cause/.test(rep),'why-traffic-changed note shown, worded as a possibility');
 ok(/-10\.1%/.test(rep)&&/DROP >10%/.test(rep),'report shows -10.1% with DROP flag');ok(/\+20\.3%/.test(rep),'report shows YoY +20.3%');
 ok((await p.$$('#report svg polyline')).length===4,'4 sparklines (6-month)');
 ok(/emergency plumber/.test(rep),'keywords table');
 // untick the paragraph option
 await p.uncheck('#why');ok(!(await p.$('#whyp')),'note hidden when option unticked');await p.check('#why');
 // edit clicks to 1580 -> flat clicks, leads +12%
 await p.fill('input[data-m="clicks"]','1580');ok(await t('#headline')==='Organic leads up 12% on flat clicks','edit clicks -> flat-clicks headline');ok(!(await p.$('#whyp')),'note disappears when clicks no longer fell');
 await p.fill('input[data-m="clicks"]','1420');
 // optional fields hidden when empty
 await p.fill('input[data-m="gbpc"]','');await p.fill('input[data-m="gbpd"]','');ok(/No local profile data/.test(await t('#report')),'local section collapses when empty');
 // branding
 fs.writeFileSync('/tmp/logo.png',Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==','base64'));
 await p.setInputFiles('#logo','/tmp/logo.png');await p.waitForTimeout(300);ok(await p.$eval('#report .rh img',i=>i.src.startsWith('data:image')),'logo becomes a data URL in the report');
 await p.fill('#bc','#aa3300');ok((await p.evaluate(()=>getComputedStyle(document.documentElement).getPropertyValue('--bc'))).trim()==='#aa3300','brand colour applied');
 await p.fill('#cn','Acme Plumbing');ok(/Acme Plumbing/.test(await t('#report')),'client name flows to the report');
 // add next month (empty) and add client
 await p.click('#addm');ok(await p.inputValue('#mo')==='2026-12','add next month -> 2026-12');ok(/Add last month|Organic/.test(await t('#headline')),'empty month renders without errors');
 await p.fill('input[data-m="clicks"]','1500');ok(/up|down/.test(await t('#headline')),'headline after entering clicks: '+await t('#headline'));
 await p.click('#addc');ok((await p.$$('#cl option')).length===2,'add client');
 // persistence / export / import
 await p.reload();ok((await p.$$('#cl option')).length===2,'persists after reload');
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#exp')]);await dl.saveAs('/tmp/seo.json');
 await p.click('#reset');ok((await p.$$('#cl option')).length===1,'reset sample');
 await p.setInputFiles('#imp','/tmp/seo.json');await p.waitForTimeout(300);ok((await p.$$('#cl option')).length===2,'import roundtrip');
 // print to PDF (A4)
 await p.selectOption('#cl','0');await p.selectOption('#mo','2026-11');
 await p.emulateMedia({media:'print'});ok(!(await p.isVisible('#editor')),'editor hidden in print');
 const pdf=await p.pdf({format:'A4',printBackground:true});fs.writeFileSync('/tmp/seo.pdf',pdf);
 const pages=(pdf.toString('latin1').match(/\/Type\s*\/Page[^s]/g)||[]).length;ok(pages>=1&&pages<=2,'A4 PDF page count = '+pages+' (limit 2)');
 console.log('INFO pdf pages',pages);await p.emulateMedia({media:'screen'});
 await p.setViewportSize({width:390,height:800});ok(await p.evaluate(()=>document.documentElement.scrollWidth<=400),'no page-level horizontal overflow at 390px');
});
