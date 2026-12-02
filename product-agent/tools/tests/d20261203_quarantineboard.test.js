// Playwright (Chromium) test for QuarantineBoard. usage: node d20261203_quarantineboard.test.js <path-to-html>
const { chromium } = require('playwright'); const fs = require('fs'); const os = require('os'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
const ok = (c, m) => { n++; if (!c) { fails++; console.log('FAIL', m); } else console.log('ok  ', m); };
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ acceptDownloads: true }); const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); p.on('dialog', d => d.accept());
  const url = 'file://' + file + '?today=2026-12-10';
  await p.goto(url); await p.evaluate(() => localStorage.clear()); await p.goto(url);
  ok(await p.locator('.bay').count() === 8, 'default 8 bays');
  await p.click('#btn-settings'); await p.fill('#s-bays', '4'); await p.fill('#s-days', '14'); await p.fill('#s-shop', 'Test Fish Shop'); await p.click('#s-save');
  ok(await p.locator('.bay').count() === 4, 'settings: 4 bays'); ok((await p.textContent('#shopname')).includes('Test Fish Shop'), 'shop name shown');
  await p.click('[data-act=add][data-bay="1"]'); await p.fill('#a-species', 'Neon tetra'); await p.fill('#a-qty', '30'); await p.fill('#a-date', '2026-12-03'); await p.fill('#a-supplier', 'Reef & Fin'); await p.click('#a-save');
  let c1 = p.locator('.bay[data-bay="1"]'); ok((await c1.textContent()).includes('7 days left'), 'bay 1 shows 7 days left (day 8 of 14)'); ok((await c1.textContent()).includes('Check due'), 'check due shown');
  await p.click('[data-act=check][data-bay="1"]'); await p.fill('#c-by', 'MK'); await p.click('#c-save');
  ok((await c1.textContent()).includes('Checked today') && (await c1.textContent()).includes('OK (MK)'), 'daily check ok recorded');
  await p.click('[data-act=check][data-bay="1"]'); await p.check('input[name=cstat][value=concern]'); await p.click('#c-save'); ok((await p.textContent('#c-err')).includes('Describe'), 'concern needs a note');
  await p.fill('#c-note', 'Clamped fins'); await p.click('#c-save'); ok((await c1.getAttribute('class')).includes('concern'), 'concern turns the card amber');
  ok(await p.evaluate(() => window.__qb.state().bays[1].checks.length) === 1, 'second check on same day replaces the first (1 check)');
  // release: checklist not ticked
  await p.click('[data-act=release][data-bay="1"]'); await p.click('#r-save'); ok((await p.textContent('#r-err')).includes('Tick every'), 'release blocked until checklist ticked');
  for (const x of await p.locator('.rchk').all()) await x.check(); await p.fill('#r-by', 'MK'); await p.click('#r-save'); ok((await p.textContent('#r-err')).includes('not over'), 'early release needs the early box');
  await p.check('#r-early'); await p.click('#r-save'); ok((await p.textContent('#r-err')).includes('reason'), 'early release needs a reason');
  await p.fill('#r-note', 'Customer pre-order, tested water'); await p.click('#r-save');
  ok(await p.locator('.bay[data-bay="1"].empty').count() === 1, 'bay empty after release'); ok((await p.textContent('#history tbody')).includes('EARLY: Customer pre-order'), 'history row with EARLY note');
  // ready bay (day 15), normal release
  await p.click('[data-act=add][data-bay="2"]'); await p.fill('#a-species', 'Clownfish'); await p.fill('#a-date', '2026-11-26'); await p.click('#a-save');
  ok((await p.locator('.bay[data-bay="2"]').getAttribute('class')).includes('ready'), 'bay at day 15 of 14 is ready');
  await p.click('[data-act=release][data-bay="2"]'); ok(await p.locator('#r-early-wrap').isHidden(), 'no early box when period is over');
  for (const x of await p.locator('.rchk').all()) await x.check(); await p.fill('#r-by', 'AB'); await p.click('#r-save'); ok((await p.textContent('#history tbody')).includes('Clownfish'), 'normal release logged');
  // overdue
  await p.click('[data-act=add][data-bay="3"]'); await p.fill('#a-species', 'Betta'); await p.fill('#a-date', '2026-11-20'); await p.click('#a-save'); ok((await p.locator('.bay[data-bay="3"]').getAttribute('class')).includes('overdue'), 'day 21 of 14 is overdue');
  // validation
  await p.click('[data-act=add][data-bay="4"]'); await p.fill('#a-species', ' '); await p.click('#a-save'); ok((await p.textContent('#a-err')).includes('species'), 'add validation'); await p.click('#a-cancel');
  // XSS
  await p.click('[data-act=add][data-bay="4"]'); await p.fill('#a-species', '<img src=x onerror="window.__x=1">'); await p.click('#a-save'); ok(await p.evaluate(() => window.__x) === undefined, 'species text is escaped (no HTML injection)');
  // reduce bays blocked
  await p.click('#btn-settings'); await p.fill('#s-bays', '2'); await p.click('#s-save'); ok((await p.textContent('#s-err')).includes('still holds'), 'cannot drop a bay that holds livestock'); await p.click('#s-cancel');
  // persistence
  await p.reload(); ok(await p.locator('.bay[data-bay="3"]').count() === 1 && (await p.textContent('.bay[data-bay="3"]')).includes('Betta'), 'state survives reload');
  // export / import round trip
  const [dl] = await Promise.all([p.waitForEvent('download'), p.click('#btn-export')]); const tmp = path.join(os.tmpdir(), 'qb-export.json'); await dl.saveAs(tmp);
  const exp = JSON.parse(fs.readFileSync(tmp, 'utf8')); ok(exp.config.bays === 4 && Object.keys(exp.bays).length === 2 && exp.history.length === 2, 'export has config, 2 bays, 2 history rows');
  await p.evaluate(() => localStorage.clear()); await p.goto(url); ok(await p.locator('.bay').count() === 8, 'cleared storage resets to defaults');
  await p.setInputFiles('#file-import', tmp); await p.waitForTimeout(300);
  ok(await p.locator('.bay').count() === 4 && (await p.textContent('#history tbody')).includes('Neon tetra'), 'import restores bays and history');
  fs.writeFileSync(tmp, '{"hello":1}'); await p.setInputFiles('#file-import', tmp); await p.waitForTimeout(200); ok(await p.locator('.bay').count() === 4, 'bad import file rejected, board unchanged');
  // demo + print
  await p.click('#btn-demo'); ok(await p.locator('.bay:not(.empty)').count() === 5, 'demo loads 5 bays'); ok((await p.textContent('#sum-ready')).startsWith('2'), 'demo: 2 ready for review');
  await p.evaluate(() => { window.print = () => { window.__printed = true; }; }); await p.click('#btn-print'); ok(await p.evaluate(() => window.__printed === true) && await p.locator('#print-area .pcard').count() === 5 && (await p.locator('#print-area .pgrid span').count()) >= 14, 'print builds one card per bay with a 14-day grid');
  await p.emulateMedia({ media: 'print' }); ok(await p.locator('#print-area').isVisible() && await p.locator('main').isHidden(), '@media print shows only the cards');
  ok(errs.length === 0, 'no console/page errors ' + errs.join(' | '));
  await p.setViewportSize({ width: 390, height: 800 }); await p.emulateMedia({ media: 'screen' }); ok(await p.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1), 'no horizontal overflow at phone width');
  await b.close(); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' CHECKS PASSED'); process.exit(fails ? 1 : 0);
})();
