// Playwright (Chromium) test for HonestyBox. usage: node d20261203_honestybox.test.js <path-to-html>
const { chromium } = require('playwright'); const fs = require('fs'); const os = require('os'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
const ok = (c, m) => { n++; if (!c) { fails++; console.log('FAIL', m); } else console.log('ok  ', m); };
const near = (a, b, t = 0.01) => Math.abs(a - b) <= t;
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ acceptDownloads: true, viewport: { width: 1100, height: 900 } }); const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); p.on('dialog', d => d.accept());
  const U = 'file://' + file + '?today=2026-12-06'; const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'hb-'));
  await p.goto(U); await p.evaluate(() => localStorage.clear()); await p.goto(U);
  ok(await p.locator('#p-body tr').count() === 0 && (await p.textContent('#k-visits')) === '0', 'starts empty');
  ok((await p.inputValue('#v-date')) === '2026-12-06', 'visit date defaults to today');
  // pure calc cases
  const c = (l, cash, f) => p.evaluate(([l, cash, f]) => window.__hb.calc(l, cash, f), [l, cash, f]);
  let r = await c([{ name: 'Eggs', price: 5, out: 20, left: 8 }], 70, 0); ok(r.expected === 60 && r.actual === 70 && r.variance === 10 && near(r.pct, 16.6667, 0.001), 'calc: over by 10 on 60 expected');
  r = await c([{ name: 'Eggs', price: 5, out: 20, left: 8 }], 55, 0); ok(r.variance === -5 && near(r.pct, -8.3333, 0.001), 'calc: short by 5');
  r = await c([{ name: 'Eggs', price: 5, out: 20, left: 8 }], 70, 10); ok(r.actual === 60 && r.variance === 0 && r.pct === 0, 'calc: float is not takings');
  r = await c([{ name: 'A', price: 0.33, out: 10, left: 0 }, { name: 'B', price: 1.1, out: 3, left: 1 }], 5.5, 0); ok(r.expected === 5.5 && r.variance === 0, 'calc: rounding (3.30 + 2.20 = 5.50)');
  r = await c([{ name: 'Eggs', price: 5, out: 5, left: 5 }], 0, 0); ok(r.expected === 0 && r.variance === 0 && r.pct === null, 'calc: nothing sold gives n/a percent, no divide by zero');
  r = await c([{ name: 'Eggs', price: 5, out: 5, left: 6 }], 10, 0); ok(r.error && r.error.includes('cannot be more'), 'calc: left more than out is an error');
  r = await c([{ name: 'Eggs', price: 5, out: 5, left: 1 }], -3, 0); ok(!!r.error, 'calc: negative cash is an error');
  r = await c([{ name: 'Eggs', price: 5, out: 5, left: 1 }], '', 0); ok(!!r.error, 'calc: blank cash is an error');
  r = await c([{ name: 'Eggs', price: 5, out: 5, left: 'x' }], 10, 0); ok(!!r.error, 'calc: non-number stock is an error');
  const ws = d => p.evaluate(d => window.__hb.weekStart(d), d);
  ok((await ws('2026-11-23')) === '2026-11-23' && (await ws('2026-11-29')) === '2026-11-23' && (await ws('2026-11-30')) === '2026-11-30' && (await ws('2027-01-01')) === '2026-12-28' && (await ws('2028-03-01')) === '2028-02-28', 'week start (Monday) incl. year and leap boundaries');
  // sample stand
  await p.click('#btn-demo'); ok(await p.locator('#p-body tr').count() === 4 && (await p.textContent('#k-visits')) === '4', 'sample stand: 4 products, 4 visits');
  let s = await p.evaluate(() => window.__hb.summary());
  ok(s.expected === 464 && s.actual === 435 && s.variance === -29 && near(s.pct, -6.25, 0.001), 'summary totals: expected 464, found 435, short 29 (-6.25%)');
  ok(near(s.avg, (0 - 5.3097 - 16.3934 - 2.5862) / 4, 0.01), 'average visit % is the mean of visit percentages (' + s.avg.toFixed(3) + ')');
  ok(s.flagged === 2, 'two visits flagged above the 5% alert'); ok((await p.textContent('#k-flag')) === '2' && (await p.textContent('#k-var')) === '-$29.00' && (await p.textContent('#k-pct')) === '-6.3%', 'dashboard tiles show -$29.00, -6.3%, 2 flagged');
  ok(s.weeks.length === 2 && s.weeks[0].w === '2026-11-23' && s.weeks[0].n === 2 && s.weeks[0].e === 226 && s.weeks[0].v === -6 && s.weeks[1].w === '2026-11-30' && s.weeks[1].v === -23, 'weekly totals: 2 weeks, -6 and -23');
  ok((await p.locator('#w-body tr').count()) === 2 && (await p.textContent('#w-body tr:first-child td:first-child')) === '2026-11-30', 'weekly table newest first');
  ok(await p.locator('#vl-body tr.flag').count() === 2, 'flagged rows highlighted');
  // new visit through the UI
  await p.fill('#v-date', '2026-12-06');
  const first = p.locator('#v-body tr').nth(0); await first.locator('[data-k=out]').fill('20'); await first.locator('[data-k=left]').fill('8');
  ok((await first.locator('[data-sold]').textContent()) === '12' && (await first.locator('[data-exp]').textContent()) === '$60.00', 'row preview: 12 sold, $60.00');
  await p.fill('#v-cash', '80'); ok((await p.textContent('#v-preview')).includes('Expected $60.00') && (await p.textContent('#v-preview')).includes('Over $10.00'), 'preview: float 10 -> found 70 -> over 10');
  await p.fill('#v-note', '=HYPERLINK("x")'); await p.click('#btn-save');
  ok((await p.textContent('#k-visits')) === '5' && (await p.textContent('#msg')).includes('Visit saved'), 'visit saved');
  s = await p.evaluate(() => window.__hb.summary()); ok(s.expected === 524 && s.actual === 505 && s.variance === -19, 'totals updated: 524 / 505 / -19');
  // bad visits
  await first.locator('[data-k=out]').fill('5'); await first.locator('[data-k=left]').fill('9'); await p.fill('#v-cash', '5'); await p.click('#btn-save');
  ok((await p.textContent('#msg')).includes('cannot be more') && (await p.textContent('#k-visits')) === '5', 'left > out is refused, nothing saved');
  await first.locator('[data-k=left]').fill('1'); await p.fill('#v-cash', ''); await p.click('#btn-save'); ok((await p.textContent('#msg')).includes('cash') && (await p.textContent('#k-visits')) === '5', 'blank cash refused');
  await p.fill('#v-date', ''); await p.fill('#v-cash', '20'); await p.click('#btn-save'); ok((await p.textContent('#msg')).includes('date') && (await p.textContent('#k-visits')) === '5', 'missing date refused');
  // csv
  const [dl] = await Promise.all([p.waitForEvent('download'), p.click('#btn-csv')]); const cp = path.join(tmp, 'v.csv'); await dl.saveAs(cp); const csv = fs.readFileSync(cp, 'utf8').split('\r\n');
  ok(csv[0] === 'date,expected,cash_counted,float,cash_found,over_short,over_short_pct,note' && csv.length === 7, 'csv: header and 5 rows');
  ok(csv[1].startsWith('2026-11-23,113.00,123.00,10.00,113.00,0.00,0.00'), 'csv: first visit row'); ok(csv[5].includes("\"'=HYPERLINK(\"\"x\"\")\""), 'csv: formula-looking note is neutralised and quoted');
  // delete a visit
  await p.locator('#vl-body tr').nth(0).locator('button').click(); ok((await p.textContent('#k-visits')) === '4', 'delete a visit');
  // persistence
  await p.goto(U); ok((await p.textContent('#k-visits')) === '4' && await p.locator('#p-body tr').count() === 4, 'data persists after reload');
  // product edit does not change old visits
  await p.locator('#p-body tr').nth(0).locator('[data-f=price]').fill('9'); s = await p.evaluate(() => window.__hb.summary()); ok(s.expected === 464, 'changing a price leaves saved visits unchanged');
  // escaping
  await p.click('#btn-addprod'); await p.locator('#p-body tr').nth(4).locator('[data-f=name]').fill('<img src=x onerror=alert(1)>'); ok(!(await p.innerHTML('#v-body')).includes('<img'), 'product names are escaped in the visit form');
  // backup / restore
  const snap = await p.evaluate(() => window.__hb.state()); const [d2] = await Promise.all([p.waitForEvent('download'), p.click('#btn-export')]); const bp = path.join(tmp, 'b.json'); await d2.saveAs(bp);
  await p.click('#btn-clear'); ok((await p.textContent('#k-visits')) === '0', 'delete all visits'); await p.setInputFiles('#f-import', bp); await p.waitForTimeout(300);
  ok(JSON.stringify(await p.evaluate(() => window.__hb.state())) === JSON.stringify(snap), 'backup then restore round trip');
  fs.writeFileSync(path.join(tmp, 'bad.json'), '{"products":[1],"visits":[]}'); await p.setInputFiles('#f-import', path.join(tmp, 'bad.json')); await p.waitForTimeout(300);
  ok((await p.textContent('#msg')).includes('not a HonestyBox') && JSON.stringify(await p.evaluate(() => window.__hb.state())) === JSON.stringify(snap), 'bad backup file refused, data unchanged');
  // phone width
  await p.setViewportSize({ width: 390, height: 800 }); const w = await p.evaluate(() => document.documentElement.scrollWidth); ok(w <= 391, 'no horizontal page overflow at 390 px (' + w + ')');
  await p.screenshot({ path: path.join(tmp, 'phone.png'), fullPage: true });
  ok(errs.length === 0, 'no console errors' + (errs.length ? ': ' + errs.join(' | ') : ''));
  console.log('screens in', tmp); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' PASSED'); await b.close(); process.exit(fails ? 1 : 0);
})();
