// node d20261207_sign_quote.test.js <path-to-html>
const { chromium } = require('playwright'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
function eq(a, b, m) { n++; const ok = typeof a === 'number' ? Math.abs(a - b) < 1e-6 : JSON.stringify(a) === JSON.stringify(b); if (!ok) { fails++; console.log('FAIL', m, 'got', JSON.stringify(a), 'want', JSON.stringify(b)); } }
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 390, height: 800 } }); const page = await ctx.newPage();
  const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await page.goto('file://' + file);
  const R = await page.evaluate(() => {
    const A = window.SignApp; A.reset(); const S = A.S(); S.set = Object.assign(S.set, { shop: 60, design: 80, markup: 100, waste: 10, overhead: 15, minCharge: 75, floor: 20, theirMult: 2 }); const o = {};
    const q = (t, extra) => { A.applyTemplate(t); Object.assign(S.q, extra || {}); return A.compute(S.set, S.q); };
    const c1 = q('banner'); o.s1 = [c1.materials, c1.materialsMarked, c1.subtotal, c1.price, c1.psf, c1.belowFloor, c1.cost, Math.round(c1.margin * 10000) / 10000];
    const c2 = q('letters'); o.s2 = [c2.materials, c2.materialsMarked, c2.outsourced, c2.subtotal, c2.price, c2.psf, c2.belowFloor, c2.permit];
    A.applyTemplate('banner'); S.q.mats = [{ qty: 4, unit: 1 }]; S.q.prod = 0.1; S.q.design = 0; S.q.area = 2; const c3 = A.compute(S.set, S.q); o.s3 = [c3.raw, c3.price, c3.minApplied, c3.psf];
    // floor boundary: overhead 0, shop 50, 4 h, area 10 -> exactly $20 per sq ft: not below; 3.99 h -> below
    const set2 = Object.assign({}, S.set, { overhead: 0, shop: 50, markup: 0, waste: 0, minCharge: 0 }); const base = { mats: [], outs: [], prod: 4, design: 0, install: 0, travel: 0, permit: 0, area: 10 };
    o.floor = [A.compute(set2, base).psf, A.compute(set2, base).belowFloor, A.compute(set2, Object.assign({}, base, { prod: 3.99 })).belowFloor, A.compute(set2, Object.assign({}, base, { area: 0 })).psf];
    const c5 = q('vehicle', { theirQuote: 350 }); o.s5 = [c5.materials, c5.subtotal, c5.price, c5.psf, c5.theirPsf, c5.belowFloor];
    o.aframe = q('aframe').price; S.set.markup = 0; S.set.waste = 0; o.noMarkup = q('banner').subtotal; S.set.markup = 100; S.set.waste = 10;
    o.empty = (A.reset(), A.compute(A.S().set, A.defQ())); const S2 = A.S(); o.emptyP = [o.empty.price, o.empty.psf, o.empty.margin, o.empty.belowFloor];
    A.sample(); o.saved = A.S().saved.length; o.csv = A.savedCsv().split('\n').length; o.row1 = A.savedCsv().split('\n')[1].split(',').slice(1, 2)[0];
    return o;
  });
  eq(R.s1, [31, 68.2, 138.2, 158.93, 8.83, true, 104.1, 0.345], 'banner: materials 31 x 1.1 x 2 = 68.20, + 30 + 40 = 138.20, x 1.15 = 158.93; $8.83 per sq ft is below the $20 floor');
  eq(R.s2, [192, 422.4, 150, 1642.4, 1888.76, 78.7, false, 150], 'channel letters: subtotal 1,642.40, price 1,888.76, $78.70 per sq ft');
  eq(R.s3, [17.02, 75, true, 37.5], 'minimum charge replaces a 17.02 calculation'); eq(R.floor, [20, false, true, null], 'floor is strict: exactly $20 per sq ft is not below, $19.9 is; zero area has no per-sq-ft figure');
  eq(R.s5, [105, 676, 777.4, 31.1, 28, false], 'vehicle lettering: 676 x 1.15 = 777.40, $31.10 per sq ft, subcontractor check 350 x 2 / 25 = $28.00'); eq(R.aframe, 279.45, 'A-frame: (65 x 2.2 + 60 + 40) x 1.15 = 279.45'); eq(R.noMarkup, 31 + 30 + 40, 'markup and waste at 0');
  eq(R.emptyP, [75, null, 1, false], 'empty quote falls back to the minimum charge (no cost, 100% margin)'); eq(R.saved, 2, 'sample saves 2 quotes'); eq(R.csv, 3, 'quotes csv rows');
  await page.reload(); await page.evaluate(() => window.SignApp.reset()); await page.reload();
  await page.click('[data-act=tpl][data-k=banner]'); const t1 = await page.innerText('#out'); eq(/Quote price/.test(t1) && /\$/.test(t1), true, 'quote panel renders for a template');
  await page.fill('[data-q=area]', '18'); await page.fill('#l_mats_d', 'Extra vinyl'); await page.fill('#l_mats_q', '2'); await page.fill('#l_mats_u', '10'); await page.click('[data-act=addl][data-k=mats]'); eq(await page.evaluate(() => window.SignApp.S().q.mats.length), 3, 'material line added via UI');
  await page.focus('[data-q=prod]'); await page.keyboard.type('1'); await page.keyboard.press('Tab'); eq(await page.evaluate(() => document.activeElement.getAttribute('data-q')), 'design', 'Tab moves to the next field without losing focus');
  const before = await page.evaluate(() => window.SignApp.compute(window.SignApp.S().set, window.SignApp.S().q).price); await page.fill('[data-q=design]', '3'); const after = await page.evaluate(() => window.SignApp.compute(window.SignApp.S().set, window.SignApp.S().q).price); eq(after > before, true, 'changing design hours changes the price live');
  await page.click('[data-act=savequote]'); eq(await page.evaluate(() => window.SignApp.S().saved.length), 1, 'quote saved via UI'); await page.click('[data-act=savequote]'); eq(await page.evaluate(() => window.SignApp.S().saved.length), 2, 'a second click right after the toast still works (toast does not block clicks)');
  await page.click('nav button[data-tab=print]'); eq(await page.evaluate(() => /Quotation/.test(document.body.innerText) && !/materials with waste/i.test(document.querySelector('.doc').innerText)), true, 'customer quote hides cost details');
  for (const t of ['quote', 'print', 'saved', 'set', 'data']) { await page.click(`nav button[data-tab=${t}]`); const w = await page.evaluate(() => document.documentElement.scrollWidth); eq(w <= 391, true, 'no overflow at 390px on ' + t + ' (' + w + ')'); }
  await page.reload(); eq(await page.evaluate(() => window.SignApp.S().saved.length), 2, 'persists after reload');
  eq(await page.evaluate(() => /undefined|NaN|\[object/.test(document.body.innerText)), false, 'no undefined/NaN'); eq(errs, [], 'no console errors');
  await br.close(); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' CHECKS PASSED'); process.exit(fails ? 1 : 0);
})();
