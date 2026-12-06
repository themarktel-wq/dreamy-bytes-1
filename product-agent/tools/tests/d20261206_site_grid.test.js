// node d20261206_site_grid.test.js <path-to-html>
const { chromium } = require('playwright'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
function eq(a, b, m) { n++; const ok = typeof a === 'number' ? Math.abs(a - b) < 1e-6 : JSON.stringify(a) === JSON.stringify(b); if (!ok) { fails++; console.log('FAIL', m, 'got', JSON.stringify(a), 'want', JSON.stringify(b)); } }
(async () => {
  const br = await chromium.launch(); const ctx = await br.newContext({ viewport: { width: 390, height: 800 } }); const page = await ctx.newPage();
  const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await page.goto('file://' + file);
  const R = await page.evaluate(() => {
    const A = window.GridApp; A.reset(); A.sample(); const S = A.S(); const T = '2026-07-10'; const o = {}; const sid = n => S.sites.find(s => s.name === n).id; const name = b => b ? b.guest : null;
    o.count = [S.sites.length, S.bk.length];
    o.cells = [name(A.cellFor(sid('Tent 1'), '2026-07-11')), name(A.cellFor(sid('Tent 1'), '2026-07-12')), name(A.cellFor(sid('Tent 1'), '2026-07-15')), name(A.cellFor(sid('Tent 1'), '2026-07-07'))];
    o.rej = [A.addBooking({ guest: 'X', site: sid('Tent 1'), arrive: '2026-07-11', depart: '2026-07-13' }), A.addBooking({ guest: 'Y', site: sid('RV 1'), arrive: '2026-07-08', depart: '2026-07-10' }), A.addBooking({ guest: 'Z', site: sid('Tent 1'), arrive: '2026-07-15', depart: '2026-07-15' }), A.addBooking({ guest: '', site: sid('Tent 1'), arrive: '2026-07-20', depart: '2026-07-21' })].map(r => r.ok ? 'ok' : r.error);
    o.turn = A.addBooking({ guest: 'Same-day', site: sid('Tent 1'), arrive: '2026-07-15', depart: '2026-07-17' }).ok; o.cnt2 = S.bk.length;
    o.arr = A.arrivalsOn(T).map(name); o.dep = A.departuresOn(T).map(name); o.over = A.overstays(T).map(x => [name(x.b), x.days]); o.rel = A.releaseList(T).map(name);
    o.hold = [['2026-07-09', A.releaseDue(S.bk.find(b => b.guest === 'Guest G'), '2026-07-10')], ['2026-07-09', A.releaseDue(S.bk.find(b => b.guest === 'Guest G'), '2026-07-12')], ['E', A.releaseDue(S.bk.find(b => b.guest === 'Guest E'), '2026-07-09')], ['E', A.releaseDue(S.bk.find(b => b.guest === 'Guest E'), '2026-07-10')]];
    S.hold = 0; o.hold0 = A.releaseList(T).map(name); S.hold = 3; o.hold3 = A.releaseList(T).map(name); S.hold = 1;
    o.occ = [A.occupiedOn(T), A.freeSites(T).map(s => s.name)];
    const gH = S.bk.find(b => b.guest === 'Guest H'); o.fee = [7, 4, 3, 2, 0].map(k => { const d = new Date(Date.UTC(2026, 6, 14) - k * 86400000); return A.feeFor(gH, d.toISOString().slice(0, 10)).fee; }); o.feeFull = A.feeFor(gH, '2026-07-10');
    const c = A.cancel(gH.id, '2026-07-12'); o.cancel = [c.fee, gH.status, gH.fee, A.cellFor(sid('Cabin 1'), '2026-07-14')]; const re = A.addBooking({ guest: 'Replacement', site: sid('Cabin 1'), arrive: '2026-07-14', depart: '2026-07-16' }); o.rebook = re.ok;
    const gE = S.bk.find(b => b.guest === 'Guest E'); o.release = [A.release(gE.id, T), gE.status, A.cellFor(sid('RV 2'), '2026-07-09') && A.cellFor(sid('RV 2'), '2026-07-09').guest, A.release(gE.id, T)];
    const gC = S.bk.find(b => b.guest === 'Guest C'); o.checkin = [A.checkIn(gC.id), gC.status, A.checkIn(gC.id)];
    o.nights = A.nights(S.bk[0]); o.overBlock = A.addBooking({ guest: 'Newcomer', site: sid('RV 1'), arrive: '2026-07-10', depart: '2026-07-12' }).ok;
    o.imp = A.importCsv('guest,phone,site,arrive,depart,rate,deposit\nCSV One,555,Tent 2,2026-08-01,2026-08-03,30,0\nCSV Two,555,Nowhere,2026-08-01,2026-08-03,30,0\nCSV Three,555,Tent 2,2026-08-02,2026-08-04,30,0'); o.csv = A.bookingsCsv().split('\n').length;
    return o;
  });
  eq(R.count, [6, 10], '6 sites, 10 bookings'); eq(R.cells, ['Guest A', 'Guest B', null, null], 'grid cells: the departure day belongs to the next guest, the night before arrival is empty');
  eq(R.rej[0].startsWith('Overlaps the booking for Guest A'), true, 'overlap rejected (Tent 1)'); eq(R.rej[1].startsWith('Overlaps the booking for Guest D'), true, 'overlap rejected (RV 1 vs Guest D)');
  eq(R.rej[2], 'Departure must be after arrival.', 'zero-night booking rejected'); eq(R.rej[3], 'Guest, site, arrival and departure are required.', 'missing guest rejected'); eq(R.turn, true, 'same-day turnover allowed'); eq(R.cnt2, 11, 'only the valid booking was added');
  eq(R.arr, ['Guest C'], 'arrivals today'); eq(R.dep, ['Guest I'], 'departures today'); eq(R.over, [['Guest D', 1]], 'overstay: departed 07-09, 1 day late'); eq(R.rel, ['Guest E'], 'release list: Guest E (arrived 07-08, hold 1 day, now 2 days)');
  eq(R.hold.map(h => h[1]), [false, true, false, true], 'release boundary: due only when MORE than N days after arrival (1 day after = not yet, 2 days = due)'); eq(R.hold0.slice().sort(), ['Guest E', 'Guest G'], 'hold 0 days: Guest E (2 days late) and Guest G (1 day late)');
  eq(R.hold3, [], 'hold 3 days: none due'); eq(R.occ[0], 5, 'occupied tonight: the overstaying guest still holds RV 1; Guest I leaves today so Cabin 2 is free'); eq(R.occ[1], ['Cabin 2'], 'free tonight');
  eq(R.fee, [0, 90, 90, 180, 180], 'fee tiers 7+ free, 3-6 days 50%, under 3 days 100% on a 2-night $90 stay');
  eq(R.feeFull, { days: 4, pct: 50, total: 180, fee: 90 }, 'fee detail'); eq(R.cancel, [180, 'cancelled', 180, null], 'cancel inside 2 days: 100% = 180; site is free again'); eq(R.rebook, true, 'cancelled site can be rebooked');
  eq(R.release, [true, 'released', null, false], 'release frees the site and cannot be repeated'); eq(R.checkin, [true, 'arrived', false], 'check-in once'); eq(R.nights, 4, 'nights'); eq(R.overBlock, false, 'a booking cannot start today on a site whose guest is overstaying'); eq(R.imp, { ok: 1, rejected: ['row 3: unknown site Nowhere', 'row 4: Overlaps the booking for CSV One (2026-08-01 to 2026-08-03).'] }, 'csv import with unknown site and overlap'); eq(R.csv, 14, 'bookings csv rows');
  await page.reload(); await page.evaluate(() => window.GridApp.reset()); await page.reload();
  await page.click('nav button[data-tab=set]'); await page.fill('#s_name', 'Site Z'); await page.fill('#s_type', 'Tent'); await page.click('[data-act=addsite]'); eq(await page.evaluate(() => window.GridApp.S().sites.length), 1, 'site added via UI');
  await page.click('nav button[data-tab=add]'); await page.fill('#b_guest', 'UI Guest'); await page.fill('#b_arr', '2026-09-01'); await page.fill('#b_dep', '2026-09-03'); await page.click('[data-act=addbooking]'); eq(await page.evaluate(() => window.GridApp.S().bk.length), 1, 'booking via UI');
  await page.fill('#b_guest', 'Clash'); await page.fill('#b_arr', '2026-09-02'); await page.fill('#b_dep', '2026-09-04'); await page.click('[data-act=addbooking]'); eq(await page.evaluate(() => window.GridApp.S().bk.length), 1, 'overlap blocked in the UI');
  await page.click('nav button[data-tab=data]'); page.once('dialog', d => d.accept()); await page.click('[data-act=sample]'); await page.click('nav button[data-tab=today]'); eq(await page.$$eval('[data-act=release]', e => e.length), 1, 'Release button shown for the no-show');
  await page.click('[data-act=release]'); eq(await page.evaluate(() => window.GridApp.S().bk.filter(b => b.status === 'released').length), 1, 'release via UI');
  await page.click('nav button[data-tab=set]'); await page.fill('[data-hold]', '2'); await page.focus('[data-tier="0"][data-f=min]'); await page.keyboard.press('Tab'); eq(await page.evaluate(() => document.activeElement.getAttribute('data-f')), 'pct', 'Tab moves between fields without losing focus');
  for (const t of ['grid', 'today', 'add', 'list', 'set', 'data']) { await page.click(`nav button[data-tab=${t}]`); const w = await page.evaluate(() => document.documentElement.scrollWidth); eq(w <= 391, true, 'no overflow at 390px on ' + t + ' (' + w + ')'); }
  await page.reload(); eq(await page.evaluate(() => window.GridApp.S().sites.length), 6, 'persists after reload');
  eq(await page.evaluate(() => /undefined|NaN|\[object/.test(document.body.innerText)), false, 'no undefined/NaN'); eq(errs, [], 'no console errors');
  await br.close(); console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' CHECKS PASSED'); process.exit(fails ? 1 : 0);
})();
