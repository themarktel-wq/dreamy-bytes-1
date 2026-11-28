const c = $('Config').first().json, DAY = 864e5;
const isoOk = s => /^\d{4}-\d{2}-\d{2}/.test(String(s || '').trim());
const toDay = s => { const p = String(s).trim().slice(0, 10).split('-').map(Number); return Date.UTC(p[0], p[1] - 1, p[2]); };
let T; if (isoOk(c.testToday)) T = toDay(c.testToday); else { const n = new Date(); T = Date.UTC(n.getFullYear(), n.getMonth(), n.getDate()); }
const iso = t => new Date(t).toISOString().slice(0, 10), todayStr = iso(T);
const cur = c.currencySymbol || '$', money = v => cur + (Math.round(Number(v) * 100) / 100).toFixed(2);
const grace = Number(c.graceDays === '' || c.graceDays === undefined ? 2 : c.graceDays), every = Number(c.followUpDays || 7), tol = Number(c.shortTolerance === '' || c.shortTolerance === undefined ? 1 : c.shortTolerance), lag = Number(c.defaultLagDays || 45);
const me = c.yourName || '', biz = c.businessName || '';
const num = v => { const n = parseFloat(String(v == null ? '' : v).replace(/[^0-9.\-]/g, '')); return isFinite(n) ? n : 0; };
const key = (s, conf, client) => (String(s || '').trim() + '|' + String(conf || client || '').trim()).toLowerCase();
const rows = $('Read commissions').all().map(i => i.json), log = $('Read chase log').all().map(i => i.json), sup = $('Read suppliers').all().map(i => i.json);
const emails = {}; sup.forEach(s => { if (s.supplier && s.email) emails[String(s.supplier).trim().toLowerCase()] = { email: String(s.email).trim(), contact: s.contact || '' }; });
const attempts = {}; log.forEach(l => { if (!l.supplier) return; const k = key(l.supplier, l.confirmation, l.client), t = isoOk(l.logged_at) ? toDay(l.logged_at) : null; const a = attempts[k] || (attempts[k] = { n: 0, last: null }); a.n++; if (t !== null && (a.last === null || t > a.last)) a.last = t; });
const skipped = [], waiting = [], groups = {}; let overdueTotal = 0, overdueCount = 0;
for (const r of rows) {
  if (!r.supplier && !r.client && !r.confirmation) continue;
  const status = String(r.status || '').toLowerCase();
  if (/paid$|^paid|cancel|void|closed|written/.test(status) && !/less|short|partial/.test(status)) continue;
  const exp = num(r.expected_commission), rec = num(r.received), out = Math.round((exp - rec) * 100) / 100;
  if (!r.supplier || !(exp > 0)) { skipped.push((r.confirmation || r.client || 'row') + ' (needs supplier and expected_commission)'); continue; }
  if (out < 0.01) continue;
  let pay = isoOk(r.expected_pay_date) ? toDay(r.expected_pay_date) : (isoOk(r.travel_end) ? toDay(r.travel_end) + lag * DAY : null);
  const hasPay = pay !== null, daysOver = hasPay ? Math.round((T - pay) / DAY) : null;
  const short = rec > 0 && out >= tol, overdue = hasPay && daysOver > grace;
  if (!overdue && !short) continue;
  if (overdue) { overdueTotal += out; overdueCount++; }
  const k = key(r.supplier, r.confirmation, r.client), a = attempts[k] || { n: 0, last: null };
  const nextDue = a.last === null ? null : a.last + every * DAY;
  if (nextDue !== null && nextDue > T) { waiting.push((r.confirmation || r.client) + ' (' + r.supplier + '): next follow-up ' + iso(nextDue)); continue; }
  const sk = String(r.supplier).trim().toLowerCase(), g = groups[sk] || (groups[sk] = { supplier: String(r.supplier).trim(), items: [] });
  g.items.push({ conf: r.confirmation || '', client: r.client || '', start: r.travel_start || '', end: r.travel_end || '', exp, rec, out, short: short ? out : 0, payTxt: hasPay ? iso(pay) : '', daysOver: overdue ? daysOver : 0, disputed: /disput/.test(status), notes: r.notes || '', attempt: a.n + 1, key: k });
}
const ord = k => { const m = k % 100, e = (m >= 11 && m <= 13) ? 'th' : ({ 1: 'st', 2: 'nd', 3: 'rd' }[k % 10] || 'th'); return k + e; };
const out = [], noEmail = [], lines = [];
for (const g of Object.values(groups)) {
  const s = emails[g.supplier.toLowerCase()];
  if (!s || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(s.email)) { noEmail.push(g.supplier + ' (' + g.items.length + ' item' + (g.items.length > 1 ? 's' : '') + ', ' + money(g.items.reduce((t, x) => t + x.out, 0)) + ')'); continue; }
  const maxA = Math.max(...g.items.map(x => x.attempt)), total = g.items.reduce((t, x) => t + x.out, 0);
  const itemLines = g.items.map(x => '- Confirmation ' + (x.conf || 'n/a') + ', client ' + (x.client || 'n/a') + ', travel ' + (x.start || '?') + ' to ' + (x.end || '?') + ': expected commission ' + money(x.exp) + (x.rec > 0 ? ', received ' + money(x.rec) + (x.short ? ' (short by ' + money(x.short) + ')' : '') : ', nothing received') + (x.payTxt ? ', expected by ' + x.payTxt : '') + (x.daysOver ? ' (' + x.daysOver + ' days overdue)' : '') + (x.attempt > 1 ? ' [request #' + x.attempt + ']' : '') + (x.disputed ? ' [disputed]' : ''));
  const hello = 'Hello ' + (s.contact || g.supplier + ' accounts team') + ',\n\n';
  const intro = maxA === 1 ? 'I am checking on commission for the following bookings' + (biz ? ' made through ' + biz : '') + ':' : (maxA === 2 ? 'Following up on my earlier request about commission for these bookings' + (biz ? ' made through ' + biz : '') + ', which still shows as unpaid or short-paid:' : 'This is my ' + ord(maxA) + ' request about commission that is still outstanding' + (biz ? ' for bookings made through ' + biz : '') + ':');
  const ask = maxA >= 3 ? 'Please confirm the payment status and the date each will be paid, or the reason for any difference. If I do not hear back I will raise this with my host agency or account manager.' : 'Could you please confirm the payment status and the date each will be paid, or the reason for any difference?';
  const body = hello + intro + '\n\n' + itemLines.join('\n') + '\n\nTotal outstanding: ' + money(total) + '.\n' + ask + '\n\nThank you,\n' + me;
  out.push({ json: { kind: 'draft', supplier: g.supplier, to: s.email, subject: (maxA > 1 ? 'Follow-up: ' : '') + 'Commission status request - ' + g.items.length + ' booking' + (g.items.length > 1 ? 's' : ''), body, count: g.items.length, total: Math.round(total * 100) / 100, logRows: g.items.map(x => ({ logged_at: todayStr, supplier: g.supplier, confirmation: x.conf, client: x.client, outstanding: x.out, attempt_no: x.attempt, next_follow_up: iso(T + every * DAY), note: 'Gmail draft created' })) } });
  lines.push('Draft created for ' + g.supplier + ': ' + g.items.length + ' item(s), ' + money(total) + (maxA > 1 ? ' (request #' + maxA + ')' : ''));
}
const dig = [];
if (lines.length) dig.push('Drafts created (review and send them from Gmail):', ...lines.map(l => '- ' + l), '');
if (noEmail.length) dig.push('No valid supplier email in the Suppliers tab:', ...noEmail.map(l => '- ' + l), '');
if (waiting.length) dig.push('Waiting for the next follow-up date:', ...waiting.slice(0, 20).map(l => '- ' + l), '');
if (skipped.length) dig.push('Skipped rows:', ...skipped.map(l => '- ' + l), '');
const wd = new Date(T).getUTCDay(), digestDay = Number(c.digestWeekday === '' || c.digestWeekday === undefined ? 1 : c.digestWeekday);
if (dig.length && (lines.length || wd === digestDay || noEmail.length)) {
  const head = 'Commission chase summary for ' + todayStr + '\nOverdue commission items: ' + overdueCount + ' (' + money(overdueTotal) + ' outstanding)\n\n';
  out.push({ json: { kind: 'digest', to: c.ownerEmail, subject: 'Commission chase summary ' + todayStr, body: head + dig.join('\n').trim() } });
}
return out.length ? out : [{ json: { none: true } }];
