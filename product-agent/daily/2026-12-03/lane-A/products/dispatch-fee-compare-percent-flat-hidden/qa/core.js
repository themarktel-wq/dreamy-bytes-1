// ---- CORE (pure functions, unit-tested in Node) ----
var WEEKS_PER_MONTH = 52 / 12;
function num(v, d) { var n = Number(String(v === null || v === undefined ? '' : v).replace(/,/g, '')); return (v === '' || v === null || v === undefined || !isFinite(n)) ? (d === undefined ? 0 : d) : n; }
function r2(x) { return Math.round((x + 1e-9) * 100) / 100; }
// weekly cost of a plan at a weekly gross: base = max(percent part + flat, minimum), then the weekly tech fee is added
function weeklyCost(p, gross) { var g = Math.max(0, num(gross)); var base = g * Math.max(0, num(p.pct)) / 100 + Math.max(0, num(p.flat)); base = Math.max(base, Math.max(0, num(p.minFee))); return base + Math.max(0, num(p.tech)); }
function totalCost(p, gross, weeks) { var w = Math.max(1, Math.round(num(weeks, 12))); return weeklyCost(p, gross) * w + Math.max(0, num(p.setup)); }
function effectivePct(p, gross, weeks) { var w = Math.max(1, Math.round(num(weeks, 12))), g = num(gross) * w; return g > 0 ? totalCost(p, gross, w) / g * 100 : 0; }
// cost per week with setup spread over the horizon (used for crossover so one-time fees are counted)
function weeklyEquivalent(p, gross, weeks) { var w = Math.max(1, Math.round(num(weeks, 12))); return weeklyCost(p, gross) + Math.max(0, num(p.setup)) / w; }
// crossover weekly gross where plan a and plan b cost the same (piecewise linear because of minimum fees); null if they never cross
function crossover(a, b, weeks, maxGross) {
  var hi = Math.max(1, num(maxGross, 100000)), pts = [0, hi];
  [a, b].forEach(function (p) { var pc = Math.max(0, num(p.pct)) / 100; if (pc > 0 && num(p.minFee) > 0) { var k = (num(p.minFee) - Math.max(0, num(p.flat))) / pc; if (k > 0 && k < hi) pts.push(k); } });
  pts.sort(function (x, y) { return x - y; });
  var d = function (g) { return weeklyEquivalent(a, g, weeks) - weeklyEquivalent(b, g, weeks); };
  for (var i = 0; i < pts.length - 1; i++) {
    var lo = pts[i], up = pts[i + 1], dl = d(lo), du = d(up);
    if (Math.abs(dl) < 1e-9 && Math.abs(du) < 1e-9) continue; // identical across this stretch
    if (Math.abs(dl) < 1e-9) return r2(lo);
    if (dl * du < 0 || Math.abs(du) < 1e-9) return r2(lo + (up - lo) * (dl / (dl - du)));
  }
  return null;
}
function bestPlan(plans, gross, weeks) { var best = null; plans.forEach(function (p, i) { var c = weeklyEquivalent(p, gross, weeks); if (best === null || c < best.cost - 1e-9) best = { index: i, name: p.name, cost: c }; }); return best; }
function compare(plans, o) {
  var weeks = Math.max(1, Math.round(num(o.weeks, 12))), g = num(o.gross);
  var rows = plans.map(function (p) { return { name: p.name, weekly: r2(weeklyCost(p, g)), total: r2(totalCost(p, g, weeks)), effPct: r2(effectivePct(p, g, weeks)), headlinePct: num(p.pct) }; });
  var cross = []; for (var i = 0; i < plans.length; i++) for (var j = i + 1; j < plans.length; j++) { var x = crossover(plans[i], plans[j], weeks, o.maxGross); if (x !== null) cross.push({ a: plans[i].name, b: plans[j].name, gross: x }); }
  var scen = [['low', o.low], ['average', o.gross], ['high', o.high]].filter(function (s) { return num(s[1]) > 0; }).map(function (s) { var bp = bestPlan(plans, num(s[1]), weeks); return { label: s[0], gross: num(s[1]), best: bp ? bp.name : '', cost: bp ? r2(bp.cost) : 0 }; });
  return { weeks: weeks, rows: rows, cross: cross, scenarios: scen };
}
// dispatcher side: percent needed to reach a monthly target, and the flat weekly fee that would do the same
function dispatcherNeeds(o) {
  var trucks = Math.max(0, num(o.trucks)), gross = Math.max(0, num(o.gross)), target = Math.max(0, num(o.target)) + Math.max(0, num(o.costs));
  var monthlyGross = trucks * gross * WEEKS_PER_MONTH;
  return { monthlyGross: r2(monthlyGross), neededMonthly: r2(target), pct: monthlyGross > 0 ? r2(target / monthlyGross * 100) : null, flatWeekly: trucks > 0 ? r2(target / (trucks * WEEKS_PER_MONTH)) : null };
}
function summaryText(plans, o, cur) { var c = compare(plans, o), L = ['DISPATCH FEE COMPARISON', 'Average weekly gross: ' + cur + ' ' + num(o.gross).toFixed(2) + ' | Horizon: ' + c.weeks + ' weeks', ''];
  c.rows.forEach(function (r) { L.push(r.name + ': ' + cur + ' ' + r.weekly.toFixed(2) + '/week, ' + cur + ' ' + r.total.toFixed(2) + ' over ' + c.weeks + ' weeks, real cost ' + r.effPct.toFixed(2) + '% of gross (headline ' + r.headlinePct + '%)'); });
  L.push(''); c.cross.forEach(function (x) { L.push(x.a + ' and ' + x.b + ' cost the same at about ' + cur + ' ' + x.gross.toFixed(2) + ' weekly gross'); });
  if (!c.cross.length) L.push('No crossover: one plan is always cheaper in the range checked.'); L.push(''); c.scenarios.forEach(function (s) { L.push('At ' + s.label + ' gross ' + cur + ' ' + s.gross.toFixed(2) + ': cheapest is ' + s.best); });
  L.push('', 'Numbers come from the plans you entered. Not legal or financial advice.'); return L.join('\n'); }
function csvCell(v) { var s = v === null || v === undefined ? '' : String(v); if (/^[=+\-@\t\r]/.test(s)) s = "'" + s; if (/[",\n\r]/.test(s)) s = '"' + s.replace(/"/g, '""') + '"'; return s; }
function toCsv(plans, o) { var c = compare(plans, o), L = [['Plan', 'Weekly cost', 'Total cost', 'Weeks', 'Real % of gross', 'Headline %'].join(',')]; c.rows.forEach(function (r) { L.push([r.name, r.weekly, r.total, c.weeks, r.effPct, r.headlinePct].map(csvCell).join(',')); }); return L.join('\r\n'); }
if (typeof module !== 'undefined') module.exports = { weeklyCost: weeklyCost, totalCost: totalCost, effectivePct: effectivePct, crossover: crossover, bestPlan: bestPlan, compare: compare, dispatcherNeeds: dispatcherNeeds, summaryText: summaryText, csvCell: csvCell, toCsv: toCsv, WEEKS_PER_MONTH: WEEKS_PER_MONTH };
