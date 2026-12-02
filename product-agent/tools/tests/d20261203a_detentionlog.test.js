// node d20261203a_detentionlog.test.js <index.html> [shotsDir]
const fs = require('fs'), assert = require('assert'), path = require('path'), os = require('os');
const file = path.resolve(process.argv[2]); const shots = process.argv[3];
const html = fs.readFileSync(file, 'utf8');
const DL = new Function('module', html.match(/<script id="logic">([\s\S]*?)<\/script>/)[1] + '; return DL;')(undefined);
let pass = 0; const ok = n => { pass++; console.log('ok  ', n); };
const near = (a, b, m, t = 0.006) => assert(Math.abs(a - b) < t, m + ': got ' + a + ' expected ' + b);
const S = { free: 2, rate: 40, clock: 'arrival', round: 'none', cur: '$', me: 'Me' };
const L = (o) => Object.assign({ ref: 'X', broker: 'A', appt: '', arr: '', checkin: '', dep: '', free: '', rate: '', status: 'not sent', paid: 0, sentOn: '', paidOn: '' }, o);
let c = DL.calc(L({ arr: '2026-11-10T08:00', dep: '2026-11-10T12:30' }), S); near(c.wait, 4.5, 'wait'); near(c.billable, 2.5, 'billable'); near(c.claim, 100, 'claim'); ok('spec: arrive 08:00, depart 12:30, 2 free hours, 40/h = 2.5 billable h = 100.00');
c = DL.calc(L({ arr: '2026-11-10T09:30', dep: '2026-11-10T14:50' }), S); near(c.billable, 3.3333, 'raw', 1e-3); near(c.claim, 133.33, 'raw claim');
c = DL.calc(L({ arr: '2026-11-10T09:30', dep: '2026-11-10T14:50' }), Object.assign({}, S, { round: 'up' })); near(c.billable, 3.5, 'up'); near(c.claim, 140, 'up claim');
c = DL.calc(L({ arr: '2026-11-10T09:30', dep: '2026-11-10T14:50' }), Object.assign({}, S, { round: 'near' })); near(c.billable, 3.25, 'near'); near(c.claim, 130, 'near claim');
c = DL.calc(L({ arr: '2026-11-10T08:00', dep: '2026-11-10T12:30' }), Object.assign({}, S, { round: 'up' })); near(c.billable, 2.5, 'exact quarter stays'); ok('quarter-hour rounding: up 3.33h -> 3.5, nearest -> 3.25, exact 2.5 unchanged');
c = DL.calc(L({ arr: '2026-11-10T08:00', dep: '2026-11-10T09:30' }), S); assert.strictEqual(c.billable, 0); assert.strictEqual(c.claim, 0); ok('under the free time: billable 0, claim 0 (never negative)');
c = DL.calc(L({ arr: '2026-11-10T08:00', dep: '2026-11-10T12:30', free: '1', rate: '50' }), S); near(c.claim, 175, 'override'); ok('per-load free hours and rate override the defaults (3.5 h x 50 = 175)');
c = DL.calc(L({ arr: '2026-11-10T08:00', checkin: '2026-11-10T09:00', dep: '2026-11-10T12:30' }), Object.assign({}, S, { clock: 'checkin' })); near(c.billable, 1.5, 'checkin clock'); near(c.claim, 60, 'checkin claim');
c = DL.calc(L({ appt: '2026-11-10T10:00', arr: '2026-11-10T09:00', dep: '2026-11-10T14:00' }), Object.assign({}, S, { clock: 'later' })); near(c.wait, 4, 'later-of'); near(c.billable, 2, 'later-of billable'); ok('clock start options: arrival, check-in, later of appointment and arrival');
c = DL.calc(L({ arr: '2026-11-10T08:00', dep: '2026-11-10T07:00' }), S); assert.strictEqual(c.claim, null); c = DL.calc(L({}), S); assert.strictEqual(c.claim, null); assert(!/NaN/.test(JSON.stringify(DL.calc(L({ arr: 'zz', dep: 'qq', free: 'x', rate: 'y' }), S)))); ok('missing or backwards times give no claim and no NaN');
const brokers = [{ name: 'A' }, { name: 'B' }];
const loads = [L({ ref: '1', broker: 'A', arr: '2026-11-10T08:00', dep: '2026-11-10T12:30', status: 'paid', paid: 100, sentOn: '2026-11-12', paidOn: '2026-11-26' }),
 L({ ref: '2', broker: 'A', arr: '2026-11-12T09:30', dep: '2026-11-12T14:50', status: 'partial', paid: 60, sentOn: '2026-11-14', paidOn: '2026-12-01' }),
 L({ ref: '3', broker: 'B', arr: '2026-11-15T13:00', dep: '2026-11-15T18:10', status: 'sent', sentOn: '2026-11-17' }),
 L({ ref: '4', broker: 'B', arr: '2026-11-18T07:00', dep: '2026-11-18T10:40', status: 'not sent' }),
 L({ ref: '5', broker: 'B', arr: '2026-11-19T07:00', dep: '2026-11-19T11:00', status: 'denied' })];
const sm = DL.summary(brokers, loads, S); const a = sm[0], b = sm[1];
assert.strictEqual(a.sent, 2); assert.strictEqual(a.paidN, 2); near(a.claimed, 233.33, 'A claimed'); near(a.paid, 160, 'A paid'); near(a.pct, 160 / 233.33, 'A pct', 1e-4); near(a.avgDays, 15.5, 'A days', 1e-9); near(a.unpaid, 73.33, 'A unpaid');
assert.strictEqual(b.sent, 2); assert.strictEqual(b.paidN, 0); near(b.claimed, 126.67 + 80, 'B claimed'); assert.strictEqual(b.paid, 0); assert.strictEqual(b.pct, 0); assert.strictEqual(b.avgDays, null); near(b.unpaid, 126.67, 'B unpaid (denied not counted as unpaid)'); assert.strictEqual(b.denied, 1);
ok('broker summary: A paid 68.6%, 15.5 avg days, 73.33 unpaid; B 0%, no days, denied excluded from unpaid, not-sent excluded');
assert.strictEqual(DL.summary([{ name: 'Z' }], [], S)[0].pct, null); ok('broker with no claims: percentages n/a, no divide by zero');
const m = DL.message(L({ ref: 'L-9', facility: 'Plant', type: 'Delivery', arr: '2026-11-10T08:00', dep: '2026-11-10T12:30' }), { name: 'Acme' }, S); assert(m.includes('load L-9 at Plant') && m.includes('billable: 2.5 h at $40.00 per hour = $100.00') && m.includes('Hi Acme')); ok('claim message shows the working');
assert(DL.toCsv([L({ ref: '=cmd', arr: '2026-11-10T08:00', dep: '2026-11-10T12:30' })], S).includes('"\'=cmd"')); ok('CSV export neutralises formula-looking cells');
(async () => {
  const { chromium } = require('playwright'); const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, permissions: ['clipboard-read', 'clipboard-write'], acceptDownloads: true }); const p = await ctx.newPage();
  const errs = []; p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); }); p.on('pageerror', e => errs.push(String(e))); p.on('dialog', d => d.accept());
  await p.goto('file://' + file); const tab = i => p.click('#tabs button:nth-child(' + (i + 1) + ')');
  const overflow = async tag => { const x = await p.evaluate(() => [document.documentElement.scrollWidth, innerWidth]); assert(x[0] <= x[1], tag + ' overflow ' + x); };
  for (let i = 0; i < 4; i++) { await tab(i); await overflow('tab' + i); } ok('4 tabs, no horizontal page overflow at 390px (table scrolls inside its box)');
  await tab(0); const cl = await p.$$eval('#lt tbody tr .cl', e => e.map(x => x.textContent)); assert.deepStrictEqual(cl, ['$100.00', '$133.33', '$126.67', '$66.67']); ok('example loads show 100.00 / 133.33 / 126.67 / 66.67');
  await p.fill('#lt tbody tr:nth-child(1) [data-f=dep]', '2026-11-10T13:30'); assert.strictEqual(await p.textContent('#lt tbody tr:nth-child(1) .cl'), '$140.00'); await p.fill('#lt tbody tr:nth-child(1) [data-f=dep]', '2026-11-10T12:30'); ok('editing a time updates the claim live');
  await p.fill('#nref', 'L-2000'); await p.click('#addL'); assert.strictEqual(await p.inputValue('#lt tbody tr:nth-child(1) [data-f=ref]'), 'L-2000'); await p.click('#lt tbody tr:nth-child(1) [data-del]'); assert.strictEqual(await p.$$eval('#lt tbody tr', e => e.length), 4); await p.fill('#nref', ''); await p.click('#addL'); assert((await p.textContent('#mL')).includes('Enter the load reference')); ok('add and delete a load; empty reference rejected');
  await tab(3); const t = await p.innerText('#smt'); assert(t.includes('68.6%') && t.includes('15.5') && t.includes('$73.33') && t.includes('0.0%')); ok('by-broker table matches the model');
  await tab(2); await p.selectOption('#cs', { index: 0 }); await p.click('#cCopy'); const clip = await p.evaluate(() => navigator.clipboard.readText()); assert(clip.includes('= $100.00') && clip.includes('rate confirmation')); await overflow('claim');
  await tab(1); await p.fill('#me', 'Acme <b>Haul</b>'); await tab(2); await p.click('#cPrint'); await p.emulateMedia({ media: 'print' }); assert.strictEqual(await p.isVisible('#sheet'), true); assert.strictEqual(await p.isVisible('nav'), false); const sh = await p.innerText('#sheet'); assert(sh.includes('Detention claimed') && sh.includes('$100.00')); assert(!(await p.innerHTML('#sheet')).includes('<b>Haul</b>')); const pdf = await p.pdf({ format: 'A4' }); assert(pdf.slice(0, 4).toString() === '%PDF' && pdf.length > 2500); await p.emulateMedia({ media: 'screen' }); ok('claim message copied; print sheet shows the claim, HTML escaped; PDF ' + pdf.length + ' bytes');
  if (shots) { await tab(3); await p.screenshot({ path: shots + '/summary.png', fullPage: true }); await tab(0); await p.screenshot({ path: shots + '/loads.png', fullPage: true }); }
  await tab(0); await p.reload(); await tab(3); assert((await p.innerText('#smt')).includes('68.6%')); ok('data persists after reload');
  await tab(3); const [d1] = await Promise.all([p.waitForEvent('download'), p.click('#csv')]); assert(fs.readFileSync(await d1.path(), 'utf8').split('\n').length === 5); const [d2] = await Promise.all([p.waitForEvent('download'), p.click('#exp')]); const data = JSON.parse(fs.readFileSync(await d2.path(), 'utf8')); data.loads[0].ref = 'RESTORED'; const tj = path.join(os.tmpdir(), 'dl-import.json'); fs.writeFileSync(tj, JSON.stringify(data)); await p.setInputFiles('#imp', tj); await p.waitForFunction(() => document.getElementById('msg').textContent.includes('restored')); fs.writeFileSync(tj, '{"x":1}'); const dlg = p.waitForEvent('dialog'); await p.setInputFiles('#imp', tj); assert((await dlg).message().includes('not a DetentionLog backup')); ok('CSV export (4 loads + header), JSON backup/restore, invalid file rejected');
  await p.click('#reset'); await tab(0); assert.strictEqual(await p.$$eval('#lt tbody tr', e => e.length), 4); ok('reset to examples');
  const ctx2 = await b.newContext({ viewport: { width: 390, height: 844 } }); const p2 = await ctx2.newPage(); const e2 = []; p2.on('pageerror', e => e2.push(String(e))); await p2.addInitScript(() => { Object.defineProperty(window, 'localStorage', { get() { throw new Error('blocked'); } }); }); await p2.goto('file://' + file); assert((await p2.innerText('#lt')).includes('$100.00')); assert.deepStrictEqual(e2, []); ok('works when localStorage is blocked');
  assert.deepStrictEqual(errs, [], errs.join('|')); ok('no console errors'); console.log('ALL ' + pass + ' CHECKS PASSED'); await b.close();
})().catch(e => { console.error('FAIL', e.message); process.exit(1); });
