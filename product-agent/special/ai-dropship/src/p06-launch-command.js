/*META
title=Launch Command Center: ad test rules engine with kill / hold / scale verdicts
desc=Log daily ad numbers and get a clear verdict for each ad: kill, hold, scale or fix the hook, body, landing page or checkout. Offline, one file.
accent=#ef4444
accent2=#f59e0b
*/
const { h, field, numIn, txtIn, selIn, money, fx, pct, bars, line, meter, copy, download, csv, toast, uid, esc, clamp } = K;
const DEF = { name: 'My product', be: 20, target: 18, budget: 25, killMult: 1.5, holdSpend: 2, hookMin: 20, holdMin: 20, atcMin: 5, icMin: 40, scaleMin: 5, step: 20 };
const agg = (rows) => { const t = rows.reduce((a, r) => { for (const k of ['spend', 'imps', 'v3', 'v15', 'clicks', 'atc', 'ic', 'buy', 'rev']) a[k] += +r[k] || 0; return a; }, { spend: 0, imps: 0, v3: 0, v15: 0, clicks: 0, atc: 0, ic: 0, buy: 0, rev: 0 }); return Object.assign(t, { cpa: t.buy ? t.spend / t.buy : Infinity, hook: t.imps ? t.v3 / t.imps : 0, hold: t.v3 ? t.v15 / t.v3 : 0, ctr: t.imps ? t.clicks / t.imps : 0, atcR: t.clicks ? t.atc / t.clicks : 0, icR: t.atc ? t.ic / t.atc : 0, roas: t.spend ? t.rev / t.spend : 0 }); };
const verdict = (t, s) => {
  const BE = s.be;
  if (t.spend < BE * 0.5) return ['WAIT', 'warn', `Only ${money(t.spend)} spent. Wait until about ${money(BE * 0.5)} before judging.`];
  if (!t.buy && t.spend >= BE * s.killMult) return ['KILL', 'bad', `Spent ${money(t.spend)} (${fx(t.spend / BE, 1)}x break-even CPA) with no purchase.`];
  if (t.buy >= s.scaleMin && t.cpa <= s.target) return ['SCALE', 'ok', `${t.buy} purchases at ${money(t.cpa)} CPA, at or under target ${money(s.target)}. Raise budget about ${s.step}%.`];
  if (t.buy && t.cpa > BE * 1.5 && t.spend >= BE * s.holdSpend) return ['KILL', 'bad', `CPA ${money(t.cpa)} is above 1.5x break-even (${money(BE)}) after ${money(t.spend)}.`];
  if (t.hook * 100 < s.hookMin) return ['FIX HOOK', 'warn', `Hook rate ${pct(t.hook, 0)} is under ${s.hookMin}%. Change only the first 3 seconds and re-test.`];
  if (t.hold * 100 < s.holdMin) return ['FIX BODY', 'warn', `Hold rate ${pct(t.hold, 0)} is under ${s.holdMin}%. The opening works but people leave: tighten pacing and get to the point sooner.`];
  if (t.clicks >= 30 && t.atcR * 100 < s.atcMin) return ['FIX LANDING PAGE', 'warn', `Only ${pct(t.atcR, 1)} of clicks add to cart (target ${s.atcMin}%+). The ad works; check page, price, trust and shipping.`];
  if (t.atc >= 10 && t.icR * 100 < s.icMin && t.buy === 0) return ['FIX CHECKOUT', 'warn', `Few carts reach checkout (${pct(t.icR, 0)}). Look at shipping cost shown late, forced account, payment options.`];
  return ['HOLD', 'ok', 'Metrics look healthy so far. Keep testing until the kill or scale line is reached.'];
};
const R = (ad, day, spend, imps, v3, v15, clicks, atc, ic, buy, rev) => ({ id: uid(), ad, day, spend, imps, v3, v15, clicks, atc, ic, buy, rev });
const sample = () => ({ s: { ...DEF, name: 'Sample product (SAMPLE)' }, rows: [
  R('UGC pain', '2026-12-01', 60, 10000, 3500, 1100, 150, 20, 13, 3, 120), R('UGC pain', '2026-12-02', 60, 10000, 3500, 1100, 150, 20, 12, 4, 160),
  R('Static offer', '2026-12-01', 35, 9000, 2700, 1000, 120, 14, 9, 0, 0),
  R('Demo weak hook', '2026-12-01', 15, 10000, 1200, 500, 100, 12, 6, 0, 0),
  R('Carousel', '2026-12-01', 25, 8000, 2400, 400, 90, 10, 6, 0, 0),
  R('Landing issue', '2026-12-01', 28, 9000, 2700, 900, 400, 6, 3, 0, 0),
  R('New test', '2026-12-02', 6, 2000, 700, 300, 30, 3, 2, 0, 0)], log: [], tasks: {} });
const TASKS = [[1, 'Launch 3-5 creatives with different angles, same offer. Budget per ad from Setup.'], [1, 'Check the page on a real phone and place one test order.'], [2, 'Log yesterday\'s numbers. Do nothing else; do not edit live ads.'], [3, 'First verdicts. Kill clear losers. Do not touch ads still marked WAIT.'], [4, 'Write down what the winners have in common (angle, opener, format).'], [5, 'Make 3 new variations of the best hook. Change one thing at a time.'], [7, 'Week review: total spend, purchases, blended CPA, refund risk. Decide go / iterate / stop.'], [8, 'If a winner exists: duplicate it into a scale ad set, raise budget about 20% at a time.'], [10, 'Check creative fatigue: rising CPA and falling hook rate on the winner.'], [14, 'Order a small stock-check or sample again to test supplier consistency.'], [21, 'Review refunds, tickets and delivery times. Are they hurting the margin?'], [30, 'Post-mortem: write what you learned. Decide the next product or test.']];
const stat = (l, v, cls = '') => h('div', { class: 'stat ' + cls }, h('small', {}, l), h('b', {}, v));
K.app({
  id: 'launch-command', name: 'Launch Command Center', tag: 'Kill, hold or scale: no more guessing', mark: 'L',
  init: () => ({ cur: '$', s: { ...DEF }, rows: [], log: [], tasks: {} }), sample,
  tabs: [
    { id: 'setup', label: 'Setup & rules', render(el, c) {
      const s = c.S.s; el.append(h('h2', {}, 'Setup and rules'), h('p', { class: 'sub' }, 'Your break-even CPA comes from your unit economics (see ProfitPilot). The rule defaults follow common ad-testing advice from agency and vendor guides: they are starting points, not Meta rules. Change them to fit your account.'));
      const F = [['name', 'Product', 'txt'], ['be', 'Break-even CPA (max you can pay per order)', 'n'], ['target', 'Target CPA (where you scale)', 'n'], ['budget', 'Daily budget per ad', 'n'], ['killMult', 'Kill after spending X times break-even with no purchase', 'n'], ['holdSpend', 'Judge CPA after spending X times break-even', 'n'], ['hookMin', 'Minimum hook rate % (3-second views / impressions)', 'n'], ['holdMin', 'Minimum hold rate % (15-second views / 3-second views)', 'n'], ['atcMin', 'Minimum add-to-cart % of clicks', 'n'], ['icMin', 'Minimum checkout-start % of add to carts', 'n'], ['scaleMin', 'Purchases needed before scaling', 'n'], ['step', 'Budget raise per scale step %', 'n']];
      el.append(h('div', { class: 'grid g2' }, F.map(([k, l, t]) => field(l, t === 'txt' ? txtIn(() => s[k], (v) => { s[k] = v; c.save(); }) : numIn(() => s[k], (v) => { s[k] = v; c.save(); }, { step: 0.5 })))));
      el.append(h('div', { class: 'card', style: 'margin-top:14px' }, h('h3', {}, 'How a verdict is decided (in this order)'), h('ol', { style: 'padding-left:20px;display:grid;gap:4px;color:var(--mut)' }, ['WAIT: spend is under half of break-even CPA.', 'KILL: spent the kill multiple with zero purchases.', 'SCALE: enough purchases and CPA at or under target.', 'KILL: CPA is over 1.5x break-even after enough spend.', 'FIX HOOK: hook rate under the minimum.', 'FIX BODY: hook fine, hold rate under the minimum.', 'FIX LANDING PAGE: clicks fine, add-to-cart rate low.', 'FIX CHECKOUT: carts are made but few start checkout and none buy.', 'HOLD: everything else, keep testing.'].map((t) => h('li', {}, t)))));
    } },
    { id: 'log', label: 'Daily log', render(el, c) {
      const S = c.S; el.append(h('h2', {}, 'Daily log'), h('p', { class: 'sub' }, 'One row per ad per day, from your ad platform report. Totals per ad are added up automatically.'));
      const add = { ad: '', day: new Date().toISOString().slice(0, 10), spend: 0, imps: 0, v3: 0, v15: 0, clicks: 0, atc: 0, ic: 0, buy: 0, rev: 0 };
      el.append(h('div', { class: 'card noprint' }, h('div', { class: 'grid gA' }, [['ad', 'Ad name', 't'], ['day', 'Date', 'd'], ['spend', 'Spend', 'n'], ['imps', 'Impressions', 'n'], ['v3', '3-second views', 'n'], ['v15', '15-second views', 'n'], ['clicks', 'Link clicks', 'n'], ['atc', 'Add to carts', 'n'], ['ic', 'Checkouts started', 'n'], ['buy', 'Purchases', 'n'], ['rev', 'Revenue', 'n']].map(([k, l, t]) => field(l, t === 'd' ? h('input', { type: 'date', value: add.day, onchange: (e) => { add.day = e.target.value; } }) : t === 't' ? txtIn(() => add.ad, (v) => { add.ad = v; }) : numIn(() => add[k], (v) => { add[k] = v; })))), h('button', { class: 'btn p', style: 'margin-top:10px', onclick: () => { if (!add.ad.trim()) { toast('Give the ad a name'); return; } S.rows.push({ id: uid(), ...add }); c.save(); c.rerender(); } }, 'Add row')));
      if (!S.rows.length) { el.append(h('div', { class: 'card empty', style: 'margin-top:12px' }, 'No rows yet.')); return; }
      el.append(h('div', { class: 'tw', style: 'margin-top:12px' }, h('table', {}, h('thead', {}, h('tr', {}, ['Date', 'Ad', 'Spend', 'Impr.', '3s', '15s', 'Clicks', 'ATC', 'IC', 'Buys', 'Revenue', ''].map((t) => h('th', {}, t)))), h('tbody', {}, S.rows.map((r) => h('tr', {}, ['day', 'ad', 'spend', 'imps', 'v3', 'v15', 'clicks', 'atc', 'ic', 'buy', 'rev'].map((k) => h('td', {}, k === 'spend' || k === 'rev' ? money(r[k]) : r[k])), h('td', {}, h('button', { class: 'btn s d', onclick: () => { S.rows = S.rows.filter((x) => x.id !== r.id); c.save(); c.rerender(); } }, 'x'))))))));
      el.append(h('button', { class: 'btn', style: 'margin-top:10px', onclick: () => download('ad-log.csv', csv([['date', 'ad', 'spend', 'impressions', '3s views', '15s views', 'clicks', 'atc', 'ic', 'purchases', 'revenue'], ...S.rows.map((r) => [r.day, r.ad, r.spend, r.imps, r.v3, r.v15, r.clicks, r.atc, r.ic, r.buy, r.rev])]), 'text/csv') }, 'Export CSV'));
    } },
    { id: 'verdict', label: 'Verdicts', render(el, c) {
      const S = c.S; el.append(h('h2', {}, 'Verdicts'), h('p', { class: 'sub' }, 'Every ad gets one clear call and the reason. Act on KILL and FIX today; leave HOLD and WAIT alone.'));
      const names = [...new Set(S.rows.map((r) => r.ad))]; if (!names.length) { el.append(h('div', { class: 'card empty' }, 'Add rows in the Daily log first.')); return; }
      const list = names.map((n) => { const t = agg(S.rows.filter((r) => r.ad === n)); return { n, t, v: verdict(t, S.s) }; });
      const cnt = (k) => list.filter((x) => x.v[0] === k).length;
      el.append(h('div', { class: 'grid g4', style: 'margin-bottom:12px' }, stat('Scale', cnt('SCALE'), 'ok'), stat('Kill', cnt('KILL'), 'bad'), stat('Fix', list.filter((x) => x.v[0].startsWith('FIX')).length, 'warn'), stat('Hold / wait', cnt('HOLD') + cnt('WAIT'))));
      el.append(h('div', { class: 'grid' }, list.map(({ n, t, v }) => h('div', { class: 'card' }, h('div', { class: 'row sp' }, h('h3', {}, n), h('span', { class: 'chip ' + v[1], 'data-verdict': v[0] }, v[0])), h('p', { style: 'margin:0 0 8px' }, v[2]), h('div', { class: 'row', style: 'gap:6px' }, [['Spend', money(t.spend)], ['Buys', t.buy], ['CPA', Number.isFinite(t.cpa) ? money(t.cpa) : 'none'], ['ROAS', fx(t.roas, 2) + 'x'], ['Hook', pct(t.hook, 0)], ['Hold', pct(t.hold, 0)], ['Add to cart', pct(t.atcR, 1)]].map(([l, x]) => h('span', { class: 'chip' }, l + ' ' + x)))))));
    } },
    { id: 'charts', label: 'Charts', render(el, c) {
      const S = c.S; el.append(h('h2', {}, 'Charts'));
      const days = [...new Set(S.rows.map((r) => r.day))].sort(); if (!days.length) { el.append(h('div', { class: 'card empty' }, 'No data yet.')); return; }
      const sp = days.map((d) => S.rows.filter((r) => r.day === d).reduce((a, r) => a + r.spend, 0)), rv = days.map((d) => S.rows.filter((r) => r.day === d).reduce((a, r) => a + r.rev, 0));
      const names = [...new Set(S.rows.map((r) => r.ad))], t = names.map((n) => agg(S.rows.filter((r) => r.ad === n)));
      el.append(h('div', { class: 'grid g2' }, h('div', { class: 'card' }, h('h3', {}, 'Spend vs revenue per day'), h('div', { html: line([{ p: sp, c: '#fb7185' }, { p: rv, c: '#34d399' }], { fmt: (v) => money(v, 0), x0: days[0], x1: days[days.length - 1] }) }), h('div', { class: 'pill-row' }, h('span', { class: 'chip bad' }, 'Spend'), h('span', { class: 'chip ok' }, 'Revenue'))), h('div', { class: 'card' }, h('h3', {}, 'CPA by ad (break-even line = ' + money(S.s.be) + ')'), h('div', { html: bars(names.map((n, i) => ({ l: n.slice(0, 9), v: Number.isFinite(t[i].cpa) ? t[i].cpa : 0, t: Number.isFinite(t[i].cpa) ? money(t[i].cpa) : 'no purchase', c: Number.isFinite(t[i].cpa) ? (t[i].cpa <= S.s.target ? '#34d399' : t[i].cpa <= S.s.be ? '#fbbf24' : '#fb7185') : '#64748b' })), { h: 230 }) }))));
    } },
    { id: 'scale', label: 'Scale planner', render(el, c) {
      const S = c.S; el.append(h('h2', {}, 'Scale planner'), h('p', { class: 'sub' }, 'Small steps protect you. Big jumps often reset the ad\'s learning and spike CPA. Enter a winner\'s budget and see a 14-day ramp that pauses if results slip.'));
      const st = { start: S.s.budget * 2, every: 2, step: S.s.step };
      const out = h('div'); const draw = () => { let b = st.start, tot = 0; const rows = []; for (let d = 1; d <= 14; d++) { rows.push([d, b]); tot += b; if (d % st.every === 0) b = b * (1 + st.step / 100); } out.replaceChildren(h('div', { class: 'grid g3' }, stat('Day-14 budget', money(rows[13][1])), stat('Total spend over 14 days', money(tot)), stat('Rule', 'Pause the step if CPA > ' + money(S.s.be))), h('div', { class: 'card', style: 'margin-top:12px', html: bars(rows.map(([d, v]) => ({ l: 'D' + d, v, t: money(v) })), { h: 200 }) })); };
      el.append(h('div', { class: 'grid g3' }, field('Winner daily budget now', numIn(() => st.start, (v) => { st.start = v; }, { on: draw })), field('Raise every N days', numIn(() => st.every, (v) => { st.every = Math.max(1, v); }, { on: draw })), field('Raise by %', numIn(() => st.step, (v) => { st.step = v; }, { on: draw }))), out); draw();
    } },
    { id: 'plan', label: '30-day plan', render(el, c) {
      const S = c.S; el.append(h('h2', {}, '30-day plan'), h('p', { class: 'sub' }, 'A calm routine for the first month of a product test. Tick tasks as you go.'));
      const done = TASKS.filter((t, i) => S.tasks['t' + i]).length; el.append(meter(done, TASKS.length), h('p', { class: 'sub' }, done + ' of ' + TASKS.length + ' done'));
      el.append(h('div', { class: 'grid' }, TASKS.map(([d, t], i) => h('label', { class: 'card row', style: 'flex-wrap:nowrap;gap:12px;align-items:flex-start' }, h('input', { type: 'checkbox', checked: !!S.tasks['t' + i], onchange: (e) => { S.tasks['t' + i] = e.target.checked; c.save(); c.rerender(); } }), h('span', {}, h('span', { class: 'chip' }, 'Day ' + d), ' ' + t)))));
    } },
    { id: 'post', label: 'Post-mortem', render(el, c) {
      const S = c.S; el.append(h('h2', {}, 'Post-mortem log'), h('p', { class: 'sub' }, 'Write down what you learned while it is fresh. This is the cheapest way to avoid paying for the same lesson twice.'));
      const e = { win: '', lose: '', next: '' };
      el.append(h('div', { class: 'card noprint' }, h('div', { class: 'grid' }, field('What worked', h('textarea', { rows: 2, oninput: (x) => { e.win = x.target.value; } })), field('What failed', h('textarea', { rows: 2, oninput: (x) => { e.lose = x.target.value; } })), field('Next test', h('textarea', { rows: 2, oninput: (x) => { e.next = x.target.value; } }))), h('button', { class: 'btn p', style: 'margin-top:10px', onclick: () => { if (!(e.win + e.lose + e.next).trim()) return; S.log.unshift({ id: uid(), date: new Date().toISOString().slice(0, 10), ...e }); c.save(); c.rerender(); } }, 'Save entry')));
      el.append(h('div', { class: 'grid', style: 'margin-top:12px' }, S.log.length ? S.log.map((l) => h('div', { class: 'card' }, h('span', { class: 'chip' }, l.date), h('p', {}, h('b', {}, 'Worked: '), l.win), h('p', {}, h('b', {}, 'Failed: '), l.lose), h('p', {}, h('b', {}, 'Next: '), l.next))) : h('div', { class: 'card empty' }, 'No entries yet.')));
    } },
  ],
});
