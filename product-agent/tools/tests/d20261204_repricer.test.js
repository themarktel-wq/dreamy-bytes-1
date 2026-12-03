// node d20261204_repricer.test.js <path-to-html>
const { chromium } = require('playwright'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
function eq(a, b, m) { n++; const ok = typeof a === 'number' ? Math.abs(a - b) < 1e-6 : JSON.stringify(a) === JSON.stringify(b); if (!ok) { fails++; console.log('FAIL', m, 'got', JSON.stringify(a), 'want', JSON.stringify(b)); } }
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 390, height: 800 } }); const page = await ctx.newPage();
  const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await page.goto('file://' + file);
  const R = await page.evaluate(() => {
    const A = window.RepriceApp; A.reset(); const S = A.S(); S.set = { laborRate: 30, overhead: 20, margin: 40, rounding: 'none', wholesale: 0.5, threshold: 5 }; const o = {};
    const ag = A.addMetal('Silver', 'oz', 31.1035, '2026-11-01'), au = A.addMetal('Gold', 'g', 60, '2026-11-01'); o.ppgOz = A.perGram(31.1035, 'oz');
    A.setMetalPrice(ag.id, 46.65525, '2026-12-01'); A.setMetalPrice(au.id, 75, '2026-12-01');
    const a = A.addSku({ code: 'A', name: 'Ring', lines: [{ mid: ag.id, grams: 5, wastage: 10 }], stones: 4, findings: 1, laborMin: 30, current: 50 });
    const b = A.addSku({ code: 'B', name: 'Pendant', lines: [{ mid: ag.id, grams: 3, wastage: 0 }], findings: 0.5, laborMin: 20, current: 28 });
    const c = A.addSku({ code: 'C', name: 'Studs', lines: [{ mid: au.id, grams: 2, wastage: 5 }], findings: 5, laborMin: 60, current: 340 });
    o.metalNow = [A.metalCost(a, 'now'), A.metalCost(a, 'prev')];
    o.costPrev = [a, b, c].map(s => Math.round(A.fullCost(s, 'prev') * 1e6) / 1e6); o.costNow = [a, b, c].map(s => A.fullCost(s, 'now'));
    o.retailNow = [a, b, c].map(s => A.retail(s, 'now')); o.retailPrev = [a, b, c].map(s => A.retail(s, 'prev')); o.whole = A.wholesale(a, 'now');
    o.chg = [a, b, c].map(s => Math.round(A.changePct(s) * 10000) / 10000);
    o.flag = [A.flagged(5, 5), A.flagged(4.99, 5), A.flagged(-5, 5), A.flagged(-4.9, 5), A.flagged(0, 0)];
    S.set.threshold = 11; o.repFlag11 = A.report().map(r => r.flag); S.set.threshold = 12; o.repFlag12 = A.report().map(r => r.flag); S.set.threshold = 5;
    const rep = A.report()[0]; o.margins = [Math.round(rep.marginOld * 1e6) / 1e6, Math.round(rep.marginNew * 1e6) / 1e6];
    o.round = ['none', '1.00', '0.50', '0.95'].map(r => [A.roundPrice(56.5, r), A.roundPrice(51.0, r), A.roundPrice(27.01, r), A.roundPrice(56.96, r)]);
    S.set.rounding = '0.95'; o.r95 = [a, b, c].map(s => A.retail(s, 'now')); S.set.rounding = 'none';
    S.set.margin = 100; o.m100 = Number.isNaN(A.rawRetail(a, 'now')); S.set.margin = 40;
    o.csv = A.priceCsv().split('\n').length; o.csv1 = A.priceCsv().split('\n')[1];
    o.single = (() => { A.reset(); const m = A.addMetal('Cu', 'g', 1, '2026-12-01'); const s = A.addSku({ name: 'x', lines: [{ mid: m.id, grams: 10, wastage: 0 }] }); return A.changePct(s); })();
    return o;
  });
  eq(R.ppgOz, 1, 'oz to gram'); eq(R.metalNow, [8.25, 5.5], 'metal cost new/old (5g +10% = 5.5g at 1.5 / 1.0)');
  eq(R.costPrev, [30.6, 16.2, 193.2], 'full cost before'); eq(R.costNow, [33.9, 18, 231], 'full cost now');
  eq(R.retailPrev, [51, 27, 322], 'retail before'); eq(R.retailNow, [56.5, 30, 385], 'retail now'); eq(R.whole, 28.25, 'wholesale');
  eq(R.chg, [10.7843, 11.1111, 19.5652], 'cost change %'); eq(R.flag, [true, false, true, false, true], 'flag boundary');
  eq(R.repFlag11, [false, true, true], 'threshold 11: ring 10.78 not flagged, 11.11 and 19.57 flagged'); eq(R.repFlag12, [false, false, true], 'threshold 12');
  eq(R.margins, [0.388, 0.322], 'margin at old and new cost');
  eq(R.round, [[56.5, 51, 27.01, 56.96], [57, 51, 28, 57], [56.5, 51, 27.5, 57], [56.95, 51.95, 27.95, 57.95]], 'rounding rules'); eq(R.r95, [56.95, 30.95, 385.95], 'retail at .95 rounding');
  eq(R.m100, true, '100% margin guarded'); eq(R.csv, 4, 'csv rows'); eq(R.csv1.startsWith('A,Ring,30.6,33.9,10.78,56.5,28.25,50,'), true, 'csv row'); eq(R.single, 0, 'one price entry = no change');
  // UI flow
  await page.reload(); await page.evaluate(() => window.RepriceApp.reset()); await page.click('nav button[data-tab=metals]'); await page.fill('#m_n', 'Brass'); await page.fill('#m_p', '0.05'); await page.click('[data-act=addmetal]');
  eq(await page.evaluate(() => window.RepriceApp.S().metals.length), 1, 'metal added via form');
  await page.click('nav button[data-tab=cat]'); await page.fill('#s_n', 'Brass cuff'); await page.selectOption('#s_m0', { index: 1 }); await page.fill('#s_g0', '20'); await page.fill('#s_w0', '5'); await page.fill('#s_l', '15'); await page.click('[data-act=savesku]');
  eq(await page.evaluate(() => window.RepriceApp.S().skus.length), 1, 'sku added via form');
  await page.click('nav button[data-tab=metals]'); await page.fill('input[id^=np]', '0.10'); await page.fill('input[id^=nd]', '2099-01-01'); await page.click('[data-act=setprice]');
  await page.click('nav button[data-tab=prices]'); eq(await page.$$eval('table tr', e => e.length), 2, 'prices table has a row'); eq(await page.evaluate(() => window.RepriceApp.report()[0].change > 0), true, 'price update shows change');
  await page.click('nav button[data-tab=data]'); page.once('dialog', d => d.accept()); await page.click('[data-act=sample]');
  for (const t of ['prices', 'metals', 'cat', 'set', 'data']) { await page.click(`nav button[data-tab=${t}]`); const w = await page.evaluate(() => document.documentElement.scrollWidth); eq(w <= 391, true, 'no overflow at 390px on ' + t + ' (' + w + ')'); }
  await page.reload(); eq(await page.evaluate(() => window.RepriceApp.S().skus.length), 3, 'persists after reload');
  eq(await page.evaluate(() => /undefined|NaN|\[object/.test(document.body.innerText)), false, 'no undefined/NaN'); eq(errs, [], 'no console errors');
  await br.close(); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' CHECKS PASSED'); process.exit(fails ? 1 : 0);
})();
