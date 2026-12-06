// Playwright (Chromium) test for TripPay Scheduler. usage: node d20261206_trippay.test.js <path-to-html>
const { chromium } = require('playwright'); const fs = require('fs'); const os = require('os'); const path = require('path'); const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
const ok = (c, m) => { n++; if (!c) { fails++; console.log('FAIL', m); } else console.log('ok  ', m); };
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ acceptDownloads: true }); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); p.on('dialog', d => d.accept());
  const url = 'file://' + file + '?today=2026-12-20'; await p.goto(url); await p.evaluate(() => localStorage.clear()); await p.goto(url);
  const rows = async () => (await p.locator('#t-sched tbody tr:not(.sup)').all()).length ? Promise.all((await p.locator('#t-sched tbody tr:not(.sup)').all()).map(async r => (await r.locator('td').allTextContents()).map(s => s.trim()))) : [];
  const set = async (id, v) => p.fill('#' + id, String(v));
  await set('i-client', 'Dana'); await set('i-trip', 'Italy'); await set('i-total', 5000); await set('i-book', '2026-12-10'); await set('i-travel', '2027-06-20'); await set('i-dep', 50); await set('i-n', 2); await set('i-final', 30);
  let r = await rows();
  ok(r.length === 3 && r[0][1] === 'Deposit' && r[0][2] === '2026-12-10' && r[0][3] === '$2500.00', 'deposit 50% of 5000 = 2500.00 due at booking');
  ok(r[1][1] === 'Instalment 1' && r[1][2] === '2027-03-01' && r[1][3] === '$1250.00', 'instalment halfway between booking and final due date = 2027-03-01, 1250.00 -> ' + r[1].join('|'));
  ok(r[2][1] === 'Final payment' && r[2][2] === '2027-05-21' && r[2][3] === '$1250.00', 'final payment 30 days before travel = 2027-05-21');
  // rounding: 1000.01 with 33% deposit and 3 payments after
  await set('i-total', 1000.01); await set('i-dep', 33); await set('i-n', 3); r = await rows();
  const amts = r.map(x => x[3]); ok(amts.join(',') === '$330.00,$223.33,$223.33,$223.35', 'rounding: 330.00, 223.33, 223.33, 223.35 -> ' + amts);
  ok(await p.evaluate(() => { const o = window.__tp.build(Object.assign({}, window.__tp.state())); return o.rows.reduce((a, r) => a + r.cents, 0) === 100001; }), 'payments sum exactly to 1000.01');
  // property check: many totals/percents/counts always sum to total
  ok(await p.evaluate(() => { const base = Object.assign({}, window.__tp.state()); let bad = 0; for (let t = 1; t <= 2000; t += 37) for (const d of [0, 10, 33, 33.3, 50, 99, 100]) for (const k of [1, 2, 3, 7, 12]) { const o = window.__tp.build(Object.assign({}, base, { total: t / 7, dep: d, n: k })); const sum = o.rows.reduce((a, r) => a + r.cents, 0); if (sum !== Math.round((t / 7) * 100)) bad++; } return bad === 0; }), 'property test: 5,000+ combinations always sum to the total');
  await set('i-total', 5000); await set('i-dep', 50); await set('i-n', 2);
  // deposit 100% and 0%
  await set('i-dep', 100); r = await rows(); ok(r.length === 1 && r[0][3] === '$5000.00', '100% deposit: single payment'); await set('i-dep', 0); r = await rows(); ok(r.length === 2 && r[0][1] === 'Instalment 1', '0% deposit: no deposit row'); await set('i-dep', 50);
  // final date before booking
  await set('i-book', '2027-05-25'); ok((await p.textContent('#msgs')).includes('moved to the booking date'), 'final date before booking is moved with a warning'); await set('i-book', '2026-12-10');
  // supplier deadline
  await set('i-sup', 60); ok((await p.textContent('#msgs')).includes('AFTER your supplier deadline') && (await p.locator('#t-sched tbody tr.sup').count()) === 1, 'client final due after supplier deadline (2027-04-21): warning + supplier row'); await set('i-sup', 20); ok(!(await p.textContent('#msgs')).includes('AFTER'), 'supplier deadline after client final: no warning'); await set('i-sup', '');
  // validations
  await set('i-travel', '2026-12-01'); ok((await p.textContent('#msgs')).includes('after the booking date'), 'travel before booking rejected'); await set('i-travel', '2027-06-20');
  await set('i-total', 0); ok((await p.textContent('#msgs')).includes('above zero'), 'zero total rejected'); await set('i-total', 5000);
  // overdue + paid (today = 2026-12-20): deposit due 12-10 -> overdue by 10 days
  r = await rows(); ok((r[0][4]).includes('OVERDUE by 10 days'), 'unpaid deposit 10 days past due -> overdue'); ok((await p.locator('#t-sched tbody tr.over').count()) === 1, 'one overdue row highlighted');
  await p.locator('#t-sched input[data-i="0"]').check(); r = await rows(); ok(r[0][4] === 'paid' && (await p.textContent('#totals')).includes('paid $2500.00') && (await p.textContent('#totals')).includes('outstanding $2500.00'), 'tick paid: totals update'); ok(!(await p.textContent('#totals')).includes('overdue'), 'no overdue left');
  ok(r[1][4].includes('due in 71 days'), 'days until instalment due: 2027-03-01 minus 2026-12-20 = 71');
  // persistence + escape
  await set('i-client', '<img src=x onerror="window.__x=1">'); await p.reload(); ok(await p.inputValue('#i-total') === '5000' && await p.locator('#t-sched input[data-i="0"]').isChecked(), 'terms and paid ticks persist after reload');
  // print
  await p.evaluate(() => { window.print = () => { window.__pr = true; }; }); await p.click('#b-print'); const pr = await p.textContent('#print'); ok(await p.evaluate(() => window.__pr === true) && pr.includes('Deposit') && pr.includes('2027-05-21') && pr.includes('$5000.00') && !pr.includes('supplier final-payment deadline'), 'client print page: schedule, total, no internal supplier row');
  ok(await p.locator('#print img').count() === 0 && await p.evaluate(() => window.__x) === undefined, 'client name escaped');
  await p.emulateMedia({ media: 'print' }); ok(await p.locator('#print').isVisible() && await p.locator('main').isHidden(), '@media print shows only the schedule'); await p.emulateMedia({ media: 'screen' });
  // json
  const [dl] = await Promise.all([p.waitForEvent('download'), p.click('#b-export')]); const tmp = path.join(os.tmpdir(), 'tp.json'); await dl.saveAs(tmp); const ex = JSON.parse(fs.readFileSync(tmp, 'utf8')); ok(ex.total === 5000 && ex.paid[0] === true, 'saved JSON');
  await p.evaluate(() => localStorage.clear()); await p.goto(url); await p.setInputFiles('#f-import', tmp); await p.waitForTimeout(300); ok(await p.inputValue('#i-total') === '5000' && await p.locator('#t-sched input[data-i="0"]').isChecked(), 'load JSON restores terms and paid ticks');
  fs.writeFileSync(tmp, '{"x":1}'); await p.setInputFiles('#f-import', tmp); await p.waitForTimeout(200); ok(await p.inputValue('#i-total') === '5000', 'bad file rejected'); await p.click('#b-reset'); ok(await p.inputValue('#i-client') === '', 'new schedule');
  ok(errs.length === 0, 'no console errors ' + errs.join('|'));
  await p.setViewportSize({ width: 390, height: 800 }); ok(await p.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1), 'no page-level horizontal overflow at 390 px');
  await b.close(); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' CHECKS PASSED'); process.exit(fails ? 1 : 0);
})();
