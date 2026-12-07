// node d20261207_job_ticket.test.js <path-to-html>
const { chromium } = require('playwright'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
function eq(a, b, m) { n++; const ok = typeof a === 'number' ? Math.abs(a - b) < 1e-6 : JSON.stringify(a) === JSON.stringify(b); if (!ok) { fails++; console.log('FAIL', m, 'got', JSON.stringify(a), 'want', JSON.stringify(b)); } }
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 390, height: 800 } }); const page = await ctx.newPage();
  const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await page.goto('file://' + file);
  const R = await page.evaluate(() => {
    const A = window.TicketApp; A.reset(); const S = A.S(); const o = {};
    [['Service call', 49], ['Labor per hour', 85], ['Rekey cylinder (part)', 18], ['Deadbolt (part)', 62], ['Key copy', 4]].forEach((x, i) => S.list.push({ id: 100 + i, name: x[0], price: x[1] })); S.lastId = 500;
    const id = k => 100 + k;
    const j1 = A.addJob({ ref: 'J1', customer: 'One' }); A.addFromList(j1.id, id(0), 1); A.addFromList(j1.id, id(1), 1); A.addFromList(j1.id, id(3), 1); A.setKm(j1.id, 8); o.j1 = A.calc(j1, false);
    const j2 = A.addJob({ ref: 'J2', customer: 'Two', afterHours: true, km: 18 }); A.addFromList(j2.id, id(0), 1); A.addFromList(j2.id, id(1), 1); A.addFromList(j2.id, id(3), 1); o.j2 = A.calc(j2, false);
    S.rules.tax = 8; const j3 = A.addJob({ ref: 'J3', customer: 'Three' }); A.addFromList(j3.id, id(0), 1); A.addFromList(j3.id, id(1), 0.6); o.j3 = A.calc(j3, false); S.rules.tax = 0;
    const j5 = A.addJob({ ref: 'J5', customer: 'Five' }); A.addFromList(j5.id, id(4), 5); A.addFromList(j5.id, id(0), 1); const o5 = A.calc(j5, false); A.addLine(j5.id, 'Odd item', 0.333, 85); o.j5 = [o5.total, A.calc(j5, false).total];
    o.badLine = [A.addLine(j5.id, '', 1, 5), A.addLine(j5.id, 'x', 0, 5), A.addLine(j5.id, 'x', -1, 5), A.addFromList(j5.id, 9999, 1)];
    // approval + lock + change flow on J1
    o.pre = [A.status(j1), A.locked(j1), A.approvedTotal(j1)]; o.badApprove = [A.approve(j1.id, '', '2026-12-01 10:00'), A.approve(j1.id, '   ', '2026-12-01 10:00'), A.approve(A.addJob({ customer: 'Empty' }).id, 'Pat', '2026-12-01 10:00')];
    o.ok = [A.approve(j1.id, 'Pat Customer', '2026-12-01 10:00'), A.status(j1), A.approvedTotal(j1), A.approve(j1.id, 'Pat Customer', '2026-12-01 10:05')];
    const l0 = j1.lines[0].id; o.locked = [A.removeLine(j1.id, l0), A.setAfterHours(j1.id, true), A.setKm(j1.id, 50), j1.afterHours, j1.km];
    S.list[0].price = 99; o.priceListEdit = A.calc(j1, false).total;
    const ch = A.addFromList(j1.id, id(4), 5); o.change = [ch.pending, A.status(j1), A.approvedTotal(j1), A.calc(j1, false).total, A.calc(j1, true).total, A.pending(j1).length];
    o.removePending = [A.removeLine(j1.id, ch.id), A.pending(j1).length, A.status(j1)]; const ch2 = A.addFromList(j1.id, id(4), 5);
    o.reapprove = [A.approve(j1.id, 'Pat Customer', '2026-12-01 11:00'), A.status(j1), A.approvedTotal(j1), j1.approvals.length, A.pending(j1).length, A.calc(j1, false).total];
    o.csv = A.jobsCsv().split('\n').length; A.reset(); A.sample(); o.sample = [A.S().jobs.length, A.status(A.S().jobs[0]), A.approvedTotal(A.S().jobs[0])];
    return o;
  });
  eq(R.j1, { subtotal: 196, uplift: 0, travel: 0, taxable: 196, tax: 0, total: 196 }, 'J1: 49 + 85 + 62 = 196, 8 km is inside the free distance'); eq(R.j2, { subtotal: 196, uplift: 49, travel: 6.4, taxable: 251.4, tax: 0, total: 251.4 }, 'J2: after-hours +25% = 49, travel 8 km beyond free x 0.80 = 6.40');
  eq(R.j3, { subtotal: 100, uplift: 0, travel: 0, taxable: 100, tax: 8, total: 108 }, 'J3: 49 + 0.6 h x 85 = 100, tax 8% = 8'); eq(R.j5, [69, 97.31], 'J5: 5 key copies + service call = 69; 0.333 x 85 rounds to $28.31');
  eq(R.badLine, [null, null, null, null], 'empty name, zero or negative qty, unknown item rejected'); eq(R.pre, ['draft', false, null], 'a new quote is a draft with no approved total'); eq(R.badApprove, [false, false, false], 'approval needs a typed name and at least one item');
  eq(R.ok, [true, 'approved', 196, false], 'approval locks the price at 196; approving again with nothing new is refused'); eq(R.locked, [false, false, false, false, 8], 'while locked: approved items cannot be removed, after-hours and distance cannot change');
  eq(R.priceListEdit, 196, 'editing the price list never changes an approved quote');
  eq(R.change, [true, 'change awaiting approval', 196, 196, 216, 1], 'a new line while locked is a pending change: approved total stays 196, proposed 216'); eq(R.removePending, [true, 0, 'approved'], 'a pending change can be withdrawn');
  eq(R.reapprove, [true, 'approved', 216, 2, 0, 216], 'second approval locks 216 and keeps both approval records'); eq(R.csv >= 5, true, 'jobs csv'); eq(R.sample, [1, 'approved', 196], 'sample data');
  await page.reload(); await page.evaluate(() => window.TicketApp.reset()); await page.reload();
  await page.click('nav button[data-tab=list]'); await page.fill('#pl_n', 'Service call'); await page.fill('#pl_p', '49'); await page.click('[data-act=addpl]'); await page.fill('#pl_n', 'Key copy'); await page.fill('#pl_p', '4'); await page.click('[data-act=addpl]'); eq(await page.evaluate(() => window.TicketApp.S().list.length), 2, 'price list built via UI');
  await page.click('nav button[data-tab=set]'); await page.fill('[data-b=licence]', 'LIC-123'); await page.focus('[data-r=ahPct]'); await page.keyboard.press('Tab'); eq(await page.evaluate(() => document.activeElement.getAttribute('data-r')), 'freeKm', 'Tab moves between fields without losing focus');
  await page.click('nav button[data-tab=jobs]'); await page.fill('#n_cust', 'UI Customer'); await page.fill('#n_desc', 'Door'); await page.click('[data-act=addjob]');
  await page.selectOption('#q_item', { index: 0 }); await page.fill('#q_qty', '1'); await page.click('[data-act=addlist]'); await page.fill('#q_qty', '2'); await page.selectOption('#q_item', { index: 1 }); await page.click('[data-act=addlist]'); eq(await page.evaluate(() => window.TicketApp.S().jobs[0].lines.length), 2, 'items added via UI');
  await page.fill('#ap_name', 'UI Customer'); await page.click('[data-act=approve]'); eq(await page.evaluate(() => window.TicketApp.approvedTotal(window.TicketApp.S().jobs[0])), 57, 'approved via UI on the first click (49 + 2 x 4 = 57)'); eq(await page.$$eval('[data-act=dell]', e => e.length), 0, 'approved items have no remove button');
  await page.selectOption('#q_item', { index: 1 }); await page.click('[data-act=addlist]'); eq(await page.evaluate(() => document.body.innerText.includes('awaiting approval')), true, 'change shown as awaiting approval in the UI');
  await page.click('nav button[data-tab=invoice]'); const inv = await page.innerText('.doc'); eq(/LIC-123/.test(inv) && /\$57\.00/.test(inv) && /awaiting customer approval/.test(inv), true, 'invoice shows licence, approved total and the pending change note');
  for (const t of ['jobs', 'quote', 'invoice', 'list', 'set', 'data']) { await page.click(`nav button[data-tab=${t}]`); const w = await page.evaluate(() => document.documentElement.scrollWidth); eq(w <= 391, true, 'no overflow at 390px on ' + t + ' (' + w + ')'); }
  await page.reload(); eq(await page.evaluate(() => window.TicketApp.S().jobs.length), 1, 'persists after reload');
  eq(await page.evaluate(() => /undefined|NaN|\[object/.test(document.body.innerText)), false, 'no undefined/NaN'); eq(errs, [], 'no console errors');
  await br.close(); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' CHECKS PASSED'); process.exit(fails ? 1 : 0);
})();
