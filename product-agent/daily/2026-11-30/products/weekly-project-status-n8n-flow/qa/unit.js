const fs = require('fs'), vm = require('vm');
const wf = JSON.parse(fs.readFileSync('workflows/01-weekly-project-status.json'));
const code = wf.nodes.find(n => n.name === 'Classify').parameters.jsCode;
const base = {}; wf.nodes.find(n => n.name === 'Config').parameters.assignments.assignments.forEach(a => base[a.name] = a.value);
function run(today, orders, projects, log, cfg) {
  const C = Object.assign({}, base, { testToday: today }, cfg || {});
  const data = { 'Read orders': orders, 'Read projects': projects === undefined ? PR : projects, 'Read status log': log || [] };
  const ctx = { $: n => ({ first: () => ({ json: C }), all: () => (data[n] || []).map(j => ({ json: j })) }), Math, Date, Number, String, Array, Object, JSON, RegExp, isFinite, parseFloat };
  return vm.runInNewContext('(function(){' + code + '\n})()', ctx).map(x => x.json);
}
let n = 0, bad = 0; const eq = (a, b, m) => { n++; if (JSON.stringify(a) !== JSON.stringify(b)) { bad++; console.log('FAIL', m, '\n  got     ', JSON.stringify(a), '\n  expected', JSON.stringify(b)); } };
const PR = [{ project: 'Living Room', client: 'Client A', client_email: 'a@example.com', contact_name: 'Ann' }, { project: 'Kitchen', client: 'Client B', client_email: 'not-an-email', contact_name: '' }];
const O = o => Object.assign({ project: 'Living Room', item: 'Sofa', vendor: 'V1', status: 'ordered', ordered: '', lead_weeks: '', eta: '2026-12-20', tracking: '' }, o);
const T = '2026-12-01'; const drafts = o => o.filter(x => x.kind === 'draft'), dig = o => o.find(x => x.kind === 'digest');
let o = run(T, [O()]); let d = drafts(o)[0];
eq([drafts(o).length, d.to, d.subject, d.logRow.open_items, d.logRow.late_items], [1, 'a@example.com', 'Weekly update: Living Room', 1, 0], 'one open item -> one draft for the project with the client email');
eq(/^Hi Ann,/.test(d.body) && /On the way\n- Sofa: expected Dec 20, 2026/.test(d.body) && /Dates are the vendors' estimates/.test(d.body) && /Your Name/.test(d.body), true, 'greeting uses contact name; on-the-way section with date; closing');
// every state in one project
const all = [O({ item: 'Sofa', eta: '2026-12-20' }), O({ item: 'Rug', status: 'shipped', eta: '2026-12-05', tracking: 'TRK1' }), O({ item: 'Lamp', eta: '2026-11-25' }), O({ item: 'Table', status: 'received' }), O({ item: 'Curtains', eta: '' }), O({ item: 'Art', status: 'planned', eta: '' }), O({ item: 'Chair', status: 'cancelled' })];
d = drafts(run(T, all))[0]; const b = d.body;
eq(/Arrived\n- Table/.test(b) && /On the way\n- Sofa: expected Dec 20, 2026\n- Rug: expected Dec 5, 2026 \(tracking: TRK1\)/.test(b) && /Running late\n- Lamp: was expected Nov 25, 2026 \(6 days ago\)\. I am following up with the vendor for a new date\./.test(b) && /Ordered, date to be confirmed\n- Curtains/.test(b) && /Not ordered yet\n- Art/.test(b) && !/Chair/.test(b), true, 'all five sections, late days computed, cancelled item hidden');
eq([d.logRow.open_items, d.logRow.late_items], [4, 1], 'log row: 4 open (sofa, rug, lamp, curtains), 1 late');
// eta from ordered + lead_weeks
d = drafts(run(T, [O({ eta: '', ordered: '2026-11-17', lead_weeks: 4 })]))[0]; eq(/expected Dec 15, 2026/.test(d.body), true, 'eta = ordered + 4 weeks = Dec 15');
d = drafts(run(T, [O({ eta: '', ordered: '2026-10-01', lead_weeks: 4 })]))[0]; eq(/Running late\n- Sofa: was expected Oct 29, 2026 \(33 days ago\)/.test(d.body), true, 'computed eta in the past is late (33 days)');
// ignores stale exported state / days_late columns
d = drafts(run(T, [O({ eta: '2026-11-30', state: 'ontrack', days_late: '' })]))[0]; eq(/Running late\n- Sofa: .*\(1 day ago\)/.test(d.body), true, 'recomputed from eta, ignoring the exported state column; singular "1 day"');
// boundary: eta today is not late
eq(/On the way\n- Sofa: expected Dec 1, 2026/.test(drafts(run(T, [O({ eta: '2026-12-01' })]))[0].body), true, 'eta today is still on the way');
// invalid dates
d = drafts(run(T, [O({ eta: '2026-02-30' })]))[0]; eq(/Ordered, date to be confirmed\n- Sofa/.test(d.body), true, 'impossible date treated as no date');
d = drafts(run(T, [O({ eta: '12/20/2026' })]))[0]; eq(/date to be confirmed/.test(d.body), true, 'non-ISO date treated as no date');
// grouping and project matching (case-insensitive), email handling
o = run(T, [O({ project: 'living room' }), O({ project: 'Kitchen', item: 'Stools', eta: '2026-12-10' }), O({ project: 'Unknown Project', item: 'X', eta: '2026-12-10' })]);
eq(drafts(o).map(x => x.project + ':' + x.to), ['living room:a@example.com', 'Kitchen:', 'Unknown Project:'], 'three projects; case-insensitive match; invalid or missing client email -> empty To');
eq(/No valid client email/.test(dig(o).body) && /- Kitchen/.test(dig(o).body) && /- Unknown Project/.test(dig(o).body), true, 'summary lists drafts that need an address');
// late summary
o = run(T, [O({ eta: '2026-11-20', item: 'Lamp', vendor: 'Lighting Co' })]); eq(/Late items to chase with vendors:\n- Living Room: Lamp \(Lighting Co\), 11 days past Nov 20, 2026/.test(dig(o).body), true, 'summary lists late items with vendor and days');
// completed project: one final draft, then not again
const done = [O({ project: 'Kitchen', item: 'Stools', status: 'received' }), O({ project: 'Kitchen', item: 'Lights', status: 'received' })];
d = drafts(run(T, done))[0]; eq([d.subject, d.logRow.signature, /every item for Kitchen has now arrived/.test(d.body)], ['All items have arrived: Kitchen', 'COMPLETE', true], 'all items received: one final "all arrived" draft');
eq(run(T, done, PR, [{ logged_at: '2026-11-24', project: 'Kitchen', signature: 'COMPLETE' }]), [{ none: true }], 'already sent the final update: nothing');
eq(run(T, [O({ project: 'Kitchen', item: 'Stools', status: 'received' }), O({ project: 'Kitchen', item: 'Art', status: 'planned', eta: '' })]), [{ none: true }], 'only arrived + not yet ordered items: no draft (nothing in transit)');
eq(run(T, [O({ status: 'cancelled' })]), [{ none: true }], 'only cancelled: nothing');
// skipUnchanged
const sigOf = ords => drafts(run(T, ords))[0].logRow.signature;
const ords = [O(), O({ item: 'Rug', status: 'shipped', eta: '2026-12-05' })]; const sig = sigOf(ords);
eq(drafts(run(T, ords, PR, [{ logged_at: '2026-11-24', project: 'Living Room', signature: sig }])).length, 1, 'default: weekly draft even when unchanged');
o = run(T, ords, PR, [{ logged_at: '2026-11-24', project: 'Living Room', signature: sig }], { skipUnchanged: 'yes' }); eq([drafts(o).length, /nothing changed/.test(dig(o).body)], [0, true], 'skipUnchanged=yes: no draft, listed in the summary');
eq(drafts(run(T, [O({ eta: '2026-12-22' }), ords[1]], PR, [{ logged_at: '2026-11-24', project: 'Living Room', signature: sig }], { skipUnchanged: 'yes' })).length, 1, 'a changed eta produces a new draft');
eq(drafts(run(T, ords, PR, [{ logged_at: '2026-11-17', project: 'Living Room', signature: 'old' }, { logged_at: '2026-11-24', project: 'Living Room', signature: sig }], { skipUnchanged: 'yes' })).length, 0, 'uses the most recent log entry');
// bad rows and empties
o = run(T, [{ project: '', item: 'Orphan', status: 'ordered', eta: '2026-12-10' }, {}, O()]); eq(/Skipped rows:\n- Orphan \(no project name\)/.test(dig(o).body), true, 'row without a project is reported');
eq(run(T, []), [{ none: true }], 'empty sheet'); eq(/undefined|NaN|\[object/.test(JSON.stringify(run(T, all))), false, 'no undefined/NaN');
eq(drafts(run(T, [O()], PR))[0].logRow, { logged_at: '2026-12-01', project: 'Living Room', client: 'Client A', open_items: 1, late_items: 0, signature: 'Sofa|way|2026-12-20' }, 'log row content');
console.log(n + ' assertions, ' + bad + ' failed'); process.exit(bad ? 1 : 0);
