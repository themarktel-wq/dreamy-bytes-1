// node d20261204_video_board.test.js <path-to-html>   (needs playwright)
const { chromium } = require('playwright'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
function eq(a, b, m) { n++; const ok = typeof a === 'number' && typeof b === 'number' ? Math.abs(a - b) < 1e-6 : JSON.stringify(a) === JSON.stringify(b); if (!ok) { fails++; console.log('FAIL', m, 'got', JSON.stringify(a), 'want', JSON.stringify(b)); } }
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 390, height: 800 } }); const page = await ctx.newPage();
  const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await page.goto('file://' + file);
  const R = await page.evaluate(() => {
    const A = window.BoardApp; A.reset(); A.setToday('2026-12-02'); const o = {};
    A.S().settings.perWeek = 2; A.S().settings.minRunway = 3;
    const cs = []; ['c5', 'c5', 'c6', 'c6', 'c6', 'c4', 'c1'].forEach((c, i) => cs.push(A.addCard({ title: 'V' + (i + 1), col: c, target: '2026-12-1' + i })));
    o.banked = A.banked(); o.run = A.runway();                                  // 5 banked at 2/wk = 2.5 weeks, below 3
    o.brk4 = A.breakPlan('2026-12-14', '2026-12-27'); o.brk6 = A.breakPlan('2026-12-14', '2026-12-31'); o.bad = A.breakPlan('2026-12-14', '2026-12-10');
    A.move(cs[5].id, 'c6'); o.afterMove = [A.banked(), A.runway().weeks, A.runway().low];                 // editing -> scheduled: 6 banked = 3 weeks, not low
    A.move(cs[0].id, 'c7'); o.afterPub = [A.banked(), A.inCol('c5').map(c => c.title), A.inCol('c7').map(c => c.title)];  // published leaves runway
    A.move(cs[6].id, 'c6', cs[2].id); o.order = A.inCol('c6').map(c => c.title);                          // insert before V3
    A.addCard({ title: 'E1', col: 'c4' }); A.toggleBanked('c4', true); o.togg = A.banked(); A.toggleBanked('c4', false); A.renameCol('c1', 'Backlog'); o.rename = A.S().settings.cols[0].name; o.bad2 = A.move(cs[0].id, 'nope');
    A.S().settings.perWeek = 1; o.brk1 = A.breakPlan('2026-12-14', '2026-12-27'); o.pace = A.breakPlan('2026-12-30', '2027-01-26');       // 4 weeks at 1/wk = 4 needed; banked 6 -> covered
    A.S().settings.perWeek = 3; o.pace3 = A.breakPlan('2026-12-30', '2027-01-26'); o.started = A.breakPlan('2026-12-01', '2026-12-10');
    A.setCheck(cs[1].id, 'Title', true); o.csv = A.csv().split('\n');
    return o;
  });
  eq(R.banked, 5, '5 banked'); eq([R.run.weeks, R.run.low], [2.5, true], 'runway 2.5 weeks below 3');
  eq([R.brk4.days, R.brk4.weeks, R.brk4.need, R.brk4.short], [14, 2, 4, 0], '14 day break at 2/wk needs 4, covered'); eq([R.brk6.days, R.brk6.need, R.brk6.short], [18, 6, 1], '18 day break needs ceil(2.571*2)=6, short 1'); eq(R.bad, null, 'end before start');
  eq(R.afterMove, [6, 3, false], 'move to scheduled lifts runway'); eq(R.afterPub[0], 5, 'published leaves runway'); eq(R.afterPub[2], ['V1'], 'V1 in Published');
  eq(R.order.indexOf('V7') < R.order.indexOf('V3'), true, 'inserted before V3'); eq(R.togg, 7, 'marking Editing as counted adds its card (7 banked)'); eq(R.rename, 'Backlog', 'rename column'); eq(R.bad2, false, 'move to unknown column refused');
  eq([R.brk1.need, R.brk1.short], [2, 0], 'at 1/wk 2 weeks needs 2'); eq([R.pace.need, R.pace.short], [4, 0], '28 days at 1/wk needs 4');
  eq([R.pace3.need, R.pace3.short], [12, 6], '28 days at 3/wk needs 12; have 6'); eq(R.pace3.pace, 1.5, 'extra videos per week = 6 / (28 days/7) = 1.5'); eq(R.started.started, true, 'break already started');
  eq(R.csv[0], 'title,column,target_date,sponsor,checklist_done', 'csv header'); eq(R.csv.length, 9, 'csv rows');
  // UI: drag and drop, tap-to-move, persistence, phone width
  await page.evaluate(() => { const A = window.BoardApp; A.reset(); A.setToday('2026-12-02'); A.addCard({ title: 'Dragme', col: 'c1' }); A.addCard({ title: 'Tapme', col: 'c1' }); A.render(); });
  await page.setViewportSize({ width: 1100, height: 800 });   // drag needs the target column on screen; phones use "Move to..."
  await page.dragAndDrop('.vc:has-text("Dragme") b', '.col[data-col="c3"]'); await page.setViewportSize({ width: 390, height: 800 }); eq(await page.evaluate(() => window.BoardApp.inCol('c3').map(c => c.title)), ['Dragme'], 'drag and drop moved card');
  await page.selectOption('.vc:has-text("Tapme") select.mv', 'c6'); eq(await page.evaluate(() => window.BoardApp.inCol('c6').map(c => c.title)), ['Tapme'], 'tap-to-move select');
  eq(await page.locator('.run').innerText(), '1', 'runway shown (1 banked at 1/wk)'); await page.reload(); eq(await page.evaluate(() => window.BoardApp.inCol('c3').length + window.BoardApp.inCol('c6').length), 2, 'state persisted after reload');
  await page.click('.vc:has-text("Tapme") button:has-text("Edit")'); await page.locator('#ec0').check(); await page.click('button:has-text("Save")'); eq(await page.evaluate(() => window.BoardApp.S().cards.find(c => c.title === 'Tapme').checks.Title), true, 'checklist saved');
  await page.click('nav button:has-text("Break planner")'); await page.fill('#bf', '2026-12-14'); await page.fill('#bt', '2026-12-27'); await page.click('button:has-text("Calculate")'); eq(await page.locator('#main').innerText().then(t => t.includes('14 days (2 weeks)') && t.includes('Short by 1')), true, 'break planner text');
  await page.click('nav button:has-text("Settings")'); await page.fill('#cn0', 'Backlog'); await page.click('button:has-text("Save settings")'); await page.click('nav button:has-text("Board")'); eq(await page.locator('.col h3').first().innerText().then(t => t.includes('Backlog')), true, 'renamed column shown');
  for (const tb of ['Board', 'Calendar', 'Break planner', 'Settings']) { await page.click('nav button:has-text("' + tb + '")'); eq(await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1), false, 'no page overflow ' + tb); eq(await page.evaluate(() => /undefined|NaN|\[object/.test(document.body.innerText)), false, 'no undefined ' + tb); }
  eq(errs, [], 'no console errors'); console.log(n + ' checks, ' + fails + ' failed'); await br.close(); process.exit(fails ? 1 : 0);
})();
