// Playwright (Chromium) test for Turnover Board. usage: node d20261206_turnoverboard.test.js <path-to-html>
const { chromium } = require('playwright'); const fs = require('fs'); const os = require('os'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
const ok = (c, m) => { n++; if (!c) { fails++; console.log('FAIL', m); } else console.log('ok  ', m); };
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ acceptDownloads: true, viewport: { width: 1200, height: 900 } }); const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); p.on('dialog', d => d.accept());
  const U = 'file://' + file + '?now=2026-12-06T08:00:00'; const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'tb-'));
  const T0 = new Date('2026-12-06T08:00:00').getTime(); const MIN = 60000;
  await p.goto(U); await p.evaluate(() => localStorage.clear()); await p.goto(U);
  ok(await p.locator('.room').count() === 0 && (await p.textContent('#board')).includes('No rooms yet'), 'starts with no rooms');
  await p.click('#btn-addroom'); await p.click('#btn-addroom'); ok(await p.locator('.room').count() === 2 && (await p.textContent('#c-Dirty')) === 'Dirty: 2', 'two rooms added, both Dirty');
  const st = () => p.evaluate(() => window.__tb.state()); const act = (id, a, w) => p.evaluate(([id, a, w]) => window.__tb.act(id, a, w), [id, a, w]);
  let s = await st(); const id = s.rooms[0].id; ok(s.rooms[0].checks.length === 6 && s.rooms[0].log.length === 1, 'new room has the 6-item checklist and one log entry');
  let r = await act(id, 'ready'); ok(!r.ok && r.reason.includes('inspected'), 'cannot mark a dirty room ready'); r = await act(id, 'pass', 'Sam'); ok(!r.ok && r.reason.includes('being cleaned'), 'cannot inspect a dirty room');
  ok(await p.locator('.room[data-id="' + id + '"] input[type=checkbox]:disabled').count() === 6, 'checkboxes are locked until cleaning starts');
  await p.evaluate(ms => window.__tb.setNow(ms), T0 + 5 * MIN);
  await p.click('.room[data-id="' + id + '"] [data-act=start]'); ok((await p.textContent('.room[data-id="' + id + '"] .badge')) === 'Cleaning', 'Start cleaning -> Cleaning');
  ok(await p.locator('.room[data-id="' + id + '"] input[type=checkbox]:disabled').count() === 0, 'checkboxes unlock while cleaning');
  await p.click('.room[data-id="' + id + '"] [data-act=pass]'); ok((await p.textContent('#msg')).includes('Enter the inspector name') && (await p.textContent('.room[data-id="' + id + '"] .badge')) === 'Cleaning', 'cannot pass without an inspector name');
  await p.fill('.room[data-id="' + id + '"] [data-by]', 'Sam'); await p.click('.room[data-id="' + id + '"] [data-act=pass]'); ok((await p.textContent('#msg')).includes('6 checklist item(s) not ticked'), 'cannot pass with 0 of 6 ticked');
  for (let i = 0; i < 5; i++) await p.check('.room[data-id="' + id + '"] [data-ci="' + i + '"]'); await p.click('.room[data-id="' + id + '"] [data-act=pass]'); ok((await p.textContent('#msg')).includes('1 checklist item(s) not ticked'), 'cannot pass with 5 of 6 ticked');
  ok((await p.inputValue('.room[data-id="' + id + '"] [data-by]')) === 'Sam', 'inspector name kept after re-render');
  await p.check('.room[data-id="' + id + '"] [data-ci="5"]'); ok((await p.textContent('#day-summary')).includes('1 room(s) fully ticked and waiting'), 'summary notes a fully ticked room waiting for inspection');
  await p.evaluate(ms => window.__tb.setNow(ms), T0 + 30 * MIN); await p.click('.room[data-id="' + id + '"] [data-act=pass]'); ok((await p.textContent('.room[data-id="' + id + '"] .badge')) === 'Inspected' && (await p.textContent('#msg')) === '', 'all ticked + name -> Inspected');
  ok(await p.locator('.room[data-id="' + id + '"] input[type=checkbox]:disabled').count() === 6, 'checklist locked again after inspection');
  await p.click('.room[data-id="' + id + '"] [data-act=fail]'); s = await st(); ok(s.rooms[0].state === 'Cleaning' && s.rooms[0].checks.every(c => c.d), 'failed inspection returns the room to Cleaning, ticks kept');
  await p.evaluate(ms => window.__tb.setNow(ms), T0 + 40 * MIN); await p.click('.room[data-id="' + id + '"] [data-act=pass]'); await p.evaluate(ms => window.__tb.setNow(ms), T0 + 45 * MIN); await p.click('.room[data-id="' + id + '"] [data-act=ready]');
  ok((await p.textContent('.room[data-id="' + id + '"] .badge')) === 'Ready', 'Inspected -> Ready'); s = await st(); ok(s.rooms[0].log.map(e => e.s).join() === 'Dirty,Cleaning,Inspected,Cleaning,Inspected,Ready', 'log records every step: ' + s.rooms[0].log.map(e => e.s).join('>'));
  let sm = await p.evaluate(() => window.__tb.summary()); ok(sm.readyToday === 1 && sm.counts.Ready === 1 && sm.counts.Dirty === 1, 'day summary: 1 ready today');
  ok(sm.cleanN === 2 && Math.abs(sm.avgClean - ((25 + 10) / 2)) < 0.01, 'average clean time counts both inspections (25 min, then 10 min of rework) (avg ' + sm.avgClean + ' min)' );
  ok((await p.textContent('#day-summary')).includes('Inspected by: Sam (1)'), 'summary lists inspector');
  await p.click('.room[data-id="' + id + '"] [data-act=dirty]'); s = await st(); ok(s.rooms[0].state === 'Dirty' && s.rooms[0].by === '' && s.rooms[0].checks.every(c => !c.d), 'Guest left: back to Dirty with a fresh checklist and no inspector');
  r = await act(id, 'dirty'); ok(!r.ok, 'already-dirty room cannot be marked dirty again');
  r = await act(99999, 'start'); ok(!r.ok && r.reason === 'No such room', 'unknown room id'); r = await act(id, 'bogus'); ok(!r.ok, 'unknown action refused');
  // checklist template edit
  await p.fill('#s-items', 'Linen\nBins\n'); s = await st(); ok(s.items.length === 3 && s.rooms[0].checks.length === 6, 'template edit does not change existing room checklists');
  await p.click('.room[data-id="' + id + '"] [data-act=start]'); await p.click('.room[data-id="' + id + '"] [data-act=dirty]'); s = await st(); ok(s.rooms[0].checks.length === 2, 'next dirty copies the edited template (blank lines dropped)');
  // escaping and rename
  await p.locator('#r-body tr').nth(0).locator('input').fill('<img src=x onerror=1>'); ok(!(await p.innerHTML('#board')).includes('<img src=x'), 'room name escaped on the board');
  await p.locator('#r-body tr').nth(0).locator('select').selectOption('Dorm'); s = await st(); ok(s.rooms[0].type === 'Dorm', 'room type edit');
  await p.locator('#r-body tr').nth(1).locator('button').click(); ok(await p.locator('.room').count() === 1, 'delete a room');
  // sample hostel
  await p.click('#btn-demo'); ok(await p.locator('.room').count() === 6, 'sample hostel has 6 rooms');
  ok((await p.textContent('#c-Dirty')) === 'Dirty: 3' && (await p.textContent('#c-Cleaning')) === 'Cleaning: 1' && (await p.textContent('#c-Inspected')) === 'Inspected: 1' && (await p.textContent('#c-Ready')) === 'Ready: 1', 'sample counts 3/1/1/1');
  sm = await p.evaluate(() => window.__tb.summary()); ok(sm.readyToday === 1 && sm.cleanN === 2 && Math.abs(sm.avgClean - 37.5) < 0.01 && sm.inspectors.Sam === 2, 'sample day summary: 1 ready, avg 37.5 min over 2, Sam inspected 2');
  // time boundary: next day
  await p.evaluate(ms => window.__tb.setNow(ms), T0 + 24 * 60 * MIN); sm = await p.evaluate(() => window.__tb.summary()); ok(sm.readyToday === 0 && sm.cleanN === 0, 'a new day starts the day summary from zero');
  await p.evaluate(ms => window.__tb.setNow(ms), T0);
  // print
  await p.click('#btn-print-board'); await p.emulateMedia({ media: 'print' }); ok(await p.isVisible('#print-area') && !(await p.isVisible('main')), 'print media shows only the print area');
  ok((await p.locator('#print-area tbody tr').count()) === 6 && (await p.textContent('#print-area')).includes('Dorm A'), 'board printout lists 6 rooms'); await p.emulateMedia({ media: 'screen' });
  await p.click('#btn-print-sheets'); ok(await p.locator('#print-area .sheet').count() === 6 && await p.locator('#print-area .box').count() === 6 * 6, 'checklist printout: 6 sheets x 6 boxes');
  // backup
  const snap = await st(); const [dl] = await Promise.all([p.waitForEvent('download'), p.click('#btn-export')]); const bp = path.join(tmp, 'b.json'); await dl.saveAs(bp);
  await p.evaluate(() => { localStorage.clear(); }); await p.goto(U); ok(await p.locator('.room').count() === 0, 'storage cleared'); await p.setInputFiles('#f-import', bp); await p.waitForTimeout(300);
  ok(JSON.stringify(await st()) === JSON.stringify(snap), 'backup then restore round trip'); fs.writeFileSync(path.join(tmp, 'bad.json'), '{"items":[1],"rooms":[]}'); await p.setInputFiles('#f-import', path.join(tmp, 'bad.json')); await p.waitForTimeout(300);
  ok((await p.textContent('#msg')).includes('not a Turnover Board') && JSON.stringify(await st()) === JSON.stringify(snap), 'bad backup refused, data unchanged');
  await p.goto(U); ok(await p.locator('.room').count() === 6, 'data persists after reload');
  await p.setViewportSize({ width: 390, height: 800 }); const w = await p.evaluate(() => document.documentElement.scrollWidth); ok(w <= 391, 'no horizontal page overflow at 390 px (' + w + ')'); await p.screenshot({ path: path.join(tmp, 'phone.png'), fullPage: true });
  ok(errs.length === 0, 'no console errors' + (errs.length ? ': ' + errs.join(' | ') : ''));
  console.log('screens in', tmp); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' PASSED'); await b.close(); process.exit(fails ? 1 : 0);
})();
