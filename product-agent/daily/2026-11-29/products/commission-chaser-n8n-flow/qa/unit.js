const fs = require('fs'), vm = require('vm');
const wf = JSON.parse(fs.readFileSync('workflows/01-commission-chaser.json'));
const code = wf.nodes.find(n => n.name === 'Classify').parameters.jsCode;
const base = {}; wf.nodes.find(n => n.name === 'Config').parameters.assignments.assignments.forEach(a => base[a.name] = a.value);
function run(today, comm, log, sup, cfg) {
  const C = Object.assign({}, base, { testToday: today }, cfg || {});
  const data = { 'Read commissions': comm, 'Read chase log': log || [], 'Read suppliers': sup === undefined ? SUP : sup };
  const ctx = { $: n => ({ first: () => ({ json: C }), all: () => (data[n] || []).map(j => ({ json: j })) }), Math, Date, Number, String, Array, Object, JSON, RegExp, isFinite, parseFloat };
  return vm.runInNewContext('(function(){' + code + '\n})()', ctx).map(x => x.json);
}
let n = 0, bad = 0; const eq = (a, b, m) => { n++; if (JSON.stringify(a) !== JSON.stringify(b)) { bad++; console.log('FAIL', m, '\n  got     ', JSON.stringify(a), '\n  expected', JSON.stringify(b)); } };
const SUP = [{ supplier: 'Sample Hotels', email: 'comm@hotels.example', contact: 'Accounts Team A' }, { supplier: 'Sample Cruises', email: 'ar@cruises.example', contact: '' }, { supplier: 'Sample Tours', email: 'not-an-email', contact: '' }];
const R = o => Object.assign({ client: 'Client', supplier: 'Sample Hotels', confirmation: 'C1', travel_start: '2026-10-01', travel_end: '2026-10-07', expected_commission: 120, received: 0, status: 'booked', expected_pay_date: '2026-11-20', notes: '' }, o);
const T = '2026-12-01';
const drafts = out => out.filter(x => x.kind === 'draft'), dig = out => out.find(x => x.kind === 'digest');
let o = run(T, [R()]); eq([drafts(o).length, drafts(o)[0].to, drafts(o)[0].count, drafts(o)[0].total], [1, 'comm@hotels.example', 1, 120], 'overdue item -> one draft with the supplier email');
let d = drafts(o)[0]; eq(/Hello Accounts Team A,/.test(d.body) && /Confirmation C1/.test(d.body) && /expected commission \$120\.00, nothing received/.test(d.body) && /11 days overdue/.test(d.body) && /Total outstanding: \$120\.00/.test(d.body) && /Your Name/.test(d.body) && /Your Agency/.test(d.body), true, 'draft body details');
eq([d.subject, /^Follow-up/.test(d.subject)], ['Commission status request - 1 booking', false], 'first request subject');
eq(d.logRows, [{ logged_at: '2026-12-01', supplier: 'Sample Hotels', confirmation: 'C1', client: 'Client', outstanding: 120, attempt_no: 1, next_follow_up: '2026-12-08', note: 'Gmail draft created' }], 'log row with next follow-up = today + 7');
// grouping, short-paid
o = run(T, [R(), R({ confirmation: 'C2', client: 'B', expected_commission: 200, received: 150, expected_pay_date: '2026-11-25' }), R({ confirmation: 'C3', supplier: ' sample hotels ', expected_commission: 50 })]);
d = drafts(o); eq([d.length, d[0].count, d[0].total], [1, 3, 120 + 50 + 50], 'three items for one supplier (case/space-insensitive) -> one draft; total 220');
eq(/received \$150\.00 \(short by \$50\.00\)/.test(d[0].body) && /3 booking/.test(d[0].subject), true, 'short-paid line and plural subject'); eq(d[0].logRows.length, 3, 'a log row per item');
// boundaries on grace (default 2): 2 days late not yet, 3 days late yes
eq(drafts(run(T, [R({ expected_pay_date: '2026-11-29' })])).length, 0, '2 days past due is within grace'); eq(drafts(run(T, [R({ expected_pay_date: '2026-11-28' })])).length, 1, '3 days past due is chased');
eq(drafts(run(T, [R({ expected_pay_date: '2026-11-29' })], [], SUP, { graceDays: '0' })).length, 1, 'graceDays configurable (0)');
// not due / paid / cancelled / zero
eq(run(T, [R({ expected_pay_date: '2027-01-10' })]), [{ none: true }], 'not yet due: nothing'); eq(drafts(run(T, [R({ status: 'paid', received: 120 })])).length, 0, 'paid skipped'); eq(drafts(run(T, [R({ received: 120 })])).length, 0, 'fully received skipped even if status not updated');
eq(drafts(run(T, [R({ status: 'Cancelled' })])).length, 0, 'cancelled skipped'); eq(drafts(run(T, [R({ status: 'void' })])).length, 0, 'void skipped');
eq(drafts(run(T, [R({ status: 'Paid less than quoted', expected_commission: 100, received: 80, expected_pay_date: '2027-02-01' })])).length, 1, 'status "Paid less than quoted" is still chased when short');
eq(drafts(run(T, [R({ expected_commission: 100, received: 80, expected_pay_date: '2027-02-01' })])).length, 1, 'short-paid is chased even before the expected pay date');
eq(drafts(run(T, [R({ expected_commission: 100, received: 99.5, expected_pay_date: '2027-02-01' })])).length, 0, 'short by less than the tolerance is ignored');
eq(drafts(run(T, [R({ expected_commission: 100, received: 99.5, expected_pay_date: '2027-02-01' })], [], SUP, { shortTolerance: '0.25' })).length, 1, 'tolerance configurable');
// parsing of messy numbers
d = drafts(run(T, [R({ expected_commission: '$1,200.50', received: '$200.25' })]))[0]; eq([d.total], [1000.25], 'currency strings parsed: 1200.50 - 200.25');
// fallback pay date from travel_end + default lag (45 days)
eq(drafts(run(T, [R({ expected_pay_date: '', travel_end: '2026-09-01' })])).length, 1, 'blank pay date: travel end + 45 days (Oct 16) is overdue'); eq(drafts(run(T, [R({ expected_pay_date: '', travel_end: '2026-11-15' })])).length, 0, 'blank pay date, recent travel: not due'); eq(drafts(run(T, [R({ expected_pay_date: '', travel_end: '' })])).length, 0, 'no dates at all and nothing received: cannot judge overdue');
// follow-up spacing and attempt numbers
const L = (days, extra) => Object.assign({ logged_at: new Date(Date.parse(T) - days * 864e5).toISOString().slice(0, 10), supplier: 'Sample Hotels', confirmation: 'C1', client: 'Client' }, extra || {});
o = run(T, [R()], [L(6)]); eq([drafts(o).length, !!dig(o)], [0, false], 'chased 6 days ago: waiting, and a quiet non-Monday day has no summary');
eq(drafts(run(T, [R()], [L(7)])).length, 1, 'chased exactly 7 days ago: due again');
d = drafts(run(T, [R()], [L(20), L(8)]))[0]; eq([d.logRows[0].attempt_no, /^Follow-up/.test(d.subject), /earlier request/.test(d.body), /\[request #3\]/.test(d.body)], [3, true, false, true], 'two earlier attempts -> attempt 3: escalation wording');
d = drafts(run(T, [R()], [L(8)]))[0]; eq([d.logRows[0].attempt_no, /earlier request/.test(d.body), /Follow-up/.test(d.subject)], [2, true, true], 'one earlier attempt -> attempt 2: follow-up wording');
d = drafts(run(T, [R()], [L(20), L(15), L(10), L(8)]))[0]; eq(/This is my 5th request/.test(d.body) && /host agency or account manager/.test(d.body), true, '5th request text');
for (const [k, w] of [[3, '3rd'], [11, '11th'], [12, '12th'], [13, '13th'], [21, '21st'], [22, '22nd']]) { const logs = Array.from({ length: k - 1 }, (_, i) => L(8 + i)); eq(new RegExp('This is my ' + w + ' request').test(drafts(run(T, [R()], logs))[0].body), true, 'ordinal ' + w); }
eq(drafts(run(T, [R()], [L(10, { confirmation: 'OTHER' })])).length, 1, 'a log entry for another booking does not delay this one');
// missing supplier email -> digest only
o = run(T, [R({ supplier: 'Unlisted' }), R({ supplier: 'Sample Tours', confirmation: 'T1' })]); eq([drafts(o).length, !!dig(o)], [0, true], 'no valid email: no draft, but a summary is sent'); eq(/No valid supplier email/.test(dig(o).body) && /Unlisted/.test(dig(o).body) && /Sample Tours/.test(dig(o).body), true, 'digest names suppliers without a valid email');
// skipped rows
o = run('2026-12-07', [R({ supplier: '' }), R({ expected_commission: 0 }), {}, R({ confirmation: 'OK', expected_pay_date: '2027-03-01' })]); eq(/Skipped rows/.test(dig(o).body), true, 'bad rows reported (Monday summary)');
// digest content on a Monday with nothing to draft but waiting items
o = run('2026-12-07', [R()], [L(6)].map(x => Object.assign(x, { logged_at: '2026-12-01' }))); eq([drafts(o).length, !!dig(o)], [0, true], 'Monday summary even with no drafts'); eq(/Waiting for the next follow-up date/.test(dig(o).body) && /next follow-up 2026-12-08/.test(dig(o).body), true, 'waiting list shows next follow-up date');
o = run(T, [R(), R({ supplier: 'Sample Cruises', confirmation: 'K1', expected_commission: 300 })]); eq(drafts(o).length, 2, 'two suppliers -> two drafts'); eq(/Overdue commission items: 2 \(\$420\.00 outstanding\)/.test(dig(o).body) && /Draft created for Sample Cruises/.test(dig(o).body), true, 'digest totals and lines');
eq(run(T, [], [], []), [{ none: true }], 'empty sheets: nothing'); eq(/undefined|NaN|\[object/.test(JSON.stringify(run(T, [R(), R({ confirmation: 'C2', received: 50 })]))), false, 'no undefined/NaN');
eq(drafts(run(T, [R({ notes: 'x', status: 'disputed' })]))[0].body.includes('[disputed]'), true, 'disputed items are marked');
console.log(n + ' assertions, ' + bad + ' failed'); process.exit(bad ? 1 : 0);
