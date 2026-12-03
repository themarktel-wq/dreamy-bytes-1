// node d20261204_issue_pipeline.test.js <path-to-html>   (needs playwright)
const { chromium } = require('playwright'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
function eq(a, b, m) { n++; const ok = typeof a === 'number' && typeof b === 'number' ? Math.abs(a - b) < 1e-3 : JSON.stringify(a) === JSON.stringify(b); if (!ok) { fails++; console.log('FAIL', m, 'got', JSON.stringify(a), 'want', JSON.stringify(b)); } }
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 390, height: 800 } }); const page = await ctx.newPage();
  const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await page.goto('file://' + file);
  const R = await page.evaluate(() => {
    const A = window.NewsApp; A.reset(); A.setToday('2026-12-02'); const o = {};
    const M = [[1000, 30, 2, 3], [1000, 28, 3, 2], [1200, 36, 2, 4], [1100, 22, 6, 1], [1100, 19, 7, 1], [1200, 18, 9, 2]];
    // added out of date order on purpose
    const ids = []; [5, 2, 0, 4, 1, 3].forEach(k => { const m = M[k]; ids[k] = A.addIssue({ topic: 'I' + (k + 1), send: '2026-10-' + String(10 + k * 7).padStart(2, '0'), status: 'sent', delivered: m[0], clicks: m[1], unsubs: m[2], paid: m[3] }); });
    o.order = A.sorted().map(i => i.topic);
    o.rates = M.map((m, k) => { const r = A.rates(A.S().issues.find(i => i.topic === 'I' + (k + 1))); return [r.click, r.unsub, r.paid].map(x => Math.round(x * 1000) / 1000); });
    o.flags = M.map((m, k) => A.flags(A.S().issues.find(i => i.topic === 'I' + (k + 1))));
    const t = A.trend(); o.trend = [t.ok, t.click, t.unsub, t.paid, Math.round(t.recent.click * 10000) / 10000, Math.round(t.prior.click * 10000) / 10000, Math.round(t.recent.unsub * 10000) / 10000, Math.round(t.prior.unsub * 10000) / 10000];
    A.S().settings.trendN = 4; o.trendNeed = A.trend(); A.S().settings.trendN = 3;
    // cadence
    ['idea', 'idea', 'idea'].forEach((s, k) => A.addIssue({ topic: 'Idea' + k, status: s })); o.cad1 = A.cadence(); A.S().settings.perWeek = 2; o.cad2 = A.cadence(); A.S().settings.perWeek = 1;
    // send risk
    const up = A.addIssue({ topic: 'Soon', send: '2026-12-03', status: 'proofing' }); const far = A.addIssue({ topic: 'Far', send: '2026-12-20', status: 'drafting' });
    o.risk1 = A.sendRisk().map(i => i.topic); A.S().settings.checklist.forEach(c => A.setCheck(up.id, c, true)); o.risk2 = A.sendRisk().map(i => i.topic); o.done = [A.checklistDone(up), A.checklistDone(far)];
    A.setCheck(up.id, A.S().settings.checklist[0], false); o.risk3 = A.sendRisk().map(i => i.topic);
    o.csv = A.csv(); A.reset(); o.imp = A.importCsv('topic,draft,proof,send,status,owner,delivered,clicks,unsubs,paid\n"Hello, world",2026-12-01,2026-12-02,2026-12-05,proofing,Sam,,,,\nB,,,,bogus,,500,10,1,2\n');
    o.imported = A.S().issues.map(i => [i.topic, i.status, i.delivered, A.rates(i) && Math.round(A.rates(i).click * 100) / 100]); o.noMetric = A.flags(A.S().issues[0]);
    return o;
  });
  eq(R.order, ['I1', 'I2', 'I3', 'I4', 'I5', 'I6'], 'sorted by send date'); eq(R.rates, [[3, 0.2, 0.3], [2.8, 0.3, 0.2], [3, 0.167, 0.333], [2, 0.545, 0.091], [1.727, 0.636, 0.091], [1.5, 0.75, 0.167]], 'click/unsub/paid rates');
  eq(R.flags, [[], [], [], ['unsub spike'], ['low clicks', 'unsub spike'], ['low clicks', 'unsub spike']], 'threshold flags (exactly 2.0 is not low)');
  eq(R.trend, [true, 'falling', 'rising', 'falling', 1.7353, 2.9375, 0.6471, 0.2188], 'trend pooled values'); eq(R.trendNeed.ok, false, 'trend needs 8 issues when N=4');
  eq([R.cad1.ideas, R.cad1.weeks, R.cad1.low], [3, 3, false], 'cadence 3 ideas at 1/wk'); eq([R.cad2.weeks, R.cad2.low], [1.5, true], 'cadence low at 2/wk');
  eq(R.risk1, ['Soon'], 'send risk: due tomorrow with open checklist'); eq(R.risk2, [], 'risk clears when checklist done'); eq(R.done, [true, false], 'checklistDone'); eq(R.risk3, ['Soon'], 'untick brings risk back');
  eq(R.csv.split('\n').length, 1 + 6 + 3 + 2, 'csv rows'); eq(R.imp, 2, 'import count'); eq(R.imported, [['Hello, world', 'proofing', '', null], ['B', 'idea', '500', 2]], 'import quoting, bad status to idea'); eq(R.noMetric, [], 'no flags without metrics');
  // UI
  await page.evaluate(() => { window.NewsApp.reset(); window.NewsApp.setToday('2026-12-02'); window.NewsApp.render(); });
  await page.click('button:has-text("Load sample issues")'); eq(await page.evaluate(() => window.NewsApp.S().issues.length), 3, 'sample issues');
  await page.locator('button:has-text("Open checklist")').first().click(); await page.locator('input[type=checkbox]').first().check(); eq(await page.evaluate(() => Object.values(window.NewsApp.S().issues[0].checks).filter(Boolean).length), 1, 'checkbox persists in state');
  await page.reload(); eq(await page.evaluate(() => Object.values(window.NewsApp.S().issues[0].checks).filter(Boolean).length), 1, 'checklist survives reload');
  await page.evaluate(() => { const A = window.NewsApp; A.S().issues[0].status = 'sent'; A.S().issues[0].delivered = 1000; A.S().issues[0].clicks = 10; A.S().issues[0].unsubs = 8; A.render(); });
  await page.click('nav button:has-text("Metrics")'); eq(await page.locator('.pill:has-text("low clicks")').count(), 1, 'ui flag low clicks'); eq(await page.locator('.pill:has-text("unsub spike")').count(), 1, 'ui flag unsub');
  await page.click('nav button:has-text("Settings")'); await page.fill('#s_mc', '0.5'); await page.click('button:has-text("Save settings")'); await page.click('nav button:has-text("Metrics")'); eq(await page.locator('.pill:has-text("low clicks")').count(), 0, 'threshold change clears flag');
  for (const tb of ['Calendar', 'Metrics', 'Settings']) { await page.click('nav button:has-text("' + tb + '")'); eq(await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1), false, 'no overflow ' + tb); eq(await page.evaluate(() => /undefined|NaN|\[object/.test(document.body.innerText)), false, 'no undefined ' + tb); }
  eq(errs, [], 'no console errors'); console.log(n + ' checks, ' + fails + ' failed'); await br.close(); process.exit(fails ? 1 : 0);
})();
