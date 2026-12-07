// node d20261207_proof_tracker.test.js <path-to-html>
const { chromium } = require('playwright'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
function eq(a, b, m) { n++; const ok = typeof a === 'number' ? Math.abs(a - b) < 1e-6 : JSON.stringify(a) === JSON.stringify(b); if (!ok) { fails++; console.log('FAIL', m, 'got', JSON.stringify(a), 'want', JSON.stringify(b)); } }
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 390, height: 800 } }); const page = await ctx.newPage();
  const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await page.goto('file://' + file);
  const R = await page.evaluate(() => {
    const A = window.ProofApp; A.reset(); A.sample(); const S = A.S(); const T = '2026-12-01'; const o = {}; const by = r => S.jobs.find(j => j.ref === r);
    o.status = S.jobs.map(j => [j.ref, A.status(j)]); o.rev = S.jobs.map(j => [j.ref, A.revCharge(j).rounds, A.revCharge(j).extra, A.revCharge(j).charge]);
    o.due = S.jobs.map(j => [j.ref, A.dueDate(j)]); o.stale = S.jobs.filter(A.staleApproval).map(j => j.ref); o.wait = A.waitingList(T).map(j => [j.ref, A.waitingDays(j, T)]);
    o.sum = Object.fromEntries(Object.entries(A.summary(T)).map(([k, v]) => [k, v.map(j => j.ref)]));
    // work-day math: Fri 2026-12-04 + 3 working days -> Wed 12-09; calendar +3 -> Mon 12-07; Sat 12-05 + 1 -> Mon 12-07; Thu 12-03 + 5 -> Thu 12-10; +0 -> same day; Sun 12-06 + 1 -> Mon 12-07
    o.wd = [A.addWorkdays('2026-12-04', 3, true), A.addWorkdays('2026-12-04', 3, false), A.addWorkdays('2026-12-05', 1, true), A.addWorkdays('2026-12-03', 5, true), A.addWorkdays('2026-12-04', 0, true), A.addWorkdays('2026-12-06', 1, true), A.addWorkdays('2026-12-31', 1, true)];
    // waiting thresholds: sent 11-28 -> 3 days (>= 3 waiting); sent 11-29 -> 2 days not
    S.pol.wait = 2; o.wait2 = A.waitingList(T).map(j => j.ref).sort(); S.pol.wait = 4; o.wait4 = A.waitingList(T).map(j => j.ref); S.pol.wait = 3;
    // free rounds and rate
    S.pol.free = 4; o.free4 = A.revCharge(by('J-102')).charge; S.pol.free = 0; S.pol.rate = 10; o.free0 = [A.revCharge(by('J-102')).charge, A.revCharge(by('J-101')).charge]; S.pol.free = 2; S.pol.rate = 25;
    // approval workflow
    const j = A.addJob({ ref: 'J-200', customer: 'X' }); o.preClock = A.dueDate(j); A.sendProof(j.id, '2026-12-01'); o.noApproveMissing = [A.approve(j.id, 1, { by: '', method: 'email', at: '2026-12-02T09:00' }), A.approve(j.id, 1, { by: 'Z', method: '', at: '2026-12-02T09:00' }), A.approve(j.id, 1, { by: 'Z', method: 'email', at: '' })];
    o.ok = [A.approve(j.id, 1, { by: 'Z', method: 'email', at: '2026-12-04T16:30', wording: 'ok' }), A.dueDate(j), A.status(j), A.approve(j.id, 1, { by: 'Z', method: 'email', at: '2026-12-05T10:00' })];
    A.sendProof(j.id, '2026-12-05'); o.afterNew = [A.staleApproval(j), A.status(j)];
    o.rc = [A.requestChanges(j.id, 2, '2026-12-06'), A.requestChanges(j.id, 2, '2026-12-06'), A.requestChanges(j.id, 9, '2026-12-06')];
    o.csv = A.jobsCsv().split('\n').length; o.csv1 = A.jobsCsv().split('\n')[1];
    return o;
  });
  eq(R.status, [['J-101', 'approved'], ['J-102', 'waiting for customer'], ['J-103', 'waiting for customer'], ['J-104', 'waiting for customer'], ['J-105', 'waiting for customer'], ['J-106', 'no proof yet']], 'status per job (J-105: approved earlier, but a newer proof was sent)');
  eq(R.rev, [['J-101', 1, 0, 0], ['J-102', 4, 2, 50], ['J-103', 0, 0, 0], ['J-104', 0, 0, 0], ['J-105', 0, 0, 0], ['J-106', 0, 0, 0]], 'revision rounds and charge: 4 rounds, 2 free, $25 each = $50');
  eq(R.due, [['J-101', '2026-11-30'], ['J-102', null], ['J-103', null], ['J-104', null], ['J-105', '2026-12-02'], ['J-106', null]], 'due date counted from approval in working days (J-101 approved Mon 11-23 + 5 working days = Mon 11-30; J-105 approved Wed 11-25 + 5 = Wed 12-02)');
  eq(R.stale, ['J-105'], 'approval older than the latest proof is flagged'); eq(R.wait, [['J-102', 13], ['J-103', 3], ['J-104', 2], ['J-105', 4]].filter(x => x[1] >= 3), 'waiting list at 3 days: J-102 (13), J-103 (3, boundary), J-105 (4); J-104 at 2 days is not yet waiting');
  eq(R.wd, ['2026-12-09', '2026-12-07', '2026-12-07', '2026-12-10', '2026-12-04', '2026-12-07', '2027-01-01'], 'working-day maths: skips weekends, Saturday + 1 = Monday, 0 days = same day, year end');
  eq(R.wait2, ['J-102', 'J-103', 'J-104', 'J-105'], 'waiting alert at 2 days includes the proof sent 2 days ago'); eq(R.wait4, ['J-102'].concat(['J-105']), 'waiting alert at 4 days: only J-102 (13) and J-105 (4)');
  eq(R.free4, 0, 'free rounds 4: no charge'); eq(R.free0, [40, 10], 'free rounds 0 at $10: 4 rounds = 40, 1 round = 10');
  eq(R.preClock, null, 'turnaround clock does not run before approval'); eq(R.noApproveMissing, [false, false, false], 'approval needs who, how and when'); eq(R.ok, [true, '2026-12-11', 'approved', false], 'approved Friday + 5 working days = Friday 12-11; approving twice refused');
  eq(R.afterNew, [true, 'waiting for customer'], 'sending a new proof after approval makes the approval stale'); eq(R.rc, [true, false, false], 'change request only on a proof that is waiting'); eq(R.csv, 8, 'csv rows');
  await page.reload(); await page.evaluate(() => window.ProofApp.reset()); await page.reload();
  await page.click('nav button[data-tab=add]'); await page.fill('#n_ref', 'J-1'); await page.fill('#n_cust', 'UI Cust'); await page.click('[data-act=addjob]'); eq(await page.evaluate(() => window.ProofApp.S().jobs.length), 1, 'job added via UI');
  await page.fill('#p_note', 'logo.pdf'); await page.click('[data-act=sendproof]'); eq(await page.evaluate(() => window.ProofApp.S().jobs[0].proofs.length), 1, 'proof sent via UI');
  await page.fill('#p_cn', 'bigger'); await page.click('[data-act=changes]'); eq(await page.evaluate(() => window.ProofApp.revCharge(window.ProofApp.S().jobs[0]).rounds), 1, 'changes via UI right after typing (first click works)');
  await page.click('[data-act=sendproof]'); await page.fill('#a_by', 'Customer One'); await page.fill('#a_at', '2026-12-04T10:00'); await page.fill('#a_w', 'Approved, thanks'); await page.click('[data-act=approve]'); eq(await page.evaluate(() => window.ProofApp.S().jobs[0].approval && window.ProofApp.S().jobs[0].approval.by), 'Customer One', 'approval recorded via UI on the first click'); eq(await page.evaluate(() => document.body.innerText.includes('Print approval form')), true, 'approval form button shown');
  await page.click('nav button[data-tab=pol]'); await page.fill('[data-p=free]', '3'); await page.focus('[data-p=rate]'); await page.keyboard.press('Tab'); eq(await page.evaluate(() => document.activeElement.getAttribute('data-p')), 'turn', 'Tab moves between policy fields without losing focus'); eq(await page.evaluate(() => window.ProofApp.S().pol.free), 3, 'policy field saved on input');
  await page.click('nav button[data-tab=data]'); page.once('dialog', d => d.accept()); await page.click('[data-act=sample]');
  for (const t of ['board', 'job', 'add', 'pol', 'data']) { await page.click(`nav button[data-tab=${t}]`); const w = await page.evaluate(() => document.documentElement.scrollWidth); eq(w <= 391, true, 'no overflow at 390px on ' + t + ' (' + w + ')'); }
  await page.reload(); eq(await page.evaluate(() => window.ProofApp.S().jobs.length), 6, 'persists after reload');
  eq(await page.evaluate(() => /undefined|NaN|\[object/.test(document.body.innerText)), false, 'no undefined/NaN'); eq(errs, [], 'no console errors');
  await br.close(); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' CHECKS PASSED'); process.exit(fails ? 1 : 0);
})();
