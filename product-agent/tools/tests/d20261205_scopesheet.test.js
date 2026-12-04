// Playwright (Chromium) test for ScopeSheet. usage: node d20261205_scopesheet.test.js <path-to-html>
const { chromium } = require('playwright'); const fs = require('fs'); const os = require('os'); const path = require('path'); const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
const ok = (c, m) => { n++; if (!c) { fails++; console.log('FAIL', m); } else console.log('ok  ', m); };
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ acceptDownloads: true }); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); p.on('dialog', d => d.accept());
  const url = 'file://' + file; await p.goto(url); await p.evaluate(() => localStorage.clear()); await p.goto(url);
  const res = async (label) => { const r = p.locator('#t-res tbody tr', { hasText: label }).first(); return (await r.locator('td').nth(1).textContent()).trim(); };
  ok(await p.locator('#t-feat tbody tr').count() === 12, '12 default features');
  // untick all, then set up a known quote
  for (const c of await p.locator('#t-feat input[data-k=on]').all()) await c.uncheck(); ok((await p.textContent('#err')).includes('Tick at least one'), 'error when nothing is ticked');
  await p.fill('#s-rate', '100'); await p.fill('#s-cont', '10'); await p.fill('#s-disc', '500'); await p.fill('#s-maint', '15'); await p.selectOption('#s-basis', 'mid');
  // Dashboard row (index 3): 8-14 standard x1.25 -> set to complexity simple for round numbers
  await p.locator('#t-feat select[data-i="3"]').selectOption('simple'); await p.locator('#t-feat input[data-i="3"][data-k=on]').check();
  // Email (index 4): 3-5 simple -> complex, qty 2
  await p.locator('#t-feat select[data-i="4"]').selectOption('complex'); await p.locator('#t-feat input[data-i="4"][data-k=q]').fill('2'); await p.locator('#t-feat input[data-i="4"][data-k=on]').check();
  // Dashboard hours 10-14 for a round number
  await p.locator('#t-feat input[data-i="3"][data-k=lo]').fill('10');
  ok((await p.locator('#lh-3').textContent()) === '10 - 14' && (await p.locator('#lh-4').textContent()) === '9.6 - 16', 'line hours: 10-14 and 3-5 x1.6 x2 = 9.6-16');
  ok(await res('Total hours') === '19.6 - 30', 'total hours 19.6 - 30 -> ' + await res('Total hours'));
  ok(await res('Build price, low end') === '$2156.00' && await res('Build price, high end') === '$3300.00' && await res('Build price, midpoint') === '$2728.00', 'prices 2156 / 3300 / 2728 with 10% contingency');
  ok(await res('QUOTED BUILD PRICE') === '$2728.00', 'quoted at midpoint 2728');
  ok(await res('Build price still to pay') === '$2228.00', 'discovery credit 500 leaves 2228');
  ok((await res('Annual maintenance')).startsWith('$409.20 per year / $34.10'), 'maintenance 15% of 2728 = 409.20/yr, 34.10/mo -> ' + await res('Annual maintenance'));
  const ms = async i => (await p.locator('#t-ms tbody tr').nth(i).locator('td').nth(2).textContent()).trim(); ok(await ms(0) === '$668.40' && await ms(1) === '$891.20' && await ms(2) === '$668.40', 'milestones 30/40/30 of 2228 = 668.40 / 891.20 / 668.40');
  await p.selectOption('#s-basis', 'low'); ok(await res('QUOTED BUILD PRICE') === '$2156.00', 'basis low'); await p.selectOption('#s-basis', 'high'); ok(await res('QUOTED BUILD PRICE') === '$3300.00', 'basis high'); await p.selectOption('#s-basis', 'mid');
  await p.uncheck('#s-credit'); ok(await res('Build price still to pay') === '$2728.00' && await ms(0) === '$818.40', 'no credit: full 2728, deposit 818.40'); await p.check('#s-credit');
  // milestone sum
  await p.locator('#t-ms input[data-mk=p]').nth(2).fill('20'); ok((await p.textContent('#ms-err')).includes('90%'), 'milestones not adding to 100 are flagged'); await p.locator('#t-ms input[data-mk=p]').nth(2).fill('30'); ok((await p.textContent('#ms-err')) === '', 'flag clears at 100');
  // validation hi<lo
  await p.locator('#t-feat input[data-i="3"][data-k=hi]').fill('5'); ok((await p.textContent('#err')).includes('below'), 'hours high below low flagged'); await p.locator('#t-feat input[data-i="3"][data-k=hi]').fill('14');
  // multiplier edit
  await p.locator('#mults input[data-mu=complex]').fill('2'); ok(await res('Total hours') === '22 - 34', 'complex multiplier 2.0: email = 12-20, total 22-34 -> ' + await res('Total hours')); await p.locator('#mults input[data-mu=complex]').fill('1.6');
  // contingency 0, discovery bigger than price
  await p.fill('#s-cont', '0'); await p.fill('#s-disc', '99999'); ok(await res('Build price still to pay') === '$0.00', 'credit cannot exceed the quoted price'); await p.fill('#s-disc', '500'); await p.fill('#s-cont', '10');
  // add / remove feature
  await p.click('#b-addfeat'); ok(await p.locator('#t-feat tbody tr').count() === 13, 'add feature'); await p.locator('#t-feat button[data-rm]').last().click(); ok(await p.locator('#t-feat tbody tr').count() === 12, 'remove feature');
  // persistence
  await p.fill('#p-client', 'Acme <b>Ltd</b>'); await p.reload(); ok(await p.inputValue('#p-client') === 'Acme <b>Ltd</b>' && await res('QUOTED BUILD PRICE') === '$2728.00', 'inputs and quote persist after reload');
  // print quote
  await p.evaluate(() => { window.print = () => { window.__pr = true; }; }); await p.fill('#p-project', 'Portal'); await p.fill('#p-by', 'Sam'); await p.click('#b-print'); ok(await p.evaluate(() => window.__pr === true), 'print triggered');
  const q = await p.textContent('#quote'); ok(q.includes('Dashboard / reporting') && q.includes('$2728.00') && q.includes('$668.40') && q.includes('Assumptions') && q.includes('Exclusions') && q.includes('not a contract'), 'quote page has features, price, milestones, assumptions, exclusions, disclaimer');
  ok(await p.locator('#quote b').count() === 0, 'client name is escaped in the quote (no injected tags)');
  await p.emulateMedia({ media: 'print' }); ok(await p.locator('#quote').isVisible() && await p.locator('main').isHidden(), '@media print shows only the quote'); await p.emulateMedia({ media: 'screen' });
  // export / import
  const [dl] = await Promise.all([p.waitForEvent('download'), p.click('#b-export')]); const tmp = path.join(os.tmpdir(), 'ss.json'); await dl.saveAs(tmp); const ex = JSON.parse(fs.readFileSync(tmp, 'utf8')); ok(ex.s.rate === 100 && ex.feats.length === 12 && ex.p.project === 'Portal', 'export JSON content');
  await p.evaluate(() => localStorage.clear()); await p.goto(url); ok(await p.inputValue('#s-rate') === '90', 'defaults after clearing'); await p.setInputFiles('#f-import', tmp); await p.waitForTimeout(300); ok(await p.inputValue('#s-rate') === '100' && await res('QUOTED BUILD PRICE') === '$2728.00', 'import restores and recalculates');
  fs.writeFileSync(tmp, '{"a":1}'); await p.setInputFiles('#f-import', tmp); await p.waitForTimeout(200); ok(await p.inputValue('#s-rate') === '100', 'bad import rejected');
  await p.click('#b-reset'); ok(await p.inputValue('#s-rate') === '90', 'reset to defaults');
  ok(errs.length === 0, 'no console errors ' + errs.join('|'));
  await p.setViewportSize({ width: 390, height: 800 }); ok(await p.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1), 'no page-level horizontal overflow at 390 px');
  await b.close(); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' CHECKS PASSED'); process.exit(fails ? 1 : 0);
})();
