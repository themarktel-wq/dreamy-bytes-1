// Record a Flowcrate website walkthrough (desktop + mobile). Usage: node record_video.js <outdir> [baseUrl]
const { chromium, devices } = require('playwright');
const OUT = process.argv[2], BASE = process.argv[3] || 'http://localhost:8790';
const CURSOR = `(()=>{const add=()=>{if(document.getElementById('__c'))return;const c=document.createElement('div');c.id='__c';
c.style.cssText='position:fixed;z-index:99999;width:22px;height:22px;border-radius:50%;background:rgba(123,97,255,.35);border:2.5px solid #7B61FF;pointer-events:none;transform:translate(-50%,-50%);transition:width .15s,height .15s';
document.body.appendChild(c);document.addEventListener('mousemove',e=>{c.style.left=e.clientX+'px';c.style.top=e.clientY+'px'});
document.addEventListener('mousedown',()=>{c.style.width=c.style.height='32px'});document.addEventListener('mouseup',()=>{c.style.width=c.style.height='22px'});};
document.body?add():document.addEventListener('DOMContentLoaded',add);})();`;
const INTRO = (t, s) => `<html><head><link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@700&family=Inter:wght@500&display=swap" rel="stylesheet"></head>
<body style="margin:0;height:100vh;display:grid;place-items:center;background:#0B0C10;font-family:Inter;color:#fff"><div style="text-align:center;animation:i 1s ease both">
<svg width="96" height="96" viewBox="0 0 64 64" style="display:block;margin:0 auto 20px"><rect width="64" height="64" rx="16" fill="#7B61FF"/><path d="M32 12 50 22v20L32 52 14 42V22z" fill="none" stroke="#fff" stroke-width="3.5" stroke-linejoin="round"/><path d="M14 22l18 10 18-10M32 32v20" fill="none" stroke="#fff" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/><circle cx="32" cy="32" r="5.5" fill="#D7FF3A"/></svg>
<div style="font-family:'Space Grotesk';font-size:${t.length > 14 ? 52 : 76}px;letter-spacing:-.04em">${t}</div><div style="font-size:24px;color:#b9bcc4;margin-top:10px">${s}</div></div>
<style>@keyframes i{from{opacity:0;transform:translateY(20px)}to{opacity:1;transform:none}}</style></body></html>`;
const wait = (p, ms) => p.waitForTimeout(ms);
async function scrollTo(p, target, d = 2200) {
  await p.evaluate(async ({ target, d }) => { const s = scrollY, e = typeof target === 'number' ? target : document.querySelector(target).getBoundingClientRect().top + scrollY - 80;
    const t0 = performance.now(); await new Promise(r => { const f = t => { const k = Math.min(1, (t - t0) / d), q = k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; scrollTo(0, s + (e - s) * q); k < 1 ? requestAnimationFrame(f) : r(); }; requestAnimationFrame(f); }); }, { target, d });
}
async function move(p, sel) { const b = await p.locator(sel).first().boundingBox(); await p.mouse.move(b.x + b.width / 2, b.y + b.height / 2, { steps: 24 }); }
async function click(p, sel) { await move(p, sel); await wait(p, 300); await p.locator(sel).first().click(); }

(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, recordVideo: { dir: OUT, size: { width: 1440, height: 900 } } });
  await ctx.addInitScript(CURSOR);
  const p = await ctx.newPage();
  await p.setContent(INTRO('flowcrate', 'Ready-to-run AI workflows · website preview'), { waitUntil: 'networkidle' }); await wait(p, 2600);
  await p.goto(BASE + '/', { waitUntil: 'networkidle' }); await p.mouse.move(700, 450); await wait(p, 3800);
  await move(p, '.hero-card'); await wait(p, 2500);
  await move(p, '.cta .btn'); await wait(p, 900);
  await scrollTo(p, '#how', 2000); await wait(p, 2200);
  await scrollTo(p, '#workflows', 2000); await wait(p, 1800);
  await move(p, '.card[data-slug="ai-inbox-triage"]'); await wait(p, 1000);
  await move(p, '.card[data-slug="ai-whatsapp-sales-assistant"]'); await wait(p, 1000);
  await scrollTo(p, 1900, 1800); await wait(p, 1200); await scrollTo(p, 2900, 1800); await wait(p, 1200);
  await scrollTo(p, '#workflows', 1600); await wait(p, 600);
  await click(p, '.chip[data-cat="content"]'); await wait(p, 1800);
  await click(p, '.chip[data-cat="ops"]'); await wait(p, 1800);
  await click(p, '.chip[data-cat="all"]'); await wait(p, 600);
  await click(p, '#q'); await p.keyboard.type('receipt', { delay: 110 }); await wait(p, 1500);
  await click(p, '.card[data-slug="ai-receipt-extractor"]'); await wait(p, 3200);
  await move(p, '.m-buy .btn'); await wait(p, 1600);
  await p.keyboard.press('Escape'); await wait(p, 400);
  await p.fill('#q', ''); await p.dispatchEvent('#q', 'input'); await wait(p, 400);
  await click(p, '.card[data-slug="ai-lead-qualifier"]'); await wait(p, 3000); await p.keyboard.press('Escape'); await wait(p, 400);
  await scrollTo(p, '#all-access', 2400); await wait(p, 2600); await move(p, '.price-box .btn'); await wait(p, 1400);
  await scrollTo(p, '#faq', 1800); await wait(p, 800); await click(p, '.faq details:nth-child(1) summary'); await wait(p, 2000);
  await p.setContent(INTRO('flowcrate', 'Mobile preview'), { waitUntil: 'networkidle' }); await wait(p, 1800);
  const dv = p.video(); await ctx.close();

  const m = await b.newContext({ ...devices['iPhone 13'], viewport: { width: 390, height: 844 }, recordVideo: { dir: OUT, size: { width: 390, height: 844 } } });
  const mp = await m.newPage();
  await mp.goto(BASE + '/', { waitUntil: 'networkidle' }); await wait(mp, 3000);
  for (const y of [700, 1500, 2500, 3500, 4600]) { await scrollTo(mp, y, 1500); await wait(mp, 900); }
  await mp.tap('.card[data-slug="ai-content-calendar"]'); await wait(mp, 2600);
  await mp.evaluate(() => document.querySelector('.modal-box').scrollTo({ top: 400, behavior: 'smooth' })); await wait(mp, 1800);
  const mv = mp.video(); await m.close(); await b.close();
  console.log(JSON.stringify({ desktop: await dv.path(), mobile: await mv.path() }));
})();
