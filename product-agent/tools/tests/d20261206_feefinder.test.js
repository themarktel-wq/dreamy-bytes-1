// Playwright (Chromium) test for FeeFinder. usage: node d20261206_feefinder.test.js <path-to-html>
const { chromium } = require('playwright'); const path = require('path'); const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
const ok = (c, m) => { n++; if (!c) { fails++; console.log('FAIL', m); } else console.log('ok  ', m); };
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext(); await ctx.grantPermissions(['clipboard-read', 'clipboard-write']).catch(() => {}); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  const url = 'file://' + file; await p.goto(url); await p.evaluate(() => localStorage.clear()); await p.goto(url);
  const set = (id, v) => p.fill('#' + id, String(v));
  const row = async (name) => (await p.locator('#t-res tbody tr', { hasText: name }).first().locator('td').allTextContents()).map(s => s.trim());
  // trip 3000, commission 10%, noncomm 0, 15h, target 40
  await set('i-val', 3000); await set('i-non', 0); await set('i-com', 10); await set('i-hrs', 15); await set('i-tgt', 40); await set('f-flat', 350); await set('f-pct', 5); await set('f-hr', 60);
  let r = await row('No planning fee'); ok(r[2] === '$300.00' && r[3] === '$300.00' && r[4] === '$20.00' && r[5].includes('$20.00 below'), 'no fee: commission 300, rate 20.00/h, 20.00 below target -> ' + r.join('|'));
  r = await row('Flat fee'); ok(r[1] === '$350.00' && r[2] === '$300.00' && r[3] === '$650.00' && r[4] === '$43.33' && r[5].includes('above'), 'flat 350: revenue 650, 43.33/h, above target -> ' + r.join('|'));
  r = await row('% of trip value'); ok(r[1] === '$150.00' && r[3] === '$450.00' && r[4] === '$30.00', '5% fee = 150: revenue 450, 30.00/h');
  r = await row('Hourly'); ok(r[1] === '$900.00' && r[3] === '$1200.00' && r[4] === '$80.00', 'hourly 60 x 15 = 900: revenue 1200, 80.00/h');
  r = await row('Recommended'); ok(r[1] === '$300.00' && r[3] === '$600.00' && r[4] === '$40.00', 'recommended fee 300 (need 600, commission 300): exactly 40.00/h -> ' + r.join('|'));
  ok((await p.textContent('#rec')).includes('planning fee of about $300.00'), 'recommendation text');
  // credit toggle
  await p.check('#i-credit'); r = await row('Flat fee'); ok(r[2] === '$265.00' && r[3] === '$615.00' && r[4] === '$41.00', 'credited flat fee 350: commission (3000-350) x 10% = 265, revenue 615, 41.00/h -> ' + r.join('|'));
  r = await row('Recommended'); ok(r[1] === '$333.33' && r[4] === '$40.00', 'credit: recommended fee (600-300)/0.9 = 333.33 gives 40.00/h -> ' + r.join('|'));
  ok((await p.textContent('#rec')).includes('(credited toward the trip)'), 'rec text mentions credit'); await p.uncheck('#i-credit');
  // non-commissionable part
  await set('i-non', 1000); r = await row('No planning fee'); ok(r[2] === '$200.00' && r[4] === '$13.33', 'non-commissionable 1000: commission 200, 13.33/h'); await set('i-non', 0);
  // commission alone enough
  await set('i-val', 10000); await set('i-hrs', 10); await set('i-tgt', 50); ok((await p.textContent('#rec')).includes('Commission alone already reaches'), 'commission alone enough: no fee needed'); r = await row('Recommended'); ok(r[1] === '$0.00', 'recommended fee 0.00');
  await set('i-val', 3000); await set('i-hrs', 15); await set('i-tgt', 40);
  // impossible target with credit
  await set('i-val', 300); await set('i-com', 10); await set('i-hrs', 20); await set('i-tgt', 500); await p.check('#i-credit'); ok((await p.textContent('#rec')).includes('does not reach your target'), 'unreachable target flagged'); await p.uncheck('#i-credit'); r = await row('Recommended'); ok(r[1] === '$9970.00' || r[1].startsWith('$99'), 'without credit the fee is simply need - commission -> ' + r[1]);
  await set('i-val', 3000); await set('i-com', 10); await set('i-hrs', 15); await set('i-tgt', 40);
  // validation
  await set('i-hrs', 0); ok((await p.textContent('#err')).includes('hours'), 'zero hours flagged'); await set('i-hrs', 15); await set('i-non', 5000); ok((await p.textContent('#err')).includes('cannot be more'), 'non-commissionable over trip value flagged'); await set('i-non', 0);
  // quote text
  await p.selectOption('#f-model', 'flat'); let q = await p.inputValue('#quote'); ok(q.includes('Planning fee: $350.00') && q.includes('separate from the trip price'), 'quote text for flat fee (not credited)');
  await p.check('#i-credit'); q = await p.inputValue('#quote'); ok(q.includes('credited toward the cost of your trip'), 'quote text mentions credit'); await p.uncheck('#i-credit');
  await p.selectOption('#f-model', 'pct'); q = await p.inputValue('#quote'); ok(q.includes('Planning fee: $150.00'), 'quote text for % fee');
  await p.selectOption('#f-model', 'rec'); q = await p.inputValue('#quote'); ok(q.includes('Planning fee: $300.00'), 'quote text for recommended fee (rounded up to whole currency unit)');
  await set('i-val', 10000); await set('i-hrs', 10); await set('i-tgt', 50); await p.selectOption('#f-model', 'rec'); q = await p.inputValue('#quote'); ok(q.includes('No planning fee applies'), 'zero recommended fee -> commission-only wording');
  await set('i-val', 3000); await set('i-hrs', 15); await set('i-tgt', 40);
  // currency, copy, persistence
  await set('i-cur', '€'); r = await row('Flat fee'); ok(r[1].startsWith('€'), 'currency symbol'); await set('i-cur', '$');
  await p.click('#b-copy'); await p.waitForTimeout(200); ok((await p.textContent('#copied')) === 'Copied.', 'copy button reports copied');
  await set('i-val', 4321); await p.selectOption('#f-model', 'hourly'); await p.reload(); ok(await p.inputValue('#i-val') === '4321' && await p.inputValue('#f-model') === 'hourly', 'inputs persist after reload');
  // property: recommended fee reaches target when reachable
  ok(await p.evaluate(() => { let bad = 0; for (let v = 500; v <= 20000; v += 700) for (const c of [5, 10, 15]) for (const h of [4, 10, 25]) for (const t of [30, 60, 120]) for (const cr of [false, true]) { const P = { val: v, non: v * 0.1, com: c, hrs: h, tgt: t, credit: cr }; const r = window.__ff.recommend(P); if (r.reached) { const e = window.__ff.earn(P, r.fee); if (Math.abs(e.rate - t) > 0.01 && !(r.none && e.rate >= t)) bad++; } } return bad === 0; }), 'property test: a reachable recommended fee always gives exactly the target rate');
  ok(errs.length === 0, 'no console errors ' + errs.join('|'));
  await p.setViewportSize({ width: 390, height: 800 }); ok(await p.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1), 'no page-level horizontal overflow at 390 px');
  await b.close(); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' CHECKS PASSED'); process.exit(fails ? 1 : 0);
})();
