// node d20261204_feecalc.test.js <path-to-html>
const { chromium } = require('playwright'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0; const rnd = x => Math.round(x * 100) / 100;
function eq(a, b, m) { n++; const ok = typeof a === 'number' ? Math.abs(a - b) < 1e-6 : JSON.stringify(a) === JSON.stringify(b); if (!ok) { fails++; console.log('FAIL', m, 'got', JSON.stringify(a), 'want', JSON.stringify(b)); } }
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 390, height: 800 } }); const page = await ctx.newPage();
  const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await page.goto('file://' + file);
  const R = await page.evaluate(() => {
    const A = window.FeeApp; A.reset(); const S = A.S(); const o = {}; const P = S.plats; const rnd = x => Math.round(x * 100) / 100;
    S.inp = { free: 4500, paid: 500, price: 8, annual: 0, annualShare: 0, refunds: 0 };
    let cmp = A.compare(S.inp); o.rows = cmp.rows.map(r => [r.p.name, rnd(r.c.net), rnd(r.c.cut), rnd(r.c.card), r.c.plan]); o.skipped = cmp.skipped.map(p => p.name); o.best = cmp.best.p.name;
    S.inp = { free: 9000, paid: 1000, price: 10, annual: 0, annualShare: 0, refunds: 0 }; cmp = A.compare(S.inp); o.s2 = cmp.rows.map(r => [r.p.name, rnd(r.c.net), r.c.plan, r.c.above]);
    o.tiers = [A.tierPrice(P[1], 1000).price, A.tierPrice(P[1], 1001).price, A.tierPrice(P[1], 10000).price, A.tierPrice(P[1], 10001).above, A.tierPrice(P[0], 1e9).price, A.tierPrice(P[2], 5)];
    // annual + refunds: 100 paid, $10/mo, $96/yr, 50% annual, 10% refunds; beehiiv: total 200 -> $59
    S.inp = { free: 100, paid: 100, price: 10, annual: 96, annualShare: 50, refunds: 10 }; const be = A.calc(P[1], S.inp), su = A.calc(P[0], S.inp);
    o.annual = [rnd(be.gross), rnd(be.revenue), rnd(be.card), rnd(be.net), rnd(su.cut), rnd(su.net)];
    // crossover: free 500, price 8, only Substack and beehiiv
    S.inp = { free: 500, paid: 0, price: 8, annual: 0, annualShare: 0, refunds: 0 }; o.co = A.crossovers(S.inp, 1000);
    // tier jump changes the winner later? (beehiiv 59 -> 139 at 501 paid) check net continuity of winner stays beehiiv
    S.inp.paid = 501; o.w501 = A.compare(S.inp).best.p.name; S.inp.paid = 73; o.w73 = A.compare(S.inp).best.p.name; S.inp.paid = 74; o.w74 = A.compare(S.inp).best.p.name;
    // add own platform with plan price: becomes winner at low size
    P[4].tiers = A.parseTiers('*:10'); P[4].cardFixed = 0.30; S.inp.paid = 20; o.own = A.compare(S.inp).best.p.name;
    o.parse = [A.parseTiers('1000:59, 10000:139'), A.parseTiers('*:20'), A.parseTiers(':5'), A.parseTiers('abc, 10:x, 5:3:2, -1:3'), A.parseTiers('10000:139,1000:59')];
    o.str = A.tiersStr(A.parseTiers('1000:59, *:139'));
    // doubling
    A.reset(); const S2 = A.S(); S2.inp = { free: 4500, paid: 500, price: 8, annual: 0, annualShare: 0, refunds: 0 }; o.dbl = A.doubled(S2.inp).rows.map(r => [r.p.name, rnd(r.c.net)]);
    // zero paid
    S2.inp.paid = 0; o.zero = A.compare(S2.inp).rows.map(r => [r.p.name, rnd(r.c.net)]);
    // no platform priced
    S2.plats.forEach(p => p.tiers = []); o.none = A.compare(S2.inp).best;
    A.reset(); A.sample(); o.saved = A.S().saved.length; o.csv = A.scenarioCsv().split('\n').length; o.res = A.resultCsv().split('\n').length;
    return o;
  });
  eq(R.rows, [['Substack', 3334, 400, 266, 0], ['beehiiv', 3595, 0, 266, 139]], 'scenario 1: 500 paid at $8 (5,000 total subs -> beehiiv $139 tier)'); eq(R.skipped, ['Ghost', 'Kit', 'My own setup'], 'platforms without plan price are skipped'); eq(R.best, 'beehiiv', 'best at scenario 1');
  eq(R.s2, [['Substack', 8410, 0, false], ['beehiiv', 9271, 139, false]], 'scenario 2: 1,000 paid at $10 (10,000 total -> still $139 tier boundary inclusive)');
  eq(R.tiers, [59, 139, 139, true, 0, null], 'tier boundaries: 1000 -> $59, 1001 -> $139, 10000 -> $139, 10001 -> flagged above; unlimited tier; no tiers -> null');
  eq(R.annual, [900, 810, 42.35, 708.65, 81, 686.65], 'annual mix + refunds: gross 100 x (5 + 4) = 900, after 10% refunds 810, Substack cut 81, card 29.50 + 12.85');
  eq(R.co, [{ paid: 74, revenue: 592, from: 'Substack', to: 'beehiiv' }], 'crossover at 74 paid subs ($592 revenue)'); eq([R.w73, R.w74, R.w501], ['Substack', 'beehiiv', 'beehiiv'], 'winners around crossover and across tier jump'); eq(R.own, 'My own setup', 'own setup at $10/mo beats the Substack 10% cut at 20 paid subs');
  eq(R.parse, [[{ upTo: 1000, price: 59 }, { upTo: 10000, price: 139 }], [{ upTo: null, price: 20 }], [{ upTo: null, price: 5 }], [], [{ upTo: 1000, price: 59 }, { upTo: 10000, price: 139 }]], 'tier parsing and sorting'); eq(R.str, '1000:59, *:139', 'tiers to string');
  eq(R.dbl, [['Substack', 6668], ['beehiiv', 7329]], 'what if paid doubles (1000 paid at $8, 5,500 total subs)'); eq(R.zero, [['Substack', 0], ['beehiiv', -139]], 'zero paid: plan fee only'); eq(R.none, null, 'no platform priced -> no best');
  eq(R.saved, 1, 'sample saves scenario'); eq(R.csv, 2, 'scenario csv rows'); eq(R.res >= 3, true, 'result csv rows');
  // UI
  await page.reload(); await page.evaluate(() => window.FeeApp.reset()); await page.reload();
  eq(await page.$$eval('#out table tr', e => e.length), 3, 'compare table has header + 2 priced platforms'); eq(await page.evaluate(() => document.getElementById('cv').width > 0), true, 'canvas present');
  await page.fill('[data-inp=paid]', '1000'); await page.fill('[data-inp=price]', '10'); eq(await page.evaluate(() => window.FeeApp.S().inp.paid), 1000, 'live input updates state');
  await page.focus('[data-inp=free]'); await page.keyboard.type('1'); await page.keyboard.press('Tab'); eq(await page.evaluate(() => document.activeElement.getAttribute('data-inp')), 'paid', 'Tab keeps focus order (no re-render focus loss)');
  const px = await page.evaluate(() => { const c = document.getElementById('cv'), x = c.getContext('2d'); const d = x.getImageData(0, 0, c.width, c.height).data; let k = 0; for (let i = 0; i < d.length; i += 4) if (d[i + 3] > 0 && !(d[i] === 255 && d[i + 1] === 255 && d[i + 2] === 255)) k++; return k; }); eq(px > 500, true, 'chart has drawn pixels');
  await page.click('nav button[data-tab=plats]'); await page.fill('[data-pl=tiers][data-id="3"]', '1000:25, 10000:50'); await page.click('nav button[data-tab=calc]'); eq(await page.$$eval('#out table tr', e => e.length), 4, 'Ghost joins comparison after entering plan');
  await page.click('nav button[data-tab=saved]'); await page.fill('#sc_n', 'UI scenario'); await page.click('[data-act=savesc]'); eq(await page.evaluate(() => window.FeeApp.S().saved.length), 1, 'scenario saved via UI');
  for (const t of ['calc', 'plats', 'saved', 'data']) { await page.click(`nav button[data-tab=${t}]`); const w = await page.evaluate(() => document.documentElement.scrollWidth); eq(w <= 391, true, 'no overflow at 390px on ' + t + ' (' + w + ')'); }
  await page.reload(); eq(await page.evaluate(() => window.FeeApp.S().saved.length), 1, 'persists after reload'); eq(await page.evaluate(() => window.FeeApp.S().plats[2].tiers.length), 2, 'fee table edit persisted');
  eq(await page.evaluate(() => /undefined|NaN|\[object/.test(document.body.innerText)), false, 'no undefined/NaN'); eq(errs, [], 'no console errors');
  await br.close(); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' CHECKS PASSED'); process.exit(fails ? 1 : 0);
})();
