// node d20261203_flock_planner.test.js <path-to-html>   (needs playwright)
const { chromium } = require('playwright'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
function near(a, b, tol, m) { n++; if (!(Math.abs(a - b) <= tol)) { fails++; console.log('FAIL', m, 'got', a, 'want', b); } }
function eq(a, b, m) { n++; if (JSON.stringify(a) !== JSON.stringify(b)) { fails++; console.log('FAIL', m, 'got', JSON.stringify(a), 'want', JSON.stringify(b)); } }
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 390, height: 800 } }); const page = await ctx.newPage();
  const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await page.goto('file://' + file);
  const R = await page.evaluate(() => {
    const A = window.FlockApp; A.reset(); A.setToday('2026-12-02'); const o = {};
    const a = A.addCohort({ breed: 'A', hatch: '2025-12-02', count: 10, mort: 0 });
    const b = A.addCohort({ breed: 'B', hatch: '2024-12-02', count: 10, mort: 0 });
    o.m0 = A.henState(a, 0); o.m6a = A.henState(a, 6); o.m6b = A.henState(b, 6); o.m12a = A.henState(a, 12);
    o.curve = [0.25, 0.5, 1, 1.5, 2.5, 3.5, 4.5, 9].map(x => A.curveRate(x));
    const p = A.project(24); o.p0 = p[0].total; o.p6 = p[6].total; o.p12 = p[12].total; o.len = p.length;
    const c = A.addCohort({ breed: 'M', hatch: '2025-12-02', count: 10, mort: 50 }); o.mort12 = A.henState(c, 12).hens; A.S().cohorts.pop();
    const ch = A.addCohort({ breed: 'chicks', hatch: '2026-09-23', count: 10, mort: 0 }); // 70 days old
    o.lay = [0, 2, 3].map(i => A.henState(ch, i).laying); A.S().cohorts.pop();
    A.S().settings.target = 7; o.plan4 = A.orderPlan(); A.S().settings.target = 3; o.plan3 = A.orderPlan();
    A.S().settings.target = 10; o.plan10 = A.orderPlan(); o.sumFlag = A.cohortSummary(a);
    A.S().settings.minNet = 6; o.review = A.cohortSummary(a).reviewNow; A.S().settings.minNet = 0.5;
    a.curRate = 60; o.scaled = A.henState(a, 0).rate; a.curRate = '';
    o.csvLines = A.csv().split('\n').length; o.csvHead = A.csv().split('\n')[0];
    return o;
  });
  const t = 0.005; const rate = (y, k) => 0; // helper unused
  near(R.m0.rate, 0.750068, 1e-5, 'A rate m0'); near(R.m0.dozWeek, 4.37540, t, 'A doz m0');
  near(R.m6a.dozWeek, 4.0831, t, 'A doz m6'); near(R.m6b.dozWeek, 3.5002, t, 'B doz m6');
  near(R.p0, R.m0.dozWeek + 3.7925, 0.005, 'total m0 = A + B');
  near(R.p6, R.m6a.dozWeek + R.m6b.dozWeek, 1e-9, 'total m6 = sum'); eq(R.len, 25, '25 months rows');
  near(R.m12a.dozWeek, 10 * R.m12a.rate * 7 / 12, 1e-9, 'm12 formula');
  eq(R.curve.map(x => Math.round(x * 1000) / 1000), [0.8, 0.8, 0.75, 0.7, 0.6, 0.5, 0.5, 0.5], 'curve interpolation/clamp');
  near(R.mort12, 5, 1e-9, 'mortality halves hens in 12 months');
  eq(R.lay, [false, false, true], 'point of lay at month 3');
  near(R.m0.netHen, 5.58, 0.01, 'net per hen per month');
  eq(R.review, true, 'review flag when net below threshold'); eq(R.sumFlag.reviewNow, false, 'no review at default threshold');
  near(R.scaled, 0.6, 1e-9, 'current lay rate scales curve');
  eq(R.plan10.needed, true, 'plan needed'); eq(R.plan10.month, 0, 'gap at month 0'); eq(R.plan10.late, true, 'order date past');
  eq(R.plan10.orderBy, '2026-06-24', 'order by = today - 23 weeks'); eq(R.plan10.chicks, 4, 'chicks: gap 1.83 doz*12/7/0.8 = 3.9 -> 4');
  eq(R.plan3.needed, false, 'no shortfall when target 3 (total stays above)');
  eq(R.plan4.needed, true, 'target 7 shortfall appears later'); eq(R.plan4.month > 0, true, 'shortfall month > 0');
  eq(R.csvLines, 26, 'csv rows'); eq(R.csvHead.startsWith('month,date,'), true, 'csv header');
  // UI
  await page.evaluate(() => { window.FlockApp.reset(); window.FlockApp.setToday('2026-12-02'); window.FlockApp.render(); });
  for (const tb of ['Cohorts', 'Projection', 'Order chicks', 'Settings']) { await page.click('nav button:has-text("' + tb + '")'); }
  await page.click('nav button:has-text("Cohorts")'); await page.click('button:has-text("Load sample data")');
  eq(await page.locator('#main table tr').count(), 3, 'two sample cohorts rendered');
  await page.click('nav button:has-text("Projection")'); eq(await page.getAttribute('#cv', 'data-drawn'), '1', 'chart drawn');
  const px = await page.evaluate(() => { const c = document.getElementById('cv'), g = c.getContext('2d'), d = g.getImageData(0, 0, c.width, c.height).data; let k = 0; for (let i = 0; i < d.length; i += 4) if (d[i] > 150 && d[i + 1] < 120 && d[i + 2] < 40) k++; return k });
  eq(px > 200, true, 'chart has orange line pixels');
  await page.click('nav button:has-text("Order chicks")');
  await page.click('nav button:has-text("Settings")'); await page.fill('#s_target', '12'); await page.click('button:has-text("Save settings")');
  eq(await page.evaluate(() => window.FlockApp.S().settings.target), 12, 'settings saved');
  await page.reload(); eq(await page.evaluate(() => window.FlockApp.S().cohorts.length), 2, 'reload persistence');
  for (const tb of ['Cohorts', 'Projection', 'Order chicks', 'Settings']) { await page.click('nav button:has-text("' + tb + '")'); const ov = await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1); eq(ov, false, 'no overflow on ' + tb); const bad = await page.evaluate(() => /undefined|NaN|\[object/.test(document.body.innerText)); eq(bad, false, 'no undefined/NaN on ' + tb); }
  eq(errs, [], 'no console errors');
  console.log(n + ' checks, ' + fails + ' failed'); await br.close(); process.exit(fails ? 1 : 0);
})();
