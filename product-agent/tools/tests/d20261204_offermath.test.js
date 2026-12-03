// Playwright (Chromium) test for OfferMath. usage: node d20261204_offermath.test.js <path-to-html>
const { chromium } = require('playwright'); const path = require('path'); const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
const ok = (c, m) => { n++; if (!c) { fails++; console.log('FAIL', m); } else console.log('ok  ', m); };
(async () => {
  const b = await chromium.launch(); const p = await (await b.newContext()).newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  const url = 'file://' + file; await p.goto(url); await p.evaluate(() => localStorage.clear()); await p.goto(url);
  const set = async (id, v) => { await p.fill('#' + id, String(v)); };
  const row = async (name) => { const r = p.locator('#res tbody tr', { hasText: name }); return (await r.locator('td').allTextContents()).map(s => s.trim()); };
  ok(await p.locator('#res tbody tr').count() === 5, '5 example platforms');
  // Poshmark-like 20%, no fixed: cost10 ship5 pack1 => costs 16, B=20.00, floor(3)=23.75, target($10)=32.50
  let r = await row('Poshmark'); ok(r[1] === '$20.00' && r[2] === '$23.75' && r[3] === '$32.50', 'Poshmark: break-even 20.00, floor 23.75, target 32.50 -> ' + r.slice(1, 4));
  ok(r[4] === '$4.00' && r[6].startsWith('Counter at $32.50'), 'offer 25 -> profit $4.00, counter at 32.50 -> ' + r[4] + ' | ' + r[6]);
  r = await row('eBay'); ok(r[1] === '$18.99' && r[2] === '$22.46', 'eBay 13.6% + 0.40 fixed: break-even 18.99, floor 22.46 -> ' + r.slice(1, 3));
  r = await row('Mercari'); ok(r[1] === '$18.95', 'Mercari 10% + 2.9% + 0.50 payment fixed: break-even 18.95 -> ' + r[1]);
  r = await row('Local'); ok(r[1] === '$16.00' && r[3] === '$26.00' && r[4] === '$9.00', 'Local cash no fees: break-even 16, target 26, profit at 25 is 9 -> ' + r.slice(1, 5));
  await set('i-offer', 32.5); r = await row('Poshmark'); ok(r[6] === 'Accept', 'offer equal to the target: Accept');
  await set('i-offer', 32.49); r = await row('Poshmark'); ok(r[6].startsWith('Counter'), 'offer 1 cent below target: Counter');
  await set('i-offer', 23.75); r = await row('Poshmark'); ok(r[6].startsWith('Counter') && r[4] === '$3.00', 'offer exactly at the floor: Counter, profit exactly $3.00');
  await set('i-offer', 23.74); r = await row('Poshmark'); ok(r[6] === 'Decline', 'offer 1 cent below floor: Decline');
  await set('i-offer', ''); r = await row('Poshmark'); ok(r[6].includes('no offer') && r[4] === '-', 'no offer entered');
  await set('i-offer', 25);
  await p.selectOption('#i-mode', 'pct'); await set('i-goal', 30); r = await row('Poshmark'); ok(r[3] === '$32.00', '30% margin at 20% fee: 16/(0.8-0.3)=32.00 -> ' + r[3]);
  await set('i-goal', 85); r = await row('Poshmark'); ok(r[3] === 'not reachable', '85% margin impossible at 20% fees: not reachable');
  await set('i-goal', 100); ok((await p.textContent('#err')).includes('100%'), 'margin 100% shows an error');
  await p.selectOption('#i-mode', 'usd'); await set('i-goal', 10);
  // free shipping off
  await set('i-ship', 0); r = await row('Poshmark'); ok(r[1] === '$13.75', 'buyer pays shipping (0): break-even 11/0.8=13.75'); await set('i-ship', 5);
  // zero cost item
  await set('i-cost', 0); await set('i-pack', 0); await set('i-ship', 0); r = await row('Local'); ok(r[1] === '$0.00', 'zero costs, no fees: break-even 0'); await set('i-cost', 10); await set('i-pack', 1); await set('i-ship', 5);
  // fee table edit
  await p.locator('#fees input[data-k=f]').nth(1).fill('25'); r = await row('Poshmark'); ok(r[1] === '$21.34', 'editing the fee to 25% gives 16/0.75 = 21.333 rounded up to 21.34 -> ' + r[1]);
  await p.locator('#fees input[data-k=f]').nth(1).fill('100'); r = await row('Poshmark'); ok(r.join(' ').includes('Cannot calculate'), '100% fees: cannot calculate');
  await p.locator('#fees input[data-k=f]').nth(1).fill('20');
  await p.click('#b-add'); ok(await p.locator('#res tbody tr').count() === 6, 'add platform adds a result row'); await p.locator('#fees button[data-rm]').last().click(); ok(await p.locator('#res tbody tr').count() === 5, 'remove platform');
  ok((await p.textContent('#best')).includes('Best platform for this offer: Local / cash'), 'best platform = highest profit at the offer');
  // persistence
  await p.locator('#fees input[data-k=n]').first().fill('My shop <b>'); await set('i-cost', 12); await p.reload(); ok(await p.inputValue('#i-cost') === '12' && (await p.locator('#fees input[data-k=n]').first().inputValue()) === 'My shop <b>', 'inputs and fee table persist after reload');
  ok(await p.locator('#res b').count() === 0, 'platform name is escaped in results');
  await p.click('#b-reset'); ok((await p.locator('#fees input[data-k=n]').first().inputValue()).includes('eBay'), 'restore example fees');
  ok(errs.length === 0, 'no console errors ' + errs.join('|'));
  await p.setViewportSize({ width: 390, height: 800 }); ok(await p.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1), 'no page-level horizontal overflow at 390 px (tables scroll inside)');
  await b.close(); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' CHECKS PASSED'); process.exit(fails ? 1 : 0);
})();
