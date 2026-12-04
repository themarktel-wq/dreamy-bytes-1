// node d20261205_remake_scorecard.test.js <path-to-html>
const { chromium } = require('playwright'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
function eq(a, b, m) { n++; const ok = typeof a === 'number' ? Math.abs(a - b) < 1e-6 : JSON.stringify(a) === JSON.stringify(b); if (!ok) { fails++; console.log('FAIL', m, 'got', JSON.stringify(a), 'want', JSON.stringify(b)); } }
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 390, height: 800 } }); const page = await ctx.newPage();
  const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await page.goto('file://' + file);
  const R = await page.evaluate(() => {
    const A = window.ScoreApp; A.reset(); A.sample(); const S = A.S(); const o = {};
    o.cnt = [S.orders.length, S.remakes.length]; o.lab = A.rateBy('lab').map(e => [e.name, e.orders, e.remakes, Math.round(e.rate * 100) / 100, e.warn, e.cost]); o.staff = A.rateBy('staff').map(e => [e.name, e.orders, e.remakes, Math.round(e.rate * 100) / 100]);
    o.reason = A.reasonBreakdown().map(e => [e.name, e.count, e.share, e.cost]); o.tot = A.totals();
    o.credits = S.remakes.map(r => [A.creditPct(r), A.credit(r)]); o.month = A.monthly();
    // boundaries: window 60/90
    const lab = S.labs[0]; const ord = S.orders[0]; const mk = d => ({ orderNo: ord.no, date: A.addDays(ord.date, d), cost: 100 }); o.bound = [0, 59, 60, 61, 90, 91, -1].map(d => A.creditPct(mk(d)));
    lab.fullDays = 30; lab.halfDays = 45; o.custom = [30, 31, 45, 46].map(d => A.creditPct(mk(d))); lab.fullDays = 60; lab.halfDays = 90;
    // warn threshold: lab A 10%; warn at 10 -> not above; at 9.99 -> above
    S.set.warn = 10; o.warn10 = A.rateBy('lab').map(e => e.warn); S.set.warn = 9.99; o.warn999 = A.rateBy('lab').map(e => e.warn); S.set.warn = 8;
    // unknown order
    const rm = A.addRemake({ date: '2026-12-31', orderNo: '999', reason: 'Warranty', cost: 25, lab: 'Lab A', staff: 'Staff X' }); o.unk = [rm.known, A.creditPct(rm), A.credit(rm)];
    // new orders in another month -> trend
    A.addOrder({ no: 100, date: '2026-10-05', lab: 'Lab A', staff: 'Staff X', value: 100 }); A.addRemake({ date: '2026-10-20', orderNo: 100, reason: 'Lab error', cost: 50 }); o.month2 = A.monthly().map(e => [e.month, e.orders, e.remakes]);
    // import
    A.reset(); o.imp = A.importOrders('order_no,date,lab,staff,frame,lens,value\n1,2026-11-01,Lab C,S1,F1,SV,120\n2,bad-date,Lab C,S1,,,\n,2026-11-02,Lab C,,,,\n3,2026-11-03,Lab C,S2,F3,PAL,200'); o.impLabs = A.S().labs.map(l => l.name);
    A.reset(); o.empty = [A.totals().rate, A.rateBy('lab')]; A.sample(); o.csv = A.remakeCsv().split('\n').length; o.csv1 = A.remakeCsv().split('\n')[1];
    return o;
  });
  eq(R.cnt, [30, 4], '30 orders, 4 remakes'); eq(R.lab, [['Lab A', 20, 2, 10, true, 140], ['Lab B', 10, 2, 20, true, 220]], 'rate by lab (A 2/20 = 10%, B 2/10 = 20%), warn above 8%');
  eq(R.staff, [['Staff X', 15, 2, 13.33], ['Staff Y', 15, 2, 13.33]], 'rate by staff 2/15'); eq(R.reason.map(r => r.join('|')).sort(), ['Lab error|1|25|80', 'Measurement|1|25|60', 'Non-adapt|1|25|120', 'Transcription|1|25|100', 'Warranty|0|0|0'], 'by reason: 25% each');
  eq([R.tot.orders, R.tot.remakes, Math.round(R.tot.rate * 100) / 100, R.tot.cost, R.tot.credit, R.tot.net, R.tot.warn], [30, 4, 13.33, 360, 190, 170, true], 'totals: cost 360, credit 80+60+50+0 = 190, net 170');
  eq(R.credits, [[100, 80], [100, 60], [50, 50], [0, 0]], 'credit by window: 30 d = 100%, 60 d = 100% (boundary), 90 d = 50% (boundary), 91 d = 0%'); eq(R.month, [{ month: '2026-09', orders: 30, remakes: 4, rate: 13.333333333333334 }], 'monthly trend');
  eq(R.bound, [100, 100, 100, 50, 50, 0, null], 'window boundaries 0/59/60/61/90/91 and negative days'); eq(R.custom, [100, 50, 50, 0], 'custom windows 30/45'); eq(R.warn10, [false, true], 'warn only when strictly above threshold (10% not above 10)'); eq(R.warn999, [true, true], 'warn when above 9.99');
  eq(R.unk, [false, null, 0], 'unknown order: flagged, no credit'); eq(R.month2, [['2026-09', 30, 4], ['2026-10', 1, 1]], 'new month in trend'); eq(R.imp, 2, 'csv import skips bad date and blank number'); eq(R.impLabs, ['Lab A', 'Lab B', 'Lab C'], 'import adds new lab'); eq(R.empty, [null, []], 'empty state'); eq(R.csv, 5, 'remakes csv rows'); eq(R.csv1, '2026-10-03,3,Lab A,Staff X,Lab error,80,100,80,0', 'csv row');
  await page.reload(); await page.evaluate(() => window.ScoreApp.reset()); await page.reload();
  await page.click('nav button[data-tab=orders]'); await page.fill('#o_no', '501'); await page.fill('#o_date', '2026-11-01'); await page.fill('#o_lab', 'Lab Z'); await page.fill('#o_staff', 'S1'); await page.click('[data-act=addorder]'); eq(await page.evaluate(() => window.ScoreApp.S().orders.length), 1, 'order added via UI');
  await page.fill('#o_no', '501'); await page.fill('#o_lab', 'Lab Z'); await page.click('[data-act=addorder]'); eq(await page.evaluate(() => window.ScoreApp.S().orders.length), 1, 'duplicate order number rejected');
  await page.click('nav button[data-tab=remakes]'); await page.fill('#r_no', '501'); await page.fill('#r_date', '2026-11-20'); await page.fill('#r_cost', '75'); await page.click('[data-act=addremake]'); eq(await page.evaluate(() => window.ScoreApp.S().remakes.length), 1, 'remake via UI'); eq(await page.evaluate(() => window.ScoreApp.creditPct(window.ScoreApp.S().remakes[0])), 100, 'UI remake credit 100% (19 days)');
  await page.click('nav button[data-tab=data]'); page.once('dialog', d => d.accept()); await page.click('[data-act=sample]');
  await page.click('nav button[data-tab=set]'); await page.fill('[data-set=warn]', '12'); await page.focus('[data-lab="0"][data-f=fullDays]'); await page.keyboard.press('Tab'); eq(await page.evaluate(() => document.activeElement.getAttribute('data-f')), 'halfDays', 'Tab moves between fields without losing focus');
  for (const t of ['over', 'orders', 'remakes', 'set', 'data']) { await page.click(`nav button[data-tab=${t}]`); const w = await page.evaluate(() => document.documentElement.scrollWidth); eq(w <= 391, true, 'no overflow at 390px on ' + t + ' (' + w + ')'); }
  await page.reload(); eq(await page.evaluate(() => window.ScoreApp.S().orders.length), 30, 'persists after reload');
  eq(await page.evaluate(() => /undefined|NaN|\[object/.test(document.body.innerText)), false, 'no undefined/NaN'); eq(errs, [], 'no console errors');
  await br.close(); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' CHECKS PASSED'); process.exit(fails ? 1 : 0);
})();
