// Playwright (Chromium) test for PlaytestLog. usage: node d20261205_playtestlog.test.js <path-to-html>
const { chromium } = require('playwright'); const fs = require('fs'); const os = require('os'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
const ok = (c, m) => { n++; if (!c) { fails++; console.log('FAIL', m); } else console.log('ok  ', m); };
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ acceptDownloads: true, viewport: { width: 1200, height: 900 } }); const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); p.on('dialog', d => d.accept());
  const U = 'file://' + file + '?today=2026-12-10'; const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'pl-')); await p.goto(U); await p.evaluate(() => localStorage.clear()); await p.goto(U);
  const bar = async (sel, k) => Number(await p.getAttribute(sel + ' .bar[data-k="' + k + '"]', 'data-v'));
  ok(await p.locator('#tb tbody tr').count() === 1 && (await p.textContent('#tb')).includes('No entries'), 'starts empty');
  await p.click('#e-save'); ok((await p.textContent('#e-err')).includes('comment'), 'empty comment rejected');
  await p.fill('#e-tester', 'Mia'); await p.fill('#e-build', '0.1'); await p.selectOption('#e-area', 'Controls'); await p.selectOption('#e-sev', 'Major'); await p.fill('#e-comment', 'Dash <b>floaty</b>'); await p.fill('#e-quote', 'it never stops'); await p.click('#e-save');
  ok(await p.locator('#tb tbody tr').count() === 1 && (await p.textContent('#tb')).includes('Dash <b>floaty</b>'), 'entry added; HTML shown as text'); ok(!(await p.innerHTML('#tb')).includes('<b>floaty'), 'comment escaped'); ok((await p.textContent('#tb')).includes('2026-12-10'), 'date defaults to today');
  await p.click('#btn-demo'); ok((await p.evaluate(() => window.__pl.state().entries.length)) === 10, 'sample loads 10 entries (replaces)');
  ok(await bar('#sum-sev', 'Major') === 4 && await bar('#sum-sev', 'Blocker') === 1 && await bar('#sum-sev', 'Praise') === 1, 'severity counts: 4 major, 1 blocker, 1 praise');
  ok(await bar('#sum-area', 'Controls') === 3 && await bar('#sum-area', 'Difficulty') === 2 && await bar('#sum-area', 'Bugs') === 2, 'theme counts: Controls 3, Difficulty 2, Bugs 2');
  const first = await p.locator('#sum-area .bar').first().getAttribute('data-k'); ok(first === 'Controls', 'top theme is Controls');
  const rows = await p.locator('#tb-build tbody tr').allTextContents(); ok(rows.length === 2 && rows[0].startsWith('0.4.1') && rows[0].includes('5') && rows[1].startsWith('0.4.2'), 'by-build table has 2 builds'); ok(rows[0].includes('1') && rows[1].includes('Controls (2)'), 'blocker count for 0.4.1 and top area for 0.4.2');
  await p.selectOption('#f-build', '0.4.2'); ok(await p.locator('#tb tbody tr').count() === 5, 'filter by build'); await p.selectOption('#f-area', 'Controls'); ok(await p.locator('#tb tbody tr').count() === 2, 'filter by build and area');
  await p.selectOption('#f-build', ''); await p.selectOption('#f-area', ''); await p.selectOption('#f-sev', 'Blocker'); ok(await p.locator('#tb tbody tr').count() === 1, 'filter by severity'); await p.selectOption('#f-sev', '');
  await p.fill('#f-q', 'boss'); ok(await p.locator('#tb tbody tr').count() === 2, 'search "boss" finds 2'); await p.fill('#f-q', ''); ok((await p.textContent('#count')).includes('10 of 10'), 'count shown');
  // edit
  await p.click('#tb tr:has-text("Soft lock") [data-edit]'); await p.selectOption('#e-sev', 'Major'); await p.click('#e-save'); ok(await bar('#sum-sev', 'Blocker') === 0 && await bar('#sum-sev', 'Major') === 5, 'edit severity updates counts');
  // delete
  await p.click('#tb tr:has-text("Soft lock") [data-del]'); ok((await p.evaluate(() => window.__pl.state().entries.length)) === 9, 'delete entry');
  // tags
  await p.click('#t-add'); ok((await p.textContent('#t-err')).includes('Type'), 'empty area name rejected'); await p.fill('#t-name', 'controls'); await p.click('#t-add'); ok((await p.textContent('#t-err')).includes('already'), 'duplicate area (case-insensitive) rejected');
  await p.fill('#t-name', 'Localization'); await p.click('#t-add'); ok((await p.locator('#e-area option').allTextContents()).includes('Localization'), 'new area available in the form');
  await p.click('[data-deltag="0"]'); ok((await p.textContent('#t-err')).includes('used by existing entries'), 'cannot remove an area in use'); await p.click('[data-deltag="8"]'); ok(!(await p.locator('#e-area option').allTextContents()).includes('Localization'), 'unused area can be removed');
  // csv
  await p.fill('#e-comment', '=HYPERLINK("http://x")'); await p.click('#e-save'); const [d1] = await Promise.all([p.waitForEvent('download'), p.click('#btn-csv')]); const cp = path.join(tmp, 'x.csv'); await d1.saveAs(cp); const csv = fs.readFileSync(cp, 'utf8');
  ok(csv.startsWith('Date,Build,Tester,Area,Severity,Comment,Quote') && csv.includes("'=HYPERLINK") && csv.split('\n').length === 11, 'CSV has header, 10 rows and a formula-injection guard');
  // json round trip
  const [d2] = await Promise.all([p.waitForEvent('download'), p.click('#btn-json')]); const jp = path.join(tmp, 'b.json'); await d2.saveAs(jp); const snap = await p.evaluate(() => window.__pl.state());
  await p.evaluate(() => localStorage.clear()); await p.goto(U); ok((await p.evaluate(() => window.__pl.state().entries.length)) === 0, 'cleared'); await p.setInputFiles('#f-import', jp); await p.waitForTimeout(300);
  ok(JSON.stringify(await p.evaluate(() => window.__pl.state())) === JSON.stringify(snap), 'export then import restores everything');
  fs.writeFileSync(path.join(tmp, 'bad.json'), '{"entries":[{"comment":1}],"areas":[]}'); await p.setInputFiles('#f-import', path.join(tmp, 'bad.json')); await p.waitForTimeout(300); ok((await p.textContent('#e-err')).includes('not a PlaytestLog') && JSON.stringify(await p.evaluate(() => window.__pl.state())) === JSON.stringify(snap), 'bad import rejected, data unchanged');
  await p.goto(U); ok((await p.evaluate(() => window.__pl.state().entries.length)) === 10, 'data persists after reload');
  await p.evaluate(() => localStorage.setItem('playtestlog_v1', '{"areas":1}')); await p.goto(U); ok((await p.evaluate(() => window.__pl.state().entries.length)) === 0, 'corrupted data falls back');
  await p.setViewportSize({ width: 390, height: 800 }); ok((await p.evaluate(() => document.documentElement.scrollWidth)) <= 391, 'no horizontal overflow at 390 px');
  ok(errs.length === 0, 'no console errors' + (errs.length ? ': ' + errs.join(' | ') : ''));
  console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' PASSED'); await b.close(); process.exit(fails ? 1 : 0);
})();
