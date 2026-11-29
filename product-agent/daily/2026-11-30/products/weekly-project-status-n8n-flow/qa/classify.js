const c = $('Config').first().json, DAY = 864e5;
const ok = s => /^\d{4}-\d{2}-\d{2}$/.test(String(s || '').trim());
const toDay = s => { const p = String(s).trim().split('-').map(Number); return Date.UTC(p[0], p[1] - 1, p[2]); };
const valid = s => { if (!ok(s)) return false; const t = toDay(s), d = new Date(t); return d.toISOString().slice(0, 10) === String(s).trim(); };
let T; if (valid(c.testToday)) T = toDay(c.testToday); else { const n = new Date(); T = Date.UTC(n.getFullYear(), n.getMonth(), n.getDate()); }
const iso = t => new Date(t).toISOString().slice(0, 10);
const pretty = s => { const d = new Date(toDay(s)); return ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][d.getUTCMonth()] + ' ' + d.getUTCDate() + ', ' + d.getUTCFullYear(); };
const todayStr = iso(T), me = c.yourName || '', skipSame = String(c.skipUnchanged || 'no').toLowerCase() === 'yes';
const orders = $('Read orders').all().map(i => i.json), projects = $('Read projects').all().map(i => i.json), log = $('Read status log').all().map(i => i.json);
const norm = s => String(s || '').trim().toLowerCase();
const clients = {}; projects.forEach(p => { if (p.project) clients[norm(p.project)] = { client: p.client || '', email: String(p.client_email || '').trim(), contact: p.contact_name || '' }; });
const lastSig = {}, completed = {}; log.forEach(l => { if (!l.project) return; const k = norm(l.project), t = ok(String(l.logged_at || '').slice(0, 10)) ? toDay(String(l.logged_at).slice(0, 10)) : 0; if (!lastSig[k] || t >= lastSig[k].t) lastSig[k] = { t, sig: String(l.signature || '') }; if (String(l.signature || '').startsWith('COMPLETE')) completed[k] = true; });
const eta = o => { if (valid(o.eta)) return String(o.eta).trim(); const lw = parseFloat(o.lead_weeks); if (valid(o.ordered) && isFinite(lw) && lw >= 0) return iso(toDay(o.ordered) + Math.round(lw * 7) * DAY); return ''; };
const byProject = {}, skipped = [];
for (const o of orders) {
  if (!o.project && !o.item) continue;
  if (!o.project) { skipped.push((o.item || 'row') + ' (no project name)'); continue; }
  const st = norm(o.status); if (st === 'cancelled' || st === 'canceled') continue;
  const g = byProject[norm(o.project)] || (byProject[norm(o.project)] = { project: String(o.project).trim(), items: [] });
  const e = eta(o), item = { name: o.item || 'Item', vendor: o.vendor || '', status: st, eta: e, tracking: String(o.tracking || '').trim() };
  if (st === 'received') item.k = 'arrived'; else if (st === 'planned' || st === '') item.k = 'planned';
  else if (!e) item.k = 'noeta'; else { const late = Math.round((T - toDay(e)) / DAY); if (late > 0) { item.k = 'late'; item.late = late; } else item.k = 'way'; }
  g.items.push(item);
}
const out = [], lines = [], noEmail = [], unchanged = [], late = [];
for (const k of Object.keys(byProject)) {
  const g = byProject[k], cl = clients[k] || { client: '', email: '', contact: '' }, it = g.items;
  const open = it.filter(x => x.k === 'way' || x.k === 'late' || x.k === 'noeta'), planned = it.filter(x => x.k === 'planned'), arrived = it.filter(x => x.k === 'arrived');
  open.filter(x => x.k === 'late').forEach(x => late.push(g.project + ': ' + x.name + (x.vendor ? ' (' + x.vendor + ')' : '') + ', ' + x.late + ' day' + (x.late === 1 ? '' : 's') + ' past ' + pretty(x.eta)));
  const complete = !open.length && arrived.length > 0 && !planned.length;
  if (!open.length && !(complete && !completed[k])) continue;
  const sig = complete ? 'COMPLETE' : it.map(x => x.name + '|' + x.k + '|' + x.eta).sort().join(';');
  if (skipSame && lastSig[k] && lastSig[k].sig === sig) { unchanged.push(g.project); continue; }
  const sec = (t, a) => a.length ? '\n' + t + '\n' + a.join('\n') + '\n' : '';
  const hello = 'Hi' + (cl.contact || cl.client ? ' ' + (cl.contact || cl.client) : '') + ',\n\n';
  let body;
  if (complete) body = hello + 'Good news: every item for ' + g.project + ' has now arrived:\n\n' + arrived.map(x => '- ' + x.name).join('\n') + '\n\nI will be in touch about the next steps.\n\n' + me;
  else body = hello + 'Here is where the orders for ' + g.project + ' stand as of ' + pretty(todayStr) + ':\n' + sec('Arrived', arrived.map(x => '- ' + x.name)) + sec('On the way', it.filter(x => x.k === 'way').map(x => '- ' + x.name + ': expected ' + pretty(x.eta) + (x.tracking ? ' (tracking: ' + x.tracking + ')' : ''))) + sec('Running late', it.filter(x => x.k === 'late').map(x => '- ' + x.name + ': was expected ' + pretty(x.eta) + ' (' + x.late + ' day' + (x.late === 1 ? '' : 's') + ' ago). I am following up with the vendor for a new date' + (x.tracking ? ' (tracking: ' + x.tracking + ')' : '') + '.')) + sec('Ordered, date to be confirmed', it.filter(x => x.k === 'noeta').map(x => '- ' + x.name + ': waiting for the vendor to confirm a date')) + sec('Not ordered yet', planned.map(x => '- ' + x.name)) + '\nDates are the vendors\' estimates and can change. I will let you know as soon as I hear more.\n\n' + me;
  const hasEmail = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(cl.email);
  if (!hasEmail) noEmail.push(g.project);
  out.push({ json: { kind: 'draft', project: g.project, to: hasEmail ? cl.email : '', subject: (complete ? 'All items have arrived: ' : 'Weekly update: ') + g.project, body, logRow: { logged_at: todayStr, project: g.project, client: cl.client, open_items: open.length, late_items: it.filter(x => x.k === 'late').length, signature: sig } } });
  lines.push('Draft for ' + g.project + (complete ? ' (all arrived)' : ': ' + open.length + ' open, ' + it.filter(x => x.k === 'late').length + ' late'));
}
const dig = [];
if (lines.length) dig.push('Drafts created (review and send them from Gmail):', ...lines.map(l => '- ' + l), '');
if (noEmail.length) dig.push('No valid client email in the Projects tab (address these drafts by hand):', ...noEmail.map(l => '- ' + l), '');
if (late.length) dig.push('Late items to chase with vendors:', ...late.map(l => '- ' + l), '');
if (unchanged.length) dig.push('Skipped, nothing changed since the last update:', ...unchanged.map(l => '- ' + l), '');
if (skipped.length) dig.push('Skipped rows:', ...skipped.map(l => '- ' + l), '');
if (dig.length) out.push({ json: { kind: 'digest', to: c.ownerEmail, subject: 'Weekly project status summary ' + todayStr, body: 'Weekly project status for ' + todayStr + '\n\n' + dig.join('\n').trim() } });
return out.length ? out : [{ json: { none: true } }];
