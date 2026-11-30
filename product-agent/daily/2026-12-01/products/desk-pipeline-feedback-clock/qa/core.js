// ---- CORE (pure functions, unit-tested in Node) ----
var STAGES = ['Sourced', 'Screened', 'Submitted', 'Interview', 'Offer', 'Placed', 'Closed'];
var WAITING = { Submitted: 1, Interview: 1, Offer: 1 };
function num(v, d) { var n = Number(v); return (v === '' || v === null || v === undefined || !isFinite(n)) ? (d === undefined ? 0 : d) : n; }
function parseDT(s) { // 'YYYY-MM-DDTHH:MM' (or with a space) -> minutes since epoch, same zone for every value; NaN if invalid
  var m = /^(\d{4})-(\d{2})-(\d{2})[T ](\d{2}):(\d{2})/.exec(String(s || '')); if (!m) return NaN;
  var t = Date.UTC(+m[1], +m[2] - 1, +m[3], +m[4], +m[5]); var d = new Date(t); if (d.getUTCMonth() !== +m[2] - 1 || +m[4] > 23 || +m[5] > 59) return NaN; return t / 60000;
}
function hoursSince(s, now) { var a = parseDT(s), b = parseDT(now); if (isNaN(a) || isNaN(b)) return null; return Math.max(0, (b - a) / 60); }
function isWaiting(c) { return !!WAITING[c.stage]; }
// feedback clock: candidate sits in a waiting stage and the client has not answered since 'waitingSince'
function feedbackClock(c, now, limit) { if (!isWaiting(c)) return { waiting: false, overdue: false, hours: null }; var h = hoursSince(c.waitingSince, now); return { waiting: true, hours: h, overdue: h !== null && h > num(limit, 72) }; }
// candidate-update clock: candidate in a waiting stage who has not heard from you since 'lastCandidateUpdate'
function candidateClock(c, now, limit) { if (!isWaiting(c)) return { waiting: false, overdue: false, hours: null }; var h = hoursSince(c.lastCandidateUpdate, now); return { waiting: true, hours: h, overdue: h !== null && h > num(limit, 72) }; }
function overdueLists(cands, reqs, now, limits) {
  var rq = {}; reqs.forEach(function (r) { rq[r.id] = r; });
  var fb = [], cu = [];
  cands.forEach(function (c) { var r = rq[c.reqId]; if (!r || r.status === 'Filled' || r.status === 'Closed') return;
    var f = feedbackClock(c, now, limits.client), u = candidateClock(c, now, limits.candidate);
    if (f.overdue) fb.push({ cand: c, req: r, hours: f.hours }); if (u.overdue) cu.push({ cand: c, req: r, hours: u.hours }); });
  var byH = function (a, b) { return b.hours - a.hours; }; fb.sort(byH); cu.sort(byH); return { feedback: fb, candidate: cu };
}
function expectedFee(r) { return Math.max(0, num(r.salary)) * Math.max(0, num(r.feePct)) / 100; }
function pipelineStats(reqs, cands) {
  var counts = {}; STAGES.forEach(function (s) { counts[s] = 0; }); var rq = {}; reqs.forEach(function (r) { rq[r.id] = r; });
  var open = reqs.filter(function (r) { return r.status === 'Open'; }).length, offerReqs = {}, placedReqs = {};
  cands.forEach(function (c) { if (!rq[c.reqId]) return; counts[c.stage] = (counts[c.stage] || 0) + 1; if (c.stage === 'Offer' && rq[c.reqId].status === 'Open') offerReqs[c.reqId] = 1; if (c.stage === 'Placed') placedReqs[c.reqId] = 1; });
  var sum = function (o) { return Object.keys(o).reduce(function (t, k) { return t + expectedFee(rq[k]); }, 0); };
  return { counts: counts, openReqs: open, offerFee: sum(offerReqs), placedFee: sum(placedReqs), offerReqCount: Object.keys(offerReqs).length, placedReqCount: Object.keys(placedReqs).length };
}
function fmtHours(h) { if (h === null) return 'n/a'; return h >= 48 ? Math.floor(h / 24) + ' days ' + Math.round(h - Math.floor(h / 24) * 24) + ' h' : Math.round(h) + ' h'; }
function chaseClient(c, r, now, me) { var h = hoursSince(c.waitingSince, now), what = c.stage === 'Offer' ? 'the offer' : (c.stage === 'Interview' ? 'the interview' : 'the submittal');
  return 'Hi ' + (r.contact || 'there') + ',\n\nI am following up on ' + (c.name || 'the candidate') + ' for the ' + (r.title || 'open') + ' role. I am waiting to hear back on ' + what + (c.waitingSince ? ' (since ' + String(c.waitingSince).replace('T', ' ') + (h !== null ? ', about ' + fmtHours(h) + ' ago' : '') + ')' : '') + '.\n\nCould you share your feedback or next steps today? Good candidates move quickly, and I would like to give ' + (c.name || 'them') + ' a clear update.\n\nThank you,\n' + (me || ''); }
function chaseCandidate(c, r, now, me) { var h = hoursSince(c.lastCandidateUpdate, now);
  return 'Hi ' + (c.name || 'there') + ',\n\nA quick update on the ' + (r.title || '') + ' role' + (r.client ? ' with ' + r.client : '') + ': I am still waiting on feedback from the client' + (h !== null ? ' and wanted to check in, since you have not heard from me for about ' + fmtHours(h) : '') + '. I will message you as soon as I have news, and no later than [DATE].\n\nPlease let me know if anything changes on your side.\n\nThanks,\n' + (me || ''); }
function csvCell(v) { var s = v === null || v === undefined ? '' : String(v); if (/^[=+\-@\t\r]/.test(s)) s = "'" + s; if (/[",\n\r]/.test(s)) s = '"' + s.replace(/"/g, '""') + '"'; return s; }
function toCsv(reqs, cands) { var rq = {}; reqs.forEach(function (r) { rq[r.id] = r; }); var lines = [['Client', 'Role', 'Requisition status', 'Fee %', 'Candidate', 'Stage', 'Waiting since', 'Last candidate update', 'Notes'].join(',')];
  cands.forEach(function (c) { var r = rq[c.reqId] || {}; lines.push([r.client, r.title, r.status, r.feePct, c.name, c.stage, c.waitingSince, c.lastCandidateUpdate, c.notes].map(csvCell).join(',')); }); return lines.join('\r\n'); }
if (typeof module !== 'undefined') module.exports = { STAGES: STAGES, parseDT: parseDT, hoursSince: hoursSince, feedbackClock: feedbackClock, candidateClock: candidateClock, overdueLists: overdueLists, expectedFee: expectedFee, pipelineStats: pipelineStats, fmtHours: fmtHours, chaseClient: chaseClient, chaseCandidate: chaseCandidate, csvCell: csvCell, toCsv: toCsv };
