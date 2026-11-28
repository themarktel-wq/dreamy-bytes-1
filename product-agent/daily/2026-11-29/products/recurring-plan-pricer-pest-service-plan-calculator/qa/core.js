// ---- CORE (pure functions, unit-tested in Node) ----
function num(v, d) { var n = Number(v); return (v === '' || v === null || v === undefined || !isFinite(n)) ? (d === undefined ? 0 : d) : n; }
// s: {labor, vehicle, overhead (all per hour), serviceMin, driveMin, materials, initMin, initMaterials, margin (0-0.95 as %), callbackPct, roundStep}
function hourlyCost(s) { return Math.max(0, num(s.labor)) + Math.max(0, num(s.vehicle)) + Math.max(0, num(s.overhead)); }
function visitCost(s) { return (Math.max(0, num(s.serviceMin)) + Math.max(0, num(s.driveMin))) / 60 * hourlyCost(s) + Math.max(0, num(s.materials)); }
function initialCost(s) { return (Math.max(0, num(s.initMin)) + Math.max(0, num(s.driveMin))) / 60 * hourlyCost(s) + Math.max(0, num(s.initMaterials)); }
function marginFrac(s) { return Math.min(95, Math.max(0, num(s.margin))) / 100; }
function annualCost(visits, s, callbackPct) { var cb = callbackPct === undefined ? s.callbackPct : callbackPct; return Math.max(0, num(visits)) * visitCost(s) * (1 + Math.max(0, num(cb)) / 100); }
function priceFor(cost, marginF) { return marginF >= 1 ? null : cost / (1 - marginF); }
function roundUp(x, step) { step = num(step); if (!(step > 0)) return x; return Math.ceil(x / step - 1e-9) * step; }
function plan(visits, s) {
  var v = Math.max(0, Math.floor(num(visits))), cost = annualCost(v, s), mf = marginFrac(s), raw = v > 0 ? priceFor(cost, mf) : null;
  if (raw === null) return { visits: v, annualCost: cost, perVisitRaw: null, perVisit: null, annualPrice: null, margin: null, profit: null };
  var pvRaw = raw / v, pv = roundUp(pvRaw, s.roundStep), annual = pv * v;
  return { visits: v, annualCost: cost, perVisitRaw: pvRaw, perVisit: pv, annualPrice: annual, profit: annual - cost, margin: annual > 0 ? (annual - cost) / annual : null };
}
// margin at a price you already charge
function marginAt(annualPrice, visits, s, callbackPct) { var p = num(annualPrice), c = annualCost(visits, s, callbackPct); return p > 0 ? { profit: p - c, margin: (p - c) / p } : null; }
function breakEvenCallback(annualPrice, visits, s) { var base = annualCost(visits, s, 0); return base > 0 ? (num(annualPrice) / base - 1) * 100 : null; }
function sensitivity(visits, s, annualPrice, levels) { return levels.map(function (cb) { var c = annualCost(visits, s, cb), p = num(annualPrice); return { callbackPct: cb, cost: c, profit: p - c, margin: p > 0 ? (p - c) / p : null }; }); }
function firstYear(visits, s, initialFee) { var p = plan(visits, s); if (p.annualPrice === null) return null; var rev = p.annualPrice + Math.max(0, num(initialFee)), cost = p.annualCost + initialCost(s); return { revenue: rev, cost: cost, profit: rev - cost, margin: rev > 0 ? (rev - cost) / rev : null }; }
if (typeof module !== 'undefined') module.exports = { num: num, hourlyCost: hourlyCost, visitCost: visitCost, initialCost: initialCost, annualCost: annualCost, priceFor: priceFor, roundUp: roundUp, plan: plan, marginAt: marginAt, breakEvenCallback: breakEvenCallback, sensitivity: sensitivity, firstYear: firstYear };
