// ---- CORE (pure functions, unit-tested in Node) ----
function num(v, d) { var n = Number(String(v === null || v === undefined ? '' : v).replace(/,/g, '')); return (v === '' || v === null || v === undefined || !isFinite(n)) ? (d === undefined ? 0 : d) : n; }
function r2(x) { return Math.round((x + 1e-9) * 100) / 100; }
function pd(s) { var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(s || '')); if (!m) return null; var d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3])); return (d.getUTCMonth() === +m[2] - 1) ? d : null; }
function fd(d) { return d.getUTCFullYear() + '-' + ('0' + (d.getUTCMonth() + 1)).slice(-2) + '-' + ('0' + d.getUTCDate()).slice(-2); }
// add months, clamping to the last day of the target month (31 Aug + 6 months = 28 Feb)
function addMonths(s, n) { var d = pd(s); if (!d) return ''; var y = d.getUTCFullYear(), m = d.getUTCMonth() + Math.round(n), day = d.getUTCDate(); var ty = y + Math.floor(m / 12), tm = ((m % 12) + 12) % 12; var last = new Date(Date.UTC(ty, tm + 1, 0)).getUTCDate(); return fd(new Date(Date.UTC(ty, tm, Math.min(day, last)))); }
function addDays(s, n) { var d = pd(s); if (!d) return ''; return fd(new Date(d.getTime() + n * 86400000)); }
function daysBetween(a, b) { var x = pd(a), y = pd(b); return (x && y) ? Math.round((y - x) / 86400000) : null; }
function lastInterview(S, staffId) { var l = S.interviews.filter(function (i) { return i.staffId === staffId && pd(i.date); }).map(function (i) { return i.date; }).sort(); return l.length ? l[l.length - 1] : ''; }
// next stay interview = last interview (or start date if none yet) + N months; only active staff
function nextDue(S, st, months) { if (st.status === 'left') return ''; var base = lastInterview(S, st.id) || st.start; return base ? addMonths(base, months) : ''; }
function dueStatus(due, asOf, soonDays) { if (!due) return ''; var d = daysBetween(asOf, due); if (d === null) return ''; return d < 0 ? 'overdue' : (d <= (soonDays === undefined ? 14 : soonDays) ? 'due soon' : 'ok'); }
function activeOn(st, date) { return !!st.start && st.start <= date && (st.status !== 'left' || !st.leave || st.leave > date); }
function headcount(S, date) { return S.staff.filter(function (s) { return activeOn(s, date); }).length; }
// 12 months ending asOf: separations / average of headcount at start and end
function turnover(S, asOf) {
  var from = addMonths(asOf, -12), seps = S.staff.filter(function (s) { return s.status === 'left' && s.leave && s.leave > from && s.leave <= asOf; });
  var h0 = headcount(S, from), h1 = headcount(S, asOf), avg = (h0 + h1) / 2;
  return { separations: seps.length, startHeadcount: h0, endHeadcount: h1, avgHeadcount: avg, ratePct: avg > 0 ? r2(seps.length / avg * 100) : null, leavers: seps };
}
function departureCost(c) { var rec = Math.max(0, num(c.recruiting)), train = Math.max(0, num(c.trainingHours)) * Math.max(0, num(c.wage)), ramp = Math.max(0, num(c.rampWeeks)) * Math.max(0, num(c.weeklyCost)); return { recruiting: r2(rec), training: r2(train), ramp: r2(ramp), total: r2(rec + train + ramp) }; }
function annualCost(S, asOf, c) { var t = turnover(S, asOf), d = departureCost(c); return { separations: t.separations, perDeparture: d.total, total: r2(t.separations * d.total) }; }
// trailing-12-month retention at the last N quarter points ending at asOf
function trend(S, asOf, points) { var out = []; for (var k = (points || 4) - 1; k >= 0; k--) { var d = addMonths(asOf, -3 * k), t = turnover(S, d); out.push({ date: d, turnoverPct: t.ratePct, retentionPct: t.ratePct === null ? null : r2(100 - t.ratePct), separations: t.separations }); } return out; }
function openActions(S, asOf) { return S.actions.filter(function (a) { return !a.done; }).map(function (a) { var d = a.due ? daysBetween(asOf, a.due) : null; return { action: a, overdue: d !== null && d < 0, daysLeft: d }; }).sort(function (x, y) { return (x.action.due || '9999') < (y.action.due || '9999') ? -1 : 1; }); }
// onboarding checklist items (day offsets from start) with due dates and whether they fall in the past
function onboarding(st, items, asOf) { return items.map(function (it) { var due = addDays(st.start, Math.round(num(it.day))); return { text: it.text, day: num(it.day), due: due, late: !!due && due < asOf }; }).sort(function (a, b) { return a.day - b.day; }); }
function csvCell(v) { var s = v === null || v === undefined ? '' : String(v); if (/^[=+\-@\t\r]/.test(s)) s = "'" + s; if (/[",\n\r]/.test(s)) s = '"' + s.replace(/"/g, '""') + '"'; return s; }
function toCsv(S, months) { var L = [['Name', 'Role', 'Start', 'Status', 'Leave date', 'Reason', 'Last stay interview', 'Next due'].join(',')];
  S.staff.forEach(function (s) { L.push([s.name, s.role, s.start, s.status, s.leave, s.reason, lastInterview(S, s.id), nextDue(S, s, months)].map(csvCell).join(',')); });
  L.push(''); L.push('Action,Staff,Owner,Due,Done'); var nm = {}; S.staff.forEach(function (s) { nm[s.id] = s.name; });
  S.actions.forEach(function (a) { L.push([a.text, nm[a.staffId], a.owner, a.due, a.done ? 'yes' : 'no'].map(csvCell).join(',')); }); return L.join('\r\n'); }
if (typeof module !== 'undefined') module.exports = { addMonths: addMonths, addDays: addDays, daysBetween: daysBetween, lastInterview: lastInterview, nextDue: nextDue, dueStatus: dueStatus, headcount: headcount, turnover: turnover, departureCost: departureCost, annualCost: annualCost, trend: trend, openActions: openActions, onboarding: onboarding, csvCell: csvCell, toCsv: toCsv, num: num };
