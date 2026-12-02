const C = require('./core.js'); let n = 0, bad = 0;
function eq(a, b, m) { n++; if (JSON.stringify(a) !== JSON.stringify(b)) { bad++; console.log('FAIL', m, 'got', JSON.stringify(a), 'expected', JSON.stringify(b)); } }
function near(a, b, m, t) { n++; t = t || 0.006; if (!(Math.abs(a - b) <= t)) { bad++; console.log('FAIL', m, 'got', a, 'expected', b); } }
const pct = { name: 'Percent', pct: 8 }, flat = { name: 'Flat', flat: 350, tech: 50 };
eq(C.weeklyCost(pct, 6000), 480, '8% of 6000 = 480'); eq(C.weeklyCost(flat, 6000), 400, 'flat 350 + tech 50 = 400');
eq(C.crossover(pct, flat, 12), 5000, 'crossover (350+50)/0.08 = 5000');
eq(C.weeklyCost(pct, 5000), C.weeklyCost(flat, 5000), 'equal cost at the crossover');
eq(C.bestPlan([pct, flat], 6000, 12).name, 'Flat', 'above 5000 the flat plan is cheaper'); eq(C.bestPlan([pct, flat], 4000, 12).name, 'Percent', 'below 5000 the percent plan is cheaper');
// hidden fees: 7% + 50 tech
const hid = { name: 'Percent+tech', pct: 7, tech: 50 }; eq(C.weeklyCost(hid, 5000), 400, '7% of 5000 + 50 = 400'); near(C.effectivePct(hid, 5000, 12), 8, 'real percent is 8, not the headline 7');
// setup fee counts over horizon
const setup = { name: 'Setup', pct: 5, setup: 600 }; eq(C.totalCost(setup, 4000, 12), 200 * 12 + 600, 'total = weekly x weeks + setup'); near(C.effectivePct(setup, 4000, 12), (2400 + 600) / 48000 * 100, 'effective incl. setup');
eq(C.crossover({ pct: 4, setup: 600 }, { pct: 5 }, 12), 5000, 'setup spread over 12 weeks: 0.04g + 50 = 0.05g -> 5000');
eq(C.crossover({ pct: 5, setup: 600 }, { pct: 4 }, 12), null, 'reverse: the plan with higher percent AND a setup fee is never cheaper');
eq(C.crossover({ pct: 8 }, { pct: 8 }, 12), null, 'identical plans never cross'); eq(C.crossover({ pct: 8 }, { flat: 100 }, 12, 1000), null, 'crossover beyond the checked range (1250) is not reported');
// minimum fee: plan M = 6% with minimum 300; plan F = flat 200. Linear parts: M = max(0.06g, 300). F = 200 constant. M>F for all g (min 300 > 200): no crossover
eq(C.crossover({ pct: 6, minFee: 300 }, { flat: 200 }, 12), null, 'minimum fee above flat: never cheaper');
// M2 = 6% min 100 vs flat 200: kink at 1666.67 (min active below). 0.06g = 200 -> g = 3333.33
near(C.crossover({ pct: 6, minFee: 100 }, { flat: 200 }, 12), 3333.33, 'crossover with a minimum fee that is not active there');
// minimum fee shifts crossover: M3 = 10% min 500 vs F2 = 400: 0.10g=400 would be 4000, but min 500 > 400 so M3 never below F2 -> null
eq(C.crossover({ pct: 10, minFee: 500 }, { flat: 400 }, 12), null, 'minimum fee removes the naive crossover at 4000');
eq(C.weeklyCost({ pct: 10, minFee: 500 }, 1000), 500, 'minimum fee applies (10% of 1000 = 100 < 500)'); eq(C.weeklyCost({ pct: 10, minFee: 500, tech: 25 }, 1000), 525, 'tech fee is added on top of the minimum');
eq(C.weeklyCost({ name: 'blank' }, 5000), 0, 'blank plan = 0'); eq(C.weeklyCost({ pct: -5, flat: -10 }, 1000), 0, 'negative inputs clamped'); eq(C.effectivePct(pct, 0, 12), 0, 'zero gross: no divide by zero'); eq(C.weeklyCost(pct, ''), 0, 'blank gross');
// compare()
const cmp = C.compare([pct, flat, hid], { gross: 6000, low: 3000, high: 9000, weeks: 12 });
eq(cmp.rows.map(r => [r.name, r.weekly, r.total, r.effPct]), [['Percent', 480, 5760, 8], ['Flat', 400, 4800, 6.67], ['Percent+tech', 470, 5640, 7.83]], 'compare rows at 6000 gross over 12 weeks');
eq(cmp.cross.map(x => [x.a, x.b, x.gross]), [['Percent', 'Flat', 5000], ['Percent', 'Percent+tech', 5000], ['Flat', 'Percent+tech', 5000]], 'all three pairs cross at 5000 (8% = 7% + 50 = 350 + 50 flat, hand-checked)');
eq(cmp.scenarios.map(s => [s.label, s.best]), [['low', 'Percent'], ['average', 'Flat'], ['high', 'Flat']], 'best plan per scenario'); eq(C.compare([pct], { gross: 1000 }).scenarios.length, 1, 'only entered scenarios shown');
// dispatcher side
const dn = C.dispatcherNeeds({ trucks: 5, gross: 6000, target: 3000 }); near(dn.monthlyGross, 5 * 6000 * 52 / 12, 'monthly gross under management'); near(dn.pct, 3000 / (5 * 6000 * 52 / 12) * 100, 'needed percent about 2.31', 0.01); near(dn.flatWeekly, 3000 / (5 * 52 / 12), 'flat weekly per truck', 0.01);
eq(C.dispatcherNeeds({ trucks: 0, gross: 6000, target: 3000 }).pct, null, 'no trucks: no percent'); near(C.dispatcherNeeds({ trucks: 1, gross: 5000, target: 500, costs: 500 }).pct, 1000 / (5000 * 52 / 12) * 100, 'costs add to the target', 0.01);
const tx = C.summaryText([pct, flat], { gross: 6000, low: 3000, weeks: 12 }, 'USD'); eq(/Percent: USD 480.00\/week/.test(tx) && /cost the same at about USD 5000.00/.test(tx) && /cheapest is Flat/.test(tx) && !/undefined|NaN/.test(tx), true, 'summary text');
const csv = C.toCsv([{ name: '=x,y', pct: 5 }], { gross: 1000 }); eq(csv.includes("\"'=x,y\""), true, 'csv guard and quoting');
console.log(n + ' assertions, ' + bad + ' failed'); process.exit(bad ? 1 : 0);
