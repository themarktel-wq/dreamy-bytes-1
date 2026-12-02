// Playwright (Chromium) test for LiveGuarantee Desk. usage: node d20261203_liveguarantee.test.js <path-to-html>
const { chromium } = require('playwright'); const fs = require('fs'); const os = require('os'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
const ok = (c, m) => { n++; if (!c) { fails++; console.log('FAIL', m); } else console.log('ok  ', m); };
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ acceptDownloads: true }); const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); p.on('dialog', d => d.accept());
  const url = 'file://' + file + '?today=2026-12-10'; await p.goto(url); await p.evaluate(() => localStorage.clear()); await p.goto(url);
  const dec = async () => (await p.textContent('#decision')).replace(/\s+/g, ' ');
  async function claim(o) { // o: cat, sale, claim, price, qty, excl[], proof
    await p.selectOption('#c-cat', o.cat); await p.fill('#c-sale', o.sale); await p.fill('#c-claim', o.claim); await p.fill('#c-price', String(o.price ?? 10)); await p.fill('#c-qty', String(o.qty ?? 1)); await p.fill('#c-cust', 'Sam'); await p.fill('#c-item', o.item || 'Neon tetra');
    for (const x of await p.locator('.cexcl').all()) await x.setChecked(false); for (const i of (o.excl || [])) await p.locator('.cexcl').nth(i).check(); if (await p.locator('#c-proof').isVisible()) await p.locator('#c-proof').setChecked(!!o.proof); }
  ok((await dec()).includes('Fill in the claim') || (await dec()).includes('Incomplete'), 'starts with no decision');
  await claim({ cat: 'Fish', sale: '2026-12-01', claim: '2026-12-04', price: 2.5, qty: 6, proof: true }); let d = await dec();
  ok(d.includes('Eligible: replacement') && d.includes('$15.00'), 'fish day 3 with proof: eligible, replacement, $15.00 -> ' + d.slice(0, 80));
  ok((await p.inputValue('#c-note')).includes('replacement of $15.00') , 'customer note mentions remedy and value');
  await claim({ cat: 'Fish', sale: '2026-12-01', claim: '2026-12-08', proof: true }); ok((await dec()).includes('Eligible'), 'boundary: day 7 of a 7-day window is eligible');
  await claim({ cat: 'Fish', sale: '2026-12-01', claim: '2026-12-09', proof: true }); d = await dec(); ok(d.includes('Not eligible') && d.includes('8 days') && d.includes('7 days'), 'boundary: day 8 is not eligible');
  await claim({ cat: 'Fish', sale: '2026-12-01', claim: '2026-12-01', proof: true }); ok((await dec()).includes('Eligible'), 'same-day claim (day 0) eligible');
  await claim({ cat: 'Fish', sale: '2026-12-01', claim: '2026-12-03', proof: false }); d = await dec(); ok(d.includes('Pending: proof needed'), 'no proof -> pending');
  await claim({ cat: 'Fish', sale: '2026-12-01', claim: '2026-12-03', proof: true, excl: [1] }); d = await dec(); ok(d.includes('Not eligible') && d.includes('Incompatible species'), 'exclusion makes it not eligible');
  await claim({ cat: 'Small animals', sale: '2026-12-07', claim: '2026-12-10', price: 30, proof: true, item: 'Hamster' }); d = await dec(); ok(d.includes('Eligible: refund') && d.includes('$30.00'), 'small animal day 3 = refund');
  await claim({ cat: 'Small animals', sale: '2026-12-06', claim: '2026-12-10', price: 30, proof: true }); ok((await dec()).includes('Not eligible'), 'small animal day 4 of 3 = not eligible');
  await claim({ cat: 'Coral and inverts', sale: '2026-12-08', claim: '2026-12-10', price: 20, proof: true, item: 'Zoanthid' }); ok((await dec()).includes('Eligible: store credit'), 'coral = store credit');
  await claim({ cat: 'Fish', sale: '2026-12-05', claim: '2026-12-01', proof: true }); ok((await dec()).includes('Check dates'), 'claim before sale flagged');
  await p.fill('#c-claim', ''); ok((await dec()).includes('Incomplete'), 'missing date -> incomplete');
  // log claims
  await p.fill('#c-claim', '2026-12-04'); await p.fill('#c-sale', '2026-12-01'); await p.selectOption('#c-cat', 'Fish'); await p.fill('#c-sup', 'Reef & Fin'); await p.fill('#c-price', '2.5'); await p.fill('#c-qty', '6'); await p.check('#c-proof'); await p.locator('.cexcl').first().uncheck();
  await p.click('#b-log'); ok((await p.textContent('#logmsg')).includes('1 total'), 'claim logged');
  await claim({ cat: 'Fish', sale: '2026-11-01', claim: '2026-12-04', proof: true }); await p.click('#b-log');
  await claim({ cat: 'Small animals', sale: '2026-12-07', claim: '2026-12-10', price: 30, proof: true, item: 'Hamster' }); await p.fill('#c-sup', 'Pet Ark'); await p.click('#b-log');
  await p.click('#tabs button[data-t=log]'); const mt = (await p.textContent('#t-month tbody')).replace(/\s+/g, ' ');
  ok(mt.includes('2026-12') && mt.includes('3') && mt.includes('$45.00'), 'monthly table: 3 claims, 2 approved, $45.00 -> ' + mt);
  const st = (await p.textContent('#t-sup tbody')).replace(/\s+/g, ' '); ok(st.includes('Reef & Fin') && st.includes('$15.00') && st.includes('Pet Ark') && st.includes('$30.00'), 'supplier table: ' + st);
  const [dl] = await Promise.all([p.waitForEvent('download'), p.click('#b-csv')]); const tmp = path.join(os.tmpdir(), 'lg.csv'); await dl.saveAs(tmp); const csv = fs.readFileSync(tmp, 'utf8').split('\r\n');
  ok(csv.length === 4 && csv[0].startsWith('claim_date,customer') && csv[1].includes('"approved"') && csv[2].includes('"declined"'), 'CSV export has header + 3 rows');
  await p.click('#t-log button[data-del]'); ok(await p.locator('#t-log tbody tr').count() === 2, 'delete a claim row');
  // formula injection guard
  await p.click('#tabs button[data-t=claim]'); await claim({ cat: 'Fish', sale: '2026-12-01', claim: '2026-12-02', proof: true, item: '=HYPERLINK("http://x")' }); await p.click('#b-log'); const [dl2] = await Promise.all([p.waitForEvent('download'), p.evaluate(() => { document.querySelector('#tabs button[data-t=log]').click(); document.getElementById('b-csv').click(); })]); await dl2.saveAs(tmp);
  ok(fs.readFileSync(tmp, 'utf8').includes('"\'=HYPERLINK'), 'CSV cells starting with = are neutralised');
  // policy edit changes decisions
  await p.click('#tabs button[data-t=policy]'); await p.locator('.pd').first().fill('10'); await p.locator('.pr').first().selectOption('refund'); await p.fill('#p-shop', 'Finn & Friends'); await p.fill('#p-cur', '£'); await p.click('#b-savepol');
  await p.click('#tabs button[data-t=claim]'); await claim({ cat: 'Fish', sale: '2026-11-30', claim: '2026-12-10', price: 4, qty: 2, proof: true }); d = await dec(); ok(d.includes('Eligible: refund') && d.includes('£8.00'), 'policy edit (10 days, refund, £) applies: ' + d.slice(0, 70));
  await p.click('#tabs button[data-t=policy]'); await p.fill('#p-excl', ''); await p.uncheck('#p-proof'); await p.click('#b-savepol'); await p.click('#tabs button[data-t=claim]'); await claim({ cat: 'Fish', sale: '2026-12-05', claim: '2026-12-06', proof: false }); ok((await dec()).includes('Eligible') && await p.locator('#c-proofwrap').isHidden(), 'proof toggle off: no proof needed, tick hidden');
  await p.click('#tabs button[data-t=policy]'); await p.locator('.pn').nth(1).fill('Fish'); await p.click('#b-savepol'); ok((await p.textContent('#p-err')).includes('different'), 'duplicate category names rejected');
  await p.locator('.pn').nth(1).fill('Coral and inverts'); await p.click('#b-addcat'); ok(await p.locator('.pn').count() === 4, 'add category'); await p.locator('#t-pol button[data-rm]').last().click(); ok(await p.locator('.pn').count() === 3, 'remove category');
  // sign
  await p.click('#tabs button[data-t=sign]'); const sg = await p.textContent('#s-prev'); ok(sg.includes('Finn & Friends') && sg.includes('10 days') && sg.includes('Refund'), 'sign preview reflects policy'); ok((await p.inputValue('#s-receipt')).startsWith('Livestock guarantee: Fish 10 days (refund)'), 'receipt line');
  await p.selectOption('#p-paper', 'Letter').catch(() => {}); await p.click('#tabs button[data-t=policy]'); await p.selectOption('#p-paper', 'Letter'); await p.click('#b-savepol'); await p.click('#tabs button[data-t=sign]');
  await p.evaluate(() => { window.print = () => { window.__pr = document.getElementById('pagesz').textContent; }; }); await p.click('#b-print'); ok((await p.evaluate(() => window.__pr)).includes('letter'), 'print sets Letter page size');
  await p.emulateMedia({ media: 'print' }); ok(await p.locator('#sign').isVisible() && await p.locator('#p-sign').isHidden() && (await p.textContent('#sign')).includes('Finn & Friends'), '@media print shows only the sign'); await p.emulateMedia({ media: 'screen' });
  // persistence + backup
  await p.reload(); ok((await p.textContent('#shopline')).includes('Finn & Friends'), 'policy persists after reload');
  const [dl3] = await Promise.all([p.waitForEvent('download'), p.evaluate(() => { document.querySelector('#tabs button[data-t=log]').click(); document.getElementById('b-json').click(); })]); const tj = path.join(os.tmpdir(), 'lg.json'); await dl3.saveAs(tj); const bk = JSON.parse(fs.readFileSync(tj, 'utf8')); ok(bk.policy.shop === 'Finn & Friends' && bk.claims.length === 3, 'JSON backup has policy and claims');
  await p.evaluate(() => localStorage.clear()); await p.goto(url); ok((await p.textContent('#shopline')).includes('Your Shop Name'), 'cleared storage returns defaults'); await p.evaluate(() => document.querySelector('#tabs button[data-t=log]').click()); await p.setInputFiles('#f-imp', tj); await p.waitForTimeout(300); ok(await p.locator('#t-log tbody tr').count() === 3 && (await p.textContent('#shopline')).includes('Finn'), 'restore brings back policy and claims');
  fs.writeFileSync(tj, '[1,2]'); await p.setInputFiles('#f-imp', tj); await p.waitForTimeout(200); ok(await p.locator('#t-log tbody tr').count() === 3, 'bad backup file rejected');
  await p.evaluate(() => document.querySelector('#tabs button[data-t=claim]').click()); await p.fill('#c-cust', '<img src=x onerror="window.__x=1">'); await p.fill('#c-sale', '2026-12-09'); await p.click('#b-log'); await p.evaluate(() => document.querySelector('#tabs button[data-t=log]').click()); ok(await p.evaluate(() => window.__x) === undefined, 'customer text escaped in log table');
  ok(errs.length === 0, 'no console/page errors ' + errs.join(' | '));
  await p.setViewportSize({ width: 390, height: 800 }); ok(await p.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth + 1), 'no horizontal overflow at phone width');
  await b.close(); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' CHECKS PASSED'); process.exit(fails ? 1 : 0);
})();
