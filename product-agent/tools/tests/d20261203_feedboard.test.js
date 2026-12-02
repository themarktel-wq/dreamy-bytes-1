// Playwright (Chromium) test for FeedBoard. usage: node d20261203_feedboard.test.js <path-to-html>
const { chromium } = require('playwright'); const fs = require('fs'); const os = require('os'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
const ok = (c, m) => { n++; if (!c) { fails++; console.log('FAIL', m); } else console.log('ok  ', m); };
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ acceptDownloads: true, viewport: { width: 1280, height: 800 } }); const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); p.on('dialog', d => d.accept());
  const U = 'file://' + file + '?today=2026-12-10'; const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'fb-'));
  await p.goto(U); await p.evaluate(() => localStorage.clear()); await p.goto(U);
  ok(await p.locator('#tb tbody tr').count() === 0, 'starts with no horses');
  await p.click('#btn-demo'); ok(await p.locator('#tb tbody tr').count() === 6, 'sample barn has 6 horses'); ok((await p.textContent('#count')).includes('6 horses'), 'count shown');
  // add / edit / delete
  await p.click('#btn-add'); ok(await p.locator('#tb tbody tr').count() === 7, 'add horse row'); 
  const last = p.locator('#tb tbody tr').nth(6); await last.locator('[data-c=name]').fill('Pepper <b>X</b>'); await last.locator('[data-c=stall]').fill('10'); await last.locator('[data-c=amhay]').fill('1 flake'); await last.locator('[data-c=meds]').fill('Gastroguard 1 tube');
  let st = await p.evaluate(() => window.__fb.state()); ok(st.horses[6].name === 'Pepper <b>X</b>' && st.horses[6].meds === 'Gastroguard 1 tube', 'edits are stored');
  await p.locator('#tb tbody tr').nth(0).locator('[data-c=amgrain]').fill('2 scoops'); st = await p.evaluate(() => window.__fb.state()); ok(st.horses[0].amgrain === '2 scoops', 'edit existing horse');
  await p.goto(U); ok(await p.locator('#tb tbody tr').count() === 7 && (await p.locator('#tb tbody tr').nth(0).locator('[data-c=amgrain]').inputValue()) === '2 scoops', 'data persists after reload');
  await p.locator('#tb tbody tr').nth(2).locator('button').click(); ok(await p.locator('#tb tbody tr').count() === 6 && !(await p.evaluate(() => JSON.stringify(window.__fb.state()))).includes('Juniper'), 'delete a horse');
  // blank-name row
  await p.click('#btn-add'); await p.click('#btn-board'); ok((await p.textContent('#msg')).includes('without a horse name'), 'unnamed row warned and left off');
  // sort: stall 10 after 9 numerically
  await p.click('#btn-sort'); const stalls = await p.locator('#tb tbody tr [data-c=stall]').evaluateAll(a => a.map(x => x.value)); ok(stalls.slice(0, 6).join(',') === '1,2,4,5,6,10', 'sort by stall is numeric (10 after 6): ' + stalls.join(','));
  // print board
  await p.click('#btn-board'); await p.emulateMedia({ media: 'print' });
  ok(await p.isVisible('#print-area') && !(await p.isVisible('header')) && !(await p.isVisible('main')), 'print media shows only the chart');
  const pt = await p.textContent('#print-area'); ok(pt.includes('Feed Board') && pt.includes('2026-12-10') && pt.includes('Biscuit') && pt.includes('Hay: 2 flakes') && pt.includes('Grain: 2 scoops'), 'board has title, date, horses and rations');
  ok(await p.locator('#print-area tbody tr').count() === 6, 'board has one row per named horse (6)'); ok(!(await p.innerHTML('#print-area')).includes('<b>X</b>'), 'horse names are escaped in the printout');
  const fsz = await p.evaluate(() => parseFloat(getComputedStyle(document.querySelector('#print-area td')).fontSize)); ok(fsz >= 18, 'wall chart text is large (' + fsz + ' px)');
  ok((await p.textContent('#pg')).includes('A4 landscape'), 'wall chart page is A4 landscape');
  await p.screenshot({ path: path.join(tmp, 'board.png') });
  await p.emulateMedia({ media: 'screen' });
  // checklist
  await p.click('#btn-check'); await p.emulateMedia({ media: 'print' });
  const ct = await p.textContent('#print-area'); ok(ct.includes('Daily Care Sheet') && ct.includes('AM staff') && ct.includes('Water checked') && ct.includes('Meds: Gastroguard 1 tube') && ct.includes('Concerns'), 'checklist has staff lines, checks, meds and concerns');
  ok(await p.locator('#print-area .box').count() >= 6 * 6, 'checklist has tick boxes (' + await p.locator('#print-area .box').count() + ')'); ok((await p.textContent('#pg')).includes('portrait'), 'checklist page is portrait');
  await p.screenshot({ path: path.join(tmp, 'check.png') }); await p.emulateMedia({ media: 'screen' });
  // settings: letter, blank date, medium text
  await p.selectOption('#s-paper', 'Letter'); await p.selectOption('#s-date', 'blank'); await p.selectOption('#s-font', '12'); await p.click('#btn-board'); ok((await p.textContent('#pg')).includes('letter landscape') && (await p.textContent('#print-area')).includes('_____') && !(await p.textContent('#print-area')).includes('2026-12-10'), 'Letter paper and blank date apply');
  await p.fill('#s-barn', 'Test <i>Barn</i>'); await p.click('#btn-board'); ok((await p.textContent('#print-area')).includes('Test <i>Barn</i>') && !(await p.innerHTML('#print-area')).includes('<i>Barn'), 'barn name escaped');
  // export / import
  const [dl] = await Promise.all([p.waitForEvent('download'), p.click('#btn-export')]); const bp = path.join(tmp, 'b.json'); await dl.saveAs(bp); const snap = await p.evaluate(() => window.__fb.state());
  await p.click('#btn-clear'); ok(await p.locator('#tb tbody tr').count() === 0, 'clear all'); await p.setInputFiles('#f-import', bp); await p.waitForTimeout(300); ok(JSON.stringify(await p.evaluate(() => window.__fb.state())) === JSON.stringify(snap), 'export then import round trip');
  fs.writeFileSync(path.join(tmp, 'bad.json'), '{"horses":[1,2]}'); await p.setInputFiles('#f-import', path.join(tmp, 'bad.json')); await p.waitForTimeout(300); ok((await p.textContent('#msg')).includes('not a FeedBoard') && JSON.stringify(await p.evaluate(() => window.__fb.state())) === JSON.stringify(snap), 'bad import rejected, data kept');
  await p.setViewportSize({ width: 390, height: 800 }); const w = await p.evaluate(() => document.documentElement.scrollWidth); ok(w <= 391, 'no horizontal page overflow at 390 px (' + w + ')');
  ok(errs.length === 0, 'no console errors' + (errs.length ? ': ' + errs.join(' | ') : ''));
  console.log('screens in', tmp); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' PASSED'); await b.close(); process.exit(fails ? 1 : 0);
})();
