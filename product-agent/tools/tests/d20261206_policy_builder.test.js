// node d20261206_policy_builder.test.js <path-to-html>
const { chromium } = require('playwright'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
function eq(a, b, m) { n++; const ok = typeof a === 'number' ? Math.abs(a - b) < 1e-6 : JSON.stringify(a) === JSON.stringify(b); if (!ok) { fails++; console.log('FAIL', m, 'got', JSON.stringify(a), 'want', JSON.stringify(b)); } }
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 390, height: 800 } }); const page = await ctx.newPage();
  const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await page.goto('file://' + file);
  const R = await page.evaluate(() => {
    const A = window.PolicyApp; A.reset(); const P = A.S().pol; const o = {};
    const base = { total: 600, nights: 3, arrive: '2026-10-31', whole: false, noshow: false };
    const fee = (cancel, extra) => A.cancelFee(P, Object.assign({}, base, { cancel }, extra || {})).fee;
    // arrival 2026-10-31: 45 days before = 2026-09-16; 30 = 10-01; 29 = 10-02; 14 = 10-17; 13 = 10-18; 0 = 10-31
    o.days = [fee('2026-09-16'), fee('2026-10-01'), fee('2026-10-02'), fee('2026-10-17'), fee('2026-10-18'), fee('2026-10-31')];
    o.rule = [A.cancelFee(P, Object.assign({}, base, { cancel: '2026-10-01' })).rule, A.cancelFee(P, Object.assign({}, base, { cancel: '2026-10-02' })).rule];
    o.after = A.cancelFee(P, Object.assign({}, base, { cancel: '2026-11-02' }));
    o.noshow = [fee('', { noshow: true })]; P.noShow = { unit: 'nights', value: 1 }; o.noshow.push(fee('', { noshow: true })); P.noShow = { unit: 'pct', value: 100 };
    // whole house: extra 14 days: 40 days before (2026-09-21) -> counted 26 -> 50%; 44 days before (2026-09-17) -> 30 -> 0
    o.whole = [fee('2026-09-21', { whole: true }), fee('2026-09-17', { whole: true }), fee('2026-09-21', { whole: false })]; P.whole.on = false; o.wholeOff = fee('2026-09-21', { whole: true }); P.whole.on = true;
    // nights tier
    const t14 = P.tiers.find(t => t.min === 14); t14.unit = 'nights'; t14.value = 2; o.nightsTier = [fee('2026-10-17'), A.charge('nights', 5, 600, 3), A.charge('nights', 1, 600, 3), A.charge('pct', 150, 600, 3)]; t14.unit = 'pct'; t14.value = 50;
    o.missing = A.cancelFee(P, { total: 600, nights: 3, arrive: '', cancel: '' }).warn;
    // deposit
    o.dep = [A.depositDue(P, 600, 3, '2026-07-01', '2026-10-31'), A.depositDue(P, 600, 3, '2026-10-29', '2026-10-31')]; P.deposit = { unit: 'nights', value: 1, dueDays: 7 }; o.depN = A.depositDue(P, 600, 3, '2026-07-01', '2026-10-31').amount; P.deposit = { unit: 'nights', value: 9, dueDays: 7 }; o.depCap = A.depositDue(P, 600, 3, '', '').amount; P.deposit = { unit: 'pct', value: 30, dueDays: 7 };
    // refund math
    o.settle = [A.settle(300, 180), A.settle(0, 180), A.settle(100, 180), A.settle(180, 180)];
    // ledger
    A.sample(); o.held = A.held(); o.heldRef = A.heldByRef(); A.addLedger('REF-103', '2026-08-01', 'received', 99.5); o.held2 = A.held(); o.csv = A.ledgerCsv().split('\n').length;
    const w = A.wording(P); o.word = [w.includes('30% of the total stay'), w.includes('within 7 days'), w.includes('30 or more days: no charge'), w.includes('14 to 29 days: 50% of the stay'), w.includes('0 to 13 days: 100% of the stay'), w.includes('Whole-house bookings: please add 14 days'), /legal|local consumer rules/i.test(w)];
    return o;
  });
  eq(R.days, [0, 0, 300, 300, 600, 600], 'fees: 45 and 30 days = free (boundary), 29 and 14 days = 50%, 13 and 0 days = 100%'); eq(R.rule, ['30+ days before arrival: no charge', '14+ days before arrival: 50% of the stay'], 'rule text');
  eq([R.after.fee, R.after.warn.length > 0], [600, true], 'cancellation after arrival: last tier plus warning'); eq(R.noshow, [600, 200], 'no-show 100% and 1 night');
  eq(R.whole, [300, 0, 0], 'whole-house: 40 days counts as 26 (50%), 44 counts as 30 (free), normal booking 40 days free'); eq(R.wholeOff, 0, 'whole-house rule off'); eq(R.nightsTier, [400, 600, 200, 600], 'nights tier: 2 nights of 3 = 400, capped at stay total');
  eq(R.missing, 'Enter the arrival and cancellation dates.', 'missing dates message'); eq(R.dep, [{ amount: 180, due: '2026-07-08' }, { amount: 180, due: '2026-10-31' }], 'deposit 30% due 7 days after booking, capped at arrival date'); eq(R.depN, 200, 'deposit of 1 night'); eq(R.depCap, 600, 'deposit capped at stay total');
  eq(R.settle, [{ refund: 0, owed: 120 }, { refund: 180, owed: 0 }, { refund: 80, owed: 0 }, { refund: 0, owed: 0 }], 'refund and balance math'); eq(R.held, 240, 'held = 180 + 240 - 150 - 30'); eq(R.heldRef, { 'REF-101': 0, 'REF-102': 240 }, 'held by reference'); eq(R.held2, 339.5, 'held after another deposit'); eq(R.csv, 6, 'ledger csv rows');
  eq(R.word, [true, true, true, true, true, true, true], 'wording generated from tiers');
  await page.reload(); await page.evaluate(() => window.PolicyApp.reset()); await page.reload();
  await page.click('nav button[data-tab=calc]'); await page.fill('[data-c=total]', '600'); await page.fill('[data-c=nights]', '3'); await page.fill('[data-c=arrive]', '2026-10-31'); await page.fill('[data-c=cancel]', '2026-10-17'); await page.fill('[data-c=paid]', '180');
  const txt = await page.innerText('#out'); eq(/\$300\.00/.test(txt) && /14\+ days before arrival: 50%/.test(txt), true, 'UI shows live result: $300 at 14 days'); eq(/Guest still owes[\s\S]*\$120\.00/.test(txt), true, 'UI shows balance owed');
  await page.focus('[data-c=total]'); await page.keyboard.type('5'); await page.keyboard.press('Tab'); eq(await page.evaluate(() => document.activeElement.getAttribute('data-c')), 'nights', 'Tab moves to the next field without losing focus');
  await page.click('nav button[data-tab=policy]'); await page.click('[data-act=addtier]'); eq(await page.evaluate(() => window.PolicyApp.S().pol.tiers.length), 4, 'tier added'); await page.click('[data-act=deltier] >> nth=3'); eq(await page.evaluate(() => window.PolicyApp.S().pol.tiers.length), 3, 'tier removed');
  await page.fill('[data-t="1"][data-f=value]', '40'); await page.click('nav button[data-tab=word]'); eq(await page.evaluate(() => document.body.innerText.includes('40% of the stay')), true, 'wording follows the edited tier');
  await page.click('nav button[data-tab=ledger]'); await page.fill('#l_ref', 'REF-9'); await page.fill('#l_amt', '50'); await page.click('[data-act=addledger]'); eq(await page.evaluate(() => window.PolicyApp.held()), 50, 'ledger entry via UI');
  for (const t of ['policy', 'calc', 'ledger', 'word', 'data']) { await page.click(`nav button[data-tab=${t}]`); const w = await page.evaluate(() => document.documentElement.scrollWidth); eq(w <= 391, true, 'no overflow at 390px on ' + t + ' (' + w + ')'); }
  await page.reload(); eq(await page.evaluate(() => window.PolicyApp.S().ledger.length), 1, 'persists after reload');
  eq(await page.evaluate(() => /undefined|NaN|\[object/.test(document.body.innerText)), false, 'no undefined/NaN'); eq(errs, [], 'no console errors');
  await br.close(); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' CHECKS PASSED'); process.exit(fails ? 1 : 0);
})();
