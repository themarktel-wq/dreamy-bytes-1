// node d20261204_commission_tracker.test.js <path-to-html>   (needs playwright)
const { chromium } = require('playwright'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
function eq(a, b, m) { n++; const ok = typeof a === 'number' && typeof b === 'number' ? Math.abs(a - b) < 1e-6 : JSON.stringify(a) === JSON.stringify(b); if (!ok) { fails++; console.log('FAIL', m, 'got', JSON.stringify(a), 'want', JSON.stringify(b)); } }
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 390, height: 800 } }); const page = await ctx.newPage();
  const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); page.on('dialog', d => d.accept());
  await page.goto('file://' + file);
  const R = await page.evaluate(() => {
    const A = window.JobApp; A.reset(); const o = {}; A.S().settings.cancelKeepPct = 50; A.setToday('2026-11-20');
    const j1 = A.addJob({ client: 'Lee, "Ann"', brief: 'Ring', materials: 100, labor: 150, design: 50, due: '2026-12-30' });
    o.q1 = [A.quote(j1), A.depositDue(j1)];
    o.r1 = [A.setStatus(j1.id, 'quoted').ok, A.setStatus(j1.id, 'making').ok, A.setStatus(j1.id, 'making').msg];
    A.recordPayment(j1.id, 'deposit', 100); o.partial = [j1.status, A.setStatus(j1.id, 'making').ok];      // 100 of 150: still blocked
    A.recordPayment(j1.id, 'deposit', 50); o.afterDep = j1.status;                                           // auto 'deposit paid'
    o.flow = ['making', 'awaiting client', 'ready'].map(s => A.setStatus(j1.id, s).ok);
    o.deliverBlocked = A.setStatus(j1.id, 'delivered'); A.recordPayment(j1.id, 'balance', 150); o.bal1 = A.balance(j1); o.deliver = A.setStatus(j1.id, 'delivered').ok; o.final1 = j1.status;
    const j2 = A.addJob({ client: 'B', brief: 'Pendant', materials: 60, labor: 100, design: 40, depPct: 30, due: '2026-11-30' }); o.dep2 = A.depositDue(j2);
    A.recordPayment(j2.id, 'deposit', 60); A.setStatus(j2.id, 'making');
    const j3 = A.addJob({ client: 'C', brief: 'Repair', materials: 50, labor: 50, design: 0, due: '2026-12-15' }); A.recordPayment(j3.id, 'deposit', 50); A.setStatus(j3.id, 'making'); A.setStatus(j3.id, 'awaiting client');
    const j6 = A.addJob({ client: 'F', brief: 'x', materials: 10, labor: 10, design: 0 }); A.recordPayment(j6.id, 'deposit', 10); A.setStatus(j6.id, 'making'); A.setStatus(j6.id, 'awaiting client');
    A.setToday('2026-12-02'); const j6s = j6.statusDate; j6.statusDate = '2026-11-29'; // waiting 3 days: not nudged
    const j4 = A.addJob({ client: 'D', brief: 'Cancel with deposit', materials: 100, labor: 100, design: 0 }); A.recordPayment(j4.id, 'deposit', 100); A.setStatus(j4.id, 'cancelled');
    const j5 = A.addJob({ client: 'E', brief: 'Cancel no deposit', materials: 20, labor: 20, design: 0 }); A.setStatus(j5.id, 'cancelled');
    o.cancel4 = [j4.kept, j4.refund]; o.cancel5 = [j5.kept, j5.refund];
    const s = A.summary(); o.sum = { bal: s.balanceDue, wipQ: s.wipQuote, wipM: s.wipMaterials, held: s.depositsHeld, overdue: s.overdue, waiting: s.waiting, kept: s.kept, refund: s.refund, counts: s.counts };
    o.qh = A.quoteHtml(j1); o.rh = A.receiptHtml(j1); o.csv = A.csv().split('\n'); o.forceDeliver = (A.setStatus(j2.id, 'delivered', true).ok);
    return o;
  });
  eq(R.q1, [300, 150], 'quote and 50% deposit'); eq(R.r1, [true, false, 'Deposit not received ($0.00 of $150.00): do not start work yet'], 'cannot make without deposit');
  eq(R.partial, ['quoted', false], 'partial deposit still blocked'); eq(R.afterDep, 'deposit paid', 'full deposit auto-sets status'); eq(R.flow, [true, true, true], 'making > awaiting > ready');
  eq(R.deliverBlocked.ok, false, 'deliver blocked until paid'); eq(R.deliverBlocked.msg, 'Balance of $150.00 still due: collect it before handing over', 'blocked message'); eq(R.bal1, 0, 'balance after payment'); eq(R.deliver, true, 'delivered ok'); eq(R.final1, 'delivered', 'status delivered');
  eq(R.dep2, 60, 'per-job deposit % override (30% of 200)');
  eq(R.cancel4, [50, 50], 'cancel keeps 50% of 100 deposit'); eq(R.cancel5, [0, 0], 'cancel with no deposit');
  eq(R.sum.bal, 140 + 50 + 10, 'balance due open jobs: j2 140 + j3 50 + j6 10'); eq(R.sum.wipQ, 200 + 100 + 20, 'WIP quote'); eq(R.sum.wipM, 60 + 50 + 10, 'WIP materials'); eq(R.sum.held, 60 + 50 + 10, 'deposits held');
  eq(R.sum.overdue.length, 1, 'one overdue (j2 due 11-30)'); eq(R.sum.waiting.map(w => w.days), [12], 'nudge only the job waiting 12 days (3-day wait not nudged)');
  eq([R.sum.kept, R.sum.refund], [50, 50], 'kept and refund totals'); eq(R.sum.counts.cancelled, 2, 'cancelled count');
  eq(R.qh.includes('$300.00') && R.qh.includes('$150.00') && R.qh.includes('Revision rounds included: 2') && R.qh.includes('not legal advice'), true, 'quote text'); eq(R.rh.includes('Balance due: $0.00') && R.rh.includes('$150.00'), true, 'receipt text');
  eq(R.csv[0], 'id,client,contact,brief,status,quote,deposit_due,deposit_paid,balance_paid,balance,due_date', 'csv header'); eq(R.csv[1].startsWith('1,"Lee, ""Ann""",'), true, 'csv quoting'); eq(R.forceDeliver, true, 'force override');
  // UI
  await page.evaluate(() => { window.JobApp.reset(); window.JobApp.render(); });
  await page.click('button:has-text("Load sample jobs")'); eq(await page.evaluate(() => window.JobApp.S().jobs.length), 2, 'sample jobs');
  await page.click('nav button:has-text("Jobs")'); await page.locator('button:has-text("Open")').first().click();
  await page.selectOption('select[id^=st]', 'making'); eq(await page.evaluate(() => window.JobApp.S().jobs[1].status), 'enquiry', 'ui blocks making without deposit'); eq(await page.locator('#toast').innerText().then(t => t.includes('Deposit not received')), true, 'toast explains');
  await page.fill('input[id^=pa]', '5'); await page.click('button:has-text("Deposit received")'); eq(await page.evaluate(() => window.JobApp.S().jobs[1].payments.length), 1, 'ui deposit recorded');
  await page.click('nav button:has-text("New job")'); await page.fill('#nc', 'Zed'); await page.fill('#nm', '40'); await page.click('button:has-text("Save job")'); eq(await page.evaluate(() => window.JobApp.S().jobs.length), 3, 'ui new job');
  await page.click('nav button:has-text("Rules")'); await page.fill('#r_d', '40'); await page.click('button:has-text("Save rules")'); eq(await page.evaluate(() => window.JobApp.S().settings.depPct), 40, 'rules saved');
  await page.reload(); eq(await page.evaluate(() => window.JobApp.S().jobs.length), 3, 'persistence');
  for (const tb of ['Dashboard', 'Jobs', 'New job', 'Rules']) { await page.click('nav button:has-text("' + tb + '")'); eq(await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1), false, 'no overflow ' + tb); eq(await page.evaluate(() => /undefined|NaN|\[object/.test(document.body.innerText)), false, 'no undefined ' + tb); }
  eq(errs, [], 'no console errors'); console.log(n + ' checks, ' + fails + ' failed'); await br.close(); process.exit(fails ? 1 : 0);
})();
