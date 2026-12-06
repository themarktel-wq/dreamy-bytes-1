const c = $('Config').first().json, DAY = 864e5;
const num = v => { const n = parseFloat(String(v == null ? '' : v).replace(/[^0-9.\-]/g, '')); return isFinite(n) ? n : null; };
// accepts 2026-12-01, 2026-12-01 09:30:00, 2026-12-01T09:30:00Z and US sheet dates like 12/1/2026 9:30:00; returns a day number or null
const toDay = s => {
  s = String(s == null ? '' : s).trim(); let m = /^(\d{4})-(\d{1,2})-(\d{1,2})/.exec(s);
  if (m) return Date.UTC(+m[1], +m[2] - 1, +m[3]) / DAY;
  m = /^(\d{1,2})\/(\d{1,2})\/(\d{4})/.exec(s); if (m) return Date.UTC(+m[3], +m[1] - 1, +m[2]) / DAY;
  return null;
};
let T = toDay(c.testToday); if (T === null) { const n = new Date(); T = Date.UTC(n.getFullYear(), n.getMonth(), n.getDate()) / DAY; }
const iso = d => new Date(d * DAY).toISOString().slice(0, 10), todayStr = iso(T);
const cooldown = num(c.cooldownDays) === null ? 5 : num(c.cooldownDays), look = Math.max(1, Math.min(26, Math.round(num(c.lookbackWeeks) || 8)));
const me = c.coachName || '', link = String(c.formLink || '').trim(), biz = c.businessName || '';
const yes = v => /^(y|yes|true|1|active)$/i.test(String(v == null ? '' : v).trim());
const clients = $('Read clients').all().map(i => i.json).filter(r => r && (r.email || r.name));
const resp = $('Read responses').all().map(i => i.json).filter(r => r && (r.client_email || r.email));
const got = {}; // email -> Set of week index k (0 = the 7 days ending today)
for (const r of resp) {
  const e = String(r.client_email || r.email).trim().toLowerCase(), d = toDay(r.timestamp || r.Timestamp);
  if (d === null || d > T) continue; const k = Math.floor((T - d) / 7); if (k >= look) continue; (got[e] = got[e] || new Set()).add(k);
}
const quiet = [], drafts = [], issues = [], recent = []; let active = 0, answered = 0;
for (const r of clients) {
  if (!yes(r.active)) continue;
  const start = toDay(r.start_date); if (start !== null && start > T) continue; // not started yet
  active++;
  const email = String(r.email || '').trim(), key = email.toLowerCase(), name = String(r.name || '').trim() || email;
  const has = got[key] || new Set();
  if (has.has(0)) { answered++; continue; }
  let misses = 0; for (let k = 0; k < look; k++) { if (start !== null && T - 7 * k < start) break; if (has.has(k)) break; misses++; }
  const label = name + ' (' + misses + (misses >= look ? '+' : '') + ' week' + (misses === 1 ? '' : 's') + ' in a row)';
  quiet.push({ name, misses, label });
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) { issues.push(name + ': no valid email in the Clients tab'); continue; }
  const ln = toDay(r.last_nudge_date);
  if (ln !== null && T - ln < cooldown) { recent.push(name + ' (nudged ' + iso(ln) + ')'); continue; }
  const first = name.split(/\s+/)[0], ask = link ? ' You can send it here: ' + link : '';
  let body;
  if (misses <= 1) body = 'Hi ' + first + ',\n\nI have not seen your check-in for this week yet. When you have a minute, could you send it over? Even a short one helps me plan.' + ask + '\n\nThanks,\n' + me;
  else if (misses === 2) body = 'Hi ' + first + ',\n\nI am still missing your check-in for this week and last week. No stress at all, I would just like to hear how things are going. Could you send it over or reply with a quick update?' + ask + '\n\nThanks,\n' + me;
  else body = 'Hi ' + first + ',\n\nIt has been ' + misses + (misses >= look ? ' or more' : '') + ' weeks since your last check-in. I just want to make sure you have what you need from me. If now is not a good time, tell me and we can adjust the schedule.' + ask + '\n\nTalk soon,\n' + me;
  drafts.push({ json: { kind: 'draft', to: email, name, misses, subject: misses >= 3 ? 'Checking in' : 'Quick check-in?', body, updateRow: { email, last_nudge_date: todayStr }, logRow: { logged_at: todayStr, client: name, email, consecutive_misses: misses, note: 'Gmail draft created' } } });
}
const out = drafts.slice();
if (quiet.length || issues.length) {
  const L = ['Check-in summary for ' + todayStr, 'Active clients: ' + active + ', checked in this week: ' + answered + ', quiet: ' + quiet.length, ''];
  if (quiet.length) L.push('Quiet clients:', ...quiet.sort((a, b) => b.misses - a.misses).map(q => '- ' + q.label), '');
  if (drafts.length) L.push('Gmail drafts created (review and send them from Gmail): ' + drafts.length, ...drafts.map(d => '- ' + d.json.name), '');
  if (recent.length) L.push('Nudged recently, no new draft:', ...recent.map(x => '- ' + x), '');
  if (issues.length) L.push('Needs attention:', ...issues.map(x => '- ' + x), '');
  out.push({ json: { kind: 'digest', to: c.ownerEmail, subject: 'Check-in summary ' + todayStr + ': ' + quiet.length + ' quiet', body: L.join('\n').trim() } });
}
return out.length ? out : [{ json: { none: true } }];
