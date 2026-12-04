// Playwright (Chromium) test for BoxMargin. usage: node d20261204_boxmargin.test.js <path-to-html>
const { chromium } = require('playwright'); const fs = require('fs'); const os = require('os'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
const ok = (c, m) => { n++; if (!c) { fails++; console.log('FAIL', m); } else console.log('ok  ', m); };
const near = (a, b, t = 0.005) => typeof a === 'number' && Math.abs(a - b) <= t;
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ acceptDownloads: true, viewport: { width: 1200, height: 900 } }); const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); p.on('dialog', d => d.accept());
  const U = 'file://' + file; const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'bm-'));
  await p.goto(U); await p.evaluate(() => localStorage.clear()); await p.goto(U);
  const A = () => p.evaluate(() => window.__bm.calc('A')), B = () => p.evaluate(() => window.__bm.calc('B'));
  // independent reference
  const items = 4.2 + 3.1 + 2.6 + 0.8, fee = 34.99 * 0.029 + 0.3, cost = items + 1.9 + 1.5 + 7.2 + fee + 0.35, con = 34.99 - cost;
  let a = await A();
  ok(near(a.cost, cost) && near(a.contribution, con), 'default A: cost per box ' + cost.toFixed(2) + ' and contribution ' + con.toFixed(2));
  ok(near(a.margin, con / 34.99 * 100, 0.01) && near(a.shipPct, 7.2 / 34.99 * 100, 0.01), 'margin and shipping share of revenue');
  ok(near(a.ltv, con / 0.09, 0.01) && near(a.ltvCac, con / 0.09 / 28, 0.001), 'LTV = contribution / churn, LTV/CAC');
  ok(a.paybackSimple === Math.ceil(28 / con) && a.paybackChurn === 3, 'payback 3 months (simple and with churn)');
  const mp = (0.3 + items + 1.9 + 1.5 + 7.2 + 0.35) / (1 - 0.029 - 0.4); ok(near(a.minPrice, mp, 0.01), 'price for 40% margin = ' + mp.toFixed(2));
  ok((await p.textContent('[data-res=A]')).includes('above 15% guide'), 'shipping flagged above the 15% guide (20.6%)');
  let bb = await B(); const feeB = 39.99 * 0.029 + 0.3, conB = 39.99 - (items + 1.9 + 1.5 + 7.2 + feeB + 0.35); ok(near(bb.contribution, conB), 'B has price 39.99: contribution ' + conB.toFixed(2));
  ok((await p.textContent('#cmp tbody')).includes('Contribution per box') && (await p.textContent('#cmp tbody')).includes('+'), 'compare table shows B minus A');
  // guide change
  await p.fill('#g-guide', '25'); ok((await p.textContent('[data-res=A]')).includes('within guide'), 'guide 25% makes shipping within guide');
  await p.fill('#g-guide', '15');
  // churn edge cases
  await p.fill('#A-churn', '0'); a = await A(); ok(a.ltv === null && a.paybackChurn === 3 && (await p.textContent('[data-res=A]')).includes('n/a'), 'zero churn: LTV n/a, payback still computed');
  await p.fill('#A-churn', '100'); a = await A(); ok(near(a.ltv, a.contribution, 0.001) && a.paybackChurn === null, 'churn 100%: LTV = one box, never pays back (CAC 28)');
  await p.fill('#A-churn', '9');
  await p.fill('#A-cac', '0'); a = await A(); ok(a.paybackSimple === 0 && a.paybackChurn === 0, 'CAC 0: payback 0');
  await p.fill('#A-cac', '28');
  // loss-making box
  await p.fill('#A-price', '15'); a = await A(); ok(a.contribution < 0 && a.paybackChurn === null && a.paybackSimple === null && (await p.textContent('[data-res=A]')).includes('never'), 'loss-making box: negative contribution, payback never');
  ok(a.ltv < 0, 'LTV is negative for a loss-making box'); await p.fill('#A-price', '34.99');
  // price for target margin impossible
  await p.fill('#A-payPct', '70'); await p.fill('#g-target', '40'); a = await A(); ok(a.minPrice === null, 'target margin impossible when fees + margin >= 100%'); await p.fill('#A-payPct', '2.9');
  // validation
  await p.fill('#A-ship', '-3'); ok((await p.getAttribute('#A-ship', 'class')).includes('bad') && (await p.textContent('[data-err=A]')).includes('Fix the red'), 'negative value flagged'); ok((await p.textContent('[data-res=A]')) === '' && (await p.textContent('#cmp tbody')).includes('Fix the red'), 'no results shown while invalid');
  await p.fill('#A-ship', '7.2'); await p.fill('#A-churn', '120'); ok((await p.getAttribute('#A-churn', 'class')).includes('bad'), 'churn above 100 flagged'); await p.fill('#A-churn', '9');
  await p.fill('#A-price', ''); ok((await p.getAttribute('#A-price', 'class')).includes('bad'), 'empty field flagged'); await p.fill('#A-price', '34.99');
  // items add/remove/escape
  await p.click('[data-add=A]'); ok(await p.locator('[data-items=A] .it').count() === 5, 'add item'); await p.locator('[data-items=A] .it').nth(4).locator('input').nth(0).fill('<b>Soap</b>'); await p.locator('[data-items=A] .it').nth(4).locator('input').nth(1).fill('2.5');
  a = await A(); ok(near(a.items, items + 2.5), 'new item adds to cost'); ok(!(await p.innerHTML('[data-items=A]')).includes('<b>Soap'), 'item name is escaped'); await p.click('[data-del="A:4"]'); ok(await p.locator('[data-items=A] .it').count() === 4 && near((await A()).items, items), 'remove item');
  // chart
  const ser = await p.evaluate(() => window.__bm.series()); ok(ser.A.length === 25 && near(ser.A[0], -28) && near(ser.A[24], -28 + con * (1 - Math.pow(0.91, 24)) / 0.09, 0.01), 'chart series: starts at -CAC, ends at the closed form');
  const px = await p.evaluate(() => { const c = document.getElementById('chart'), d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let col = 0; for (let i = 0; i < d.length; i += 4) { if (d[i] !== d[i + 1] || d[i + 1] !== d[i + 2]) col++; } return col; }); ok(px > 500, 'chart canvas has coloured lines (' + px + ' px)');
  await p.fill('#g-hor', '12'); ok((await p.evaluate(() => window.__bm.series().A.length)) === 13, 'chart months setting changes the horizon'); await p.fill('#g-hor', '24');
  // copy A to B, persistence
  await p.fill('#A-price', '41'); await p.click('#btn-copy'); ok((await p.inputValue('#B-price')) === '41' && near((await B()).contribution, (await A()).contribution), 'Copy A to B');
  await p.goto(U); ok((await p.inputValue('#A-price')) === '41' && (await p.inputValue('#B-price')) === '41', 'values persist after reload');
  // csv
  const [dl] = await Promise.all([p.waitForEvent('download'), p.click('#btn-csv')]); const cp = path.join(tmp, 'x.csv'); await dl.saveAs(cp); const csv = fs.readFileSync(cp, 'utf8'); ok(csv.startsWith('Metric,A,B') && csv.includes('Contribution per box') && csv.includes('Payback months, with churn'), 'CSV export has inputs and metrics');
  await p.click('[data-add=A]'); await p.locator('[data-items=A] .it').nth(4).locator('input').nth(0).fill('=HYPERLINK("x")'); const c2 = await p.evaluate(() => window.__bm.csv()); ok(c2.includes('A item: =HYPERLINK') && !c2.split('\n').some(l => /^[=+@]/.test(l) || /,[=+@]/.test(l)), 'CSV: item names are prefixed so no cell starts with a formula character');
  // reset
  await p.click('#btn-reset'); ok((await p.inputValue('#A-price')) === '34.99' && (await p.inputValue('#B-price')) === '39.99', 'reset restores examples');
  // corrupted storage
  await p.evaluate(() => localStorage.setItem('boxmargin_v1', '{"v":1,"A":5}')); await p.goto(U); ok((await p.inputValue('#A-price')) === '34.99', 'corrupted saved data falls back to examples');
  await p.setViewportSize({ width: 390, height: 800 }); const w = await p.evaluate(() => document.documentElement.scrollWidth); ok(w <= 391, 'no horizontal page overflow at 390 px (' + w + ')');
  ok(errs.length === 0, 'no console errors' + (errs.length ? ': ' + errs.join(' | ') : ''));
  console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' PASSED'); await b.close(); process.exit(fails ? 1 : 0);
})();
