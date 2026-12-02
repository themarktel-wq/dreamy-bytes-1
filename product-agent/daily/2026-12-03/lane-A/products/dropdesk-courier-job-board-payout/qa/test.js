const C = require('./core.js'); let n = 0, bad = 0;
function eq(a, b, m) { n++; if (JSON.stringify(a) !== JSON.stringify(b)) { bad++; console.log('FAIL', m, 'got', JSON.stringify(a), 'expected', JSON.stringify(b)); } }
const drivers = [{ id: 'd1', name: 'Pct', rule: 'percent', value: 30 }, { id: 'd2', name: 'Flat', rule: 'flat', value: 8 }, { id: 'd3', name: 'Km', rule: 'km', value: 0.5 }];
const J = (o) => Object.assign({ id: 'j', date: '2026-12-01', clientId: 'c1', fee: 40, distance: 14, status: 'delivered', driverId: 'd1' }, o);
eq(C.jobPay(drivers[0], J()), 12, '30% of 40 = 12'); eq(C.jobPay(drivers[1], J()), 8, 'flat 8'); eq(C.jobPay(drivers[2], J()), 7, '0.5/km x 14 = 7');
eq(C.jobPay(drivers[0], J({ status: 'failed' })), 0, 'failed job earns nothing'); eq(C.jobPay(drivers[0], J({ status: 'picked up' })), 0, 'undelivered job earns nothing'); eq(C.jobPay(null, J()), 0, 'no driver = 0');
eq(C.jobPay(drivers[0], J({ fee: '' })), 0, 'blank fee'); eq(C.jobPay(drivers[2], J({ distance: '' })), 0, 'blank distance'); eq(C.jobPay({ rule: 'percent', value: -10 }, J()), 0, 'negative rule value clamped'); eq(C.jobPay({ rule: 'percent', value: 33.3333 }, J({ fee: 10 })), 3.33, 'rounded to 2 dp'); eq(C.jobPay({ rule: 'weird', value: 5 }, J()), 0, 'unknown rule = 0');
// transitions
eq(C.nextStatus({ status: 'new', driverId: '' }), 'new', 'cannot assign without a driver'); eq(C.nextStatus({ status: 'new', driverId: 'd1' }), 'assigned', 'new -> assigned'); eq(C.nextStatus({ status: 'assigned', driverId: 'd1' }), 'picked up', 'assigned -> picked up'); eq(C.nextStatus({ status: 'picked up', driverId: 'd1' }), 'delivered', 'picked up -> delivered'); eq(C.nextStatus({ status: 'delivered' }), 'delivered', 'delivered is final'); eq(C.nextStatus({ status: 'failed' }), 'failed', 'failed is final'); eq(C.nextStatus({ status: 'junk' }), 'new', 'unknown -> new');
// payouts + statements
const S = { clients: [{ id: 'c1', name: 'Acme' }, { id: 'c2', name: 'Beta' }], drivers, jobs: [
  J({ id: 'a', fee: 40, driverId: 'd1', date: '2026-12-01', paid: true }), J({ id: 'b', fee: 25, driverId: 'd1', date: '2026-12-02' }), J({ id: 'c', fee: 30, driverId: 'd2', date: '2026-12-02', clientId: 'c2' }),
  J({ id: 'd', fee: 20, distance: 10, driverId: 'd3', date: '2026-12-03', clientId: 'c2' }), J({ id: 'e', fee: 50, driverId: 'd1', status: 'failed', date: '2026-12-03' }), J({ id: 'f', fee: 18, driverId: '', status: 'new', date: '2026-12-04' }), J({ id: 'g', fee: 99, driverId: 'd1', date: '2026-11-20' })] };
let t = C.payoutTable(S, '2026-12-01', '2026-12-07');
eq(t.rows.map(r => [r.name, r.jobs, r.delivered, r.failed, r.fees, r.pay, r.margin]), [['Pct', 3, 2, 1, 65, 19.5, 45.5], ['Flat', 1, 1, 0, 30, 8, 22], ['Km', 1, 1, 0, 20, 5, 15]], 'weekly payout rows (Pct: 12 + 7.5 = 19.5)');
eq(t.total, { jobs: 5, delivered: 4, fees: 115, pay: 32.5, margin: 82.5 }, 'totals; unassigned job and out-of-range job excluded');
eq(C.payoutTable(S, '', '').rows[0].delivered, 3, 'no date range = all dates (incl. Nov 20 job)');
let st = C.clientStatement(S, 'c1', '2026-12-01', '2026-12-07'); eq([st.jobs.length, st.total, st.paid, st.due], [2, 65, 40, 25], 'Acme statement: 2 delivered (40 paid + 25 due), failed and new excluded');
eq(C.clientStatement(S, 'c2', '2026-12-01', '2026-12-07').due, 50, 'Beta due 50');
const u = C.unpaid(S); eq(u.map(x => [x.clientId, x.due, x.oldest]), [['c1', 124, '2026-11-20'], ['c2', 50, '2026-12-02']], 'unpaid list per client oldest first (c1: 25 + 99 from Nov 20)');
const tx = C.statementText(S, 'c1', '2026-12-01', '2026-12-07', 'PKR'); eq(/STATEMENT: Acme/.test(tx) && /Total: PKR 65.00/.test(tx) && /Due: PKR 25.00/.test(tx) && /\(paid\)/.test(tx) && !/undefined|NaN/.test(tx), true, 'statement text');
eq(C.clientStatement({ clients: [], drivers: [], jobs: [] }, 'x', '', '').total, 0, 'empty safe');
const csv = C.toCsv({ clients: [{ id: 'c1', name: '=bad' }], drivers: [drivers[0]], jobs: [J({ pickup: 'A,B', pod: 'say "x"' })] }); eq(csv.includes("'=bad") && csv.includes('"A,B"') && csv.includes('""x""') && csv.split('\r\n')[1].endsWith(',12'), true, 'csv: injection guard, quoting, driver pay column');
eq(C.parseImport('{"clients":[],"drivers":[],"jobs":[]}').ok, true, 'import valid'); eq(C.parseImport('nope').ok, false, 'import: bad json'); eq(C.parseImport('{"jobs":1}').ok, false, 'import: wrong shape');
console.log(n + ' assertions, ' + bad + ' failed'); process.exit(bad ? 1 : 0);
