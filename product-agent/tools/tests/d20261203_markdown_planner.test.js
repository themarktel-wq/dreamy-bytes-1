// node d20261203_markdown_planner.test.js <path-to-html>   (needs playwright)
const { chromium } = require('playwright'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
function eq(a, b, m) { n++; const ok = typeof a === 'number' && typeof b === 'number' ? Math.abs(a - b) < 1e-6 : JSON.stringify(a) === JSON.stringify(b); if (!ok) { fails++; console.log('FAIL', m, 'got', JSON.stringify(a), 'want', JSON.stringify(b)); } }
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 390, height: 800 } }); const page = await ctx.newPage();
  const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await page.goto('file://' + file);
  const R = await page.evaluate(() => {
    const A = window.MarkApp; A.reset(); A.setToday('2026-12-02'); const o = {};
    const L = [
      A.addLot({ plant: 'L1', cost: 4, price: 10, qty: 20, sold: 10, received: '2026-11-02' }),
      A.addLot({ plant: 'L2', cost: 8, price: 10, qty: 10, sold: 2, received: '2026-10-03' }),
      A.addLot({ plant: 'L3', cost: 5, price: 12, qty: 6, sold: 0, received: '2026-11-22' }),
      A.addLot({ plant: 'L4', cost: 2, price: 5, qty: 5, sold: 5, received: '2026-11-01' }),
      A.addLot({ plant: 'L5', cost: 3, price: 6, qty: 40, sold: 4, received: '2026-10-18' })];
    o.m = L.map(l => { const m = A.metrics(l); return { days: m.days, st: Math.round(m.st * 1000) / 1000, rate: m.rate == null ? null : Math.round(m.rate * 10000) / 10000, sellout: m.sellout, target: m.target, clamped: m.clamped, stuck: m.stuck, action: m.action, cash: m.cash, rec: m.recover } });
    o.tot = A.totals();
    L[4].shelf = 4.8; o.l5after = A.metrics(L[4]).action;       // already marked down
    L[1].shelf = 9.6; o.l2after = A.metrics(L[1]).action;       // at floor, stuck
    o.zeroDay = A.metrics(A.addLot({ plant: 'new', cost: 1, price: 2, qty: 5, sold: 0, received: '2026-12-02' }));
    o.csv = A.csv(); A.reset(); A.setToday('2026-12-02');
    o.imp = A.importCsv('plant,supplier,cost,price,qty_received,qty_sold,received,shelf_price\n"Rose, red",Acme,4,10,20,10,2026-11-02,\nFern,,3,6,40,4,2026-10-18,5\n');
    o.names = A.S().lots.map(l => [l.plant, l.shelf]); o.ladder = [0, 29, 30, 44, 45, 60, 90].map(d => A.ladderPrice({ cost: 3, price: 10 }, d).price);
    return o;
  });
  eq(R.m[0].days, 30, 'L1 days'); eq(R.m[0].st, 0.5, 'L1 sell-through'); eq(R.m[0].rate, 2.3333, 'L1 rate/wk'); eq(R.m[0].sellout, '2027-01-01', 'L1 sell-out date');
  eq(R.m[0].target, 9, 'L1 ladder 10% off'); eq(R.m[0].action, 'Mark down to $9.00', 'L1 action'); eq(R.m[0].cash, 40, 'L1 cash'); eq(R.m[0].stuck, false, 'L1 not stuck');
  eq(R.m[1].target, 9.6, 'L2 floor clamp (cost 8 x 1.2)'); eq(R.m[1].clamped, true, 'L2 clamped'); eq(R.m[1].cash, 64, 'L2 cash'); eq(R.m[1].stuck, true, 'L2 stuck'); eq(R.m[1].action, 'Mark down to $9.60', 'L2 action');
  eq(R.m[2].rate, 0, 'L3 zero sales rate'); eq(R.m[2].sellout, null, 'L3 no sell-out date'); eq(R.m[2].target, 12, 'L3 no step yet'); eq(R.m[2].action, 'Hold', 'L3 hold'); eq(R.m[2].stuck, false, 'L3 not stuck at 10 days');
  eq(R.m[3].action, 'Sold out', 'L4 sold out'); eq(R.m[3].cash, 0, 'L4 cash');
  eq(R.m[4].st, 0.1, 'L5 sell-through'); eq(R.m[4].stuck, true, 'L5 stuck'); eq(R.m[4].target, 4.8, 'L5 20% off'); eq(R.m[4].cash, 108, 'L5 cash'); eq(R.m[4].rec, 172.8, 'L5 recovery');
  eq(R.tot.cash, 242, 'total cash tied up'); eq(R.tot.recover, 411.6, 'total recovery'); eq(R.tot.stuck, 2, 'stuck count'); eq(R.tot.markdowns, 3, 'markdowns due');
  eq(R.l5after, 'Hold', 'already at ladder price: hold'); eq(R.l2after, 'At margin floor: bundle, move or stop reordering', 'at floor and stuck');
  eq(R.zeroDay.rate, null, 'day-0 lot has no rate'); eq(R.zeroDay.days, 0, 'day 0');
  eq(R.imp, 2, 'csv import'); eq(R.names, [['Rose, red', ''], ['Fern', '5']], 'csv quoting + shelf'); eq(R.ladder, [10, 10, 9, 9, 8, 7, 7], 'ladder by day');
  eq(R.csv.split('\n').length, 7, 'csv export rows');
  // UI
  await page.evaluate(() => { window.MarkApp.reset(); window.MarkApp.setToday('2026-12-02'); window.MarkApp.render(); });
  await page.click('button:has-text("Load sample data")'); eq(await page.locator('#main table tr').count(), 4, 'sample lots shown');
  await page.click('button:has-text("+1 sold")'); eq(await page.evaluate(() => window.MarkApp.S().lots[0].sold), 11, '+1 sold');
  await page.click('button:has-text("Apply price")'); eq(await page.evaluate(() => window.MarkApp.S().lots[0].shelf), 9, 'apply price');
  await page.click('nav button:has-text("Markdown list")'); eq(await page.locator('#main table tr').count() >= 2, true, 'markdown list rows');
  await page.click('nav button:has-text("Settings")'); await page.fill('#s_m', '30'); await page.click('button:has-text("Save settings")');
  eq(await page.evaluate(() => window.MarkApp.S().settings.minMargin), 30, 'settings saved'); await page.reload(); eq(await page.evaluate(() => window.MarkApp.S().lots.length), 3, 'persistence');
  for (const tb of ['Lots', 'Markdown list', 'Settings']) { await page.click('nav button:has-text("' + tb + '")'); eq(await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1), false, 'no overflow ' + tb); eq(await page.evaluate(() => /undefined|NaN|\[object/.test(document.body.innerText)), false, 'no undefined ' + tb); }
  eq(errs, [], 'no console errors'); console.log(n + ' checks, ' + fails + ' failed'); await br.close(); process.exit(fails ? 1 : 0);
})();
