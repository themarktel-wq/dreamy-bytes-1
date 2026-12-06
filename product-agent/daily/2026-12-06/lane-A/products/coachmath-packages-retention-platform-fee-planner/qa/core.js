// ---- CORE (pure functions, unit-tested in Node) ----
var WPM = 52 / 12; // weeks per month
function num(v, d) { var n = Number(String(v === null || v === undefined ? '' : v).replace(/,/g, '')); return (v === '' || v === null || v === undefined || !isFinite(n)) ? (d === undefined ? 0 : d) : n; }
function r2(x) { return Math.round((x + 1e-9) * 100) / 100; }
function pos(v) { return Math.max(0, num(v)); }
// monthly price of a package: monthly packages as entered; programs of W weeks spread over W/WPM months
function monthlyPrice(p) { if (p.kind === 'program') { var w = pos(p.weeks); return w > 0 ? pos(p.price) / (w / WPM) : 0; } return pos(p.price); }
// expected months a client stays: entered months, or 1 / monthly churn % when months is blank
function expectedMonths(months, churnPct) { var m = pos(months); if (m > 0) return m; var c = pos(churnPct); return c > 0 ? 100 / c : 0; }
function platformCost(pf, n, price) { n = Math.max(0, num(n)); return pos(pf.monthly) + pos(pf.perClient) * n + pos(pf.txnPct) / 100 * n * price; }
function ltv(price, months, txnPct) { return pos(price) * pos(months) * (1 - Math.min(100, pos(txnPct)) / 100); }
function plan(pkg, pf, n, tools) {
  var price = monthlyPrice(pkg), rev = price * Math.max(0, num(n)), cost = platformCost(pf, n, price), profit = rev - cost - pos(tools);
  var hours = Math.max(0, num(n)) * pos(pkg.checkins) * pos(pkg.minutes) / 60, weekly = hours / WPM;
  return { price: r2(price), revenue: r2(rev), platformCost: r2(cost), tools: r2(pos(tools)), profit: r2(profit), hoursMonth: r2(hours), hoursWeek: r2(weekly), hourly: hours > 0 ? r2(profit / hours) : null };
}
// number of clients at which platform a and b cost the same; null if costs never cross for n > 0 (up to max)
function crossover(a, b, price, max) { var sa = pos(a.perClient) + pos(a.txnPct) / 100 * price, sb = pos(b.perClient) + pos(b.txnPct) / 100 * price, ds = sa - sb; if (Math.abs(ds) < 1e-12) return null; var n = (pos(b.monthly) - pos(a.monthly)) / ds; return (n > 0 && n <= (max || 1000)) ? r2(n) : null; }
function cheapest(pfs, n, price) { var best = null; pfs.forEach(function (p, i) { var c = platformCost(p, n, price); if (best === null || c < best.cost - 1e-9) best = { index: i, name: p.name, cost: r2(c) }; }); return best; }
// largest whole number of clients whose coaching time fits in the weekly hours you set aside
function capacity(pkg, weeklyHours) { var per = pos(pkg.checkins) * pos(pkg.minutes) / 60 / WPM; return per > 0 ? Math.floor(pos(weeklyHours) / per + 1e-9) : null; }
function table(pkg, pf, counts, tools) { return counts.map(function (n) { var p = plan(pkg, pf, n, tools); p.clients = n; return p; }); }
function csvCell(v) { var s = v === null || v === undefined ? '' : String(v); if (/^[=+\-@\t\r]/.test(s)) s = "'" + s; if (/[",\n\r]/.test(s)) s = '"' + s.replace(/"/g, '""') + '"'; return s; }
function toCsv(pkg, pf, counts, tools) { var L = ['Clients,Revenue,Platform cost,Tools,Profit,Coaching hours per month,Profit per coaching hour']; table(pkg, pf, counts, tools).forEach(function (r) { L.push([r.clients, r.revenue, r.platformCost, r.tools, r.profit, r.hoursMonth, r.hourly === null ? '' : r.hourly].map(csvCell).join(',')); }); return L.join('\r\n'); }
if (typeof module !== 'undefined') module.exports = { WPM: WPM, monthlyPrice: monthlyPrice, expectedMonths: expectedMonths, platformCost: platformCost, ltv: ltv, plan: plan, crossover: crossover, cheapest: cheapest, capacity: capacity, table: table, csvCell: csvCell, toCsv: toCsv };
