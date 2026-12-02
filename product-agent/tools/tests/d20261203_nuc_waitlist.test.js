// node d20261203_nuc_waitlist.test.js <path-to-html>   (needs playwright)
const { chromium } = require('playwright'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
function eq(a, b, m) { n++; const ok = typeof a === 'number' && typeof b === 'number' ? Math.abs(a - b) < 1e-6 : JSON.stringify(a) === JSON.stringify(b); if (!ok) { fails++; console.log('FAIL', m, 'got', JSON.stringify(a), 'want', JSON.stringify(b)); } }
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 390, height: 800 } }); const page = await ctx.newPage();
  const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  page.on('dialog', d => d.dismiss());
  await page.goto('file://' + file);
  const R = await page.evaluate(() => {
    const A = window.NucApp; A.reset(); const o = {};
    const nuc = A.addProduct({ name: 'Nuc', price: 150, cap: 10, deposit: 50 });
    const st = () => A.S().orders.map(x => ({ confirmed: 'C', waitlist: 'w', cancelled: 'x' }[x.status])).join('');
    for (let i = 1; i <= 12; i++) A.addOrder({ name: 'C' + i, pid: nuc.id, qty: 1 });
    o.s12 = st(); o.confirmed = A.S().orders.filter(x => x.status === 'confirmed').length; o.wait = A.S().orders.filter(x => x.status === 'waitlist').map(x => x.name);
    o.promoted = A.cancel(3); o.afterCancel = st();
    o.cancelWait = A.cancel(A.S().orders[11].id); o.s2 = st();            // cancelling a waitlisted order promotes nobody
    o.cap = A.setCap(nuc.id, 12); o.afterCap = st();                       // raise cap: nothing waiting any more
    // skip rule: cap 3, A qty2 confirmed, B qty3 waits, C qty1 fits and jumps B
    const p2 = A.addProduct({ name: 'Queen', price: 40, cap: 3, deposit: 10 });
    const a = A.addOrder({ name: 'A', pid: p2.id, qty: 2 }), b = A.addOrder({ name: 'B', pid: p2.id, qty: 3 }), c = A.addOrder({ name: 'C', pid: p2.id, qty: 1 });
    o.skip = [a.status, b.status, c.status]; o.promoteB = A.cancel(a.id); o.afterB = [b.status];  // freeing 2 -> 1 held, free 2 <3: B still waits
    A.cancel(c.id); o.afterB2 = b.status;                                   // all free -> B (3) promoted
    // money: qty 2 nuc, discount 20, deposit 100
    const p3 = A.addProduct({ name: 'Pkg', price: 150, cap: 10, deposit: 50 });
    const m = A.addOrder({ name: 'M', phone: '555', pid: p3.id, qty: 2, paid: 100, discount: 20 });
    o.total = A.total(m); o.bal = A.balance(m); const w1 = A.addWindow('Sat', '2027-04-24'); m.wid = w1.id;
    o.msg = A.message(m); A.shiftWindows(3); o.shifted = A.S().windows[0].date; o.msg2 = A.message(m);
    A.shiftWindows(-10); o.shiftedBack = A.S().windows[0].date; A.shiftWindows(7);
    A.depositReceived(m.id); o.paidAfterDep = m.paid; m.paid = 40; A.depositReceived(m.id); o.paidMin = m.paid; // deposit never lowers amount paid
    A.setStatus(m.id, 'picked'); o.pickedBal = A.balance(m); o.rep = A.report().filter(r => r.name === 'Pkg')[0];
    o.cancelBal = (A.cancel(m.id), A.balance(m)); o.csv = A.csv().split('\n')[0];
    return o;
  });
  eq(R.s12, 'CCCCCCCCCCww', '10 confirmed then 2 waitlisted'); eq(R.confirmed, 10, 'cap 10 confirmed'); eq(R.wait, ['C11', 'C12'], 'waitlist names');
  eq(R.promoted, [12], 'cancel C2 (id 3) promotes C11 (id 12), first on waitlist'); eq(R.afterCancel, 'CxCCCCCCCCCw', 'status string after cancel');
  eq(R.cancelWait, [], 'cancel waitlisted promotes nobody'); eq(R.cap, [], 'cap raise with empty waitlist');
  eq(R.skip, ['confirmed', 'waitlist', 'confirmed'], 'C jumps B because B does not fit'); eq(R.promoteB, [], 'freeing A: B (3) still waits as C holds 1');
  eq(R.afterB2, 'confirmed', 'B promoted when all 3 free');
  eq(R.total, 280, 'total 2x150-20'); eq(R.bal, 180, 'balance after 100 deposit');
  eq(R.msg, 'Hi M, your 2 x Pkg is ready for pickup on 2027-04-24. Balance due: $180.00. Reply to confirm or reschedule.', 'message text');
  eq(R.shifted, '2027-04-27', 'shift +3 days'); eq(R.msg2.includes('2027-04-27'), true, 'message uses shifted date'); eq(R.shiftedBack, '2027-04-17', 'shift -10 days');
  eq(R.paidAfterDep, 100, 'deposit due 100 (2x50) already met'); eq(R.paidMin, 100, 'deposit-in raises paid to due');
  eq(R.pickedBal, 0, 'picked up = fully paid'); eq(R.rep.pickedUnits, 2, 'report units'); eq(R.rep.revenue, 280, 'report revenue'); eq(R.rep.avgRealized, 140, 'avg realized 140 vs list 150'); eq(R.rep.discounts, 20, 'report discounts'); eq(R.rep.unsold, 8, 'unsold cap');
  eq(R.cancelBal, 0, 'cancelled balance 0'); eq(R.csv, 'id,customer,phone,product,qty,status,pickup_date,total,deposit_paid,balance', 'csv header');
  // UI
  await page.evaluate(() => { window.NucApp.reset(); window.NucApp.render(); });
  await page.click('button:has-text("Load sample data")');
  await page.fill('#on', 'Zed'); await page.fill('#oq', '3'); await page.click('button:has-text("Add order")');
  eq(await page.evaluate(() => window.NucApp.S().orders.length), 1, 'ui order'); eq(await page.locator('.pill:has-text("confirmed")').count(), 1, 'status pill');
  await page.click('button:has-text("Deposit in")'); eq(await page.evaluate(() => window.NucApp.S().orders[0].paid), 150, 'ui deposit in = 3 x 50');
  for (const tb of ['Products and caps', 'Pickup windows', 'Pickup sheet', 'Realized price', 'Orders']) { await page.click('nav button:has-text("' + tb + '")'); eq(await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 1), false, 'no overflow ' + tb); eq(await page.evaluate(() => /undefined|NaN|\[object/.test(document.body.innerText)), false, 'no undefined ' + tb); }
  await page.reload(); eq(await page.evaluate(() => window.NucApp.S().orders.length), 1, 'persistence');
  eq(errs, [], 'no console errors'); console.log(n + ' checks, ' + fails + ' failed'); await br.close(); process.exit(fails ? 1 : 0);
})();
