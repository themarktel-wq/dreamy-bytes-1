// Playwright (Chromium) test for SourceRun. usage: node d20261204_sourcerun.test.js <path-to-html>
const { chromium } = require('playwright'); const fs = require('fs'); const os = require('os'); const path = require('path'); const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
const ok = (c, m) => { n++; if (!c) { fails++; console.log('FAIL', m); } else console.log('ok  ', m); };
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ acceptDownloads: true }); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); p.on('dialog', d => d.accept());
  const url = 'file://' + file; await p.goto(url); await p.evaluate(() => localStorage.clear()); await p.goto(url);
  async function stop(i, s) { const r = p.locator('#stops .stop').nth(i); await r.locator('.x-store').fill(s[0]); await r.locator('.x-spend').fill(String(s[1])); await r.locator('.x-bought').fill(String(s[2])); await r.locator('.x-sell').fill(String(s[3])); await r.locator('.x-rev').fill(String(s[4])); }
  async function trip(date, miles, stops) { await p.fill('#t-date', date); await p.fill('#t-miles', String(miles)); for (let i = 0; i < stops.length; i++) { if (i > 0) await p.click('#b-addstop'); await stop(i, stops[i]); } await p.click('#b-save'); }
  const rowOf = async (tbl, name) => (await p.locator(tbl + ' tbody tr', { hasText: name }).first().locator('td').allTextContents()).map(s => s.trim());
  ok(await p.locator('#t-trips tbody tr').count() === 1 && (await p.textContent('#t-trips')).includes('No trips'), 'starts empty');
  await p.fill('#s-rate', '0.5');
  await trip('2026-11-03', 40, [['Goodwill North', 30, 10, 8, 120], ['Estate sale', 20, 3, 3, 30]]);
  await trip('2026-11-10', 25, [['Goodwill North', 15, 5, 4, 40]]);
  await trip('2026-12-02', 10, [['Thrift Hub', 25, 9, 6, 0]]);
  let r = await rowOf('#t-store', 'Goodwill'); ok(r[1] === '2' && r[2] === '$45.00' && r[3] === '15' && r[4] === '12' && r[5] === '$3.75' && r[6] === '$160.00' && r[7] === '$13.33', 'Goodwill: 2 visits, spend 45, 15/12 items, 3.75 cost per sellable, revenue 160, 13.33 per sellable -> ' + r.slice(1, 8));
  ok(r[8] === '45' && r[9] === '$22.50' && r[10] === '$92.50' && r[11].includes('earns'), 'Goodwill: 45 miles share, driving 22.50, net 92.50, earns its drive -> ' + r.slice(8));
  r = await rowOf('#t-store', 'Estate'); ok(r[5] === '$6.67' && r[7] === '$10.00' && r[10] === '$0.00' && r[11].includes('break-even'), 'Estate sale: 6.67 cost per sellable, 10.00 revenue per sellable, net 0.00, break-even -> ' + r.slice(5, 12));
  r = await rowOf('#t-store', 'Thrift Hub'); ok(r[11].includes('waiting for revenue') && r[7] === '-', 'store with no revenue: waiting for revenue');
  r = await rowOf('#t-month', '2026-11'); ok(r[1] === '2' && r[2] === '65' && r[3] === '$65.00' && r[4] === '18' && r[5] === '15' && r[6] === '$190.00' && r[7] === '$32.50' && r[8] === '$92.50', 'November totals -> ' + r.slice(1));
  r = await rowOf('#t-month', '2026-12'); ok(r[1] === '1' && r[8] === '-$30.00', 'December: net -30.00 (spend 25 + driving 5, no revenue yet) -> ' + r.slice(1));
  // edit: add revenue to Thrift Hub
  await p.locator('#t-trips tbody tr', { hasText: 'Thrift Hub' }).locator('button[data-edit]').click(); ok((await p.textContent('#f-title')) === 'Edit trip', 'edit mode'); await p.locator('#stops .x-rev').first().fill('75'); await p.click('#b-save');
  r = await rowOf('#t-store', 'Thrift Hub'); ok(r[6] === '$75.00' && r[10] === '$45.00' && r[11].includes('earns'), 'after editing revenue: net 75-25-5 = 45 -> ' + r.slice(6, 12)); ok(await p.locator('#t-trips tbody tr').count() === 3, 'edit does not duplicate the trip');
  // no rate
  await p.fill('#s-rate', ''); r = await rowOf('#t-store', 'Goodwill'); ok(r[9] === '$0.00' && r[10] === '$115.00', 'blank mileage rate = driving cost ignored (net 115.00)'); await p.fill('#s-rate', '0.5');
  // validation
  await p.fill('#t-date', '2026-12-05'); await p.locator('#stops .x-store').first().fill(''); await p.click('#b-save'); ok((await p.textContent('#t-err')).includes('store name'), 'store name required');
  await p.locator('#stops .x-store').first().fill('X'); await p.locator('#stops .x-bought').first().fill('2'); await p.locator('#stops .x-sell').first().fill('5'); await p.click('#b-save'); ok((await p.textContent('#t-err')).includes('Sellable'), 'sellable cannot exceed bought'); await p.click('#b-cancel').catch(() => {}); await p.reload();
  ok(await p.locator('#t-trips tbody tr').count() === 3 && await p.inputValue('#s-rate') === '0.5', 'data and rate persist after reload');
  // escaping
  await trip('2026-12-06', 5, [['<img src=x onerror="window.__x=1">', 5, 1, 1, 0]]); ok(await p.evaluate(() => window.__x) === undefined, 'store names are escaped');
  // csv
  const [d1] = await Promise.all([p.waitForEvent('download'), p.click('#b-csv')]); const tmp = path.join(os.tmpdir(), 'sr.csv'); await d1.saveAs(tmp); const csv = fs.readFileSync(tmp, 'utf8').split('\r\n');
  ok(csv.length === 1 + 5 && csv[0].startsWith('date,trip_miles') && csv[1].includes('Goodwill North'), 'CSV: header + one row per stop (5 stops)');
  await p.locator('#t-trips tbody tr', { hasText: 'img' }).locator('button[data-del]').click(); ok(await p.locator('#t-trips tbody tr').count() === 3, 'delete a trip');
  // json backup / restore
  const [d2] = await Promise.all([p.waitForEvent('download'), p.click('#b-json')]); const tj = path.join(os.tmpdir(), 'sr.json'); await d2.saveAs(tj); const bk = JSON.parse(fs.readFileSync(tj, 'utf8')); ok(bk.trips.length === 3 && bk.rate === '0.5', 'JSON backup content');
  await p.evaluate(() => localStorage.clear()); await p.goto(url); ok((await p.textContent('#t-trips')).includes('No trips'), 'cleared'); await p.setInputFiles('#f-imp', tj); await p.waitForTimeout(300);
  r = await rowOf('#t-store', 'Goodwill'); ok(await p.locator('#t-trips tbody tr').count() === 3 && r[10] === '$92.50', 'restore brings trips back and recomputes'); fs.writeFileSync(tj, '{"x":1}'); await p.setInputFiles('#f-imp', tj); await p.waitForTimeout(200); ok(await p.locator('#t-trips tbody tr').count() === 3, 'bad file rejected');
  await p.click('#b-demo'); ok(await p.locator('#t-trips tbody tr').count() === 6, 'demo adds 3 trips');
  ok(errs.length === 0, 'no console errors ' + errs.join('|'));
  await p.setViewportSize({ width: 390, height: 800 }); ok(await p.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1), 'no page-level horizontal overflow at 390 px');
  await b.close(); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' CHECKS PASSED'); process.exit(fails ? 1 : 0);
})();
