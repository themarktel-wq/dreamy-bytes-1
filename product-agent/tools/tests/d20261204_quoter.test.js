// node d20261204_quoter.test.js <path-to-html>
const { chromium } = require('playwright'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
function eq(a, b, m) { n++; const ok = typeof a === 'number' ? Math.abs(a - b) < 1e-6 : JSON.stringify(a) === JSON.stringify(b); if (!ok) { fails++; console.log('FAIL', m, 'got', JSON.stringify(a), 'want', JSON.stringify(b)); } }
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 390, height: 800 } }); const page = await ctx.newPage();
  const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await page.goto('file://' + file);
  const R = await page.evaluate(() => {
    const A = window.QuoterApp; A.reset(); const S = A.S(); S.step = 0; const o = {};
    S.ch.v30 = 10000; S.ch.v90 = 12000; S.basis = 'lower';
    let q = A.quotes(); o.s1 = [q.views, q.low.price, q.mid.price, q.high.price, q.mid.effCpm];
    S.form.fmt = 1; S.form.usage = 6; S.form.excl = 60; S.form.rush = true; q = A.quotes(); o.add2 = q.addPct; o.s2 = [q.low.price, q.mid.price, q.high.price, q.mid.effCpm];
    Object.assign(S.form, { fmt: 2, usage: 0, excl: 0, rush: false, shorts: true }); S.basis = '90'; S.step = 5; q = A.quotes(); o.s3 = [q.views, q.mid.raw, q.mid.price];
    Object.assign(S.form, { fmt: 0, shorts: false, rev: 2 }); S.basis = 'weighted'; S.w30 = 60; S.step = 0; q = A.quotes(); o.s4 = [q.views, q.mid.price];
    o.b = [A.basisViews(0, 8000, 'lower', 60), A.basisViews(9000, 0, '90', 60), A.basisViews(9000, 0, 'lower', 60), A.basisViews(5000, 8000, '30', 60), A.basisViews(0, 0, 'lower', 60), A.basisViews(10000, 12000, 'weighted', 100)];
    S.ch.v30 = 0; S.ch.v90 = 0; o.zero = A.quotes().error; o.zeroCard = A.rateCard(); o.zeroSave = A.saveQuote();
    S.ch.v30 = 10000; S.ch.v90 = 12000; S.basis = 'lower'; Object.assign(S.form, { fmt: 0, rev: 0 }); S.step = 0;
    o.card = A.rateCard().map(r => [r.low, r.mid, r.high]);
    S.step = 5; S.cpm = { low: 7, mid: 13, high: 22 }; o.round = A.quotes();   // 70, 130, 220 exact
    S.step = 5; S.cpm = { low: 10.3, mid: 20.3, high: 35 }; o.r2 = [A.quotes().low.price, A.quotes().mid.price];   // 103 -> 105, 203 -> 205
    o.q0 = A.quote(0, 20, 1, 0, 0); o.qn = A.quote(1000, -1, 1, 0, 0);
    A.reset(); A.sample(); o.saved = A.S().saved.length; o.csv = A.savedCsv().split('\n').length; o.sv = A.S().saved[0];
    return o;
  });
  eq(R.s1, [10000, 100, 200, 350, 20], 'scenario 1: 10k views, CPM 10/20/35, integration, no add-ons');
  eq(R.add2, 65, 'add-ons 6 mo x5 + 60 days (10) + rush 25 = 65%'); eq(R.s2, [330, 660, 1155, 66], 'scenario 2: dedicated x2, add-ons 65%');
  eq(R.s3[0], 12000, '90-day basis'); eq(Math.round(R.s3[1] * 1e6) / 1e6, 138, 'scenario 3 raw: 12 x 20 x 0.5 x 1.15'); eq(R.s3[2], 140, 'scenario 3 rounded to $5');
  eq(R.s4[0], 10800, 'weighted 60/40 views'); eq(Math.round(R.s4[1] * 1e6) / 1e6, 237.6, 'scenario 4: 10.8 x 20 x 1.10');
  eq(R.b, [8000, 0, 9000, 5000, 0, 10000], 'basis edge cases'); eq(R.zero, 'Enter your average views (last 30 or 90 days) to get a quote.', 'zero views validation'); eq(R.zeroCard, null, 'rate card needs views'); eq(R.zeroSave, null, 'cannot save zero-views quote');
  eq(R.card, [[100, 200, 350], [200, 400, 700], [50, 100, 175], [35, 70, 122.5]], 'rate card all formats'); eq([R.round.low.price, R.round.mid.price, R.round.high.price], [70, 130, 220], 'rounding exact multiples'); eq(R.r2, [105, 205], 'rounding to nearest $5'); eq(R.q0, null, 'quote null for 0 views'); eq(R.qn, null, 'quote null for negative cpm');
  eq(R.saved, 1, 'sample saves a quote'); eq(R.csv, 2, 'csv rows'); eq(R.sv.floor > 0 && R.sv.target > R.sv.floor && R.sv.stretch > R.sv.target, true, 'floor < target < stretch');
  // UI
  await page.reload(); await page.evaluate(() => window.QuoterApp.reset()); await page.reload();
  await page.fill('[data-ch=v30]', '10000'); await page.fill('[data-ch=v90]', '12000'); await page.selectOption('[data-form=fmt]', '1'); await page.fill('[data-form=usage]', '6'); await page.click('[data-form=rush]');
  const txt = await page.innerText('.q'); eq(/\$/.test(txt), true, 'quote boxes render');
  await page.click('[data-act=savequote]'); eq(await page.evaluate(() => window.QuoterApp.S().saved.length), 1, 'quote saved via UI');
  await page.fill('[data-ch=v30]', '0'); await page.fill('[data-ch=v90]', '0'); eq(await page.evaluate(() => document.body.innerText.includes('Enter your average views')), true, 'UI shows zero-views message');
  await page.fill('[data-ch=v30]', '10000'); await page.fill('[data-ch=v90]', '12000');
  await page.focus('[data-ch=v30]'); await page.keyboard.type('5'); await page.keyboard.press('Tab'); eq(await page.evaluate(() => document.activeElement.getAttribute('data-ch')), 'v90', 'Tab from views field keeps focus moving to next field (no re-render focus loss)');
  await page.fill('[data-ch=v30]', '10000');
  for (const t of ['quote', 'card', 'saved', 'set', 'data']) { await page.click(`nav button[data-tab=${t}]`); const w = await page.evaluate(() => document.documentElement.scrollWidth); eq(w <= 391, true, 'no overflow at 390px on ' + t + ' (' + w + ')'); }
  await page.reload(); eq(await page.evaluate(() => window.QuoterApp.S().saved.length), 1, 'persists after reload');
  eq(await page.evaluate(() => /undefined|NaN|\[object/.test(document.body.innerText)), false, 'no undefined/NaN'); eq(errs, [], 'no console errors');
  await br.close(); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' CHECKS PASSED'); process.exit(fails ? 1 : 0);
})();
