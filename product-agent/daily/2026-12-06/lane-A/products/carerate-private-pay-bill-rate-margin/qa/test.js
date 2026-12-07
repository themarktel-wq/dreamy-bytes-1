const C = require('./core.js'); let n = 0, bad = 0;
function eq(a, b, m) { n++; if (JSON.stringify(a) !== JSON.stringify(b)) { bad++; console.log('FAIL', m, 'got', JSON.stringify(a), 'expected', JSON.stringify(b)); } }
function near(a, b, m, t) { n++; t = t || 0.006; if (!(Math.abs(a - b) <= t)) { bad++; console.log('FAIL', m, 'got', a, 'expected', b); } }
const I = { wage: 18, burdenPct: 20, insurancePerHour: 0.5, mileagePerShift: 4, avgShiftHours: 4, recruitPerHour: 0.4, monthlyOverhead: 6000, billableHoursMonth: 1200, targetMargin: 30, currentRate: 38 };
let c = C.costs(I);
near(c.items.burden, 3.6, 'burden 20% of 18 = 3.6'); near(c.items.mileage, 1, 'mileage 4 per 4h shift = 1/h'); near(c.items.overhead, 5, 'overhead 6000/1200 = 5/h'); near(c.loaded, 28.5, 'loaded 18+3.6+0.5+1+0.4+5 = 28.5');
near(C.rateForMargin(c.loaded, 30), 40.714, 'rate at 30% margin = 28.5/0.7', 0.001); near(C.rateForMargin(c.loaded, 0), 28.5, '0% margin = cost'); eq(C.rateForMargin(c.loaded, 100), null, '100% margin impossible'); eq(C.rateForMargin(c.loaded, -5), null, 'negative margin rejected');
near(C.marginAt(c.loaded, 38), 25, 'margin at 38 = 25%'); near(C.marginAt(c.loaded, 28.5), 0, 'margin at cost = 0'); near(C.marginAt(c.loaded, 25), -14, 'below cost = negative margin'); eq(C.marginAt(c.loaded, 0), null, 'no rate = n/a');
// shift minimum: 2h worked, 4h minimum, rate 38. revenue 152. variable (18+3.6+.5+.4)=22.5 x2 = 45; overhead 5x4 = 20; mileage 4 -> cost 69; profit 83; margin 54.61
let s = C.shiftResult(I, 38, 2, 4, false); eq([s.billed, s.revenue, s.cost, s.profit, s.marginPct, s.effectivePerWorkedHour], [4, 152, 69, 83, 54.61, 76], '2h shift with 4h minimum billing, caregiver paid for worked hours');
// pay the caregiver the minimum too: variable 22.5 x 4 = 90 + 20 + 4 = 114; profit 38; margin 25
s = C.shiftResult(I, 38, 2, 4, true); eq([s.cost, s.profit, s.marginPct], [114, 38, 25], 'caregiver also paid for 4h: margin 25%');
s = C.shiftResult(I, 38, 6, 4, false); eq([s.billed, s.revenue, s.cost, s.marginPct], [6, 228, 169, 25.88], 'shift longer than minimum bills actual hours (135 + 30 + 4 = 169; profit 59)');
eq(C.shiftResult(I, 38, 0, 0, false).marginPct, null, 'zero-hour shift: no divide by zero');
// weekend premium: wage 18 +25% = 22.5, burden 4.5 -> loaded 22.5+4.5+.5+1+.4+5 = 33.9; base rate 38 + 20% = 45.6 -> margin (45.6-33.9)/45.6 = 25.66%
let p = C.premiumRate(I, 25, 20, 38); eq([p.loaded, p.rate, p.marginPct], [33.9, 45.6, 25.66], 'weekend: 25% pay premium, 20% client uplift');
eq(C.premiumRate(I, 0, 0, 38).marginPct, 25, 'no premium, no uplift = same margin');
// table
let t = C.rateTable(I, 16, 1, 4, 30); eq(t.map(r => r.wage), [16, 17, 18, 19], 'wage steps'); near(t[2].loaded, 28.5, 'row at wage 18 matches loaded'); near(t[0].loaded, 16 * 1.2 + 0.5 + 1 + 0.4 + 5, 'row at wage 16'); eq(C.rateTable(I, 10, 1, 100, 30).length, 25, 'table capped at 25 rows');
// blanks and negatives
c = C.costs({}); eq(c.loaded, 0, 'blank inputs = 0'); eq(C.rateForMargin(0, 30), 0, 'zero cost = zero rate');
c = C.costs({ wage: 20, mileagePerShift: 5, avgShiftHours: 0, monthlyOverhead: 1000, billableHoursMonth: 0 }); eq(c.items.mileage + c.items.overhead, 0, 'zero divisors handled'); eq(c.warnings.length, 2, 'both divisor warnings');
eq(C.costs({ wage: -5, burdenPct: -10 }).loaded, 0, 'negatives clamped');
const tx = C.sheetText(I, {}, 'USD'); eq(/Loaded cost per hour: USD 28.50/.test(tx) && /Rate that reaches the target: USD 40.71/.test(tx) && /margin of 25%/.test(tx) && /No market rates are asserted/.test(tx) && !/undefined|NaN/.test(tx), true, 'rate sheet text');
eq(C.toCsv(I, 18, 1, 2).split('\r\n').length, 3, 'csv rows'); eq(C.csvCell('=1+1'), "'=1+1", 'csv guard');
console.log(n + ' assertions, ' + bad + ' failed'); process.exit(bad ? 1 : 0);
