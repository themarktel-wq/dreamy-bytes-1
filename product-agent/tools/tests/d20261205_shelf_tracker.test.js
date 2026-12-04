// node d20261205_shelf_tracker.test.js <path-to-html>
const { chromium } = require('playwright'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
function eq(a, b, m) { n++; const ok = typeof a === 'number' ? Math.abs(a - b) < 1e-6 : JSON.stringify(a) === JSON.stringify(b); if (!ok) { fails++; console.log('FAIL', m, 'got', JSON.stringify(a), 'want', JSON.stringify(b)); } }
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 390, height: 800 } }); const page = await ctx.newPage();
  const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await page.goto('file://' + file);
  const R = await page.evaluate(() => {
    const A = window.ShelfApp; A.reset(); A.sample(); const S = A.S(); const T = '2026-12-10'; const o = {}; const byBag = n => S.bags.find(b => b.bag === n);
    o.count = [S.bags.length, S.bags.filter(b => b.status === 'waiting').length]; o.ages = ['101', '102', '103', '104', '105', '106', '107', '108', '109'].map(n => A.age(byBag(n), T));
    o.nudge = A.nudgeList(T).map(b => b.bag); o.ret = A.returnList(T).map(b => b.bag); o.bk = A.buckets(T); o.weekly = A.weekly();
    o.bound = [['104', A.needsNudge(byBag('104'), T)], ['105', A.needsNudge(byBag('105'), T)], ['108', A.dueReturn(byBag('108'), T)], ['107', A.dueReturn(byBag('107'), T)], ['108n', A.needsNudge(byBag('108'), T)]];
    // advance day: 2026-12-11 -> 107 becomes due (age 10), 104 gap 3 -> nudge
    o.next = [A.nudgeList('2026-12-11').map(b => b.bag), A.returnList('2026-12-11').map(b => b.bag)];
    // log contact today for 103 -> no longer nudged
    A.logAttempt(byBag('103').id, T); o.after = A.nudgeList(T).map(b => b.bag);
    // changing deadline to 9 makes 107 due, deadline 15 makes 109 due exactly
    S.set.deadline = 9; o.d9 = A.returnList(T).map(b => b.bag); S.set.deadline = 15; o.d15 = A.returnList(T).map(b => b.bag); S.set.deadline = 16; o.d16 = A.returnList(T).map(b => b.bag); S.set.deadline = 10;
    S.set.nudgeStart = 5; o.ns5 = A.nudgeList(T).map(b => b.bag); S.set.nudgeStart = 3;
    A.close(byBag('105').id, 'picked', T); o.afterClose = [A.nudgeList(T).map(b => b.bag), A.weekly().slice(-1)[0]];
    o.names = ['Jane Doe', '1234567890123456', '10234', 'A-77', ' 55 ', 'john'].map(A.looksLikeName); o.csv = A.bagsCsv().split('\n').length;
    A.reset(); o.empty = [A.weekly(), A.nudgeList(T), A.buckets(T)];
    return o;
  });
  eq(R.count, [15, 9], '15 bags, 9 waiting'); eq(R.ages, [0, 2, 3, 5, 5, 7, 9, 10, 15], 'ages in days on 2026-12-10');
  eq(R.nudge.slice().sort(), ['103', '105', '106', '107'], 'nudge list: age>=3, no contact or last contact >= 3 days ago (103, 105 boundary gap 3, 106, 107), excludes 104 (gap 2) and due-to-return');
  eq(R.ret, ['109', '108'], 'due to return: age >= deadline (108 at exactly 10 days), oldest first'); eq(R.bk, { '0-2': 2, '3-5': 3, '6-9': 2, '10+': 2 }, 'ageing buckets');
  eq(R.weekly, [{ week: '2026-11-30', picked: 2, returned: 0, abandon: 0 }, { week: '2026-12-07', picked: 2, returned: 2, abandon: 50 }], 'abandonment per week (Mon start): 0/2 then 2/4 = 50%');
  eq(R.bound, [['104', false], ['105', true], ['108', true], ['107', false], ['108n', false]], 'boundaries: gap 2 no, gap 3 yes, age 10 = due, age 9 not due, due bags not in nudge list');
  eq(R.next[1], ['109', '108', '107'], 'next day: 107 reaches the deadline');
  eq(R.next[0].slice().sort(), ['102', '103', '104', '105', '106'], 'next day nudges: 102 reaches age 3, 104 gap 3, 107 moves to the return list');
  eq(R.after.includes('103'), false, 'logging a contact removes bag from nudge list'); eq(R.d9, ['109', '108', '107'], 'deadline 9'); eq(R.d15, ['109'], 'deadline 15: age 15 is due (inclusive)'); eq(R.d16, [], 'deadline 16: none'); eq(R.ns5.slice().sort(), ['105', '106', '107'], 'nudgeStart 5 drops 103');
  eq(R.afterClose[1], { week: '2026-12-07', picked: 3, returned: 2, abandon: 40 }, 'closing a bag updates weekly abandonment 2/5 = 40%'); eq(R.names, [true, true, false, false, false, false], 'name-like entries detected (space or too long)'); eq(R.csv, 16, 'csv rows'); eq(R.empty, [[], [], { '0-2': 0, '3-5': 0, '6-9': 0, '10+': 0 }], 'empty state');
  await page.reload(); await page.evaluate(() => window.ShelfApp.reset()); await page.reload();
  await page.click('nav button[data-tab=add]'); await page.fill('#a_bag', 'Jane Doe'); await page.click('[data-act=addbag]'); eq(await page.evaluate(() => window.ShelfApp.S().bags.length), 0, 'name-like entry rejected');
  await page.fill('#a_bag', '4501'); await page.fill('#a_shelf', 'A1'); await page.click('[data-act=addbag]'); eq(await page.evaluate(() => window.ShelfApp.S().bags.length), 1, 'bag added'); await page.click('[data-act=addbag]'); eq(await page.evaluate(() => window.ShelfApp.S().bags.length), 1, 'empty/duplicate bag rejected');
  await page.fill('#a_many', '4502, 4503 4504'); await page.click('[data-act=addmany]'); eq(await page.evaluate(() => window.ShelfApp.S().bags.length), 4, 'bulk add');
  await page.click('nav button[data-tab=data]'); page.once('dialog', d => d.accept()); await page.click('[data-act=sample]'); await page.click('nav button[data-tab=today]');
  const before = await page.evaluate(() => window.ShelfApp.S().bags.filter(b => b.status === 'waiting').length); await page.click('[data-act=picked] >> nth=0'); eq(await page.evaluate(() => window.ShelfApp.S().bags.filter(b => b.status === 'waiting').length), before - 1, 'Picked up button closes a bag');
  await page.click('nav button[data-tab=data]'); await page.fill('[data-set=deadline]', '12'); await page.focus('[data-set=nudgeStart]'); await page.keyboard.press('Tab'); eq(await page.evaluate(() => document.activeElement.getAttribute('data-set')), 'nudgeGap', 'Tab moves between settings without losing focus');
  for (const t of ['today', 'add', 'shelf', 'rep', 'data']) { await page.click(`nav button[data-tab=${t}]`); const w = await page.evaluate(() => document.documentElement.scrollWidth); eq(w <= 391, true, 'no overflow at 390px on ' + t + ' (' + w + ')'); }
  await page.reload(); eq(await page.evaluate(() => window.ShelfApp.S().bags.length), 15, 'persists after reload');
  eq(await page.evaluate(() => /undefined|NaN|\[object/.test(document.body.innerText)), false, 'no undefined/NaN'); eq(errs, [], 'no console errors');
  await br.close(); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' CHECKS PASSED'); process.exit(fails ? 1 : 0);
})();
