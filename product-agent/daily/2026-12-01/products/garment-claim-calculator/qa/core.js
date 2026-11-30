// ---- CORE (pure functions, unit-tested in Node) ----
function num(v, d) { var n = Number(v); return (v === '' || v === null || v === undefined || !isFinite(n)) ? (d === undefined ? 0 : d) : n; }
function pos(v) { return Math.max(0, num(v)); }
function r2(x) { return Math.round(x * 100) / 100; }
function money(x) { return (x < 0 ? '-' : '') + Math.abs(r2(x)).toFixed(2); }
// policy: {depOn, floorPct, lives:{category:years}, refundCharge, perItemCap, perOrderCap, wfMultiple}
// claim: {category, priceYears (age), price, extentPct, type, service ('dryclean'|'washfold'), cleaningCharge, weightLb, perLbPrice, alreadyPaid}
function depFactor(age, life, floorPct, on) {
  if (!on) return 1; var l = num(life), a = pos(age), f = Math.min(1, Math.max(0, num(floorPct)) / 100);
  if (!(l > 0)) return 1; return Math.max(f, 1 - a / l);
}
function calculate(pol, cl) {
  var steps = [], amount, life = (pol.lives || {})[cl.category];
  var factor = depFactor(cl.age, life, pol.floorPct, pol.depOn), price = pos(cl.price), ext = Math.min(100, pos(cl.extentPct === '' || cl.extentPct === undefined ? 100 : cl.extentPct)) / 100;
  steps.push('Price paid: ' + money(price));
  var dep = price * factor;
  if (pol.depOn) steps.push('Age and life: ' + (num(life) > 0 ? pos(cl.age) + ' of ' + num(life) + ' years' : 'no life set for this category, no depreciation') + ' -> value kept ' + (factor * 100).toFixed(1) + '% (floor ' + num(pol.floorPct) + '%) = ' + money(dep));
  else steps.push('Depreciation is off: value = price paid');
  amount = dep * ext; if (ext < 1) steps.push('Damage extent ' + (ext * 100).toFixed(0) + '% -> ' + money(amount));
  var charge = pos(cl.cleaningCharge);
  if (pol.refundCharge && ext >= 1 && charge > 0) { amount += charge; steps.push('Plus cleaning charge refunded: ' + money(charge) + ' -> ' + money(amount)); }
  var rules = [];
  if (cl.service === 'washfold' && pos(pol.wfMultiple) > 0) { var cap = pos(pol.wfMultiple) * pos(cl.weightLb) * pos(cl.perLbPrice); rules.push({ name: 'Wash-and-fold cap: ' + pos(pol.wfMultiple) + ' x ' + pos(cl.weightLb) + ' lb x ' + money(pos(cl.perLbPrice)) + ' per lb', cap: cap }); }
  if (pos(pol.perItemCap) > 0) rules.push({ name: 'Per-item cap', cap: pos(pol.perItemCap) });
  if (pos(pol.perOrderCap) > 0) rules.push({ name: 'Per-order cap ' + money(pos(pol.perOrderCap)) + ' minus ' + money(pos(cl.alreadyPaid)) + ' already paid on this order', cap: Math.max(0, pos(pol.perOrderCap) - pos(cl.alreadyPaid)) });
  var binding = null;
  rules.forEach(function (r) { if (amount > r.cap + 1e-9) { amount = r.cap; binding = r.name; steps.push('Capped by: ' + r.name + ' = ' + money(r.cap) + ' -> ' + money(amount)); } });
  amount = r2(amount);
  steps.push('Reimbursement: ' + money(amount));
  return { amount: amount, binding: binding, steps: steps, factor: factor, depreciated: r2(dep) };
}
function letter(o) { // o: {company, customer, order, item, date, decision ('approve'|'deny'), amount, steps, denyReason, policyText, signer}
  var h = 'Date: ' + (o.date || '') + '\n\nDear ' + (o.customer || 'Customer') + ',\n\nRe: order ' + (o.order || 'n/a') + ', ' + (o.item || 'your item') + '\n\n';
  if (o.decision === 'deny') return h + 'Thank you for contacting ' + (o.company || 'us') + ' about your claim. After reviewing it under our claim policy we are unable to approve a reimbursement for this item.' + (o.denyReason ? '\nReason: ' + o.denyReason : '') + '\n\n' + (o.policyText ? o.policyText + '\n\n' : '') + 'If you have more information, please reply and we will review it again.\n\nSincerely,\n' + (o.signer || '') + '\n' + (o.company || '');
  return h + 'Thank you for contacting ' + (o.company || 'us') + ' about your claim. We have reviewed it under our claim policy and approved a reimbursement of ' + money(num(o.amount)) + '.\n\nHow it was calculated:\n' + (o.steps || []).map(function (s) { return '- ' + s; }).join('\n') + '\n\n' + (o.policyText ? o.policyText + '\n\n' : '') + 'If you believe any detail above is wrong, please reply and we will review it again.\n\nSincerely,\n' + (o.signer || '') + '\n' + (o.company || '');
}
function csvCell(v) { var s = v === null || v === undefined ? '' : String(v); if (/^[=+\-@\t\r]/.test(s)) s = "'" + s; if (/[",\n\r]/.test(s)) s = '"' + s.replace(/"/g, '""') + '"'; return s; }
function logCsv(log) { var head = ['Date', 'Customer', 'Order', 'Item', 'Category', 'Type', 'Service', 'Price paid', 'Decision', 'Reimbursement', 'Binding rule', 'Note']; var lines = [head.join(',')]; log.forEach(function (r) { lines.push([r.date, r.customer, r.order, r.item, r.category, r.type, r.service, r.price, r.decision, r.amount, r.binding || '', r.note || ''].map(csvCell).join(',')); }); return lines.join('\r\n'); }
if (typeof module !== 'undefined') module.exports = { num: num, depFactor: depFactor, calculate: calculate, letter: letter, csvCell: csvCell, logCsv: logCsv, money: money };
