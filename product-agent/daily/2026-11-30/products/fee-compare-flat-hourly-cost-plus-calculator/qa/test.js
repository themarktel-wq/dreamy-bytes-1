const C = require('./core.js'); let n = 0, bad = 0;
function near(a, b, m, t) { n++; t = t || 1e-9; if (!(Math.abs(a - b) <= t)) { bad++; console.log('FAIL', m, 'got', a, 'expected', b); } }
function eq(a, b, m) { n++; if (JSON.stringify(a) !== JSON.stringify(b)) { bad++; console.log('FAIL', m, 'got', JSON.stringify(a), 'expected', JSON.stringify(b)); } }
const phases = [{ hours: 8 }, { hours: 20 }, { hours: 12 }, { hours: 10 }, { hours: 6 }, { hours: 4 }]; near(C.totalHours(phases), 60, 'phase hours total 60'); near(C.totalHours([{ hours: -5 }, { hours: '' }, { hours: 'x' }]), 0, 'bad hours ignored');
const inp = { rate: 100, flatFee: 6000, spend: 20000, markupPct: 25, budget: 40000, pctFee: 12, hourlyCapPct: '', targetRate: 90 };
let m = C.models(inp, 60, 60); const by = k => m.find(x => x.key === k);
near(by('flat').fee, 6000, 'flat fee'); near(by('hourly').fee, 6000, 'hourly 60 x 100'); near(by('costplus').fee, 5000, 'cost-plus 20000 x 25%'); near(by('percent').fee, 4800, 'percent 40000 x 12%');
near(by('flat').eff, 100, 'flat effective 100/h'); near(by('hourly').eff, 100, 'hourly 100/h'); near(by('costplus').eff, 5000 / 60, 'cost-plus 83.33/h'); near(by('percent').eff, 80, 'percent 80/h');
eq(C.best(m), 'flat', 'tie at 100: first (flat) wins');
// +20% hours
let c = C.compare(inp, 60, 20); near(c.hoursRisk, 72, 'risk hours 72'); const r = k => c.rows.find(x => x.key === k);
near(r('flat').effRisk, 6000 / 72, 'flat at 72h = 83.33'); near(r('hourly').feeRisk, 7200, 'hourly bills the extra hours'); near(r('hourly').effRisk, 100, 'hourly stays 100/h'); near(r('costplus').effRisk, 5000 / 72, 'cost-plus 69.44'); near(r('percent').effRisk, 4800 / 72, 'percent 66.67');
near(r('flat').effDrop, 6000 / 72 - 100, 'flat drop -16.67'); near(r('hourly').effDrop, 0, 'hourly no drop'); eq([c.bestBase, c.bestRisk], ['flat', 'hourly'], 'flat best at base (tie order), hourly best when hours grow');
// hourly with a cap at estimate + 10%: bill at most 66 hours of 72
const capped = Object.assign({}, inp, { hourlyCapPct: 10 }); c = C.compare(capped, 60, 20); near(c.rows.find(x => x.key === 'hourly').feeRisk, 6600, 'hourly capped: 66 x 100 = 6600'); near(c.rows.find(x => x.key === 'hourly').effRisk, 6600 / 72, 'capped hourly effective 91.67/h');
near(C.compare(capped, 60, 5).rows.find(x => x.key === 'hourly').feeRisk, 6300, 'cap not reached at +5%: 63 x 100');
near(C.compare(Object.assign({}, inp, { hourlyCapPct: 0 }), 60, 20).rows.find(x => x.key === 'hourly').feeRisk, 6000, 'cap 0% = bills the estimate only');
// break-even
near(C.breakEvenHours(6000, 90), 66.6666666667, 'flat 6000 at target 90/h pays for 66.67 hours', 1e-9); eq(C.breakEvenHours(6000, 0), null, 'no target: no break-even');
// edge cases
m = C.models(inp, 0, 0); eq(m.every(x => x.eff === null), true, 'zero hours: no effective rate'); eq(C.best(m), null, 'no best with zero hours');
c = C.compare({ rate: '', flatFee: '', spend: '', markupPct: '', budget: '', pctFee: '', hourlyCapPct: '' }, 40, ''); eq(JSON.stringify(c).includes('NaN'), false, 'blank inputs: no NaN'); eq(c.hoursRisk, 40, 'blank overrun = 0%');
near(C.compare(inp, 60, -50).hoursRisk, 60, 'negative overrun treated as 0');
// ordering: percent best when budget is large
eq(C.best(C.models(Object.assign({}, inp, { budget: 200000 }), 60, 60)), 'percent', 'large budget: percentage fee pays most');
console.log(n + ' assertions, ' + bad + ' failed'); process.exit(bad ? 1 : 0);
