// ---- CORE (pure functions, unit-tested in Node) ----
var FLOW = ['new', 'assigned', 'picked up', 'delivered'];
var ALL_STATUS = ['new', 'assigned', 'picked up', 'delivered', 'failed'];
function num(v, d) { var n = Number(String(v === null || v === undefined ? '' : v).replace(/,/g, '')); return (v === '' || v === null || v === undefined || !isFinite(n)) ? (d === undefined ? 0 : d) : n; }
function r2(x) { return Math.round((x + 1e-9) * 100) / 100; }
// next status when the card is tapped; a job cannot reach assigned without a driver
function nextStatus(job) {
  if (job.status === 'delivered' || job.status === 'failed') return job.status;
  var i = FLOW.indexOf(job.status); if (i < 0) return 'new';
  var nx = FLOW[i + 1]; if (nx === 'assigned' && !job.driverId) return job.status; return nx;
}
// pay for one job under the driver's rule; only delivered jobs earn pay
function jobPay(driver, job) {
  if (!driver || job.status !== 'delivered') return 0;
  var v = Math.max(0, num(driver.value)), fee = Math.max(0, num(job.fee)), km = Math.max(0, num(job.distance));
  if (driver.rule === 'percent') return r2(fee * v / 100);
  if (driver.rule === 'flat') return r2(v);
  if (driver.rule === 'km') return r2(v * km);
  return 0;
}
function inRange(d, from, to) { d = String(d); return (!from || d >= from) && (!to || d <= to); }
function payoutTable(S, from, to) {
  var rows = S.drivers.map(function (dr) {
    var js = S.jobs.filter(function (j) { return j.driverId === dr.id && inRange(j.date, from, to); });
    var del = js.filter(function (j) { return j.status === 'delivered'; });
    var fees = r2(del.reduce(function (t, j) { return t + num(j.fee); }, 0)), pay = r2(del.reduce(function (t, j) { return t + jobPay(dr, j); }, 0));
    return { driverId: dr.id, name: dr.name, jobs: js.length, delivered: del.length, failed: js.filter(function (j) { return j.status === 'failed'; }).length, fees: fees, pay: pay, margin: r2(fees - pay) };
  });
  var tot = rows.reduce(function (t, r) { return { jobs: t.jobs + r.jobs, delivered: t.delivered + r.delivered, fees: r2(t.fees + r.fees), pay: r2(t.pay + r.pay), margin: r2(t.margin + r.margin) }; }, { jobs: 0, delivered: 0, fees: 0, pay: 0, margin: 0 });
  return { rows: rows, total: tot };
}
function clientStatement(S, clientId, from, to) {
  var js = S.jobs.filter(function (j) { return j.clientId === clientId && j.status === 'delivered' && inRange(j.date, from, to); });
  var total = r2(js.reduce(function (t, j) { return t + num(j.fee); }, 0)), paid = r2(js.filter(function (j) { return j.paid; }).reduce(function (t, j) { return t + num(j.fee); }, 0));
  return { jobs: js, total: total, paid: paid, due: r2(total - paid) };
}
function unpaid(S) { // delivered, not paid, grouped by client, oldest first
  var m = {}; S.jobs.forEach(function (j) { if (j.status === 'delivered' && !j.paid) { (m[j.clientId] = m[j.clientId] || []).push(j); } });
  return Object.keys(m).map(function (cid) { var js = m[cid].sort(function (a, b) { return String(a.date) < String(b.date) ? -1 : 1; }); return { clientId: cid, jobs: js, due: r2(js.reduce(function (t, j) { return t + num(j.fee); }, 0)), oldest: js[0].date }; })
    .sort(function (a, b) { return String(a.oldest) < String(b.oldest) ? -1 : 1; });
}
function statementText(S, clientId, from, to, cur) {
  var c = S.clients.filter(function (x) { return x.id === clientId; })[0] || {}, st = clientStatement(S, clientId, from, to);
  var L = ['STATEMENT: ' + (c.name || ''), 'Period: ' + (from || 'start') + ' to ' + (to || 'today'), ''];
  st.jobs.forEach(function (j) { L.push(j.date + '  ' + (j.pickup || '') + ' -> ' + (j.dropoff || '') + '  ' + (cur ? cur + ' ' : '') + r2(num(j.fee)).toFixed(2) + (j.paid ? '  (paid)' : '') + (j.pod ? '  POD: ' + j.pod : '')); });
  L.push('', 'Jobs: ' + st.jobs.length, 'Total: ' + (cur ? cur + ' ' : '') + st.total.toFixed(2), 'Paid: ' + (cur ? cur + ' ' : '') + st.paid.toFixed(2), 'Due: ' + (cur ? cur + ' ' : '') + st.due.toFixed(2)); return L.join('\n');
}
function csvCell(v) { var s = v === null || v === undefined ? '' : String(v); if (/^[=+\-@\t\r]/.test(s)) s = "'" + s; if (/[",\n\r]/.test(s)) s = '"' + s.replace(/"/g, '""') + '"'; return s; }
function toCsv(S) { var cn = {}, dn = {}; S.clients.forEach(function (c) { cn[c.id] = c.name; }); S.drivers.forEach(function (d) { dn[d.id] = d.name; });
  var L = [['Date', 'Client', 'Pickup', 'Drop-off', 'Distance km', 'Fee', 'Driver', 'Status', 'POD note', 'Waiting min', 'Client paid', 'Driver pay'].join(',')];
  S.jobs.forEach(function (j) { var dr = S.drivers.filter(function (d) { return d.id === j.driverId; })[0]; L.push([j.date, cn[j.clientId], j.pickup, j.dropoff, j.distance, j.fee, dn[j.driverId], j.status, j.pod, j.waiting, j.paid ? 'yes' : 'no', jobPay(dr, j)].map(csvCell).join(',')); });
  return L.join('\r\n'); }
// import: accepts the JSON this tool exports; returns {ok, state, error}
function parseImport(text) { try { var o = JSON.parse(text); if (!o || !Array.isArray(o.jobs) || !Array.isArray(o.drivers) || !Array.isArray(o.clients)) return { ok: false, error: 'Not a DropDesk export (needs clients, drivers, jobs).' }; return { ok: true, state: { clients: o.clients, drivers: o.drivers, jobs: o.jobs, cur: o.cur || 'PKR' } }; } catch (e) { return { ok: false, error: 'Could not read the file as JSON.' }; } }
if (typeof module !== 'undefined') module.exports = { FLOW: FLOW, ALL_STATUS: ALL_STATUS, nextStatus: nextStatus, jobPay: jobPay, payoutTable: payoutTable, clientStatement: clientStatement, unpaid: unpaid, statementText: statementText, csvCell: csvCell, toCsv: toCsv, parseImport: parseImport, num: num };
