const fs = require('fs'), vm = require('vm');
const wf = JSON.parse(fs.readFileSync('workflows/01-missed-checkin-alert.json'));
const code = wf.nodes.find(n => n.name === 'Classify').parameters.jsCode;
const base = {}; wf.nodes.find(n => n.name === 'Config').parameters.assignments.assignments.forEach(a => base[a.name] = a.value);
function run(today, clients, resp, cfg) {
  const C = Object.assign({}, base, { testToday: today, coachName: 'Coach Sam' }, cfg || {});
  const data = { 'Read clients': clients, 'Read responses': resp || [] };
  const ctx = { $: n => ({ first: () => ({ json: C }), all: () => (data[n] || []).map(j => ({ json: j })) }), Math, Date, Number, String, Array, Object, JSON, RegExp, Set, isFinite, parseFloat };
  return vm.runInNewContext('(function(){' + code + '\n})()', ctx).map(x => x.json);
}
let n = 0, bad = 0; const eq = (a, b, m) => { n++; if (JSON.stringify(a) !== JSON.stringify(b)) { bad++; console.log('FAIL', m, '\n  got     ', JSON.stringify(a), '\n  expected', JSON.stringify(b)); } };
const T = '2026-12-07';
const C = (name, o) => Object.assign({ name, email: name.toLowerCase().replace(/\s/g, '') + '@x.example', active: 'Y', last_nudge_date: '', start_date: '' }, o);
const R = (c, ts) => ({ timestamp: ts, client_email: c.email });
const drafts = o => o.filter(x => x.kind === 'draft'), dig = o => o.find(x => x.kind === 'digest');
// 1 simple: one client, no responses -> draft + digest
const ana = C('Ana Lee');
let o = run(T, [ana], []); eq([drafts(o).length, drafts(o)[0].to, drafts(o)[0].misses, drafts(o)[0].subject], [1, 'analee@x.example', 8, 'Checking in'], 'no responses ever: 8 weeks in a row (lookback), gentle long-gap subject');
// responded this week: nothing
eq(run(T, [ana], [R(ana, '2026-12-03 09:00:00')]), [{ none: true }], 'checked in this week: no draft, no digest');
// window boundaries: Dec 1 (6 days ago) counts for this week; Nov 30 (7 days) does not
eq(run(T, [ana], [R(ana, '2026-12-01 00:00:00')]), [{ none: true }], '6 days ago counts as this week'); o = run(T, [ana], [R(ana, '2026-11-30 23:59:00')]); eq([drafts(o).length, drafts(o)[0].misses], [1, 1], '7 days ago is last week: quiet this week, 1 miss');
eq(run(T, [ana], [R(ana, '2026-12-07 08:00:00')]), [{ none: true }], 'response today counts'); eq(drafts(run(T, [ana], [R(ana, '2026-12-09 08:00:00')])).length, 1, 'future response ignored');
// consecutive misses
const resp = d => d.map(x => R(ana, x));
o = run(T, [ana], resp(['2026-11-20'])); eq(drafts(o)[0].misses, 2, 'last response 17 days ago (week 2): misses weeks 0 and 1 = 2'); eq(/still missing your check-in for this week and last week/.test(drafts(o)[0].body), true, 'second-miss wording');
o = run(T, [ana], resp(['2026-11-10'])); eq(drafts(o)[0].misses, 3, 'last response 27 days ago (week 3): 3 misses'); eq(/It has been 3 weeks since your last check-in/.test(drafts(o)[0].body) && drafts(o)[0].subject === 'Checking in', true, 'third-miss wording');
o = run(T, [ana], resp(['2026-12-01'.replace('12-01', '11-26')])); eq(drafts(o)[0].misses, 1, 'response 11 days ago (week 1): only this week missed');
o = run(T, [ana], resp(['2026-11-26', '2026-11-12'])); eq(drafts(o)[0].misses, 1, 'streak stops at the first response even if older ones exist');
// US date format and ISO T format
eq(run(T, [ana], [R(ana, '12/3/2026 9:30:00')]), [{ none: true }], 'US date format 12/3/2026 recognised'); eq(run(T, [ana], [R(ana, '2026-12-03T09:30:00.000Z')]), [{ none: true }], 'ISO T format recognised'); eq(drafts(run(T, [ana], [R(ana, 'garbage')])).length, 1, 'unreadable timestamp is ignored, client stays quiet');
// email matching case/space, alternate column name
eq(run(T, [ana], [{ timestamp: '2026-12-03', client_email: '  AnaLee@X.example ' }]), [{ none: true }], 'response email is trimmed and case-insensitive'); eq(run(T, [ana], [{ Timestamp: '2026-12-03', email: 'analee@x.example' }]), [{ none: true }], 'alternate column names Timestamp/email');
// inactive, not started
eq(run(T, [C('Dee', { active: 'N' })], []), [{ none: true }], 'inactive client ignored'); for (const v of ['y', 'Yes', 'TRUE', '1', 'active']) eq(drafts(run(T, [C('Ana', { active: v })], [])).length, 1, 'active value ' + v);
eq(run(T, [C('Fay', { start_date: '2026-12-10' })], []), [{ none: true }], 'client who has not started yet is not chased');
o = run(T, [C('Gus', { start_date: '2026-11-25' })], []); eq(drafts(o)[0].misses, 2, 'start 25 Nov: only weeks 0 and 1 count (week 2 ended before they started)');
// cooldown
o = run(T, [C('Hal', { last_nudge_date: '2026-12-03' })], []); eq([drafts(o).length, /Nudged recently/.test(dig(o).body), /Hal/.test(dig(o).body)], [0, true, true], 'nudged 4 days ago (cooldown 5): no new draft, listed in digest');
eq(drafts(run(T, [C('Hal', { last_nudge_date: '2026-12-02' })], [])).length, 1, 'nudged 5 days ago: cooldown over'); eq(drafts(run(T, [C('Hal', { last_nudge_date: '2026-12-05' })], [], { cooldownDays: '3' })).length, 0, 'cooldown configurable'); eq(drafts(run(T, [C('Hal', { last_nudge_date: '2026-12-06' })], [], { cooldownDays: '0' })).length, 1, 'cooldown 0 never blocks');
// invalid email
o = run(T, [C('Ivy', { email: 'not-an-email' })], []); eq([drafts(o).length, /Needs attention/.test(dig(o).body), /Ivy: no valid email/.test(dig(o).body)], [0, true, true], 'invalid email: no draft, flagged in digest'); eq(run(T, [C('Ivy', { email: '' })], [])[0].kind, 'digest', 'blank email: digest only');
// digest content and ordering
const cl = [C('Ana Lee'), C('Ben Ray'), C('Cy Moss')]; o = run(T, cl, [R(cl[0], '2026-12-04'), R(cl[1], '2026-11-30')]);
const dg = dig(o); eq(drafts(o).map(d => d.name), ['Ben Ray', 'Cy Moss'], 'drafts only for the quiet clients'); eq(/Active clients: 3, checked in this week: 1, quiet: 2/.test(dg.body) && /- Cy Moss \(8\+ weeks in a row\)\n- Ben Ray \(1 week in a row\)/.test(dg.body) && /Gmail drafts created[^\n]*: 2/.test(dg.body), true, 'digest counts and quiet list sorted by misses'); eq(dg.subject, 'Check-in summary 2026-12-07: 2 quiet', 'digest subject');
eq(dg.to, base.ownerEmail, 'digest goes to the owner email');
// rows
const d0 = drafts(run(T, [ana], []))[0]; eq(d0.updateRow, { email: 'analee@x.example', last_nudge_date: '2026-12-07' }, 'update row sets last_nudge_date'); eq(d0.logRow, { logged_at: '2026-12-07', client: 'Ana Lee', email: 'analee@x.example', consecutive_misses: 8, note: 'Gmail draft created' }, 'nudge log row');
// text safety
const all = JSON.stringify(run(T, [ana, C('Ben Ray')], [], { formLink: 'https://forms.example/abc' })); eq(/undefined|NaN|\[object/.test(all), false, 'no undefined/NaN/[object] in drafts or digest'); eq(/Hi Ana,/.test(drafts(run(T, [ana], [], { formLink: 'https://forms.example/abc' }))[0].body) && /https:\/\/forms\.example\/abc/.test(drafts(run(T, [ana], [], { formLink: 'https://forms.example/abc' }))[0].body) && /Coach Sam/.test(d0.body), true, 'first name, form link and coach name in the draft');
eq(/calorie|diet|weight|macro|medical|health|doctor|injur/i.test(JSON.stringify(drafts(run(T, [ana, C('Ben Ray', { }), C('Cy Moss')], [])))), false, 'drafts contain no health, nutrition or diet wording');
// blank rows ignored (Always Output Data gives {}), empty sheets
eq(run(T, [{}], [{}]), [{ none: true }], 'blank rows from empty sheets are ignored'); eq(run(T, [], []), [{ none: true }], 'no clients: nothing');
// lookback config
eq(drafts(run(T, [ana], [], { lookbackWeeks: '4' }))[0].misses, 4, 'lookbackWeeks configurable'); eq(/\(4\+ weeks in a row\)/.test(dig(run(T, [ana], [], { lookbackWeeks: '4' })).body), true, 'plus sign when the lookback is reached');
// many clients
const many = Array.from({ length: 60 }, (_, i) => C('Client ' + i)); eq(drafts(run(T, many, [])).length, 60, '60 quiet clients -> 60 drafts, 1 digest'); eq(run(T, many, []).filter(x => x.kind === 'digest').length, 1, 'single digest');
console.log(n + ' assertions, ' + bad + ' failed'); process.exit(bad ? 1 : 0);
