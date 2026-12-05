// ---- CORE (pure functions, unit-tested in Node) ----
function num(v, d) { var n = Number(String(v === null || v === undefined ? '' : v).replace(/,/g, '')); return (v === '' || v === null || v === undefined || !isFinite(n)) ? (d === undefined ? 0 : d) : n; }
function r2(x) { return Math.round((x + 1e-9) * 100) / 100; }
function pos(v) { return Math.max(0, num(v)); }
// cost per billed hour, itemised
function costs(i, wageOverride) {
  var wage = wageOverride === undefined ? pos(i.wage) : Math.max(0, wageOverride);
  var burden = wage * pos(i.burdenPct) / 100;
  var shiftH = pos(i.avgShiftHours), mileage = shiftH > 0 ? pos(i.mileagePerShift) / shiftH : 0;
  var billable = pos(i.billableHoursMonth), overhead = billable > 0 ? pos(i.monthlyOverhead) / billable : 0;
  var ins = pos(i.insurancePerHour), rec = pos(i.recruitPerHour);
  var items = { wage: wage, burden: burden, insurance: ins, mileage: mileage, recruiting: rec, overhead: overhead };
  var loaded = wage + burden + ins + mileage + rec + overhead;
  return { items: items, loaded: loaded, warnings: (shiftH <= 0 && pos(i.mileagePerShift) > 0 ? ['Average shift hours is 0, so mileage is not spread over hours.'] : []).concat(billable <= 0 && pos(i.monthlyOverhead) > 0 ? ['Billable hours per month is 0, so overhead is not spread over hours.'] : []) };
}
function rateForMargin(loaded, marginPct) { var m = num(marginPct) / 100; if (m >= 1 || m < 0) return null; return loaded / (1 - m); }
function marginAt(loaded, rate) { rate = num(rate); return rate > 0 ? (rate - loaded) / rate * 100 : null; }
// one shift: revenue = rate x max(worked, minimum billed hours); caregiver pay follows worked hours unless payMinimum
function shiftResult(i, rate, workedHours, minHours, payMinimum) {
  var c = costs(i).items, worked = pos(workedHours), minH = pos(minHours), billed = Math.max(worked, minH), paid = payMinimum ? billed : worked;
  var variable = (c.wage + c.burden + c.insurance + c.recruiting) * paid, overhead = c.overhead * billed, mileage = pos(i.mileagePerShift);
  var revenue = pos(rate) * billed, cost = variable + overhead + mileage;
  return { billed: billed, revenue: r2(revenue), cost: r2(cost), profit: r2(revenue - cost), marginPct: revenue > 0 ? r2((revenue - cost) / revenue * 100) : null, effectivePerWorkedHour: worked > 0 ? r2(revenue / worked) : null };
}
// weekend/holiday: caregiver premium raises wage (and burden), client uplift raises the rate
function premiumRate(i, premiumPct, upliftPct, baseRate) {
  var c = costs(i, pos(i.wage) * (1 + pos(premiumPct) / 100)), rate = pos(baseRate) * (1 + pos(upliftPct) / 100);
  return { loaded: r2(c.loaded), rate: r2(rate), marginPct: marginAt(c.loaded, rate) === null ? null : r2(marginAt(c.loaded, rate)) };
}
function rateTable(i, start, step, count, marginPct) { var rows = []; for (var k = 0; k < Math.min(25, Math.max(1, count)); k++) { var w = pos(start) + k * pos(step), c = costs(i, w), rt = rateForMargin(c.loaded, marginPct); rows.push({ wage: r2(w), loaded: r2(c.loaded), rate: rt === null ? null : r2(rt) }); } return rows; }
function sheetText(i, o, cur) {
  var c = costs(i), rt = rateForMargin(c.loaded, i.targetMargin), f = function (n) { return cur + ' ' + (n === null ? 'n/a' : r2(n).toFixed(2)); };
  var L = ['PRIVATE-PAY RATE SHEET (non-medical home care)', '', 'Caregiver wage: ' + f(c.items.wage), 'Payroll burden: ' + f(c.items.burden), 'Insurance and bonding: ' + f(c.items.insurance), 'Mileage per hour: ' + f(c.items.mileage), 'Recruiting and training: ' + f(c.items.recruiting), 'Office overhead: ' + f(c.items.overhead), 'Loaded cost per hour: ' + f(c.loaded), '', 'Target gross margin: ' + num(i.targetMargin) + '%', 'Rate that reaches the target: ' + f(rt)];
  if (num(i.currentRate) > 0) L.push('Current rate: ' + f(num(i.currentRate)) + ' gives a margin of ' + (marginAt(c.loaded, i.currentRate) === null ? 'n/a' : r2(marginAt(c.loaded, i.currentRate)) + '%'));
  L.push('', 'Figures come from the costs you entered. No market rates are asserted. Labour and licensing rules vary by state.'); return L.join('\n'); }
function csvCell(v) { var s = v === null || v === undefined ? '' : String(v); if (/^[=+\-@\t\r]/.test(s)) s = "'" + s; if (/[",\n\r]/.test(s)) s = '"' + s.replace(/"/g, '""') + '"'; return s; }
function toCsv(i, start, step, count) { var L = ['Caregiver wage,Loaded cost per hour,Rate at target margin']; rateTable(i, start, step, count, i.targetMargin).forEach(function (r) { L.push([r.wage, r.loaded, r.rate === null ? '' : r.rate].map(csvCell).join(',')); }); return L.join('\r\n'); }
if (typeof module !== 'undefined') module.exports = { costs: costs, rateForMargin: rateForMargin, marginAt: marginAt, shiftResult: shiftResult, premiumRate: premiumRate, rateTable: rateTable, sheetText: sheetText, csvCell: csvCell, toCsv: toCsv };
