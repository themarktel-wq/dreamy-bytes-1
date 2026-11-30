const C = require('./core.js'); let n = 0, bad = 0;
function near(a, b, m, t) { n++; t = t || 1e-9; if (!(Math.abs(a - b) <= t)) { bad++; console.log('FAIL', m, 'got', a, 'expected', b); } }
function eq(a, b, m) { n++; if (JSON.stringify(a) !== JSON.stringify(b)) { bad++; console.log('FAIL', m, 'got', JSON.stringify(a), 'expected', JSON.stringify(b)); } }
const NOW = '2026-12-01T12:00';
near(C.hoursSince('2026-11-30T12:00', NOW), 24, '24 hours'); near(C.hoursSince('2026-11-27T09:00', NOW), 99, '99 hours across 4 days'); near(C.hoursSince('2026-12-01 06:30', NOW), 5.5, 'space separator, 5.5 hours'); near(C.hoursSince('2026-12-02T12:00', NOW), 0, 'future time clamps to 0');
eq(C.hoursSince('garbage', NOW), null, 'invalid time -> null'); eq(C.hoursSince('2026-02-30T10:00', NOW), null, 'impossible date -> null'); eq(C.hoursSince('2026-12-01T25:00', NOW), null, 'impossible hour -> null'); eq(C.hoursSince('', NOW), null, 'blank -> null');
near(C.hoursSince('2026-03-28T12:00', '2026-03-29T12:00'), 24, 'no DST effect: 24 hours across a typical DST date (times are compared as plain clock times)');
const c = o => Object.assign({ id: 'c1', reqId: 'r1', name: 'Alex', stage: 'Submitted', waitingSince: '2026-11-27T09:00', lastCandidateUpdate: '2026-11-30T12:00' }, o);
eq(C.feedbackClock(c(), NOW, 72), { waiting: true, hours: 99, overdue: true }, '99 h > 72 h overdue');
eq(C.feedbackClock(c({ waitingSince: '2026-11-28T12:00' }), NOW, 72).overdue, false, 'exactly 72 hours is not overdue (must be over the limit)');
eq(C.feedbackClock(c({ waitingSince: '2026-11-28T11:59' }), NOW, 72).overdue, true, '72 h 1 min is overdue');
eq(C.feedbackClock(c({ stage: 'Screened' }), NOW, 72), { waiting: false, overdue: false, hours: null }, 'not a waiting stage: no clock');
for (const s of ['Submitted', 'Interview', 'Offer']) eq(C.feedbackClock(c({ stage: s }), NOW, 72).waiting, true, s + ' is a waiting stage');
for (const s of ['Sourced', 'Screened', 'Placed', 'Closed']) eq(C.feedbackClock(c({ stage: s }), NOW, 72).waiting, false, s + ' is not a waiting stage');
eq(C.feedbackClock(c({ waitingSince: '' }), NOW, 72), { waiting: true, hours: null, overdue: false }, 'waiting with no date: no overdue flag');
eq(C.feedbackClock(c(), NOW, 24).overdue, true, 'limit configurable (24 h)'); eq(C.feedbackClock(c(), NOW, '').overdue, true, 'blank limit falls back to 72');
eq(C.candidateClock(c(), NOW, 72), { waiting: true, hours: 24, overdue: false }, 'candidate updated 24 h ago: fine'); eq(C.candidateClock(c({ lastCandidateUpdate: '2026-11-25T08:00' }), NOW, 72).overdue, true, 'candidate not updated for 148 h: overdue');
// lists
const reqs = [{ id: 'r1', client: 'Acme', title: 'Engineer', status: 'Open', feePct: 20, salary: 100000, contact: 'Sam' }, { id: 'r2', client: 'Beta', title: 'Analyst', status: 'Filled', feePct: 18, salary: 80000 }, { id: 'r3', client: 'Gamma', title: 'PM', status: 'On hold', feePct: 20, salary: 90000 }];
const cands = [c({ id: 'a', name: 'A', waitingSince: '2026-11-27T09:00' }), c({ id: 'b', name: 'B', waitingSince: '2026-11-26T09:00' }), c({ id: 'd', name: 'D', waitingSince: '2026-11-30T09:00' }), c({ id: 'e', name: 'E', reqId: 'r2', waitingSince: '2026-11-20T09:00' }), c({ id: 'f', name: 'F', stage: 'Sourced' }), c({ id: 'g', name: 'G', reqId: 'nope', waitingSince: '2026-11-01T09:00' })];
let L = C.overdueLists(cands, reqs, NOW, { client: 72, candidate: 72 });
eq(L.feedback.map(x => x.cand.name), ['B', 'A'], 'overdue feedback: oldest first; recent, sourced, filled-requisition and unknown-requisition candidates excluded'); eq(L.feedback.map(x => x.hours), [123, 99], 'hours 123 and 99');
eq(C.overdueLists(cands, reqs, NOW, { client: 72, candidate: 10 }).candidate.length, 3, 'candidate clock with a 10-hour limit flags the three waiting candidates of the open requisition (24 h each)');
eq(C.overdueLists(cands, reqs.map(r => r.id === 'r1' ? Object.assign({}, r, { status: 'Closed' }) : r), NOW, { client: 72, candidate: 72 }).feedback.length, 0, 'closed requisition: no flags');
eq(C.overdueLists(cands, reqs.map(r => r.id === 'r3' ? r : r), NOW, { client: 72, candidate: 72 }).feedback.length, 2, 'on-hold requisitions are kept out only when Filled/Closed (this one has no candidates)');
// stats
const pc = [{ reqId: 'r1', stage: 'Offer' }, { reqId: 'r1', stage: 'Offer' }, { reqId: 'r1', stage: 'Submitted' }, { reqId: 'r2', stage: 'Placed' }, { reqId: 'r3', stage: 'Offer' }, { reqId: 'zzz', stage: 'Offer' }];
const st = C.pipelineStats(reqs, pc); eq([st.counts.Offer, st.counts.Submitted, st.counts.Placed, st.openReqs], [3, 1, 1, 1], 'stage counts (unknown requisition ignored) and open requisitions');
near(st.offerFee, 100000 * 0.2, 'offer-stage fee counts each open requisition once (r1: 20,000; the on-hold r3 is not Open)'); eq(st.offerReqCount, 1, 'one requisition with an offer'); near(st.placedFee, 80000 * 0.18, 'placed fee 14,400'); near(C.expectedFee({ salary: '', feePct: 20 }), 0, 'blank salary: 0'); near(C.expectedFee({ salary: 50000, feePct: -5 }), 0, 'negative fee clamped');
// messages
const m1 = C.chaseClient(cands[0], reqs[0], NOW, 'Jo'); eq(/^Hi Sam,/.test(m1) && /Engineer role/.test(m1) && /submittal/.test(m1) && /since 2026-11-27 09:00, about 4 days 3 h ago/.test(m1) && /Jo/.test(m1), true, 'client chase text with waiting time');
eq(/the offer/.test(C.chaseClient(c({ stage: 'Offer' }), reqs[0], NOW, '')) && /the interview/.test(C.chaseClient(c({ stage: 'Interview' }), reqs[0], NOW, '')), true, 'wording follows the stage');
const m2 = C.chaseCandidate(c({ lastCandidateUpdate: '2026-11-25T08:00' }), reqs[0], NOW, 'Jo'); eq(/^Hi Alex,/.test(m2) && /with Acme/.test(m2) && /about 6 days 4 h/.test(m2) && /\[DATE\]/.test(m2), true, 'candidate chase text with placeholder date for the user to fill');
eq(/undefined|NaN|\[object/.test(C.chaseClient({ stage: 'Submitted' }, {}, NOW, '') + C.chaseCandidate({ stage: 'Submitted' }, {}, NOW, '')), false, 'no undefined/NaN with missing fields');
eq(C.fmtHours(5.4), '5 h', '5 h'); eq(C.fmtHours(47.9), '48 h', '48 h rounding below the 48 h threshold'); eq(C.fmtHours(99), '4 days 3 h', '4 days 3 h'); eq(C.fmtHours(null), 'n/a', 'n/a');
const csv = C.toCsv(reqs, [c({ notes: '=bad,"quote"' })]); eq(csv.split('\r\n').length, 2, 'csv header + row'); eq(csv.includes("'=bad") && csv.includes('""quote""'), true, 'csv injection guard and quoting');
console.log(n + ' assertions, ' + bad + ' failed'); process.exit(bad ? 1 : 0);
