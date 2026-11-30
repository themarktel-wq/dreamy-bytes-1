const C = require('./core.js'); let n = 0, bad = 0;
function near(a, b, m, t) { n++; t = t || 1e-9; if (!(Math.abs(a - b) <= t)) { bad++; console.log('FAIL', m, 'got', a, 'expected', b); } }
function eq(a, b, m) { n++; if (JSON.stringify(a) !== JSON.stringify(b)) { bad++; console.log('FAIL', m, 'got', JSON.stringify(a), 'expected', JSON.stringify(b)); } }
const P = { perLb: { rate: 2.25, minOrder: 30, deliveryFee: 8, bulkyFee: 10 }, perBag: { bagPrice: 32, bagLimit: 20, overPerLb: 1.5, minOrder: 30, deliveryFee: 8, bulkyFee: 10 }, perItem: { itemPrice: 1.5, minOrder: 30, deliveryFee: 8, bulkyFee: 10 } };
const K = { wage: 18, minPerLb: 2, minPerOrder: 6, utilPerLb: 0.30, suppliesPerOrder: 0.75, bulkyCost: 2, deliveryCost: 6, feePct: 3, lbsPerMachineHour: 25 };
const O = { name: 'Std', perWeek: 10, lbs: 15, bags: 1, garments: 20, bulky: 1, deliveredPct: 50 };
// revenue by model (hand calculated)
near(C.revenue('perLb', O, P), 33.75 + 10 + 4, 'per pound: 15 x 2.25 = 33.75 (above the 30 minimum) + bulky 10 + half-delivery 4 = 47.75');
near(C.revenue('perBag', O, P), 32 + 10 + 4, 'per bag: 1 bag 32 (15 lb is under the 20 lb limit) + 10 + 4 = 46');
near(C.revenue('perItem', O, P), 30 + 10 + 4, 'per item: 20 x 1.5 = 30 + 10 + 4 = 44');
near(C.revenue('perLb', Object.assign({}, O, { lbs: 8 }), P), 30 + 14, 'minimum order applies: 8 lb x 2.25 = 18 -> 30, + 14');
near(C.revenue('perBag', Object.assign({}, O, { lbs: 26 }), P), 32 + 6 * 1.5 + 14, 'overweight bag: 26 lb on one 20 lb bag adds 6 x 1.5 = 9');
near(C.revenue('perBag', Object.assign({}, O, { bags: 2, lbs: 26 }), P), 64 + 14, 'two bags hold 40 lb: no overweight charge');
near(C.revenue('perLb', Object.assign({}, O, { deliveredPct: 0, bulky: 0 }), P), 33.75, 'no delivery, no bulky');
near(C.revenue('perLb', Object.assign({}, O, { deliveredPct: 150 }), P), 33.75 + 10 + 8, 'delivered share capped at 100%');
// cost parts
const rev = C.revenue('perLb', O, P), parts = C.orderCost(O, rev, K);
near(parts.labor, (2 * 15 + 6) / 60 * 18, 'labor 36 min x 18/h = 10.80'); near(parts.util, 4.5, 'utilities 0.30 x 15'); near(parts.supplies, 0.75, 'supplies'); near(parts.bulky, 2, 'bulky extra cost'); near(parts.delivery, 3, 'delivery cost 6 x 50%'); near(parts.fees, 0.03 * 47.75, 'card fee on revenue');
near(C.totalCost(parts), 10.8 + 4.5 + 0.75 + 2 + 3 + 1.4325, 'total cost 22.4825'); near(C.machineHours(O, K), 0.6, 'machine hours 15 / 25');
// analysis across models and a two-type mix
const mix = [O, { name: 'Large', perWeek: 5, lbs: 40, bags: 2, garments: 55, bulky: 0, deliveredPct: 100 }];
const a = C.analyze(mix, P, K); const pl = a.models[0], pb = a.models[1], pi = a.models[2];
near(pl.rows[0].profit, 47.75 - 22.4825, 'per-lb Std profit 25.2675'); near(pl.rows[0].margin, (47.75 - 22.4825) / 47.75, 'per-lb Std margin');
// Large per lb: rev = 40 x 2.25 = 90 + delivery 8 = 98; cost: labor (80+6)/60 x 18 = 25.8, util 12, supplies .75, bulky 0, delivery 6, fee 2.94
near(pl.rows[1].revenue, 98, 'large per-lb revenue 98'); near(pl.rows[1].cost, 25.8 + 12 + 0.75 + 0 + 6 + 2.94, 'large cost 47.49'); near(pl.rows[1].profit, 98 - 47.49, 'large profit 50.51');
near(pl.weekly.revenue, 10 * 47.75 + 5 * 98, 'weekly revenue 967.50'); near(pl.weekly.profit, 10 * 25.2675 + 5 * 50.51, 'weekly profit 505.175'); near(pl.weekly.orders, 15, '15 orders'); near(pl.weekly.profitPerOrder, (10 * 25.2675 + 5 * 50.51) / 15, 'profit per order');
near(pl.weekly.machineHours, 10 * 0.6 + 5 * 1.6, 'machine hours 14'); near(pl.weekly.profitPerMachineHour, pl.weekly.profit / 14, 'profit per machine hour');
// per bag Large: 2 bags 64 + (40 - 40 = 0) = 64 + delivery 8 = 72 (cheaper than per lb 98 for heavy orders)
near(pb.rows[1].revenue, 72, 'large per-bag revenue 72'); near(pi.rows[1].revenue, 55 * 1.5 + 8, 'large per-item revenue 90.5');
eq(a.best, 'perLb', 'best model by weekly profit');
// edge cases
const z = C.analyze([], P, K); eq([z.best, z.models[0].weekly.orders, z.models[0].weekly.margin], [null, 0, null], 'no orders');
const blank = C.analyze([{ name: 'x', perWeek: '', lbs: '', bags: '', garments: '', bulky: '', deliveredPct: '' }], { perLb: {}, perBag: {}, perItem: {} }, {}); eq(JSON.stringify(blank).includes('NaN'), false, 'blank inputs: no NaN');
near(C.machineHours(O, Object.assign({}, K, { lbsPerMachineHour: 0 })), 0, 'no machine capacity: 0 hours, no divide by zero');
const free = C.analyze([O], { perLb: { rate: 0, minOrder: 0 }, perBag: {}, perItem: {} }, K); eq(free.models[0].rows[0].margin, null, 'zero revenue: margin n/a');
console.log(n + ' assertions, ' + bad + ' failed'); process.exit(bad ? 1 : 0);
