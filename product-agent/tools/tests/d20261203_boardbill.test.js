// Playwright (Chromium) test for BoardBill. usage: node d20261203_boardbill.test.js <path-to-html>
const { chromium } = require('playwright'); const fs = require('fs'); const os = require('os'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
const ok = (c, m) => { n++; if (!c) { fails++; console.log('FAIL', m); } else console.log('ok  ', m); };
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ acceptDownloads: true, viewport: { width: 1200, height: 900 } }); const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); p.on('dialog', d => d.accept());
  const U = d => 'file://' + file + '?today=' + d; const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'bb-'));
  const rowText = async name => (await p.locator('#tb-boarders tbody tr', { hasText: name }).textContent());
  await p.goto(U('2026-12-10')); await p.evaluate(() => localStorage.clear()); await p.goto(U('2026-12-10'));
  ok(await p.locator('#tb-boarders tbody tr').count() === 0 && await p.isVisible('#b-empty'), 'starts empty with a hint');
  await p.click('#btn-demo');
  ok(await p.locator('#tb-boarders tbody tr').count() === 3, 'sample barn has 3 boarders');
  let sam = await rowText('Sam Patel'), lee = await rowText('Lee Ortiz'), dana = await rowText('Dana Reyes');
  ok(sam.includes('$520.00') && sam.includes('$26.00'), 'Sam balance 520 and late fee 26 (5% on day 9, grace 5)');
  ok(lee.includes('$740.00') && lee.includes('$37.00'), 'Lee balance 740 and late fee 37 (5% of 740)');
  ok(dana.includes('$0.00') && !dana.includes('$26'), 'Dana is paid up: balance 0, no fee');
  const f = (rem, d) => p.evaluate(([r, d]) => window.__bb.feeFor(r, d), [rem, d]);
  ok(await f(500, 5) === 0 && await f(500, 6) === 25, 'grace boundary: day 5 no fee, day 6 first tier 5%');
  ok(await f(500, 14) === 25 && await f(500, 15) === 50, 'tier step: day 15 adds flat 25');
  ok(await f(500, 30) === 75 && await f(0, 40) === 0 && await f(-5, 40) === 0, 'day 30 third tier; nothing unpaid means no fee');
  await p.goto(U('2026-12-06')); sam = await rowText('Sam Patel'); ok(!sam.includes('$26.00'), 'today 12-06 (day 5): no fee');
  await p.goto(U('2026-12-07')); sam = await rowText('Sam Patel'); ok(sam.includes('$26.00'), 'today 12-07 (day 6): fee appears');
  await p.goto(U('2026-12-10'));
  // partial payment
  await p.click('#tb-boarders tr:has-text("Sam Patel") [data-act=pay]'); await p.fill('#p-amt', '0'); await p.click('#p-save'); ok((await p.textContent('#p-err')).includes('above 0'), 'payment of 0 rejected');
  await p.fill('#p-amt', '220'); await p.click('#p-save'); sam = await rowText('Sam Patel');
  ok(sam.includes('$300.00') && sam.includes('$15.00'), 'partial payment 220: balance 300, fee 5% of remaining 300 = 15');
  // post fees
  await p.click('[data-tab=run]'); ok(await p.locator('#tb-fees tbody tr').count() === 2, 'two charges have fees');
  await p.click('#btn-post'); ok((await p.textContent('#post-msg')).includes('Posted 2') && (await p.textContent('#post-msg')).includes('$52.00'), 'posted 2 fees totalling 52');
  await p.click('#btn-post'); ok((await p.textContent('#post-msg')).includes('Nothing new'), 'posting again charges nothing');
  let st = await p.evaluate(() => window.__bb.state()); ok(st.charges.filter(c => c.kind === 'late').length === 2, 'exactly 2 late-fee charges on the ledger');
  await p.click('[data-tab=boarders]'); sam = await rowText('Sam Patel'); ok(sam.includes('$315.00'), 'Sam balance now 315 (300 + posted fee 15)');
  // monthly run
  await p.click('[data-tab=run]'); await p.fill('#run-month', '2027-01'); await p.click('#btn-run'); ok((await p.textContent('#run-msg')).includes('3 boarder(s) charged'), 'monthly run charges 3 boarders');
  const before = (await p.evaluate(() => window.__bb.state())).charges.length; await p.click('#btn-run'); ok((await p.textContent('#run-msg')).includes('0 boarder(s) charged') && (await p.textContent('#run-msg')).includes('3 already'), 'second run skips all 3');
  ok((await p.evaluate(() => window.__bb.state())).charges.length === before, 'no duplicate charges created');
  st = await p.evaluate(() => window.__bb.state()); ok(st.charges.filter(c => c.month === '2027-01').length === 5 && st.charges.filter(c => c.month === '2027-01' && c.due === '2027-01-01').length === 5, 'January: 3 board + 2 extra charges, due on the 1st');
  // aging
  await p.click('[data-tab=aging]'); const ag = await p.textContent('#tb-aging'); ok(ag.includes('Total') && ag.includes('Sam Patel'), 'aged balance table shows rows and total');
  const rows = await p.locator('#tb-aging tbody tr').allTextContents(); const lr = rows.find(r => r.includes('Lee'));
  ok(lr.includes('$740.00'), 'Lee: 740 shown as owed');
  // add boarder: validation and escaping
  await p.click('[data-tab=boarders]'); await p.click('#btn-addb'); await p.click('#b-save'); ok((await p.textContent('#b-err')).includes('name'), 'empty boarder name rejected');
  await p.fill('#b-name', '<img src=x onerror="window.__x=1">'); await p.fill('#b-board', '500'); await p.click('#b-addx'); await p.fill('#b-extras .x-l', 'Lesson'); await p.click('#b-save'); ok((await p.textContent('#b-err')).includes('extra'), 'incomplete extra rejected');
  await p.fill('#b-extras .x-a', '45'); await p.click('#b-save');
  ok(await p.locator('#tb-boarders tbody tr').count() === 4, 'boarder added'); ok(await p.evaluate(() => window.__x) === undefined && (await p.textContent('#tb-boarders')).includes('<img src=x'), 'name is shown as text, no HTML injected');
  // statement + print
  await p.click('#tb-boarders tr:has-text("Sam Patel") [data-act=stmt]'); const sv = await p.textContent('#st-view'); ok(sv.includes('Balance due') && sv.includes('Payment') && sv.includes('Board 2026-12'), 'statement lists charges, payment and balance');
  ok(sv.includes('$315.00') || sv.includes('$1,'), 'statement balance shown');
  await p.click('#btn-print'); await p.emulateMedia({ media: 'print' });
  ok(await p.isVisible('#print-area') && !(await p.isVisible('header')) && !(await p.isVisible('main')), 'print media: only the statement shows');
  ok((await p.textContent('#print-area')).includes('Sam Patel') && (await p.textContent('#print-area')).includes('Balance due'), 'print area has the statement');
  await p.screenshot({ path: path.join(tmp, 'print.png') }); await p.emulateMedia({ media: 'screen' });
  await p.fill('#st-from', '2026-12-01'); ok((await p.textContent('#st-view')).includes('Balance brought forward'), 'from date gives a balance brought forward line');
  // CSV
  await p.click('#tb-boarders >> xpath=ancestor::section//button[@data-act="edit"] >> nth=0').catch(() => {});
  await p.click('[data-tab=boarders]'); await p.click('#btn-addb'); await p.fill('#b-name', '=HYPERLINK("x")'); await p.fill('#b-board', '10'); await p.click('#b-save');
  await p.click('[data-tab=aging]'); const [dl] = await Promise.all([p.waitForEvent('download'), p.click('#btn-csv-ledger')]); const cp = path.join(tmp, 'l.csv'); await dl.saveAs(cp); const csv = fs.readFileSync(cp, 'utf8');
  ok(csv.startsWith('Date,Boarder,Type,Description,Charge,Payment') && csv.includes('Late fee on'), 'ledger CSV has header and late-fee rows');
  const [dl2] = await Promise.all([p.waitForEvent('download'), p.click('#btn-csv-aging')]); await dl2.saveAs(path.join(tmp, 'a.csv')); const csv2 = fs.readFileSync(path.join(tmp, 'a.csv'), 'utf8'); ok(csv2.includes("\"'=HYPERLINK") || csv2.includes("'=HYPERLINK"), 'CSV guards against formula injection in names');
  // settings
  await p.click('[data-tab=settings]'); await p.fill('#s-grace', '-1'); await p.click('#s-save'); ok((await p.textContent('#s-err')).includes('Grace'), 'negative grace rejected');
  await p.fill('#s-grace', '10'); await p.click('#s-save'); ok((await p.textContent('#s-err')).includes('Saved'), 'settings saved');
  await p.click('[data-tab=boarders]'); lee = await rowText('Lee Ortiz'); ok(!lee.includes('$37.00') || lee.includes('$0.00'), 'grace 10: day 9 charge no longer has a pending fee');
  await p.click('[data-tab=settings]'); await p.click('#btn-addtier'); ok(await p.locator('#tb-tiers tbody tr').count() === 4, 'tier added'); await p.click('#tb-tiers [data-del="3"]'); ok(await p.locator('#tb-tiers tbody tr').count() === 3, 'tier removed');
  await p.fill('#s-grace', '5'); await p.click('#s-save');
  // backup round trip
  const [dl3] = await Promise.all([p.waitForEvent('download'), p.click('#btn-export')]); const bp = path.join(tmp, 'b.json'); await dl3.saveAs(bp); const snap = await p.evaluate(() => window.__bb.state());
  await p.click('#btn-reset'); ok(await p.evaluate(() => window.__bb.state().boarders.length) === 0, 'erase all data works');
  await p.setInputFiles('#f-import', bp); await p.waitForTimeout(300); ok(JSON.stringify(await p.evaluate(() => window.__bb.state())) === JSON.stringify(snap), 'export then import restores identical data');
  fs.writeFileSync(path.join(tmp, 'bad.json'), '{"hello":1}'); await p.setInputFiles('#f-import', path.join(tmp, 'bad.json')); await p.waitForTimeout(300);
  ok((await p.textContent('#imp-err')).includes('not a BoardBill') && JSON.stringify(await p.evaluate(() => window.__bb.state())) === JSON.stringify(snap), 'bad import rejected, data unchanged');
  // persistence and delete
  await p.goto(U('2026-12-10')); ok(await p.locator('#tb-boarders tbody tr').count() === 5, 'data persists after reload');
  await p.click('#tb-boarders tr:has-text("Lee Ortiz") [data-act=edit]'); await p.click('#b-del'); ok(await p.locator('#tb-boarders tbody tr').count() === 4 && !(await p.evaluate(() => JSON.stringify(window.__bb.state()))).includes('"bid":"b3"'), 'delete removes boarder and ledger entries');
  // mobile
  await p.setViewportSize({ width: 390, height: 800 }); for (const t of ['boarders', 'run', 'aging', 'statement', 'settings']) { await p.click('[data-tab=' + t + ']'); const w = await p.evaluate(() => document.documentElement.scrollWidth); ok(w <= 391, 'no horizontal page overflow at 390 px on ' + t + ' (' + w + ')'); }
  ok(errs.length === 0, 'no console errors' + (errs.length ? ': ' + errs.join(' | ') : ''));
  console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' PASSED'); await b.close(); process.exit(fails ? 1 : 0);
})();
