// ---- CORE (pure functions, unit-tested in Node) ----
var STATUSES = ['out', 'delivered', 'failed', 'returned', 'partial'];
function num(v, d) { var n = Number(String(v === null || v === undefined ? '' : v).replace(/,/g, '')); return (v === '' || v === null || v === undefined || !isFinite(n)) ? (d === undefined ? 0 : d) : n; }
function r2(x) { return Math.round((x + 1e-9) * 100) / 100; }
// cash the rider should hold for one order
function cashDue(o) { if (o.status === 'delivered') return Math.max(0, num(o.amount)); if (o.status === 'partial') return Math.min(Math.max(0, num(o.collected)), Math.max(0, num(o.amount))); return 0; }
function sameDay(a, b) { return String(a) === String(b); }
function dayOrders(S, riderId, date) { return S.orders.filter(function (o) { return o.riderId === riderId && sameDay(o.date, date); }); }
function dayPayments(S, riderId, date) { return S.payments.filter(function (p) { return p.riderId === riderId && sameDay(p.date, date); }); }
function dayDeductions(S, riderId, date) { return (S.deductions || []).filter(function (p) { return p.riderId === riderId && sameDay(p.date, date); }); }
function sum(arr, f) { return arr.reduce(function (t, x) { return t + f(x); }, 0); }
function dueOn(S, riderId, date) { return r2(sum(dayOrders(S, riderId, date), cashDue)); }
function handedOn(S, riderId, date) { return r2(sum(dayPayments(S, riderId, date), function (p) { return num(p.amount); })); }
// positive = rider owes the firm; negative = firm owes rider (excess handed in)
function balanceBefore(S, riderId, date) {
  var dates = {}; S.orders.concat(S.payments).forEach(function (x) { if (x.riderId === riderId && String(x.date) < String(date)) dates[x.date] = 1; });
  return r2(Object.keys(dates).reduce(function (t, d) { return t + dueOn(S, riderId, d) - handedOn(S, riderId, d); }, 0));
}
function riderPay(rider, delivered, deductionsTotal) {
  var base = rider.payMode === 'delivery' ? num(rider.base) * delivered : num(rider.base);
  var bonus = num(rider.bonus) * delivered;
  var gross = base + bonus, ded = Math.max(0, num(deductionsTotal));
  return { base: r2(base), bonus: r2(bonus), deductions: r2(ded), net: r2(gross - ded) };
}
function dayStats(S, riderId, date) {
  var os = dayOrders(S, riderId, date), rider = S.riders.filter(function (r) { return r.id === riderId; })[0] || {};
  var c = { out: 0, delivered: 0, failed: 0, returned: 0, partial: 0 };
  os.forEach(function (o) { if (c[o.status] !== undefined) c[o.status]++; });
  var due = dueOn(S, riderId, date), handed = handedOn(S, riderId, date), carryIn = balanceBefore(S, riderId, date);
  var shortage = r2(due - handed), balance = r2(carryIn + shortage);
  var ded = r2(sum(dayDeductions(S, riderId, date), function (d) { return num(d.amount); }));
  var pay = riderPay(rider, c.delivered + c.partial, ded);
  var fees = r2(sum(os.filter(function (o) { return o.status === 'delivered' || o.status === 'partial'; }), function (o) { return num(o.fee); }));
  return { orders: os.length, counts: c, due: due, handed: handed, shortage: shortage, carryIn: carryIn, balance: balance, pay: pay, fees: fees,
    openOrders: c.out, unmarked: c.out };
}
function merchantTotals(S, date) {
  var m = {}; S.orders.filter(function (o) { return !date || sameDay(o.date, date); }).forEach(function (o) {
    var k = o.merchant || '(no merchant)'; m[k] = m[k] || { merchant: k, orders: 0, delivered: 0, failed: 0, returned: 0, out: 0, collected: 0 };
    m[k].orders++; if (o.status === 'delivered' || o.status === 'partial') m[k].delivered++; else if (o.status === 'failed') m[k].failed++; else if (o.status === 'returned') m[k].returned++; else m[k].out++;
    m[k].collected = r2(m[k].collected + cashDue(o));
  }); return Object.keys(m).sort().map(function (k) { return m[k]; });
}
// lines like "ORD-1,1500" or "ORD-2 2,500" or "ORD-3;Rs 900"; returns {rows, errors}
function parseBulk(text) {
  var rows = [], errors = [];
  String(text || '').split(/\r?\n/).forEach(function (line, i) {
    var t = line.trim(); if (!t) return;
    var m = /^([^\s,;]+)\s*[,;\t]\s*(?:rs\.?|pkr)?\s*([\d][\d,]*(?:\.\d+)?)\s*$/i.exec(t) || /^(\S+)\s+(?:rs\.?|pkr)?\s*([\d][\d,]*(?:\.\d+)?)\s*$/i.exec(t);
    if (!m) { errors.push({ line: i + 1, text: t }); return; }
    rows.push({ ref: m[1].trim(), amount: num(m[2]) });
  }); return { rows: rows, errors: errors };
}
function money(n, cur) { var neg = n < 0; var s = Math.abs(n).toLocaleString('en-US', { maximumFractionDigits: 2 }); return (neg ? '-' : '') + (cur ? cur + ' ' : '') + s; }
function slipText(S, riderId, date, cur) {
  var rider = S.riders.filter(function (r) { return r.id === riderId; })[0] || {}, d = dayStats(S, riderId, date);
  var L = ['SETTLEMENT SLIP  ' + date, 'Rider: ' + (rider.name || ''), '',
    'Orders: ' + d.orders + ' (delivered ' + d.counts.delivered + ', partial ' + d.counts.partial + ', failed ' + d.counts.failed + ', returned ' + d.counts.returned + ', still out ' + d.counts.out + ')',
    'Cash due today: ' + money(d.due, cur), 'Cash handed in: ' + money(d.handed, cur),
    (d.shortage >= 0 ? 'Shortage today: ' : 'Excess today: ') + money(Math.abs(d.shortage), cur),
    'Brought forward: ' + money(d.carryIn, cur),
    (d.balance >= 0 ? 'Balance owed by rider: ' : 'Balance owed to rider: ') + money(Math.abs(d.balance), cur), '',
    'Rider pay: base ' + money(d.pay.base, cur) + ' + bonus ' + money(d.pay.bonus, cur) + ' - agreed deductions ' + money(d.pay.deductions, cur) + ' = ' + money(d.pay.net, cur)];
  return L.join('\n');
}
function csvCell(v) { var s = v === null || v === undefined ? '' : String(v); if (/^[=+\-@\t\r]/.test(s)) s = "'" + s; if (/[",\n\r]/.test(s)) s = '"' + s.replace(/"/g, '""') + '"'; return s; }
function toCsv(S) { var rn = {}; S.riders.forEach(function (r) { rn[r.id] = r.name; });
  var L = [['Date', 'Rider', 'Merchant', 'Order ref', 'Customer ref', 'COD amount', 'Status', 'Collected (partial)', 'Cash due', 'Note'].join(',')];
  S.orders.forEach(function (o) { L.push([o.date, rn[o.riderId], o.merchant, o.ref, o.customer, o.amount, o.status, o.collected, cashDue(o), o.note].map(csvCell).join(',')); });
  L.push(''); L.push(['Date', 'Rider', 'Cash handed in', 'Method / reference'].join(','));
  S.payments.forEach(function (p) { L.push([p.date, rn[p.riderId], p.amount, p.method].map(csvCell).join(',')); });
  return L.join('\r\n'); }
if (typeof module !== 'undefined') module.exports = { STATUSES: STATUSES, cashDue: cashDue, dayStats: dayStats, balanceBefore: balanceBefore, riderPay: riderPay, merchantTotals: merchantTotals, parseBulk: parseBulk, slipText: slipText, csvCell: csvCell, toCsv: toCsv, money: money, num: num };
