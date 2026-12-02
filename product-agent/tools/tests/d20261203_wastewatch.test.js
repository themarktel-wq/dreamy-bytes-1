// Playwright (Chromium) test for WasteWatch. usage: node d20261203_wastewatch.test.js <path-to-html>
const { chromium } = require('playwright'); const fs = require('fs'); const os = require('os'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
const ok = (c, m) => { n++; if (!c) { fails++; console.log('FAIL', m); } else console.log('ok  ', m); };
const near = (a, b, t = 0.005) => Math.abs(a - b) <= t;
// independent expectation from the same sample spec: [daysAgo,item,rec,sold,md,mdDay,bin]
const ITEMS = [['Tomatoes', 'Produce', 2, 4, 5], ['Salad leaves', 'Produce', 1.2, 2.9, 3], ['Eggs, dozen', 'Eggs and dairy', 3, 5, 21], ['Sourdough loaf', 'Bakery', 1.8, 4.5, 2], ['Strawberry jam', 'Pantry', 2.6, 7.5, 365]];
const B = [[6, 0, 40, 28, 8, 3, 4], [12, 0, 40, 30, 6, 3, 4], [9, 0, 30, 20, 6, 4, 4], [7, 1, 20, 12, 4, 2, 4], [3, 1, 20, 10, 5, 2, 3], [1, 3, 12, 5, 0, '', 0], [25, 2, 60, 55, 3, 14, 2], [2, 0, 30, 10, 0, '', 0], [8, 3, 12, 6, 3, 1, 3], [5, 3, 10, 7, 0, '', 0]];
function expect(md) { let rec = 0, bin = 0, mdu = 0, cost = 0, mdl = 0, rev = 0; for (const [d, i, r, s, m, md_, bi] of B) { const [, , co, pr] = ITEMS[i]; rec += r; bin += bi; mdu += m; cost += bi * co; mdl += m * pr * md / 100; rev += s * pr + m * pr * (1 - md / 100); } return { rec, bin, mdu, cost, mdl, rev }; }
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ acceptDownloads: true, viewport: { width: 1300, height: 900 } }); const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); p.on('dialog', d => d.accept());
  const U = 'file://' + file + '?today=2026-12-06'; const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'ww-'));
  await p.goto(U); await p.evaluate(() => localStorage.clear()); await p.goto(U);
  ok(await p.locator('#i-body tr').count() === 0 && (await p.textContent('#k-rec')) === '0' && (await p.textContent('#k-shrink')) === 'n/a', 'starts empty, shrink n/a (no divide by zero)');
  const calc = (bt, it, md) => p.evaluate(([bt, it, md]) => window.__ww.calc(bt, it, md, '2026-12-06'), [bt, it, md]);
  const IT = { id: 1, name: 'X', cat: 'P', cost: 2, price: 4, shelf: 5 };
  let c = await calc({ date: '2026-12-04', rec: 10, sold: 4, md: 3, bin: 2 }, IT, 25); ok(c.valid && c.left === 1 && near(c.shrink, 20) && c.costLost === 4 && c.mdGiven === 3 && c.rev === 16 + 9 && c.daysLeft === 3 && c.status === 'OK', 'calc: left 1, shrink 20%, cost 4, markdown 3, sales 25, 3 days left');
  c = await calc({ date: '2026-12-04', rec: 10, sold: 6, md: 3, bin: 2 }, IT, 25); ok(!c.valid && c.err.includes('Over by 1'), 'calc: sold+markdown+binned over qty in is invalid');
  c = await calc({ date: '2026-12-04', rec: 10, sold: -1 }, IT, 25); ok(!c.valid, 'calc: negative is invalid'); c = await calc({ date: '2026-12-04', rec: 0 }, IT, 25); ok(!c.valid, 'calc: zero quantity in is invalid (no divide by zero)');
  c = await calc({ date: '2026-12-04', rec: 10 }, null, 25); ok(!c.valid && c.err === 'Pick an item', 'calc: no item picked');
  c = await calc({ date: '2026-12-05', rec: 10, sold: 10 }, IT, 25); ok(c.valid && c.status === 'Closed' && c.left === 0, 'calc: fully sold batch is Closed');
  c = await calc({ date: '2026-12-06', rec: 10 }, { ...IT, shelf: 0 }, 25); ok(c.daysLeft === null && c.status === 'OK', 'calc: no shelf life set gives no prompt');
  // sample shop
  await p.click('#btn-demo'); ok(await p.locator('#i-body tr').count() === 5 && await p.locator('#b-body tr').count() === 10, 'sample shop: 5 items, 10 batches');
  let s = await p.evaluate(() => window.__ww.summary()); let e = expect(30);
  ok(s.rec === e.rec && s.bin === e.bin && s.mdu === e.mdu, 'units: received ' + s.rec + ', binned ' + s.bin + ', marked down ' + s.mdu);
  ok(near(s.cost, e.cost) && near(s.mdl, e.mdl) && near(s.rev, e.rev), 'money: cost lost ' + s.cost + ', margin given away ' + s.mdl + ', sales ' + s.rev);
  ok(near(s.shrink, e.bin / e.rec * 100, 0.001) && (await p.textContent('#k-shrink')) === (e.bin / e.rec * 100).toFixed(1) + '%', 'shrink % shown: ' + (await p.textContent('#k-shrink')));
  ok((await p.textContent('#k-cost')) === '$' + e.cost.toFixed(2) && (await p.textContent('#k-bin')) === String(e.bin), 'tiles show cost and binned');
  const cats = await p.locator('#cat-body tr').allTextContents(); ok(cats.length === 3 && cats.some(t => t.startsWith('Produce') && t.includes('180') && t.includes('19')), 'category table: Produce received 180, binned 19 (' + cats.join(' | ') + ')');
  const rs = await p.locator('#reason-body tr').allTextContents(); ok(rs[0].startsWith('Past date') && rs.length === 3, 'reasons sorted by cost, Past date first (' + rs.join(' | ') + ')');
  // prompts
  const pr = s.prompts; ok(pr.length === 3 && pr.filter(x => x.status === 'PAST DATE').length === 1 && pr.filter(x => x.status === 'MARK DOWN NOW').length === 2, 'prompts: 1 past date, 2 mark down now');
  ok((await p.textContent('#prompts')).includes('Sourdough loaf') && (await p.textContent('#prompts')).includes('3 day(s) past its shelf life'), 'prompt text names the past-date sourdough');
  ok((await p.locator('#b-body tr').nth(7).locator('[data-status]').textContent()) === 'OK', 'tomato batch with 3 days left is OK');
  await p.fill('#s-pr', '3'); s = await p.evaluate(() => window.__ww.summary()); ok(s.prompts.length === 4, 'prompt window 3 days adds the tomato batch');
  await p.fill('#s-pr', '1');
  // best markdown day
  const best = s.best.find(x => x.item === 'Tomatoes'); ok(best && best.n === 3 && best.day === 3 && near(best.rate, 14 / 22 * 100, 0.01), 'best markdown day: tomatoes day 3, rescued ' + (best && best.rate.toFixed(1)) + '%');
  ok(s.best.filter(x => x.day == null).length === s.best.length - 1, 'items with fewer than 3 markdown batches say not enough data');
  // markdown % setting
  await p.fill('#s-md', '50'); s = await p.evaluate(() => window.__ww.summary()); e = expect(50); ok(near(s.mdl, e.mdl) && near(s.rev, e.rev), 'markdown % 50 recomputes margin given away ' + s.mdl);
  await p.fill('#s-md', '30');
  // edit row to invalid then valid
  const row = p.locator('#b-body tr').nth(0); await row.locator('[data-f=sold]').fill('39');
  ok(await row.evaluate(r => r.classList.contains('invalid')) && (await row.locator('[data-status]').textContent()).includes('Over by'), 'over-allocated row is flagged');
  s = await p.evaluate(() => window.__ww.summary()); ok(s.rec === 274 - 40 && s.invalid === 1 && (await p.textContent('#msg')).includes('1 batch row'), 'flagged row left out of totals and message shown');
  await row.locator('[data-f=sold]').fill('28'); s = await p.evaluate(() => window.__ww.summary()); ok(s.invalid === 0 && s.rec === 274, 'fixing the row brings it back');
  await row.locator('[data-f=bin]').fill('6'); await row.locator('[data-f=md]').fill('6'); ok((await row.locator('[data-left]').textContent()) === '0' && (await row.locator('[data-status]').textContent()) === 'Closed', 'closing out a batch: left 0, Closed');
  // add batch via UI
  await p.click('#btn-addbatch'); const nb = p.locator('#b-body tr').nth(10); await nb.locator('select[data-f=itemId]').selectOption({ label: 'Eggs, dozen' }); await nb.locator('[data-f=rec]').fill('30'); await nb.locator('[data-f=bin]').fill('3'); await nb.locator('select[data-f=reason]').selectOption('Damaged');
  s = await p.evaluate(() => window.__ww.summary()); ok(s.rec === 304 && (await nb.locator('[data-shrink]').textContent()) === '10.0%', 'new batch counted: shrink 10.0%');
  // delete item flags batches
  await p.locator('#i-body tr').nth(4).locator('button').click(); ok(await p.locator('#i-body tr').count() === 4, 'delete an item');
  // csv
  const [dl] = await Promise.all([p.waitForEvent('download'), p.click('#btn-csv')]); const cp = path.join(tmp, 'b.csv'); await dl.saveAs(cp); const csv = fs.readFileSync(cp, 'utf8').split('\r\n');
  ok(csv[0].startsWith('received_on,item,category,qty_in') && csv.length === 13, 'csv: header + 11 rows'); ok(csv[1].includes('Tomatoes,Produce,40,28,6,3,6,Past date,0,15.00,12.00,') , 'csv: first row values (' + csv[1] + ')');
  // escaping + formula safety
  await p.click('#btn-additem'); const ni = p.locator('#i-body tr').nth(4); await ni.locator('[data-f=name]').fill('=cmd|x'); await ni.locator('[data-f=cat]').fill('<b>Hi</b>');
  ok(!(await p.innerHTML('#cat-body')).includes('<b>Hi') && !(await p.innerHTML('#b-body')).includes('<b>Hi'), 'category and item names are escaped');
  await p.click('#btn-addbatch'); const nb2 = p.locator('#b-body tr').nth(11); await nb2.locator('select[data-f=itemId]').selectOption({ label: '=cmd|x' }); await nb2.locator('[data-f=rec]').fill('5');
  const [dl2] = await Promise.all([p.waitForEvent('download'), p.click('#btn-csv')]); await dl2.saveAs(cp); ok(fs.readFileSync(cp, 'utf8').includes(",'=cmd|x,"), 'csv: item name starting with = is neutralised');
  // persistence + backup
  await p.goto(U); ok(await p.locator('#b-body tr').count() === 12 && await p.locator('#i-body tr').count() === 5, 'data persists after reload');
  const snap = await p.evaluate(() => window.__ww.state()); const [d3] = await Promise.all([p.waitForEvent('download'), p.click('#btn-export')]); const bp = path.join(tmp, 'b.json'); await d3.saveAs(bp);
  await p.click('#btn-clear'); ok(await p.locator('#b-body tr').count() === 0 && (await p.textContent('#k-rec')) === '0', 'delete all batches'); await p.setInputFiles('#f-import', bp); await p.waitForTimeout(300);
  ok(JSON.stringify(await p.evaluate(() => window.__ww.state())) === JSON.stringify(snap), 'backup then restore round trip');
  fs.writeFileSync(path.join(tmp, 'bad.json'), '{"items":[3],"batches":[]}'); await p.setInputFiles('#f-import', path.join(tmp, 'bad.json')); await p.waitForTimeout(300);
  ok((await p.textContent('#msg')).includes('not a WasteWatch') && JSON.stringify(await p.evaluate(() => window.__ww.state())) === JSON.stringify(snap), 'bad backup refused, data unchanged');
  await p.setViewportSize({ width: 390, height: 800 }); const w = await p.evaluate(() => document.documentElement.scrollWidth); ok(w <= 391, 'no horizontal page overflow at 390 px (' + w + ')'); await p.screenshot({ path: path.join(tmp, 'phone.png'), fullPage: true });
  ok(errs.length === 0, 'no console errors' + (errs.length ? ': ' + errs.join(' | ') : ''));
  console.log('screens in', tmp); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' PASSED'); await b.close(); process.exit(fails ? 1 : 0);
})();
