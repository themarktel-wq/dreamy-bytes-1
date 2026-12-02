// node d20261203_egg_ledger.test.js <path-to-html>   (needs playwright)
const { chromium } = require('playwright'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
function eq(a, b, m) { n++; const ok = typeof a === 'number' ? Math.abs(a - b) < 1e-9 : JSON.stringify(a) === JSON.stringify(b); if (!ok) { fails++; console.log('FAIL', m, 'got', JSON.stringify(a), 'want', JSON.stringify(b)); } }
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 390, height: 800 } }); const page = await ctx.newPage();
  const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await page.goto('file://' + file);
  const R = await page.evaluate(() => {
    const A = window.EggApp; A.reset(); A.setToday('2026-12-02');
    const w = d => A.weekStart(d); const out = {};
    out.ws = [w('2026-12-02'), w('2026-11-30'), w('2026-12-06'), w('2026-12-07')];   // Mon-start weeks
    const a = A.addCustomer({ name: 'A', order: 1, dozens: 2, price: 5 }), b = A.addCustomer({ name: 'B', order: 2, dozens: 1, price: 5 }), c = A.addCustomer({ name: 'C', order: 3, dozens: 3, price: 4.5 });
    const W = ['2026-11-09', '2026-11-16', '2026-11-23', '2026-11-30'];  // 4 Mondays
    A.addPayment(a.id, W[0], 40, 8, 'prepaid');
    W.forEach((d, i) => {
      A.deliver(a.id, d, 2, false);
      if (i === 2) { const cu = A.S().customers.find(x => x.id === b.id); cu.price = 6; }   // price change before week 3
      if (i === 1) { /* nothing */ }
      A.deliver(b.id, d, 1, i < 2);                                                       // weeks 1,2 paid at delivery
      if (i === 2) A.skip(c.id, d); else A.deliver(c.id, d, 3, i < 2);                    // skip week 3; paid weeks 1,2
    });
    out.bal = [a, b, c].map(x => A.balances(x.id));
    out.rev = A.revenueByWeek();
    A.S().supply[W[3]] = 5; A.S().supply[W[2]] = 9;
    const p3 = A.weekPlan(W[2]), p4 = A.weekPlan(W[3]);
    out.plan = [p3.expected, p3.short, p3.spare, p4.expected, p4.short];
    out.csv = A.customersCsv();
    out.imp = (A.reset(), A.importCustomers('name,phone,stop,route_order,dozens_per_week,price_per_dozen,notes\n"Lee, Ann",555,"Elm St",1,2,5.5,"gate code ""7"""\nBo,,,2,1,5,'));
    out.imported = A.S().customers.map(x => [x.name, x.dozens, x.price, x.notes]);
    return out;
  });
  eq(R.ws, ['2026-11-30', '2026-11-30', '2026-11-30', '2026-12-07'], 'weekStart Monday');
  eq(R.bal[0].eggsOwed, 0, 'A eggs owed'); eq(R.bal[0].money, 0, 'A money');
  eq(R.bal[1].money, -12, 'B money after price change'); eq(R.bal[1].delivered, 4, 'B delivered');
  eq(R.bal[2].delivered, 9, 'C delivered (skip week)'); eq(R.bal[2].money, -13.5, 'C money');
  eq(R.rev.map(x => x.revenue), [28.5, 28.5, 16, 29.5], 'revenue by week');
  eq(R.plan, [3, 0, 6, 6, 1], 'week plan expected/short/spare (skip removes C)');
  eq(R.imp, 2, 'csv import count'); eq(R.imported, [['Lee, Ann', 2, 5.5, 'gate code "7"'], ['Bo', 1, 5, '']], 'csv import quoting');
  // UI flow
  await page.evaluate(() => { window.EggApp.reset(); window.EggApp.setToday('2026-12-02'); });
  await page.click('nav button[data-tab=data]'); page.once('dialog', d => d.accept()); await page.click('[data-act=sample]');
  await page.click('nav button[data-tab=today]');
  const stops = await page.$$eval('.stop', e => e.length); eq(stops > 0, true, 'today stops visible after sample');
  const before = await page.evaluate(() => window.EggApp.S().deliveries.length);
  await page.click('[data-act=deliver] >> nth=0'); const after = await page.evaluate(() => window.EggApp.S().deliveries.length); eq(after, before + 1, 'Delivered button records a delivery');
  await page.click('[data-act=deliverpaid] >> nth=0'); eq(await page.evaluate(() => window.EggApp.S().payments.some(p => p.note === 'Paid at delivery' && p.date === '2026-12-02')), true, 'Delivered + paid records payment');
  for (const t of ['cust', 'pay', 'week', 'rep', 'data']) { await page.click(`nav button[data-tab=${t}]`); const w = await page.evaluate(() => document.documentElement.scrollWidth); eq(w <= 391, true, 'no horizontal overflow at 390px on ' + t + ' (' + w + ')'); }
  await page.reload(); eq(await page.evaluate(() => window.EggApp.S().customers.length), 3, 'localStorage persists after reload');
  eq(await page.evaluate(() => /undefined|NaN|\[object/.test(document.body.innerText)), false, 'no undefined/NaN text');
  eq(errs, [], 'no console errors');
  await br.close(); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' CHECKS PASSED'); process.exit(fails ? 1 : 0);
})();
