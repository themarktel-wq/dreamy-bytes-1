// node d20261206_case_board.test.js <path-to-html>
const { chromium } = require('playwright'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
function eq(a, b, m) { n++; const ok = typeof a === 'number' ? Math.abs(a - b) < 1e-6 : JSON.stringify(a) === JSON.stringify(b); if (!ok) { fails++; console.log('FAIL', m, 'got', JSON.stringify(a), 'want', JSON.stringify(b)); } }
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 390, height: 800 } }); const page = await ctx.newPage();
  const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await page.goto('file://' + file);
  const R = await page.evaluate(() => {
    const A = window.CaseApp; A.reset(); A.sample(); const S = A.S(); const T = '2026-12-01'; const o = {}; const by = id => S.cases.find(c => c.cid === id);
    o.flags = S.cases.map(c => [c.cid, A.deadlineFlag(c, T).flag, A.deadlineFlag(c, T).days]); o.stuck = S.cases.map(c => [c.cid, A.stuckItems(c, T).length]);
    o.prog = S.cases.map(c => [c.cid, A.progress(c).total, A.progress(c).submitted, A.progress(c).pct, A.progress(c).done]);
    o.val = S.cases.map(c => { const v = A.validity(c); return v ? [c.cid, v.requiredUntil, v.ok] : [c.cid, null]; });
    o.mm = S.cases.map(c => [c.cid, A.mismatches(c).map(m => m.field)]); const s = A.summary(T); o.sum = Object.fromEntries(Object.entries(s).map(([k, v]) => [k, v.map(c => c.cid).sort()]));
    // validity boundaries and month math
    const probe = (planned, expiry, dest) => A.validity({ planned, expiry, dest }); o.vb = [probe('2027-03-15', '2027-09-15', 'Xland').ok, probe('2027-03-15', '2027-09-14', 'Xland').ok, probe('2027-08-31', '2028-02-29', 'Xland').ok, probe('2027-08-31', '2028-02-28', 'Xland').ok, probe('2027-08-31', '2028-02-29', 'Xland').requiredUntil, probe('2026-11-30', '2027-02-28', 'Q'), A.addMonths('2026-12-31', 2), A.addMonths('2026-01-31', 13)];
    S.rules.byDest.xland = 3; o.vdest = [probe('2027-03-15', '2027-06-15', 'XLand').ok, probe('2027-03-15', '2027-06-14', 'xland').ok, probe('2027-03-15', '2027-06-15', 'Other').ok]; delete S.rules.byDest.xland;
    // stuck boundary: exactly 5 days since vs 4
    const c = A.addCase({ cid: 'ZZ', category: S.templates[0].category }); c.items[0].since = '2026-11-26'; c.items[1].since = '2026-11-27'; o.stuckB = A.stuckItems(c, T).map(i => i.name); A.setStatus(c.id, 0, 'checked', T); o.stuckAfter = A.stuckItems(c, T).length; o.badStatus = A.setStatus(c.id, 0, 'nonsense', T);
    // deadline thresholds
    S.set.dueSoon = 8; o.d8 = A.deadlineFlag(by('DT-04'), T).flag; S.set.dueSoon = 6; o.d6 = A.deadlineFlag(by('CS-03'), T).flag; S.set.dueSoon = 7;
    // completing a case clears overdue
    by('BM-02').items.forEach(i => i.status = 'submitted'); o.afterDone = A.deadlineFlag(by('BM-02'), T).flag;
    o.names = ['Jane Doe Smith', 'J.D.', 'AK-01', 'A very long identifier here'].map(A.looksLikeName);
    A.reset(); A.addTemplate({ category: 'Cat', items: ['a', ' ', 'b'] }); const cc = A.addCase({ cid: 'X1', category: 'Cat' }); o.items = cc.items.map(i => i.name); o.empty = [A.progress(A.addCase({ cid: 'NoList' })).done, A.deadlineFlag({ items: [], deadline: '2026-12-01' }, T).flag];
    o.imp = A.importCsv('client_id,category,destination,deadline,planned_return,passport_expiry\nQ1,Cat,Xland,2026-12-05,2027-01-01,2027-08-01\n,Cat,,,,\nJohn Michael Smith,Cat,,,,\nQ2,Cat,Yland,,,'); o.csv = A.casesCsv().split('\n').length; o.csvq1 = A.casesCsv().split('\n').find(l => l.startsWith('Q1,'));
    return o;
  });
  eq(R.flags, [['AK-01', 'due soon', 0], ['BM-02', 'overdue', -1], ['CS-03', 'due soon', 7], ['DT-04', 'ok', 8], ['EU-05', 'done', null], ['FV-06', 'none', null]], 'deadline flags: today = due soon, yesterday = overdue, 7 days = due soon (boundary), 8 = ok, all submitted = done');
  eq(R.stuck, [['AK-01', 5], ['BM-02', 0], ['CS-03', 0], ['DT-04', 0], ['EU-05', 0], ['FV-06', 0]], 'stuck items: 5 days = stuck (inclusive), 3 and 4 days not; completed case never stuck');
  eq(R.prog, [['AK-01', 5, 0, 0, false], ['BM-02', 5, 0, 100, false], ['CS-03', 5, 0, 0, false], ['DT-04', 5, 0, 0, false], ['EU-05', 5, 5, 100, true], ['FV-06', 5, 0, 0, false]], 'progress');
  eq(R.val.slice(0, 3), [['AK-01', '2027-09-15', true], ['BM-02', '2027-09-15', false], ['CS-03', null]], 'passport validity: expiry exactly 6 months after return is OK, one day short is flagged');
  eq(R.mm, [['AK-01', []], ['BM-02', ['Name', 'Date of birth']], ['CS-03', []], ['DT-04', []], ['EU-05', []], ['FV-06', []]], 'mismatch: case and spacing ignored for names, passport punctuation ignored, name and DOB differences flagged for BM-02');
  eq(R.sum, { overdue: ['BM-02'], soon: ['AK-01', 'CS-03'], stuck: ['AK-01'], validity: ['BM-02'], mismatch: ['BM-02'] }, 'board summary');
  eq(R.vb, [true, false, true, false, '2028-02-29', { months: 6, requiredUntil: '2027-05-30', ok: false }, '2027-02-28', '2027-02-28'], 'validity boundaries and month-end arithmetic (Aug 31 + 6 months = Feb 29 2028; Dec 31 + 2 = Feb 28; Jan 31 + 13 = Feb 28)'); eq(R.vdest, [true, false, false], 'per-destination rule (case-insensitive), other destinations use the default');
  eq(R.stuckB, ['Passport copy'], 'new case: item 5 days old is stuck, 4 days is not'); eq(R.stuckAfter, 0, 'moving an item to checked clears it'); eq(R.badStatus, false, 'invalid status rejected'); eq([R.d8, R.d6], ['due soon', 'ok'], 'due-soon threshold changes'); eq(R.afterDone, 'done', 'all submitted clears overdue');
  eq(R.names, [true, false, false, true], 'name-like client IDs detected'); eq(R.items, ['a', 'b'], 'blank checklist lines dropped'); eq(R.empty[0], false, 'a case without items is never done');
  eq(R.imp.ok, 2, 'csv import: 2 valid rows'); eq(R.imp.rejected, ['row 3: no client id', 'row 4: use an ID or initials'], 'csv rejects blank and name-like IDs'); eq(R.csv >= 4, true, 'cases csv rows'); eq(R.csvq1.includes('ok') || R.csvq1.includes('FLAG'), true, 'cases csv includes validity');
  await page.reload(); await page.evaluate(() => window.CaseApp.reset()); await page.reload();
  await page.click('nav button[data-tab=tpl]'); await page.fill('#t_cat', 'Cat A'); await page.fill('#t_src', 'official source'); await page.fill('#t_items', 'Item one\nItem two\n\nItem three'); await page.click('[data-act=addtpl]'); eq(await page.evaluate(() => window.CaseApp.S().templates[0].items.length), 3, 'checklist saved via UI');
  await page.click('nav button[data-tab=add]'); await page.fill('#a_cid', 'Jane Mary Doe'); await page.click('[data-act=addcase]'); eq(await page.evaluate(() => window.CaseApp.S().cases.length), 0, 'full name rejected');
  await page.fill('#a_cid', 'JD-1'); await page.selectOption('#a_cat', 'Cat A'); await page.fill('#a_dest', 'Xland'); await page.click('[data-act=addcase]'); eq(await page.evaluate(() => window.CaseApp.S().cases[0].items.length), 3, 'case added with copied checklist');
  await page.selectOption('[data-st]:nth-of-type(1)', 'received').catch(async () => { await page.selectOption('select[data-i="0"]', 'received'); }); eq(await page.evaluate(() => window.CaseApp.S().cases[0].items[0].status), 'received', 'status changed via UI');
  await page.fill('#d_label', 'Passport'); await page.fill('#d_name', 'A B'); await page.fill('#d_pass', 'X1'); await page.fill('#d_dob', '1990-01-01'); await page.click('[data-act=adddoc]'); await page.fill('#d_label', 'Form'); await page.fill('#d_name', 'A C'); await page.click('[data-act=adddoc]'); eq(await page.evaluate(() => document.body.innerText.includes('Name differs')), true, 'mismatch shown in the UI');
  await page.click('nav button[data-tab=data]'); page.once('dialog', d => d.accept()); await page.click('[data-act=sample]'); await page.fill('[data-set=dueSoon]', '9'); await page.focus('[data-set=stuck]'); await page.keyboard.press('Tab'); eq(await page.evaluate(() => document.activeElement.getAttribute('data-rule')), 'def', 'Tab moves between settings without losing focus');
  for (const t of ['board', 'case', 'add', 'tpl', 'data']) { await page.click(`nav button[data-tab=${t}]`); const w = await page.evaluate(() => document.documentElement.scrollWidth); eq(w <= 391, true, 'no overflow at 390px on ' + t + ' (' + w + ')'); }
  await page.reload(); eq(await page.evaluate(() => window.CaseApp.S().cases.length), 6, 'persists after reload');
  eq(await page.evaluate(() => /undefined|NaN|\[object/.test(document.body.innerText)), false, 'no undefined/NaN'); eq(errs, [], 'no console errors');
  await br.close(); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' CHECKS PASSED'); process.exit(fails ? 1 : 0);
})();
