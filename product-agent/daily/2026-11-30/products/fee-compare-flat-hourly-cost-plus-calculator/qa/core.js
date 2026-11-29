// ---- CORE (pure functions, unit-tested in Node) ----
function num(v, d) { var n = Number(v); return (v === '' || v === null || v === undefined || !isFinite(n)) ? (d === undefined ? 0 : d) : n; }
function totalHours(phases) { return phases.reduce(function (t, p) { return t + Math.max(0, num(p.hours)); }, 0); }
// inp: {rate (your hourly rate), flatFee, spend, markupPct, budget, pctFee, hourlyCapPct ('' = no cap), targetRate}
// hours: hours you really work; est: hours you estimated. Fees are computed from est (what you quoted) except hourly, which bills actual hours (up to the cap).
function models(inp, est, hours) {
  var rate = Math.max(0, num(inp.rate)), cap = (inp.hourlyCapPct === '' || inp.hourlyCapPct === null || inp.hourlyCapPct === undefined) ? null : Math.max(0, num(inp.hourlyCapPct)) / 100;
  var billed = cap === null ? hours : Math.min(hours, est * (1 + cap));
  var list = [
    { key: 'flat', label: 'Flat fee', fee: Math.max(0, num(inp.flatFee)) },
    { key: 'hourly', label: 'Hourly', fee: billed * rate },
    { key: 'costplus', label: 'Cost-plus (markup on product spend)', fee: Math.max(0, num(inp.spend)) * Math.max(0, num(inp.markupPct)) / 100 },
    { key: 'percent', label: 'Percentage of project budget', fee: Math.max(0, num(inp.budget)) * Math.max(0, num(inp.pctFee)) / 100 }
  ];
  list.forEach(function (m) { m.eff = hours > 0 ? m.fee / hours : null; });
  return list;
}
function best(list) { var b = null; list.forEach(function (m) { if (m.eff !== null && (b === null || m.eff > b.eff + 1e-9)) b = m; }); return b ? b.key : null; }
function compare(inp, est, overrunPct) {
  var over = Math.max(0, num(overrunPct)) / 100, hrsRisk = est * (1 + over), base = models(inp, est, est), risk = models(inp, est, hrsRisk);
  var rows = base.map(function (m, i) { var r = risk[i]; return { key: m.key, label: m.label, fee: m.fee, eff: m.eff, feeRisk: r.fee, effRisk: r.eff, effDrop: (m.eff !== null && r.eff !== null) ? r.eff - m.eff : null }; });
  return { rows: rows, hours: est, hoursRisk: hrsRisk, bestBase: best(base), bestRisk: best(risk) };
}
// hours at which a fee just pays your target hourly rate, and the cushion vs your estimate
function breakEvenHours(fee, targetRate) { var t = num(targetRate); return t > 0 ? fee / t : null; }
if (typeof module !== 'undefined') module.exports = { num: num, totalHours: totalHours, models: models, best: best, compare: compare, breakEvenHours: breakEvenHours };
