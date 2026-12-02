const C = require('./core.js'); let n = 0, bad = 0;
function eq(a, b, m) { n++; if (JSON.stringify(a) !== JSON.stringify(b)) { bad++; console.log('FAIL', m, 'got', JSON.stringify(a), 'expected', JSON.stringify(b)); } }
const S = { riders: [{ id: 'r1', name: 'Ali', payMode: 'day', base: 1000, bonus: 20 }, { id: 'r2', name: 'Bilal', payMode: 'delivery', base: 50, bonus: 0 }], orders: [], payments: [], deductions: [] };
const D1 = '2026-12-03', D2 = '2026-12-04', D3 = '2026-12-05';
[1000, 1500, 2000, 2500, 3000, 3500, 4000].forEach((a, i) => S.orders.push({ id: 'o' + i, riderId: 'r1', date: D1, merchant: i < 4 ? 'ShopA' : 'ShopB', ref: 'R' + i, amount: a, status: 'delivered' }));
S.orders.push({ id: 'f1', riderId: 'r1', date: D1, merchant: 'ShopA', ref: 'F1', amount: 900, status: 'failed' }, { id: 'f2', riderId: 'r1', date: D1, merchant: 'ShopB', ref: 'F2', amount: 800, status: 'failed' }, { id: 'rt', riderId: 'r1', date: D1, merchant: 'ShopA', ref: 'RT', amount: 700, status: 'returned' });
S.payments.push({ id: 'p1', riderId: 'r1', date: D1, amount: 17000, method: 'cash' });
let d = C.dayStats(S, 'r1', D1);
eq([d.orders, d.counts.delivered, d.counts.failed, d.counts.returned], [10, 7, 2 - 0, 1].map((x, i) => i == 2 ? 2 : x), '10 orders: 7 delivered, 2 failed, 1 returned');
eq(d.due, 17500, 'cash due = sum of delivered (17,500)'); eq(d.handed, 17000, 'handed 17,000'); eq(d.shortage, 500, 'shortage 500'); eq(d.carryIn, 0, 'no carry in on day 1'); eq(d.balance, 500, 'balance 500 owed by rider');
eq(d.pay, { base: 1000, bonus: 140, deductions: 0, net: 1140 }, 'rider pay day mode: 1000 + 20x7');
// day 2: 3000 delivered, handed 3000 -> balance stays 500
S.orders.push({ id: 'q1', riderId: 'r1', date: D2, merchant: 'ShopA', ref: 'Q1', amount: 3000, status: 'delivered' }); S.payments.push({ id: 'p2', riderId: 'r1', date: D2, amount: 3000, method: 'Raast ref 123' });
d = C.dayStats(S, 'r1', D2); eq([d.due, d.handed, d.shortage, d.carryIn, d.balance], [3000, 3000, 0, 500, 500], 'day 2: nothing new owed, 500 carried forward');
// day 3: partial payments over two days: due 2000, hands 2500 -> excess 500 clears the 500
S.orders.push({ id: 'z1', riderId: 'r1', date: D3, merchant: 'ShopA', ref: 'Z1', amount: 2000, status: 'delivered' }); S.payments.push({ id: 'p3', riderId: 'r1', date: D3, amount: 1500, method: 'cash' }, { id: 'p4', riderId: 'r1', date: D3, amount: 1000, method: 'bank' });
d = C.dayStats(S, 'r1', D3); eq([d.handed, d.shortage, d.carryIn, d.balance], [2500, -500, 500, 0], 'two payments on day 3: excess 500 cancels carried 500');
// payment on a day with no orders still counts forward
S.payments.push({ id: 'p5', riderId: 'r1', date: '2026-12-06', amount: 100, method: 'cash' }); eq(C.dayStats(S, 'r1', '2026-12-07').carryIn, -100, 'payment on a no-order day counted: firm owes rider 100');
// other rider unaffected
eq(C.dayStats(S, 'r2', D1).balance, 0, 'other rider untouched');
// partial orders
const P = { riders: [{ id: 'r', name: 'X', payMode: 'delivery', base: 50, bonus: 10 }], orders: [{ riderId: 'r', date: D1, amount: 2000, status: 'partial', collected: 1200 }, { riderId: 'r', date: D1, amount: 500, status: 'partial', collected: 900 }, { riderId: 'r', date: D1, amount: 400, status: 'out' }, { riderId: 'r', date: D1, amount: 400, status: 'delivered' }], payments: [], deductions: [{ riderId: 'r', date: D1, amount: 30 }] };
d = C.dayStats(P, 'r', D1); eq(d.due, 1200 + 500 + 400, 'partial counts collected, capped at the order amount'); eq(d.counts.partial, 2, '2 partial'); eq(d.unmarked, 1, 'one order still marked out'); eq(d.pay, { base: 150, bonus: 30, deductions: 30, net: 150 }, 'per-delivery pay: 3 delivered/partial x 50 + 3 x 10 bonus - 30');
eq(C.cashDue({ status: 'failed', amount: 500 }), 0, 'failed = no cash'); eq(C.cashDue({ status: 'returned', amount: 500 }), 0, 'returned = no cash'); eq(C.cashDue({ status: 'delivered', amount: '1,200' }), 1200, 'amount with comma'); eq(C.cashDue({ status: 'delivered', amount: -5 }), 0, 'negative clamped');
eq(C.riderPay({ payMode: 'day', base: 500, bonus: 0 }, 0, 800).net, -300, 'deductions can exceed pay (shown negative, user decides)');
eq(C.dayStats({ riders: [], orders: [], payments: [] }, 'x', D1).due, 0, 'empty state safe');
// merchants
const M = C.merchantTotals(S, D1); eq(M.map(x => [x.merchant, x.orders, x.delivered, x.failed, x.returned, x.collected]), [['ShopA', 6, 4, 1, 1, 7000], ['ShopB', 4, 3, 1, 0, 10500]], 'merchant totals for remittance (ShopA 1000+1500+2000+2500, ShopB 3000+3500+4000)');
eq(C.merchantTotals(S).length, 2, 'all dates merchant totals');
// bulk paste
const B = C.parseBulk('ORD-1,1500\nORD-2 2,500\n\nORD-3;Rs 900\nbad line\nORD-4, 1,200.50\nX 12abc'); eq(B.rows, [{ ref: 'ORD-1', amount: 1500 }, { ref: 'ORD-2', amount: 2500 }, { ref: 'ORD-3', amount: 900 }, { ref: 'ORD-4', amount: 1200.5 }].slice(0, 4), 'bulk lines parsed (comma, space, semicolon, Rs, thousands)');
eq(B.errors.map(e => e.line), [5, 7], 'bad lines reported by line number, blank lines skipped');
// slip
const sl = C.slipText(S, 'r1', D1, 'PKR'); eq(/Cash due today: PKR 17,500/.test(sl) && /Shortage today: PKR 500/.test(sl) && /Balance owed by rider: PKR 500/.test(sl) && /1,140/.test(sl) && !/undefined|NaN/.test(sl), true, 'slip text');
eq(/Excess today: PKR 500/.test(C.slipText(S, 'r1', D3, 'PKR')) && /Brought forward: PKR 500/.test(C.slipText(S, 'r1', D3, 'PKR')), true, 'slip shows excess and carry in');
const csv = C.toCsv({ riders: [{ id: 'r', name: '=evil' }], orders: [{ riderId: 'r', date: D1, ref: 'A,1', amount: 5, status: 'delivered', note: 'say "hi"' }], payments: [{ riderId: 'r', date: D1, amount: 5, method: '@x' }] });
eq(csv.includes("'=evil") && csv.includes('"A,1"') && csv.includes('""hi""') && csv.includes("'@x"), true, 'csv quoting + injection guard');
console.log(n + ' assertions, ' + bad + ' failed'); process.exit(bad ? 1 : 0);
