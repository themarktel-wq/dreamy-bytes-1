// node d20261205_visits_board.test.js <path-to-html>
const { chromium } = require('playwright'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
function eq(a, b, m) { n++; const ok = typeof a === 'number' ? Math.abs(a - b) < 1e-6 : JSON.stringify(a) === JSON.stringify(b); if (!ok) { fails++; console.log('FAIL', m, 'got', JSON.stringify(a), 'want', JSON.stringify(b)); } }
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 390, height: 800 } }); const page = await ctx.newPage();
  const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await page.goto('file://' + file);
  const R = await page.evaluate(() => {
    const A = window.VisitsApp; A.reset(); A.sample(); const S = A.S(); const T = '2026-12-01'; const o = {};
    const B = A.board(T); o.order = B.map(b => b.p.pid + ':' + b.i.level);
    const by = {}; B.forEach(b => by[b.p.pid] = b.i); o.rem = ['AB-101', 'CD-102', 'EF-103', 'GH-104', 'IJ-105', 'KL-106', 'MN-107', 'OP-108', 'QR-109'].map(k => [by[k].rem, by[k].days]);
    o.reasons = [by['QR-109'].reasons, by['MN-107'].reasons, by['OP-108'].reasons, by['CD-102'].reasons, by['GH-104'].reasons];
    o.reauth = [by['AB-101'].reauthDue, by['GH-104'].reauthDue, by['GH-104'].pending, by['IJ-105'].reauthOverdue, by['IJ-105'].needReauth, by['AB-101'].needReauth, by['MN-107'].reauthOverdue];
    // record visits on EF-103 (remaining 4): visits 1-4 ok, 5th unauthorized
    const ef = S.pts.find(p => p.pid === 'EF-103'); const r = [1, 2, 3, 4, 5].map(() => A.recordVisit(ef.id, T)); o.rec = r; o.efUnauth = ef.unauth; o.efInfo = [A.info(ef, T).level, A.info(ef, T).reasons.join('|')];
    // visit after end date -> unauthorized
    const ij = S.pts.find(p => p.pid === 'IJ-105'); o.late = A.recordVisit(ij.id, '2026-12-17');
    // approve reauth for GH-104: +6 visits, new end 2027-01-31
    const gh = S.pts.find(p => p.pid === 'GH-104'); const rid = S.reauth.find(x => x.pid === 'GH-104').id; A.approveReauth(rid, T, 6, '2027-01-31'); o.gh = [gh.authorized, gh.end, A.info(gh, T).level, A.info(gh, T).pending, A.info(gh, T).rem];
    // thresholds: change visits to 4 -> EF boundary etc.
    S.set.visits = 4; o.p3 = A.info(S.pts.find(p => p.pid === 'AB-101'), T).level; S.pts.find(p => p.pid === 'AB-101').used = 8; o.b4 = A.info(S.pts.find(p => p.pid === 'AB-101'), T).level; S.pts.find(p => p.pid === 'AB-101').used = 4; S.set.visits = 3;
    o.days = [A.info({ authorized: 20, used: 0, end: '2026-12-15' }, T).level, A.info({ authorized: 20, used: 0, end: '2026-12-16' }, T).level, A.info({ authorized: 20, used: 0, end: '2026-12-01' }, T).reasons[0], A.info({ authorized: 20, used: 0, end: '2026-11-30' }, T).level];
    o.denied = A.deniedByReason(); A.addDenied('X-1', T, 'Visit limit reached'); A.addDenied('X-2', T, 'Visit limit reached'); o.denied2 = A.deniedByReason();
    A.reset(); o.imp = A.importCsv('patient_id,payer,therapist,authorized,used,start,end\nZZ-1,P,T,10,3,2026-11-01,2026-12-31\n,,,,,,\nZZ-2,P,T,8,8,2026-11-01,2026-12-31'); o.csvOut = A.boardCsv().split('\n').length;
    return o;
  });
  const lv = Object.fromEntries(R.order.map(x => x.split(':'))); eq(Object.keys(lv).sort().map(k => k + ':' + lv[k]), Object.entries({ 'AB-101': 'green', 'CD-102': 'amber', 'EF-103': 'green', 'GH-104': 'amber', 'IJ-105': 'green', 'KL-106': 'red', 'MN-107': 'red', 'OP-108': 'red', 'QR-109': 'red' }).map(([k, v]) => k + ':' + v), 'traffic light levels incl. boundaries (3 visits left = amber, 4 = green, 14 days = amber, 15 days = green)');
  eq(R.reasons[0].includes('Authorization expired 3 days ago') && R.reasons[0].some(x => x.includes('after the end date')), true, 'QR-109 expired and visit after expiry flagged'); eq(R.reasons[1], ['Authorization expired 1 day ago'], 'MN-107 expired 1 day ago');
  eq(R.reasons[2], ['More visits used than authorized'], 'OP-108 overused'); eq(R.reasons[3], ['3 visits left'], 'CD-102 3 left'); eq(R.reasons[4], ['14 days to expiry'], 'GH-104 14 days');
  eq(R.reauth, ['2026-12-17', '2026-12-01', true, false, false, false, false], 're-auth due date = end - 14 days; pending; overdue logic; green needs none');
  eq(R.rec, [true, true, true, true, false], '5th visit beyond authorization is flagged'); eq(R.efUnauth, 1, 'unauthorized visit counted'); eq(R.efInfo[0], 'red', 'EF-103 turns red after unauthorized visit'); eq(R.late, false, 'visit after end date is unauthorized');
  eq(R.gh, [18, '2027-01-31', 'green', false, 16], 'approval adds visits, extends end, clears alert and pending'); eq(R.p3, 'green', 'AB-101 with 8 left stays green at threshold 4');
  eq(R.b4, 'amber', 'remaining 4 with threshold 4 is amber (inclusive)'); eq(R.days, ['amber', 'green', 'Expires today', 'red'], 'day boundaries 14/15, expires today, expired yesterday');
  eq(R.denied, { 'Authorization expired': 1 }, 'denied counts'); eq(R.denied2, { 'Authorization expired': 1, 'Visit limit reached': 2 }, 'denied counts update'); eq(R.imp, 2, 'csv import skips blank id'); eq(R.csvOut, 3, 'board csv rows');
  await page.reload(); await page.evaluate(() => window.VisitsApp.reset()); await page.reload();
  await page.click('nav button[data-tab=add]'); await page.fill('#f_pid', 'Jane Q Public Smith'); await page.fill('#f_auth', '10'); await page.click('[data-act=savept]'); eq(await page.evaluate(() => window.VisitsApp.S().pts.length), 0, 'full-name-like entry is rejected');
  await page.fill('#f_pid', 'AB-1'); await page.fill('#f_auth', '10'); await page.fill('#f_end', '2099-01-31'); await page.click('[data-act=savept]'); eq(await page.evaluate(() => window.VisitsApp.S().pts.length), 1, 'patient added via UI');
  await page.click('[data-act=visit]'); eq(await page.evaluate(() => window.VisitsApp.S().pts[0].used), 1, 'Record visit button');
  await page.click('nav button[data-tab=data]'); page.once('dialog', d => d.accept()); await page.click('[data-act=sample]');
  await page.fill('[data-set=visits]', '5'); await page.focus('[data-set=days]'); await page.keyboard.press('Tab'); eq(await page.evaluate(() => document.activeElement.getAttribute('data-set')), 'lead', 'Tab moves between threshold fields without losing focus');
  for (const t of ['board', 'add', 'reauth', 'denied', 'data']) { await page.click(`nav button[data-tab=${t}]`); const w = await page.evaluate(() => document.documentElement.scrollWidth); eq(w <= 391, true, 'no overflow at 390px on ' + t + ' (' + w + ')'); }
  await page.reload(); eq(await page.evaluate(() => window.VisitsApp.S().pts.length), 9, 'persists after reload');
  eq(await page.evaluate(() => /undefined|NaN|\[object/.test(document.body.innerText)), false, 'no undefined/NaN'); eq(errs, [], 'no console errors');
  await br.close(); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' CHECKS PASSED'); process.exit(fails ? 1 : 0);
})();
