// Playwright (Chromium) test for WaxMath. usage: node d20261204_waxmath.test.js <path-to-html>
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
const ok = (c, m) => { n++; if (!c) { fails++; console.log('FAIL', m); } else console.log('ok  ', m); };
const near = (a, b, t = 0.005) => typeof a === 'number' && Math.abs(a - b) <= t;
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1200, height: 900 } }); const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); p.on('dialog', d => d.accept());
  const U = 'file://' + file; await p.goto(U); await p.evaluate(() => localStorage.clear()); await p.goto(U);
  const C = () => p.evaluate(() => window.__wm.candle()), S = () => p.evaluate(() => window.__wm.soap());
  // reference for defaults: 12 candles, fill 250 g, load 8% of wax, waste 3%, wax 6.5/kg, frag 45/kg, wick .25 cont 2.2 label .45, 10 min @15, margin 55, wholesale 50
  let c = await C(); const wax = 250 / 1.08, frag = wax * 0.08, f = 1.03;
  ok(near(c.waxPer, wax, 0.001) && near(c.fragPer, frag, 0.001), 'wax-basis split: wax 231.48 g + fragrance 18.52 g per 250 g candle');
  ok(near(c.fragOfWax, 8, 0.001) && near(c.fragOfTotal, frag / 250 * 100, 0.001), 'shows both percentages (8.0% of wax = 7.4% of total)');
  const batch = wax * 12 * f / 1000 * 6.5 + frag * 12 * f / 1000 * 45 + (0.25 + 2.2 + 0.45) * 12 + 10 / 60 * 15 * 12;
  ok(near(c.batch, batch) && near(c.per, batch / 12), 'batch cost ' + batch.toFixed(2) + ', per candle ' + (batch / 12).toFixed(2));
  ok(near(c.price, batch / 12 / 0.45) && near(c.wholesale, c.price * 0.5), 'retail at 55% margin and wholesale at 50% of retail');
  ok(near(c.wholeMargin, (c.wholesale - c.per) / c.wholesale * 100, 0.01), 'wholesale margin computed');
  await p.selectOption('#c-basis', 'total'); c = await C(); const fr2 = 250 * 0.08, wx2 = 250 - fr2;
  ok(near(c.fragPer, fr2, 0.001) && near(c.waxPer, wx2, 0.001) && near(c.fragOfTotal, 8, 0.001), 'total basis: fragrance 20 g, wax 230 g (basis toggle changes the split)');
  const b2 = wx2 * 12 * f / 1000 * 6.5 + fr2 * 12 * f / 1000 * 45 + 2.9 * 12 + 30; ok(near(c.batch, b2), 'batch cost follows the basis (' + b2.toFixed(2) + ')');
  // conversion consistency: 8% of wax == 7.407% of total
  await p.selectOption('#c-basis', 'wax'); await p.fill('#c-load', '8'); const w1 = await C(); await p.selectOption('#c-basis', 'total'); await p.fill('#c-load', String(w1.fragOfTotal)); const w2 = await C(); ok(near(w1.batch, w2.batch, 0.001), 'converted load gives the same batch (basis conversion)');
  await p.selectOption('#c-basis', 'wax'); await p.fill('#c-load', '8');
  await p.fill('#c-load', '0'); c = await C(); ok(c.fragBatch === 0 && near(c.waxPer, 250), 'no fragrance: all wax');
  await p.fill('#c-load', '8'); await p.fill('#c-waste', '0'); c = await C(); ok(near(c.waxBatch, wax * 12, 0.01), 'waste 0: exact batch weight'); await p.fill('#c-waste', '3');
  ok((await p.textContent('#res')).includes('Cost per candle'), 'results panel labels candle'); 
  // validation
  await p.fill('#c-units', '0'); ok((await p.getAttribute('#c-units', 'class')).includes('bad') && (await p.textContent('#c-err')).includes('Fix the red'), 'zero candles flagged'); await p.fill('#c-units', '12');
  await p.fill('#c-margin', '100'); ok((await p.getAttribute('#c-margin', 'class')).includes('bad'), 'margin 100 flagged'); await p.fill('#c-margin', '55');
  await p.fill('#c-fill', ''); ok((await p.getAttribute('#c-fill', 'class')).includes('bad') && (await p.textContent('#res')).includes('Fix the red'), 'empty field hides results'); await p.fill('#c-fill', '250');
  // soap
  await p.click('#m-soap'); ok(await p.isVisible('#c-soap') && !(await p.isVisible('#c-candle')), 'soap mode shown');
  let s = await S(); const oils = 1000 * 1.02, sf = oils * 0.03, sb = oils / 1000 * 5.5 + sf / 1000 * 45 + 2.4 + 90 / 60 * 15 + 0.3 * 12;
  ok(near(s.oilsBatch, oils, 0.01) && near(s.fragBatch, sf, 0.01), 'soap: oils 1020 g with waste, fragrance 3% of oils = 30.6 g');
  ok(near(s.batch, sb) && near(s.per, sb / 12) && near(s.price, sb / 12 / 0.45), 'soap batch ' + sb.toFixed(2) + ', per bar ' + (sb / 12).toFixed(2) + ', retail price');
  await p.fill('#s-bars', '0'); ok((await p.getAttribute('#s-bars', 'class')).includes('bad'), 'zero bars flagged'); await p.fill('#s-bars', '12');
  // recipes
  await p.fill('#r-name', 'Lavender bar'); await p.click('#r-save'); await p.click('#m-candle'); await p.fill('#r-name', ''); await p.click('#r-save'); ok((await p.textContent('#r-err')).includes('name'), 'recipe needs a name');
  await p.fill('#r-name', '<i>Vanilla</i> 8oz'); await p.fill('#c-load', '9'); await p.click('#r-save'); ok((await p.evaluate(() => window.__wm.state().recipes.length)) === 2, 'two recipes saved');
  ok(!(await p.innerHTML('#rlist')).includes('<i>Vanilla'), 'recipe names escaped'); await p.fill('#c-load', '10'); await p.fill('#r-name', '<i>Vanilla</i> 8oz'); await p.click('#r-save'); ok((await p.evaluate(() => window.__wm.state().recipes.length)) === 2, 'saving the same name overwrites');
  await p.fill('#c-load', '3'); await p.click('[data-load="1"]'); ok((await p.inputValue('#c-load')) === '10', 'load recipe restores values');
  await p.click('[data-load="0"]'); ok(await p.isVisible('#c-soap'), 'loading a soap recipe switches to soap mode');
  await p.click('[data-del="0"]'); ok((await p.evaluate(() => window.__wm.state().recipes.length)) === 1, 'delete recipe');
  // persistence
  await p.click('#m-candle'); await p.fill('#c-units', '24'); await p.goto(U); ok((await p.inputValue('#c-units')) === '24' && (await p.evaluate(() => window.__wm.state().recipes.length)) === 1, 'inputs and recipes persist');
  // print
  await p.fill('#r-name', 'Test batch'); await p.click('#btn-print'); await p.emulateMedia({ media: 'print' }); const pt = await p.textContent('#print-area');
  ok(await p.isVisible('#print-area') && !(await p.isVisible('main')) && pt.includes('Test batch') && pt.includes('Fragrance oil') && pt.includes('Batch cost'), 'print sheet shows ingredients and cost only'); await p.emulateMedia({ media: 'screen' });
  await p.evaluate(() => localStorage.setItem('waxmath_v1', '{"v":1,"mode":"x"}')); await p.goto(U); ok((await p.inputValue('#c-units')) === '12', 'corrupted data falls back to defaults');
  await p.setViewportSize({ width: 390, height: 800 }); ok((await p.evaluate(() => document.documentElement.scrollWidth)) <= 391, 'no horizontal overflow at 390 px');
  ok(errs.length === 0, 'no console errors' + (errs.length ? ': ' + errs.join(' | ') : ''));
  console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' PASSED'); await b.close(); process.exit(fails ? 1 : 0);
})();
