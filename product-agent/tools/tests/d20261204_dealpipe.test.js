// node d20261204_dealpipe.test.js <path-to-html>
const { chromium } = require('playwright'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
function eq(a, b, m) { n++; const ok = typeof a === 'number' ? Math.abs(a - b) < 1e-6 : JSON.stringify(a) === JSON.stringify(b); if (!ok) { fails++; console.log('FAIL', m, 'got', JSON.stringify(a), 'want', JSON.stringify(b)); } }
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 390, height: 800 } }); const page = await ctx.newPage();
  const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await page.goto('file://' + file);
  const R = await page.evaluate(() => {
    const A = window.DealApp; A.reset(); A.sample(); const S = A.S(); const T = '2026-12-01'; const o = {}; const D = S.deals;
    o.due = D.map(d => A.dueDate(d)); o.od = D.map(d => A.daysOverdue(d, T)); o.fee = D.map(d => A.lateFee(d, T));
    o.cf = D.map(d => A.conflicts(d).map(c => c.brand));
    o.usage = [A.usageEnd(D[0]), A.usageEnd(D[4])]; o.excl = [A.exclWindow(D[0]), A.exclWindow(D[1])];
    o.months = [A.addMonths('2028-01-31', 1), A.addMonths('2027-01-31', 1), A.addMonths('2028-02-29', 12), A.addMonths('2026-11-30', 3), A.addMonths('2026-12-15', 1), A.addMonths('2026-01-31', -2)];
    o.days = [A.addDays('2028-02-20', 30), A.addDays('2027-01-31', 30), A.addDays('2026-12-31', 1), A.daysBetween('2028-02-28', '2028-03-01'), A.daysBetween('2027-02-28', '2027-03-01')];
    o.ov = [A.overlaps({ start: '2026-10-10', end: '2026-12-09' }, { start: '2026-12-09', end: '2026-12-20' }), A.overlaps({ start: '2026-10-10', end: '2026-12-09' }, { start: '2026-12-10', end: '2026-12-20' })];
    o.fc = A.forecast(T);
    o.lv = [A.level(-3), A.level(0), A.level(1), A.level(30), A.level(31)];
    o.dFriendly = A.draft(D[0], '2026-11-10'); o.dFirm = A.draft(D[0], T); o.dFinal = A.draft(D[0], '2027-01-05');
    o.paidFee = (() => { D[0].stage = 'paid'; return [A.daysOverdue(D[0], T), A.lateFee(D[0], T)]; })(); D[0].stage = 'invoiced';
    o.noLfFlag = (() => { D[0].lateFeeOn = false; const v = A.lateFee(D[0], T); D[0].lateFeeOn = true; return v; })();
    o.netPub = (() => { const d = A.addDeal({ brand: 'N', fee: 10, publishDate: '2026-03-01', invoiceDate: '2026-03-20', netDays: 30, netFrom: 'publish' }); const e = A.dueDate(d); d.netFrom = 'invoice'; return [e, A.dueDate(d)]; })();
    o.csv = A.dealsCsv().split('\n').length;
    return o;
  });
  eq(R.due, ['2026-11-14', '2026-11-19', '2026-10-05', null, '2027-03-02', null], 'due dates (net from invoice vs publish, month ends, no invoice -> null)');
  eq(R.od, [17, 12, 0, 0, 0, 0], 'days overdue; paid deal never overdue'); eq(R.fee, [17, 0, 0, 0, 0, 0], 'late fee 2000 x 1.5%/mo x 17/30 = 17.00 only where contract has a late fee');
  eq(R.cf, [['Beta Gear'], ['Alpha Tools'], [], [], [], []], 'exclusivity clash Alpha/Beta (case-insensitive category), none for others');
  eq(R.usage, ['2027-01-10', '2027-02-28'], 'usage end (+3 months; Jan 31 + 1 month = Feb 28)'); eq(R.excl[0], { start: '2026-10-10', end: '2026-12-09', cat: 'tools' }, 'exclusivity window'); eq(R.excl[1].end, '2026-11-19', 'exclusivity window Beta');
  eq(R.months, ['2028-02-29', '2027-02-28', '2029-02-28', '2027-02-28', '2027-01-15', '2025-11-30'], 'month arithmetic incl. leap year'); eq(R.days, ['2028-03-21', '2027-03-02', '2027-01-01', 2, 1], 'day arithmetic incl. leap year');
  eq(R.ov, [true, false], 'exclusivity overlap is inclusive of end date');
  eq(R.fc, { overdue: 3500, undated: 1000, months: [{ month: '2027-03', amount: 500 }], upcoming: 500 }, 'cash forecast: overdue 2000+1500, undated 1000, upcoming 500 in 2027-03');
  eq(R.lv, ['friendly', 'friendly', 'firm', 'firm', 'final'], 'tone levels');
  eq(/due on 2026-11-14/.test(R.dFriendly) && !/overdue/.test(R.dFriendly), true, 'friendly draft'); eq(/17 days overdue/.test(R.dFirm) && /late fee of 1.5%/.test(R.dFirm) && /\$17.00/.test(R.dFirm) && /^Hi Sam,/.test(R.dFirm), true, 'firm draft with late fee and first name');
  eq(/52 days overdue/.test(R.dFinal) && /final reminder/.test(R.dFinal) && /2027-01-12/.test(R.dFinal), true, 'final draft (52 days, pay by +7 days)');
  eq(R.paidFee, [0, 0], 'paid deal: no overdue and no late fee'); eq(R.noLfFlag, 0, 'late fee off when contract flag off'); eq(R.netPub, ['2026-03-31', '2026-04-19'], 'net from publish vs invoice differ'); eq(R.csv, 8, 'csv rows');
  // UI
  await page.reload(); await page.evaluate(() => window.DealApp.reset()); await page.reload();
  await page.click('nav button[data-tab=add]'); await page.fill('#f_brand', 'UI Brand'); await page.fill('#f_fee', '1200'); await page.fill('#f_inv', '2026-11-01'); await page.fill('#f_net', '30'); await page.selectOption('#f_stage', 'invoiced'); await page.click('[data-act=savedeal]');
  eq(await page.evaluate(() => window.DealApp.S().deals.length), 1, 'deal added via UI'); eq(await page.evaluate(() => window.DealApp.dueDate(window.DealApp.S().deals[0])), '2026-12-01', 'UI deal due date');
  await page.click('nav button[data-tab=data]'); page.once('dialog', d => d.accept()); await page.click('[data-act=sample]'); await page.click('nav button[data-tab=deals]');
  eq(await page.$$eval('.deal', e => e.length), 6, 'sample deals listed'); await page.selectOption('[data-stage]', 'paid', { timeout: 3000 }).catch(() => {});
  for (const t of ['deals', 'add', 'chase', 'cal', 'cash', 'data']) { await page.click(`nav button[data-tab=${t}]`); const w = await page.evaluate(() => document.documentElement.scrollWidth); eq(w <= 391, true, 'no overflow at 390px on ' + t + ' (' + w + ')'); }
  await page.reload(); eq(await page.evaluate(() => window.DealApp.S().deals.length), 6, 'persists after reload');
  eq(await page.evaluate(() => /undefined|NaN|\[object/.test(document.body.innerText)), false, 'no undefined/NaN'); eq(errs, [], 'no console errors');
  await br.close(); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' CHECKS PASSED'); process.exit(fails ? 1 : 0);
})();
