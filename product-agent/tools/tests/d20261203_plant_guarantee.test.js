// node d20261203_plant_guarantee.test.js <path-to-html>
const { chromium } = require('playwright'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
function eq(a, b, m) { n++; const ok = typeof a === 'number' ? Math.abs(a - b) < 1e-9 : JSON.stringify(a) === JSON.stringify(b); if (!ok) { fails++; console.log('FAIL', m, 'got', JSON.stringify(a), 'want', JSON.stringify(b)); } }
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 390, height: 800 } }); const page = await ctx.newPage();
  const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await page.goto('file://' + file);
  const R = await page.evaluate(() => {
    const A = window.PlantApp; A.reset(); A.sample(); const o = {}; const S = A.S();
    o.days = A.daysBetween('2026-10-01', '2026-10-31');
    o.auto = S.claims.map(c => c.auto.eligible);
    o.reasons5 = S.claims[4].auto.reasons; o.reasons3 = S.claims[2].auto.reasons; o.reasons2 = S.claims[1].auto.reasons;
    o.final = S.claims.map(c => A.finalDecision(c));
    o.liab = A.liability('2026-12-02'); o.liabLate = A.liability('2026-12-20');
    o.exp = S.credits.map(c => c.expires);
    const s = A.summary(); o.cost = s.cost; o.pct = s.pctOfSales; o.appr = [s.approved, s.denied]; o.cat = s.by.cat; o.sup = s.by.supplier;
    // boundary: window 14, day 14 ok, day 15 not
    o.b14 = A.evaluate(S.policy, { category: 'Annuals', purchaseDate: '2026-06-01', date: '2026-06-15', receipt: true }).eligible;
    o.b15 = A.evaluate(S.policy, { category: 'Annuals', purchaseDate: '2026-06-01', date: '2026-06-16', receipt: true }).eligible;
    o.neg = A.evaluate(S.policy, { category: 'Annuals', purchaseDate: '2026-06-10', date: '2026-06-01', receipt: true }).reasons;
    // override deny the tree claim -> credit removed
    S.claims[5].override = 'deny'; A.applyRemedy(S.claims[5]); o.liabDeny = A.liability('2026-12-02').outstanding;
    S.claims[5].override = ''; A.applyRemedy(S.claims[5]);
    // override approve houseplant outside window
    S.claims[1].override = 'approve'; o.cost2 = A.summary().cost; S.claims[1].override = '';
    // policy edit re-checks: widen houseplant window to 31
    S.policy.cats[0].days = 31; A.recheck(); o.afterWiden = S.claims[1].auto.eligible; S.policy.cats[0].days = 30; A.recheck();
    // turn off repot rule -> claim 3 becomes eligible credit issued 06-10, expires 12-07
    S.policy.rules.repotted = false; A.recheck(); o.afterRepotOff = [S.claims[2].auto.eligible, A.liability('2026-12-02').outstanding]; S.policy.rules.repotted = true; A.recheck();
    o.sign = A.signHtml(); o.csv = A.claimsCsv().split('\n').length;
    return o;
  });
  eq(R.days, 30, 'days between'); eq(R.auto, [true, false, false, true, false, true], 'auto eligibility of 6 claims');
  eq(R.reasons2[0], 'Outside the 30-day window (day 31)', 'boundary day 31 reason'); eq(R.reasons3, ['Plant was repotted'], 'repot voids'); eq(R.reasons5, ['No receipt', 'Replacement plant: one replacement only'], 'no receipt + replacement-once');
  eq(R.final, [true, false, false, true, false, true], 'final = auto');
  eq(R.liab, { outstanding: 87, lapsed: 0 }, 'liability 12-02 (12-5 used + 80)'); eq(R.liabLate, { outstanding: 80, lapsed: 7 }, 'liability 12-20: Lou credit expired');
  eq(R.exp, ['2026-12-12', '2027-05-30'], 'credit expiry = claim date + 180 days');
  eq(R.cost, 116, 'cost of guarantee'); eq(R.pct, 2.9, 'cost % of sales (116/4000)'); eq(R.appr, [3, 3], 'approved/denied');
  eq(R.cat['Houseplants'], { claims: 2, approved: 1, cost: 24 }, 'by category houseplants'); eq(R.cat['Trees and shrubs'], { claims: 1, approved: 1, cost: 80 }, 'by category trees');
  eq(R.sup['Hill Nursery'], { claims: 2, approved: 1, cost: 80 }, 'by supplier'); eq(R.b14, true, 'day 14 of 14 eligible'); eq(R.b15, false, 'day 15 of 14 not eligible'); eq(R.neg, ['Claim date is before purchase date'], 'claim before purchase');
  eq(R.liabDeny, 7, 'override deny removes credit'); eq(R.cost2, 128, 'override approve adds cost'); eq(R.afterWiden, true, 'policy widen re-checks claims'); eq(R.afterRepotOff, [true, 99], 'repot rule off -> new credit');
  eq(/Green Corner Plants Plant Guarantee/.test(R.sign) && /Houseplants:<\/b> 30 days/.test(R.sign) && /Not covered/.test(R.sign), true, 'sign content'); eq(R.csv, 7, 'csv rows');
  for (const t of ['claims', 'policy', 'sign', 'credits', 'rep', 'data']) { await page.click(`nav button[data-tab=${t}]`); const w = await page.evaluate(() => document.documentElement.scrollWidth); eq(w <= 391, true, 'no horizontal overflow at 390px on ' + t + ' (' + w + ')'); }
  // UI: log a new claim through the form
  await page.click('nav button[data-tab=claims]'); await page.fill('#f_date', '2026-12-02'); await page.fill('#f_pd', '2026-11-20'); await page.selectOption('#f_cat', 'Houseplants'); await page.fill('#f_plant', 'Fern'); await page.fill('#f_val', '15'); await page.click('[data-act=addclaim]');
  eq(await page.evaluate(() => window.PlantApp.S().claims.length), 7, 'claim added via form'); eq(await page.evaluate(() => window.PlantApp.S().claims[6].auto.eligible), true, 'form claim eligible');
  await page.click('nav button[data-tab=credits]'); eq(await page.$$eval('[data-act=use]', e => e.length) > 0, true, 'credits Use buttons present');
  await page.reload(); eq(await page.evaluate(() => window.PlantApp.S().claims.length), 7, 'persists after reload');
  eq(await page.evaluate(() => /undefined|NaN|\[object/.test(document.body.innerText)), false, 'no undefined/NaN'); eq(errs, [], 'no console errors');
  await br.close(); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' CHECKS PASSED'); process.exit(fails ? 1 : 0);
})();
