const C = require('./core.js'); let n = 0, bad = 0;
function eq(a, b, m) { n++; if (JSON.stringify(a) !== JSON.stringify(b)) { bad++; console.log('FAIL', m, 'got', JSON.stringify(a), 'expected', JSON.stringify(b)); } }
function near(a, b, m, t) { n++; t = t || 0.006; if (!(Math.abs(a - b) <= t)) { bad++; console.log('FAIL', m, 'got', a, 'expected', b); } }
const pkg = { name: 'Monthly', kind: 'monthly', price: 120, checkins: 4, minutes: 15 }, pf = { name: 'Platform', monthly: 69, perClient: 0, txnPct: 2.9 };
near(C.platformCost(pf, 20, 120), 138.6, 'platform cost at 20 clients: 69 + 2.9% of 2,400 = 138.60');
let p = C.plan(pkg, pf, 20, 0); eq([p.price, p.revenue, p.platformCost, p.profit, p.hoursMonth, p.hoursWeek], [120, 2400, 138.6, 2261.4, 20, 4.62], '20 clients x 120: profit 2,261.40; 20 coaching hours a month = 4.62 a week'); near(p.hourly, 113.07, 'profit per coaching hour');
eq(C.plan(pkg, pf, 20, 100).profit, 2161.4, 'tool costs subtract'); eq(C.plan(pkg, pf, 0, 0).profit, -69, 'zero clients: the platform fee is a loss'); eq(C.plan(pkg, pf, 0, 0).hourly, null, 'no hours: no hourly');
near(C.ltv(120, 6, 2.9), 699.12, 'LTV = 120 x 6 x (1 - 2.9%) = 699.12'); eq(C.ltv(120, 6, 0), 720, 'LTV without fees'); eq(C.ltv(120, 0, 2.9), 0, 'no months = 0'); eq(C.ltv(120, 6, 150), 0, 'transaction % capped at 100');
eq(C.expectedMonths(8, 10), 8, 'entered months win'); eq(C.expectedMonths('', 10), 10, 'churn 10% a month = 10 months'); eq(C.expectedMonths('', 25), 4, 'churn 25% = 4 months'); eq(C.expectedMonths('', ''), 0, 'neither entered = 0 (no guess)');
near(C.monthlyPrice({ kind: 'program', price: 600, weeks: 12 }), 600 / (12 / (52 / 12)), '12-week program of 600 = about 216.67 a month', 0.01); eq(C.monthlyPrice({ kind: 'program', price: 600, weeks: 0 }), 0, 'program with no weeks = 0'); eq(C.monthlyPrice({ kind: 'monthly', price: -5 }), 0, 'negative price clamped');
// crossover: per-client plan A (0 + 5/client) vs flat plan B (69): 13.8 clients
const A = { name: 'Per client', monthly: 0, perClient: 5, txnPct: 0 }, B = { name: 'Flat', monthly: 69, perClient: 0, txnPct: 0 };
eq(C.crossover(A, B, 120), 13.8, 'per-client $5 vs flat $69 cross at 13.8 clients'); eq(C.platformCost(A, 14, 120) > C.platformCost(B, 14, 120), true, 'at 14 clients the flat plan is cheaper'); eq(C.platformCost(A, 13, 120) < C.platformCost(B, 13, 120), true, 'at 13 clients the per-client plan is cheaper');
eq(C.cheapest([A, B], 10, 120).name, 'Per client', 'cheapest at 10'); eq(C.cheapest([A, B], 20, 120).name, 'Flat', 'cheapest at 20'); eq(C.cheapest([], 10, 120), null, 'no platforms');
eq(C.crossover({ monthly: 69, txnPct: 2.9 }, { monthly: 35, txnPct: 2.9 }, 120), null, 'same slope never crosses'); eq(C.crossover({ monthly: 35, perClient: 0 }, { monthly: 69, perClient: 0 }, 120), null, 'two flat fees never cross');
near(C.crossover({ monthly: 0, txnPct: 8 }, { monthly: 69, txnPct: 2.9 }, 120), 69 / (0.08 * 120 - 0.029 * 120), 'transaction-percent plan vs flat + small percent', 0.01); eq(C.crossover(A, { monthly: 5000, perClient: 0 }, 120, 100), null, 'crossover beyond the range is not reported');
eq(C.capacity({ checkins: 4, minutes: 15 }, 10), 43, '10 hours a week / (4 x 15 min per month = 1 hour a month = 0.23 h/week) = 43 clients'); eq(C.capacity({ checkins: 0, minutes: 15 }, 10), null, 'no check-ins: no capacity figure'); eq(C.capacity({ checkins: 4, minutes: 15 }, 0), 0, '0 hours = 0 clients');
eq(C.table(pkg, pf, [5, 10, 20], 0).map(r => r.clients), [5, 10, 20], 'table rows'); near(C.table(pkg, pf, [10], 0)[0].profit, 1200 - (69 + 0.029 * 1200), 'table profit at 10 clients');
const csv = C.toCsv({ checkins: 1, minutes: 10, price: 50 }, { monthly: 10 }, [2], 0); eq(csv.split('\r\n').length, 2, 'csv rows'); eq(C.csvCell('=1+1'), "'=1+1", 'csv guard');
eq(/NaN|undefined|Infinity/.test(JSON.stringify(C.plan({}, {}, 5, ''))), false, 'blank inputs: no NaN');
console.log(n + ' assertions, ' + bad + ' failed'); process.exit(bad ? 1 : 0);
