// ---- CORE (pure functions, unit-tested in Node) ----
function num(v, d) { var n = Number(v); return (v === '' || v === null || v === undefined || !isFinite(n)) ? (d === undefined ? 0 : d) : n; }
function pos(v) { return Math.max(0, num(v)); }
// order: {name, perWeek, lbs, bags, garments, bulky, deliveredPct}
// prices: {perLb:{rate,minOrder,deliveryFee,bulkyFee}, perBag:{bagPrice,bagLimit,overPerLb,minOrder,deliveryFee,bulkyFee}, perItem:{itemPrice,minOrder,deliveryFee,bulkyFee}}
function revenue(model, o, p) {
  var lbs = pos(o.lbs), base, q = p[model] || {};
  if (model === 'perLb') base = lbs * pos(q.rate);
  else if (model === 'perBag') base = pos(o.bags) * pos(q.bagPrice) + Math.max(0, lbs - pos(o.bags) * pos(q.bagLimit)) * pos(q.overPerLb);
  else base = pos(o.garments) * pos(q.itemPrice);
  base = Math.max(pos(q.minOrder), base);
  var del = Math.min(100, pos(o.deliveredPct)) / 100;
  return base + pos(o.bulky) * pos(q.bulkyFee) + del * pos(q.deliveryFee);
}
// costs: {wage, minPerLb, minPerOrder, utilPerLb, suppliesPerOrder, bulkyCost, deliveryCost, feePct, lbsPerMachineHour}
function orderCost(o, rev, c) {
  var lbs = pos(o.lbs), del = Math.min(100, pos(o.deliveredPct)) / 100;
  var labor = (pos(c.minPerLb) * lbs + pos(c.minPerOrder)) / 60 * pos(c.wage);
  return { labor: labor, util: pos(c.utilPerLb) * lbs, supplies: pos(c.suppliesPerOrder), bulky: pos(o.bulky) * pos(c.bulkyCost), delivery: del * pos(c.deliveryCost), fees: pos(c.feePct) / 100 * rev };
}
function totalCost(parts) { return parts.labor + parts.util + parts.supplies + parts.bulky + parts.delivery + parts.fees; }
function machineHours(o, c) { var cap = pos(c.lbsPerMachineHour); return cap > 0 ? pos(o.lbs) / cap : 0; }
var MODELS = [['perLb', 'Per pound'], ['perBag', 'Per bag'], ['perItem', 'Per item']];
function analyze(orders, p, c) {
  var out = MODELS.map(function (m) {
    var rows = orders.map(function (o) { var rev = revenue(m[0], o, p), cost = totalCost(orderCost(o, rev, c)), n = pos(o.perWeek); return { name: o.name, perWeek: n, revenue: rev, cost: cost, profit: rev - cost, margin: rev > 0 ? (rev - cost) / rev : null, machineHours: machineHours(o, c) }; });
    var orders_ = rows.reduce(function (t, r) { return t + r.perWeek; }, 0), rev = rows.reduce(function (t, r) { return t + r.revenue * r.perWeek; }, 0), cost = rows.reduce(function (t, r) { return t + r.cost * r.perWeek; }, 0), mh = rows.reduce(function (t, r) { return t + r.machineHours * r.perWeek; }, 0);
    return { key: m[0], label: m[1], rows: rows, weekly: { orders: orders_, revenue: rev, cost: cost, profit: rev - cost, margin: rev > 0 ? (rev - cost) / rev : null, profitPerOrder: orders_ > 0 ? (rev - cost) / orders_ : null, profitPerMachineHour: mh > 0 ? (rev - cost) / mh : null, machineHours: mh } };
  });
  var best = null; out.forEach(function (m) { if (m.weekly.orders > 0 && (best === null || m.weekly.profit > best.weekly.profit + 1e-9)) best = m; });
  return { models: out, best: best ? best.key : null };
}
if (typeof module !== 'undefined') module.exports = { num: num, revenue: revenue, orderCost: orderCost, totalCost: totalCost, machineHours: machineHours, analyze: analyze };
