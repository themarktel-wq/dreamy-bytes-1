const C = require('./core.js'); let n = 0, bad = 0;
function near(a, b, m, t) { n++; t = t || 1e-9; if (!(Math.abs(a - b) <= t)) { bad++; console.log('FAIL', m, 'got', a, 'expected', b); } }
function eq(a, b, m) { n++; if (JSON.stringify(a) !== JSON.stringify(b)) { bad++; console.log('FAIL', m, 'got', JSON.stringify(a), 'expected', JSON.stringify(b)); } }
const pol = { depOn: true, floorPct: 10, lives: { Suit: 8, Shirt: 4, Other: 0 }, refundCharge: true, perItemCap: '', perOrderCap: 750, wfMultiple: 10 };
near(C.depFactor(2, 8, 10, true), 0.75, 'depreciation 2 of 8 years keeps 75%'); near(C.depFactor(10, 8, 10, true), 0.10, 'beyond life: floor 10%'); near(C.depFactor(0, 8, 10, true), 1, 'new item keeps 100%'); near(C.depFactor(3, 0, 10, true), 1, 'no life set: no depreciation'); near(C.depFactor(3, 8, 10, false), 1, 'depreciation off'); near(C.depFactor(-2, 8, 10, true), 1, 'negative age ignored');
let r = C.calculate(pol, { category: 'Suit', age: 2, price: 400, extentPct: 100, service: 'dryclean', cleaningCharge: 18, alreadyPaid: 0 });
near(r.amount, 318, 'suit: 400 x 75% = 300 + 18 cleaning charge refunded = 318'); eq(r.binding, null, 'no cap binding'); near(r.depreciated, 300, 'depreciated value 300');
r = C.calculate(pol, { category: 'Shirt', age: 1, price: 60, extentPct: 100, service: 'washfold', weightLb: 1, perLbPrice: 2.25, cleaningCharge: 0, alreadyPaid: 0 }); near(r.amount, 22.5, 'wash-and-fold cap 10 x 1 lb x 2.25 = 22.50 (value 45)'); eq(/Wash-and-fold cap/.test(r.binding), true, 'binding rule named');
r = C.calculate(pol, { category: 'Suit', age: 10, price: 400, extentPct: 100, service: 'dryclean', cleaningCharge: 0 }); near(r.amount, 40, 'old suit: floor 10% of 400');
r = C.calculate(pol, { category: 'Suit', age: 2, price: 400, extentPct: 100, service: 'dryclean', cleaningCharge: 18, alreadyPaid: 700 }); near(r.amount, 50, 'order cap: 750 - 700 already paid = 50'); eq(/Per-order cap/.test(r.binding), true, 'order cap binding');
r = C.calculate(pol, { category: 'Suit', age: 2, price: 400, extentPct: 100, service: 'dryclean', cleaningCharge: 18, alreadyPaid: 800 }); near(r.amount, 0, 'order cap already used up: 0');
r = C.calculate(pol, { category: 'Suit', age: 2, price: 400, extentPct: 50, service: 'dryclean', cleaningCharge: 18 }); near(r.amount, 150, 'half damaged: 300 x 50% = 150, cleaning charge not refunded');
r = C.calculate(Object.assign({}, pol, { refundCharge: false }), { category: 'Suit', age: 2, price: 400, extentPct: 100, service: 'dryclean', cleaningCharge: 18 }); near(r.amount, 300, 'charge refund off');
r = C.calculate(Object.assign({}, pol, { perItemCap: 200 }), { category: 'Suit', age: 2, price: 400, extentPct: 100, service: 'dryclean', cleaningCharge: 18 }); near(r.amount, 200, 'per-item cap 200'); eq(r.binding, 'Per-item cap', 'per-item cap named');
r = C.calculate(Object.assign({}, pol, { depOn: false }), { category: 'Suit', age: 6, price: 400, extentPct: 100, service: 'dryclean', cleaningCharge: 0 }); near(r.amount, 400, 'depreciation off: price paid');
r = C.calculate(Object.assign({}, pol, { wfMultiple: 0 }), { category: 'Shirt', age: 1, price: 60, extentPct: '', service: 'washfold', weightLb: 1, perLbPrice: 2.25 }); near(r.amount, 45, 'multiple 0 = no wash-and-fold cap; blank extent = 100%');
r = C.calculate(pol, { category: 'Shirt', age: 1, price: 60, extentPct: 100, service: 'dryclean', weightLb: 1, perLbPrice: 2.25 }); near(r.amount, 45, 'wash-and-fold cap does not apply to dry cleaning');
// both caps: the strictest wins and the last binding rule is reported
r = C.calculate(Object.assign({}, pol, { perItemCap: 30 }), { category: 'Shirt', age: 1, price: 60, extentPct: 100, service: 'washfold', weightLb: 1, perLbPrice: 2.25 }); near(r.amount, 22.5, 'strictest cap (22.50) wins over 30');
eq(C.calculate(pol, { category: 'Suit', age: 2, price: 400, service: 'dryclean' }).steps.length >= 3, true, 'working steps shown');
eq(JSON.stringify(C.calculate({}, {})).includes('NaN'), false, 'blank policy and claim: no NaN');
// letter
const ok = C.calculate(pol, { category: 'Suit', age: 2, price: 400, service: 'dryclean', cleaningCharge: 18 });
let L = C.letter({ company: 'Test Cleaners', customer: 'Pat Doe', order: 'A-100', item: 'Navy suit', date: '2026-12-01', decision: 'approve', amount: ok.amount, steps: ok.steps, policyText: 'Our claim policy is available at the counter.', signer: 'Sam' });
eq(/Dear Pat Doe,/.test(L) && /approved a reimbursement of 318\.00/.test(L) && /How it was calculated/.test(L) && /Price paid: 400\.00/.test(L) && /claim policy is available/.test(L) && /Sam/.test(L), true, 'approval letter content');
L = C.letter({ company: 'Test Cleaners', customer: 'Pat Doe', order: 'A-100', item: 'Navy suit', decision: 'deny', denyReason: 'Claim made after the 30-day period in our policy', signer: 'Sam' }); eq(/unable to approve/.test(L) && /Reason: Claim made after/.test(L) && !/How it was calculated/.test(L), true, 'denial letter content');
eq(/undefined|NaN/.test(C.letter({})), false, 'empty letter has no undefined/NaN');
// CSV
eq(C.csvCell('=1+1'), "'=1+1", 'formula injection guard'); eq(C.csvCell('a,b'), '"a,b"', 'comma quoting');
const csv = C.logCsv([{ date: '2026-12-01', customer: 'Pat, Doe', order: 'A-1', item: 'Suit', category: 'Suit', type: 'Lost', service: 'dryclean', price: 400, decision: 'approve', amount: 318, binding: '', note: '=cmd' }]); eq(csv.split('\r\n').length, 2, 'header + one row'); eq(csv.split('\r\n')[1].includes('"Pat, Doe"') && csv.split('\r\n')[1].includes("'=cmd"), true, 'row quoting and injection guard');
console.log(n + ' assertions, ' + bad + ' failed'); process.exit(bad ? 1 : 0);
