// Playwright (Chromium) test for StackCost. usage: node d20261205_stackcost.test.js <path-to-html>
const { chromium } = require('playwright'); const fs = require('fs'); const os = require('os'); const path = require('path'); const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
const ok = (c, m) => { n++; if (!c) { fails++; console.log('FAIL', m); } else console.log('ok  ', m); };
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ acceptDownloads: true }); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); p.on('dialog', d => d.accept());
  const url = 'file://' + file; await p.goto(url); await p.evaluate(() => localStorage.clear()); await p.goto(url);
  const cell = async (tool, col) => (await p.locator('#t-res tbody tr', { hasText: tool }).first().locator('td').nth(col).textContent()).trim();
  ok(await p.locator('#t-tools tbody tr').count() === 5 && await p.locator('#t-scn tbody tr').count() === 3, '5 seeded tools and 3 scenarios');
  // Scenario 1: 2 editors, 5 members, 800 ops. Airtable Team annual 20/editor = 40; Notion 10/member = 50; Make 800 ops tier 1 = 0
  ok(await cell('Airtable Team', 1) === '$40.00', 'Airtable bills editors only: 2 x 20 = 40.00 -> ' + await cell('Airtable Team', 1));
  ok(await cell('Notion Plus', 1) === '$50.00', 'Notion bills every member: 5 x 10 = 50.00');
  ok(await cell('Make', 1) === '$0.00', 'Make at 800 ops falls in the free 1,000-op tier: 0.00');
  ok((await cell('Monthly total', 1)) === '$90.00', 'monthly total 90.00 -> ' + await cell('Monthly total', 1)); ok((await cell('Annual total', 1)) === '$1080.00', 'annual total 1080.00');
  // Scenario 2: 4 editors, 12 members, 5000 ops -> airtable 80, notion 120, make tier 2 has no price
  ok(await cell('Airtable Team', 2) === '$80.00' && await cell('Notion Plus', 2) === '$120.00', 'scenario 2 seats: 80.00 and 120.00');
  ok((await cell('Make', 2)).includes('enter price') , 'Make at 5,000 ops: tier price missing -> "enter price"');
  ok((await cell('Monthly total', 2)).includes('1 tool not priced') && (await cell('Monthly total', 2)).startsWith('$200.00'), 'total flags the unpriced tool: ' + await cell('Monthly total', 2));
  ok((await p.textContent('#note')).includes('too low'), 'warning that totals are too low');
  // enter Make tier price
  await p.locator('#t-tools tbody tr').nth(3).locator('textarea[data-k=tiers]').fill('1000, 0\n10000, 29\n40000, 99'); ok(await cell('Make', 2) === '$29.00' && await cell('Make', 3) === '$99.00', 'with tier prices: 5000 ops = 29, 25000 ops = 99 (scenario 3)');
  ok((await cell('Monthly total', 2)) === '$229.00' && (await p.textContent('#note')) === '', 'complete total 229.00, warning gone');
  // above last tier
  await p.locator('#t-scn tbody tr').nth(2).locator('input[data-sk=ops]').fill('90000'); ok((await cell('Make', 3)).includes('above the last tier'), 'ops above the last tier is flagged'); await p.locator('#t-scn tbody tr').nth(2).locator('input[data-sk=ops]').fill('25000');
  // boundary: exactly 1000 ops is still in tier 1
  await p.locator('#t-scn tbody tr').nth(0).locator('input[data-sk=ops]').fill('1000'); ok(await cell('Make', 1) === '$0.00', 'exactly 1,000 ops stays in the first tier'); await p.locator('#t-scn tbody tr').nth(0).locator('input[data-sk=ops]').fill('1001'); ok(!(await cell('Make', 1)).startsWith('$0.00'), '1,001 ops moves to the next tier'); await p.locator('#t-scn tbody tr').nth(0).locator('input[data-sk=ops]').fill('800');
  // monthly billing
  await p.selectOption('#s-billing', 'monthly'); ok(await cell('Airtable Team', 1) === '$48.00' && await cell('Notion Plus', 1) === '$60.00', 'monthly billing prices: 2 x 24 = 48, 5 x 12 = 60'); await p.selectOption('#s-billing', 'annual');
  // add Airtable Business
  await p.locator('#t-tools tbody tr').nth(1).locator('input[data-k=on]').check(); ok(await cell('Airtable Business', 1) === '$90.00', 'Airtable Business 2 x 45 = 90');
  await p.locator('#t-tools tbody tr').nth(1).locator('input[data-k=on]').uncheck();
  // flat tool + blank price
  await p.click('#b-add'); const last = p.locator('#t-tools tbody tr').last(); await last.locator('input[data-k=n]').fill('Hosting'); await last.locator('select[data-k=by]').selectOption('flat'); ok((await cell('Hosting', 1)).includes('enter price'), 'flat tool with no price shows enter price');
  await p.locator('#t-tools tbody tr').last().locator('input[data-k=pa]').fill('25'); ok(await cell('Hosting', 1) === '$25.00', 'flat tool uses its price once entered');
  await p.locator('#t-tools tbody tr').last().locator('button[data-rm]').click(); ok(await p.locator('#t-tools tbody tr').count() === 5, 'remove tool');
  // zero seats
  await p.locator('#t-scn tbody tr').nth(0).locator('input[data-sk=ed]').fill('0'); ok(await cell('Airtable Team', 1) === '$0.00', 'zero editors = 0.00');
  await p.locator('#t-scn tbody tr').nth(0).locator('input[data-sk=ed]').fill('2');
  // none ticked
  for (const c of await p.locator('#t-tools input[data-k=on]').all()) await c.uncheck(); ok((await p.textContent('#t-res tbody')).includes('Tick at least one tool'), 'message when no tool is ticked'); for (const i of [0, 2, 3]) await p.locator('#t-tools tbody tr').nth(i).locator('input[data-k=on]').check();
  // currency + escaping + persistence
  await p.fill('#s-cur', '€'); ok((await cell('Airtable Team', 1)).startsWith('€'), 'currency symbol'); await p.fill('#s-cur', '$');
  await p.locator('#t-tools tbody tr').nth(0).locator('input[data-k=n]').fill('<img src=x onerror="window.__x=1">'); await p.fill('#s-client', 'Acme'); await p.reload(); ok(await p.evaluate(() => window.__x) === undefined && await p.inputValue('#s-client') === 'Acme', 'tool names escaped and inputs persist after reload');
  await p.locator('#t-tools tbody tr').nth(0).locator('input[data-k=n]').fill('Airtable Team');
  // print
  await p.evaluate(() => { window.print = () => { window.__pr = true; }; }); await p.click('#b-print'); const pa = await p.textContent('#printarea'); ok(await p.evaluate(() => window.__pr === true) && pa.includes('Monthly total') && pa.includes('Annual total') && pa.includes('Vendor prices change'), 'print area has totals and the verify-prices note');
  await p.emulateMedia({ media: 'print' }); ok(await p.locator('#printarea').isVisible() && await p.locator('main').isHidden(), '@media print shows only the estimate'); await p.emulateMedia({ media: 'screen' });
  // export/import
  const [dl] = await Promise.all([p.waitForEvent('download'), p.click('#b-export')]); const tmp = path.join(os.tmpdir(), 'sc.json'); await dl.saveAs(tmp); const ex = JSON.parse(fs.readFileSync(tmp, 'utf8')); ok(ex.tools.length === 5 && ex.scn.length === 3, 'export JSON');
  await p.evaluate(() => localStorage.clear()); await p.goto(url); await p.setInputFiles('#f-import', tmp); await p.waitForTimeout(300); ok(await p.inputValue('#s-client') === 'Acme', 'import restores'); fs.writeFileSync(tmp, '[1]'); await p.setInputFiles('#f-import', tmp); await p.waitForTimeout(200); ok(await p.inputValue('#s-client') === 'Acme', 'bad file rejected');
  await p.click('#b-reset'); ok(await p.inputValue('#s-client') === '', 'reset');
  ok(errs.length === 0, 'no console errors ' + errs.join('|'));
  await p.setViewportSize({ width: 390, height: 800 }); ok(await p.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1), 'no page-level horizontal overflow at 390 px');
  await b.close(); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' CHECKS PASSED'); process.exit(fails ? 1 : 0);
})();
