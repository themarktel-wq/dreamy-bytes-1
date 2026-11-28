const C = require('./core.js'); let n = 0, bad = 0;
function near(a, b, m, t) { n++; t = t || 1e-9; if (!(Math.abs(a - b) <= t)) { bad++; console.log('FAIL', m, 'got', a, 'expected', b); } }
function eq(a, b, m) { n++; if (JSON.stringify(a) !== JSON.stringify(b)) { bad++; console.log('FAIL', m, 'got', JSON.stringify(a), 'expected', JSON.stringify(b)); } }
const S = { labor: 25, vehicle: 8, overhead: 12, serviceMin: 30, driveMin: 20, materials: 6, initMin: 60, initMaterials: 15, margin: 35, callbackPct: 10, roundStep: 0 };
near(C.hourlyCost(S), 45, 'hourly cost 25+8+12'); near(C.visitCost(S), 50 / 60 * 45 + 6, 'visit cost 43.5'); near(C.visitCost(S), 43.5, 'visit cost = 43.50');
near(C.initialCost(S), 80 / 60 * 45 + 15, 'initial cost = 75');
near(C.annualCost(4, S), 4 * 43.5 * 1.1, 'quarterly annual cost 191.4'); near(C.annualCost(4, S, 0), 174, 'with 0% callbacks 174'); near(C.annualCost(12, S, 20), 12 * 43.5 * 1.2, 'monthly at 20% callbacks');
let p = C.plan(4, S); near(p.annualCost, 191.4, 'plan cost'); near(p.annualPrice, 191.4 / 0.65, 'annual price at 35% margin = 294.4615'); near(p.perVisit, 191.4 / 0.65 / 4, 'per visit 73.6154'); near(p.margin, 0.35, 'margin back to 35%'); near(p.profit, 191.4 / 0.65 - 191.4, 'profit');
// rounding up to the next $5 per visit raises price and margin
const S5 = Object.assign({}, S, { roundStep: 5 }); p = C.plan(4, S5); near(p.perVisitRaw, 73.6153846153846, 'raw per visit', 1e-9); near(p.perVisit, 75, 'rounded up to 75'); near(p.annualPrice, 300, 'annual 300'); near(p.margin, (300 - 191.4) / 300, 'margin after rounding 36.2%');
near(C.roundUp(75, 5), 75, 'exact multiple stays'); near(C.roundUp(75.01, 5), 80, 'just above goes up'); near(C.roundUp(10, 0), 10, 'no rounding when step 0'); near(C.roundUp(0.1 + 0.2, 0.3), 0.3, 'float safe');
// margin and callbacks
let m = C.marginAt(300, 4, S); near(m.margin, (300 - 191.4) / 300, 'margin at 300'); near(m.profit, 108.6, 'profit at 300');
near(C.breakEvenCallback(300, 4, S), (300 / 174 - 1) * 100, 'break-even callback % = 72.41'); near(C.breakEvenCallback(174, 4, S), 0, 'priced at cost: 0% callbacks to break even'); near(C.breakEvenCallback(150, 4, S), (150 / 174 - 1) * 100, 'priced below cost: negative');
const sens = C.sensitivity(4, S, 300, [0, 10, 20]); near(sens[0].profit, 126, 'profit at 0% callbacks'); near(sens[1].profit, 108.6, 'at 10%'); near(sens[2].cost, 208.8, 'cost at 20%'); near(sens[2].margin, (300 - 208.8) / 300, 'margin at 20%');
// first year with initial fee
const fy = C.firstYear(4, S, 99); near(fy.revenue, 191.4 / 0.65 + 99, 'first-year revenue'); near(fy.cost, 191.4 + 75, 'first-year cost'); near(fy.profit, fy.revenue - fy.cost, 'first-year profit');
// comparison across frequencies keeps margin constant when no rounding
for (const v of [4, 6, 12]) near(C.plan(v, S).margin, 0.35, 'margin 35% for ' + v + ' visits');
// per-visit price falls as visits... (same per-visit cost) -> per-visit price constant when unrounded
near(C.plan(4, S).perVisit, C.plan(12, S).perVisit, 'per-visit price same for any frequency when cost per visit is equal');
// edge cases
eq(C.plan(0, S).annualPrice, null, 'zero visits: no price'); eq(C.plan(4, Object.assign({}, S, { margin: 100 })).annualPrice !== null, true, 'margin clamped to 95%, still a price'); near(C.plan(4, Object.assign({}, S, { margin: 100 })).margin, 0.95, 'margin clamped at 95%');
near(C.plan(4, Object.assign({}, S, { margin: 0 })).annualPrice, 191.4, 'zero margin: price = cost'); near(C.plan('4.9', S).visits, 4, 'visits floored');
eq(JSON.stringify(C.plan(4, { labor: '', vehicle: '', overhead: '', serviceMin: '', driveMin: '', materials: '', margin: '', callbackPct: '' })).includes('NaN'), false, 'blank inputs: no NaN');
eq(C.marginAt(0, 4, S), null, 'no price: no margin'); eq(C.breakEvenCallback(300, 0, S), null, 'no visits: no break-even');
console.log(n + ' assertions, ' + bad + ' failed'); process.exit(bad ? 1 : 0);
