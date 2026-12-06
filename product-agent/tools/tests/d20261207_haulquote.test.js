// Playwright (Chromium) test for HaulQuote. usage: node d20261207_haulquote.test.js <path-to-html>
const { chromium } = require('playwright'); const fs = require('fs'); const os = require('os'); const path = require('path'); const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
const ok = (c, m) => { n++; if (!c) { fails++; console.log('FAIL', m); } else console.log('ok  ', m); };
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ acceptDownloads: true }); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); p.on('dialog', d => d.accept());
  const url = 'file://' + file; await p.goto(url); await p.evaluate(() => localStorage.clear()); await p.goto(url);
  const set = (id, v) => p.fill('#' + id, String(v));
  const cell = async (label) => (await p.locator('#t-cost tbody tr', { hasText: label }).first().locator('td').nth(1).textContent()).trim();
  // defaults: cap 15, half truck = 7.5 yd, crew 2, rate 25, hours 2 -> labor 100; miles 20 x 0.9 = 18; dump per ton: 7.5 x 0.2 x 80 = 120; cost 238; margin 40% -> 396.67
  ok(await cell('Labor') === '$100.00' && await cell('Fuel') === '$18.00' && await cell('Dump fee') === '$120.00', 'default job: labor 100, fuel 18, dump 120');
  ok(await cell('Total cost') === '$238.00' && await cell('Price at 40%') === '$396.67', 'cost 238.00, price 238/0.6 = 396.67');
  ok((await p.textContent('#quote')) === '$396.67' && await cell('Profit on this quote') === '$158.67' && await cell('Margin on this quote') === '40%', 'quote 396.67, profit 158.67, margin 40%');
  // surcharges
  await p.locator('#sur input[data-i="0"]').check(); ok((await p.textContent('#quote')) === '$436.67' && await cell('Surcharge') === '$40.00', 'stairs surcharge 40 added: quote 436.67');
  ok(await cell('Profit on this quote') === '$198.67' && await cell('Margin on this quote') === '45.5%', 'profit 198.67, margin 45.5% (surcharge raises margin)'); await p.locator('#sur input[data-i="0"]').uncheck();
  // dump per load
  await p.selectOption('#s-dmode', 'load'); await set('s-dfee', 150); ok(await cell('Dump fee') === '$75.00', 'per-load dump fee 150 x half truck = 75.00'); ok((await p.textContent('#quote')) === '$321.67', 'quote 193/0.6 = 321.67'); ok(await p.locator('#w-tpy').isHidden(), 'tons per cubic yard hidden for per-load fees');
  await p.selectOption('#s-dmode', 'ton'); await set('s-dfee', 80);
  // fractions
  await p.selectOption('#j-frac', '1'); ok(await cell('Dump fee') === '$240.00', 'full truck: 15 x 0.2 x 80 = 240'); await p.selectOption('#j-frac', '0.125');
  // minimum load: 60 cu ft = 2.2222 yd; 1/8 of 15 = 1.875 < 2.222 -> priced as 2.22 -> dump 2.2222 x 0.2 x 80 = 35.56
  ok(await cell('Dump fee') === '$35.56', 'below minimum: dump priced on 2.22 yd = 35.56 -> ' + await cell('Dump fee')); ok((await p.textContent('#msgs')).includes('below your minimum load'), 'minimum-load notice shown');
  await set('s-min', 0); ok(await cell('Dump fee') === '$30.00', 'minimum 0: dump on the real 1.875 yd = 30.00'); await set('s-min', 60); await p.selectOption('#j-frac', '0.5');
  // cubic yards mode
  await p.selectOption('#j-mode', 'cuyd'); await set('j-cuyd', 10); ok(await cell('Dump fee') === '$160.00' && await p.locator('#w-frac').isHidden(), 'cubic yards mode: 10 yd -> dump 160.00');
  await set('j-cuyd', 20); ok((await p.textContent('#msgs')).includes('bigger than one truck'), 'warning when load exceeds the truck'); await set('j-cuyd', 0); ok((await p.textContent('#msgs')).includes('Enter the load size') && (await p.textContent('#quote')) === '-', 'no load size: error and no quote'); await p.selectOption('#j-mode', 'frac');
  // margin edge
  await set('s-margin', 100); ok((await p.textContent('#msgs')).includes('between 0 and 95') && (await p.textContent('#quote')) === '-', 'margin 100% rejected'); await set('s-margin', 0); ok((await p.textContent('#quote')) === '$238.00', '0% margin: price = cost'); await set('s-margin', 40);
  // surcharge editing/removal keeps selection consistent
  await p.locator('#sur input[data-i="1"]').check(); await p.locator('#t-sur input[data-i="1"][data-k=a]').fill('100'); ok(await cell('Surcharge') === '$100.00', 'editing a ticked surcharge amount updates the quote');
  await p.locator('#t-sur button[data-rm]').first().click(); ok(await p.locator('#sur input').count() === 2 && await p.locator('#sur input:checked').count() === 1 && await cell('Surcharge') === '$100.00', 'removing the first surcharge keeps the ticked one ticked');
  await p.click('#b-addsur'); ok(await p.locator('#sur input').count() === 3, 'add surcharge'); await p.locator('#sur input:checked').uncheck();
  // currency, persistence, escaping
  await set('s-cur', '€'); ok((await p.textContent('#quote')).startsWith('€'), 'currency symbol'); await set('s-cur', '$'); await set('j-cust', '<img src=x onerror="window.__x=1">'); await set('s-crew', 3); await p.reload(); ok(await p.inputValue('#s-crew') === '3' && await p.evaluate(() => window.__x) === undefined, 'settings persist, customer text escaped'); await set('s-crew', 2); await set('j-cust', 'Mrs Lee');
  // print
  await p.evaluate(() => { window.print = () => { window.__pr = true; }; }); await p.click('#b-print'); const pr = await p.textContent('#print'); ok(await p.evaluate(() => window.__pr === true) && pr.includes('Mrs Lee') && pr.includes('$396.67') && pr.includes('Total estimate') && !pr.includes('Total cost') && !pr.includes('margin'), 'print page shows the customer price without cost or margin');
  await p.emulateMedia({ media: 'print' }); ok(await p.locator('#print').isVisible() && await p.locator('main').isHidden(), '@media print shows only the quote'); await p.emulateMedia({ media: 'screen' });
  // export/import/reset
  const [dl] = await Promise.all([p.waitForEvent('download'), p.click('#b-export')]); const tmp = path.join(os.tmpdir(), 'hq.json'); await dl.saveAs(tmp); const ex = JSON.parse(fs.readFileSync(tmp, 'utf8')); ok(ex.s.cap === 15 && ex.sur.length === 3, 'export JSON');
  await set('s-cap', 20); await p.setInputFiles('#f-import', tmp); await p.waitForTimeout(300); ok(await p.inputValue('#s-cap') === '15', 'import restores settings'); fs.writeFileSync(tmp, '{"x":1}'); await p.setInputFiles('#f-import', tmp); await p.waitForTimeout(200); ok(await p.inputValue('#s-cap') === '15', 'bad file rejected');
  await set('s-rate', 99); await p.click('#b-reset'); ok(await p.inputValue('#s-rate') === '25', 'reset to defaults');
  ok(errs.length === 0, 'no console errors ' + errs.join('|'));
  await p.setViewportSize({ width: 390, height: 800 }); ok(await p.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1), 'no page-level horizontal overflow at 390 px');
  await b.close(); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' CHECKS PASSED'); process.exit(fails ? 1 : 0);
})();
