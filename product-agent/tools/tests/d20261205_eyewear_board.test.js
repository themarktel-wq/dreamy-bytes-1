// node d20261205_eyewear_board.test.js <path-to-html>   (needs playwright)
const { chromium } = require('playwright'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
function eq(a, b, m) { n++; const ok = typeof a === 'number' && typeof b === 'number' ? Math.abs(a - b) < 1e-6 : JSON.stringify(a) === JSON.stringify(b); if (!ok) { fails++; console.log('FAIL', m, 'got', JSON.stringify(a), 'want', JSON.stringify(b)); } }
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 390, height: 800 } }); const page = await ctx.newPage();
  const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); page.on('dialog', d => d.dismiss());
  await page.goto('file://' + file);
  const R = await page.evaluate(() => {
    const A = window.EyeApp; A.reset(); A.setToday('2026-12-02'); const o = {};
    const D = [['O1', '2026-12-02', 300, 100, []], ['O2', '2026-11-30', 250, 50, []], ['O3', '2026-11-28', 400, 0, [0]], ['O4', '2026-11-25', 180, 80, [0, 1]], ['O5', '2026-11-18', 500, 200, [0, 1, 2]], ['O6', '2026-11-10', 220, 20, [0, 1, 2, 3]],
      ['O7', '2026-10-20', 350, 150, []], ['O8', '2026-10-01', 280, 80, []], ['O9', '2026-12-01', 150, 150, []], ['O10', '2026-11-02', 600, 100, []], ['O11', '2026-09-02', 200, 0, []], ['O12', '2026-11-26', 320, 120, []]];
    const rec = D.map(d => A.addOrder({ orderNo: d[0], who: 'X' + d[0], ready: d[1], value: d[2], deposit: d[3], contacts: d[4].map(s => ({ step: s, label: 's' + s, date: '2026-11-30' })) }));
    A.collect(rec[8].id);
    o.ages = rec.map(r => A.age(r)); o.bal = rec.map(r => A.balance(r));
    o.b = A.buckets().map(b => [b.label, b.count, b.value, b.deposit, b.balance]); o.t = A.totals();
    o.due = A.dueToday().map(r => r.orderNo); o.next = rec.map(r => { const n = A.nextStep(r); return n ? [n.idx, n.due] : null; });
    o.clean = A.cleanout().map(r => r.orderNo);
    o.msg = A.message(rec[2]); A.logContact(rec[2].id, 'sms'); o.afterLog = [A.nextStep(rec[2]).idx, A.nextStep(rec[2]).due, A.dueToday().length];
    A.collect(rec[0].id); o.afterCollect = [A.totals().count, A.totals().balance]; o.noMore = [A.logContact(rec[5].id), A.nextStep(rec[5])];
    A.setToday('2026-12-09'); o.later = [A.age(rec[0]), A.nextStep(rec[2]).due];     // a week later O3 step 2 (7 days) is due
    A.S().settings.edges = [10, 20, 40, 80]; o.labels = A.buckets().map(b => b.label);
    o.csv = A.csv().split('\n'); return o;
  });
  eq(R.ages, [0, 2, 4, 7, 14, 22, 43, 62, 1, 30, 91, 6], 'ages'); eq(R.bal, [200, 200, 400, 100, 300, 200, 200, 200, 0, 500, 200, 200], 'balances');
  eq(R.b, [['0-7 days', 5, 1450, 350, 1100], ['8-14 days', 1, 500, 200, 300], ['15-30 days', 2, 820, 120, 700], ['31-60 days', 1, 350, 150, 200], ['over 60 days', 2, 480, 80, 400]], 'ageing buckets (collected excluded)');
  eq(R.t, { count: 11, value: 3600, deposit: 900, balance: 2700 }, 'totals');
  eq(R.due, ['O11', 'O8', 'O10', 'O7', 'O5', 'O4', 'O3', 'O12', 'O2', 'O1'], 'due list sorted oldest first (O6 all steps done, O9 collected)');
  eq(R.next, [[0, true], [0, true], [1, true], [2, true], [3, true], null, [0, true], [0, true], [0, true], [0, true], [0, true], [0, true]], 'next step per order');
  eq(R.clean, ['O11', 'O8'], 'clean-out over 60 days'); eq(R.msg.includes('order O3') && R.msg.includes('4 days') && R.msg.includes('$400.00') && R.msg.includes('(Reminder)'), true, 'message text');
  eq(R.afterLog, [2, false, 9], 'after logging O3 step 1 it is no longer due (age 4 < 7)'); eq(R.afterCollect, [10, 2500], 'collected order leaves the board'); eq(R.noMore, [false, null], 'no further step after all done');
  eq(R.later, [7, true], 'a week later O3 step 3 is due'); eq(R.labels, ['0-10 days', '11-20 days', '21-40 days', '41-80 days', 'over 80 days'], 'bucket labels follow settings'); eq(R.csv.length, 13, 'csv rows');
  // UI
  await page.evaluate(() => { window.EyeApp.reset(); window.EyeApp.setToday('2026-12-02'); window.EyeApp.render(); });
  await page.click('button:has-text("Load sample orders")'); eq(await page.evaluate(() => window.EyeApp.S().orders.length), 3, 'sample orders');
  await page.locator('button:has-text("Contacted")').first().click(); eq(await page.evaluate(() => window.EyeApp.S().orders.reduce((a, o) => a + o.contacts.length, 0)), 1, 'ui contacted logs a step');
  await page.locator('button:has-text("Collected")').first().click(); eq(await page.evaluate(() => window.EyeApp.S().orders.filter(o => o.status === 'collected').length), 1, 'ui collected');
  await page.click('nav button:has-text("Add order")'); await page.fill('#a_no', 'Z-1'); await page.fill('#a_v', '200'); await page.click('button:has-text("Add order")'); eq(await page.evaluate(() => window.EyeApp.S().orders.length), 4, 'ui add order');
  await page.click('nav button:has-text("Settings")'); await page.fill('#s_cl', '30'); await page.click('button:has-text("Save settings")'); eq(await page.evaluate(() => window.EyeApp.S().settings.cleanDays), 30, 'settings saved');
  await page.reload(); eq(await page.evaluate(() => window.EyeApp.S().orders.length), 4, 'persistence');
  for (const tb of ['Today', 'Shelf and ageing', 'Add order', 'Settings']) { await page.click('nav button:has-text("' + tb + '")'); eq(await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1), false, 'no overflow ' + tb); eq(await page.evaluate(() => /undefined|NaN|\[object/.test(document.body.innerText)), false, 'no undefined ' + tb); }
  eq(errs, [], 'no console errors'); console.log(n + ' checks, ' + fails + ' failed'); await br.close(); process.exit(fails ? 1 : 0);
})();
