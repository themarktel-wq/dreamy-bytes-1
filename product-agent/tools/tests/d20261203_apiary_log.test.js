// node d20261203_apiary_log.test.js <path-to-html>
const { chromium } = require('playwright'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
function eq(a, b, m) { n++; const ok = typeof a === 'number' ? Math.abs(a - b) < 1e-6 : JSON.stringify(a) === JSON.stringify(b); if (!ok) { fails++; console.log('FAIL', m, 'got', JSON.stringify(a), 'want', JSON.stringify(b)); } }
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 390, height: 800 } }); const page = await ctx.newPage();
  const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await page.goto('file://' + file);
  const R = await page.evaluate(() => {
    const A = window.ApiaryApp; A.reset(); const o = {};
    const y = A.addYard('Y'); const h1 = A.addHive(y.id, 'H1'), h2 = A.addHive(y.id, 'H2'), h3 = A.addHive(y.id, 'H3');
    o.p = [A.pct(3, 300), A.pct(5, 250), A.pct(2, 300), A.pct(0, 300), A.pct(3, 0), A.pct(-1, 300)];
    o.thr = [A.threshold('2026-04-10'), A.threshold('2026-07-10'), A.threshold('2026-03-01'), A.threshold('2026-06-01')];
    o.lv = [A.level(1.0, '2026-04-10'), A.level(0.99, '2026-04-10'), A.level(2.0, '2026-07-10'), A.level(1.99, '2026-07-10'), A.level(1.0, '2026-07-10'), A.level(null, '2026-07-10')];
    A.addVarroa(h1.id, '2026-04-10', 'Alcohol wash', 3, 300); A.addVarroa(h2.id, '2026-07-10', 'Alcohol wash', 5, 250); A.addVarroa(h3.id, '2026-04-10', 'Sugar roll', 2, 300);
    o.bad = A.addVarroa(h1.id, '2026-04-11', 'x', 3, 0);
    o.status = [A.hiveStatus(h1.id).level, A.hiveStatus(h2.id).level, A.hiveStatus(h3.id).level]; o.need = A.needTreatment().map(h => h.name);
    // treatment efficacy: before 9/300=3.0, after 1/200=0.5 -> 83.33%
    A.addVarroa(h1.id, '2026-07-10', 'Alcohol wash', 9, 300); const t = A.addTreatment(h1.id, '2026-07-15', 'Test treatment'); A.addVarroa(h1.id, '2026-08-15', 'Alcohol wash', 1, 200);
    const e = A.treatmentEfficacy(t); o.eff = [e.before, e.after, Math.round(e.eff * 100) / 100]; o.effNoAfter = (() => { const t2 = A.addTreatment(h2.id, '2026-07-20', 'x'); return A.treatmentEfficacy(t2).eff; })();
    o.effZero = A.efficacy(0, 0); o.effUp = A.efficacy(2, 3);
    o.status2 = A.hiveStatus(h1.id).level; // latest is Aug 0.5 < 2
    A.addInsp({ hid: h1.id, date: '2026-05-01', queen: 'Seen', brood: 'Good', stores: 'OK', temper: 'Calm', notes: 'n', tasks: 't' });
    o.tl = A.timeline(h1.id).map(x => x.date + ' ' + x.kind); o.tlText = A.timeline(h1.id).filter(x => x.kind === 'Treatment')[0].text;
    o.csv = A.varroaCsv().split('\n')[1]; o.tcsv = A.treatCsv().split('\n').slice(1, 3);
    A.S().thr.spring = 0.5; o.lvSpring = A.level(A.pct(2, 300), '2026-04-10');   // custom threshold 0.5: 0.667 -> treat
    return o;
  });
  eq(R.p.map(x => x == null ? null : Math.round(x * 10000) / 10000), [1, 2, 0.6667, 0, null, null], 'mites per 100 bees');
  eq(R.thr, [1, 2, 1, 2], 'seasonal threshold (Mar-May spring)'); eq(R.lv, ['treat', 'ok', 'treat', 'ok', 'ok', 'none'], 'threshold boundaries (at or above = treat)');
  eq(R.bad, null, 'zero bees rejected'); eq(R.status, ['treat', 'treat', 'ok'], 'hive status H1 1.0 spring treat, H2 2.0 summer treat, H3 0.67 ok'); eq(R.need, ['H1', 'H2'], 'needs-treatment list');
  eq(R.eff, [3, 0.5, 83.33], 'efficacy before 3.0 after 0.5 -> 83.3%'); eq(R.effNoAfter, null, 'no after-count -> no efficacy'); eq(R.effZero, null, 'zero before -> null'); eq(R.effUp, -50, 'efficacy negative when worse');
  eq(R.status2, 'ok', 'status updates after later low count'); eq(R.tl, ['2026-04-10 Varroa', '2026-05-01 Inspection', '2026-07-10 Varroa', '2026-07-15 Treatment', '2026-08-15 Varroa'], 'timeline sorted');
  eq(/83\.33% fewer mites/.test(R.tlText), true, 'timeline treatment text'); eq(R.csv.split(',').slice(-1)[0], '1', 'varroa csv first row pct'); eq(R.tcsv[0].split(',').slice(-3), ['3', '0.5', '83.33'], 'treatment csv'); eq(R.lvSpring, 'treat', 'user threshold change applies');
  // UI flow
  await page.evaluate(() => { window.ApiaryApp.reset(); }); await page.reload(); await page.click('nav button[data-tab=data]'); await page.click('[data-act=sample]'); await page.click('nav button[data-tab=visit]');
  eq(await page.$$eval('[data-act=inspect]', e => e.length), 3, 'three hives to inspect');
  await page.click('[data-act=inspect] >> nth=1'); await page.click('[data-chip=queen][data-v="Not found"]'); await page.fill('#i_notes', 'no eggs seen'); await page.click('[data-act=saveinsp]');
  eq(await page.evaluate(() => window.ApiaryApp.S().insp.length), 4, 'inspection saved'); eq(await page.evaluate(() => window.ApiaryApp.S().insp[3].queen), 'Not found', 'chip choice saved');
  await page.click('nav button[data-tab=varroa]'); await page.selectOption('#v_h', { index: 2 }); await page.fill('#v_mi', '6'); await page.fill('#v_b', '300'); await page.click('[data-act=addvarroa]');
  eq(await page.evaluate(() => window.ApiaryApp.S().varroa.slice(-1)[0].pct), 2, 'UI varroa 6/300 = 2.0');
  for (const t of ['visit', 'varroa', 'treat', 'hives', 'history', 'data']) { await page.click(`nav button[data-tab=${t}]`); const w = await page.evaluate(() => document.documentElement.scrollWidth); eq(w <= 391, true, 'no overflow at 390px on ' + t + ' (' + w + ')'); }
  await page.context().setOffline(true); await page.reload(); eq(await page.evaluate(() => window.ApiaryApp.S().hives.length), 3, 'works offline + persists');
  eq(await page.evaluate(() => /undefined|NaN|\[object/.test(document.body.innerText)), false, 'no undefined/NaN'); eq(errs, [], 'no console errors');
  await br.close(); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' CHECKS PASSED'); process.exit(fails ? 1 : 0);
})();
