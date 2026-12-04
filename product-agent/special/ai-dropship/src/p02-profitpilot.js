/*META
title=ProfitPilot: true unit economics and 30-day scale simulator
desc=Real profit per order, break-even ROAS, stress tests, cash needed and a day-by-day scaling simulator. Offline, one file.
accent=#10b981
accent2=#38bdf8
*/
const { h, field, numIn, txtIn, selIn, money, fx, pct, line, bars, meter, copy, download, csv, modal, toast, clamp, uid, esc } = K;
const DEF = { price: 39.9, cogs: 8.5, ship: 4.2, pack: 0.4, payPct: 2.9, payFixed: 0.3, platPct: 0, ret: 6, retCost: 3, disp: 0.5, dispFee: 15, cod: 0, apps: 90, cpm: 12, ctr: 1.4, cvr: 1.6, budget: 60, days: 30, grow: 20, growEvery: 3, cpmRise: 8, cvrDecay: 12, delay: 7, scalePause: 1 };
const M = (p) => { // per-order model
  const paid = 1 - p.cod / 100, refunded = p.ret / 100, disputed = p.disp / 100;
  const netRev = p.price * paid * (1 - refunded - disputed);
  const fees = (p.price * (p.payPct / 100 + p.platPct / 100) + p.payFixed) * paid;
  const variable = p.cogs + p.ship + p.pack;
  const returnCost = refunded * p.retCost, dispCost = disputed * p.dispFee;
  const contrib = netRev - variable - fees - returnCost - dispCost;
  return { netRev, fees, variable, returnCost, dispCost, contrib, be: contrib > 0 ? p.price / contrib : Infinity, margin: contrib / p.price };
};
const sim = (p, o = {}) => {
  const q = { ...p, ...o }, m = M(q), out = { rows: [], cash: [], cum: [] };
  let budget = q.budget, cum = 0, cash = 0, minCash = 0, payQueue = [], peakBudget = budget;
  for (let d = 0; d < q.days; d++) {
    const week = Math.floor(d / 7), cpm = q.cpm * Math.pow(1 + q.cpmRise / 100, week);
    const scale = budget / q.budget, cvr = q.cvr * Math.max(0.4, 1 - (q.cvrDecay / 100) * (scale - 1));
    const imps = budget / cpm * 1000, clicks = imps * q.ctr / 100, orders = clicks * cvr / 100, cpa = orders > 0 ? budget / orders : Infinity;
    const profit = orders * m.contrib - budget - q.apps / 30; cum += profit;
    // cash: pay ads and supplier now, revenue arrives after payout delay
    cash -= budget + orders * m.variable + q.apps / 30; payQueue.push({ d: d + q.delay, v: orders * m.netRev - orders * m.fees - orders * m.returnCost - orders * m.dispCost });
    payQueue = payQueue.filter((x) => { if (x.d <= d) { cash += x.v; return false; } return true; });
    minCash = Math.min(minCash, cash);
    out.rows.push({ d: d + 1, budget, cpm, cvr, orders, cpa, profit, cum, cash }); out.cash.push(cash); out.cum.push(cum);
    // scale rule: raise budget every N days only if yesterday profit was positive
    if ((d + 1) % Math.max(1, q.growEvery) === 0 && profit > 0) budget *= 1 + q.grow / 100;
    peakBudget = Math.max(peakBudget, budget);
  }
  const tot = out.rows.reduce((a, r) => ({ spend: a.spend + r.budget, orders: a.orders + r.orders }), { spend: 0, orders: 0 });
  return Object.assign(out, { m, minCash, spend: tot.spend, orders: tot.orders, profit: cum, peakBudget, roas: tot.spend ? tot.orders * q.price / tot.spend : 0 });
};
const F = [['price', 'Selling price', 0.5], ['cogs', 'Product cost', 0.1], ['ship', 'Shipping cost you pay', 0.1], ['pack', 'Packaging / extras per order', 0.1], ['payPct', 'Payment fee %', 0.1], ['payFixed', 'Payment fixed fee per order', 0.05], ['platPct', 'Other % fees (apps, platform)', 0.1], ['ret', 'Refund / return rate %', 0.5], ['retCost', 'Handling cost per return', 0.1], ['disp', 'Dispute / chargeback rate %', 0.1], ['dispFee', 'Dispute fee each', 1], ['cod', 'Orders never paid (COD refused, fraud) %', 0.5], ['apps', 'Fixed monthly costs (apps, tools)', 5]];
const G = [['cpm', 'CPM (cost per 1000 views)', 0.5], ['ctr', 'Click-through rate %', 0.1], ['cvr', 'Conversion rate (click to order) %', 0.1], ['budget', 'Start daily ad budget', 5], ['days', 'Days to simulate', 1], ['grow', 'Raise budget by % ...', 5], ['growEvery', '... every N days (only if profitable)', 1], ['cpmRise', 'CPM rise per week %', 1], ['cvrDecay', 'Conversion loss per 100% extra budget %', 1], ['delay', 'Days until payout reaches you', 1]];
const grid = (el, c, list, on) => el.append(h('div', { class: 'grid g2' }, list.map(([k, l, st]) => field(l, numIn(() => c.S.p[k], (v) => { c.S.p[k] = v; c.save(); }, { step: st, on })))));
const stat = (l, v, cls = '') => h('div', { class: 'stat ' + cls }, h('small', {}, l), h('b', {}, v));
K.app({
  id: 'profitpilot', name: 'ProfitPilot', tag: 'True profit, break-even and scaling before you spend', mark: 'P',
  init: () => ({ cur: '$', p: { ...DEF }, scen: [] }),
  sample: () => ({ p: { ...DEF }, scen: [] }),
  tabs: [
    { id: 'unit', label: 'Unit economics', render(el, c) {
      const p = c.S.p; el.append(h('h2', {}, 'What one order really earns'), h('p', { class: 'sub' }, 'Enter your real numbers. Everything on the other tabs follows from this page.'));
      const out = h('div'); const draw = () => { const m = M(p), tgt = (x) => { const cpa = m.contrib - x * p.price; return cpa > 0 ? p.price / cpa : Infinity; };
        out.replaceChildren(h('div', { class: 'grid g2' }, stat('Profit per order before ads', money(m.contrib), m.contrib > 0 ? 'ok' : 'bad'), stat('Break-even ROAS', Number.isFinite(m.be) ? fx(m.be, 2) + 'x' : 'never', m.be < 2.5 ? 'ok' : 'warn'), stat('Break-even CPA (max you can pay)', money(Math.max(0, m.contrib)), ''), stat('Margin before ads', pct(m.margin, 0))),
          h('div', { class: 'card', style: 'margin-top:14px' }, h('h3', {}, 'Where the price goes'), h('div', { html: K.donut([{ l: 'Product', v: p.cogs }, { l: 'Shipping+pack', v: p.ship + p.pack }, { l: 'Fees', v: m.fees }, { l: 'Refunds+disputes+unpaid', v: p.price - m.netRev + m.returnCost + m.dispCost }, { l: 'Profit before ads', v: Math.max(0, m.contrib) }], { center: money(p.price) }) }), h('div', { class: 'pill-row' }, [['Product', 0], ['Shipping+pack', 1], ['Fees', 2], ['Refunds, disputes, unpaid', 3], ['Profit', 4]].map(([t, i]) => h('span', { class: 'chip', style: 'border-color:' + K.palette[i] }, t)))),
          h('div', { class: 'card', style: 'margin-top:14px' }, h('h3', {}, 'ROAS you need for a target profit'), h('div', { class: 'grid g3' }, [0, 0.1, 0.2].map((x) => stat(x ? pct(x, 0) + ' of revenue as profit' : 'Break-even', Number.isFinite(tgt(x)) ? fx(tgt(x), 2) + 'x' : 'not possible')))),
          m.contrib <= 0 ? h('p', { class: 'note w', style: 'margin-top:14px' }, 'You lose money on every order before paying for ads. Raise the price, cut cost, or drop the product.') : null);
      }; grid(el, c, F, draw); el.append(out); draw();
    } },
    { id: 'funnel', label: 'Ad funnel', render(el, c) {
      const p = c.S.p; el.append(h('h2', {}, 'From ad cost to profit'), h('p', { class: 'sub' }, 'Your CPM, click rate and conversion rate decide your CPA. The grid shows how fragile profit is.'));
      const out = h('div'); const draw = () => { const m = M(p), cpc = p.cpm / 1000 / (p.ctr / 100), cpa = cpc / (p.cvr / 100), profit = m.contrib - cpa, roas = p.price / cpa;
        const cvrs = [0.6, 0.9, 1.2, 1.6, 2.0, 2.6, 3.2], cpms = [6, 9, 12, 15, 20, 26];
        out.replaceChildren(h('div', { class: 'grid g4' }, stat('Cost per click', money(cpc)), stat('CPA (cost per order)', money(cpa)), stat('ROAS', fx(roas, 2) + 'x', roas >= m.be ? 'ok' : 'bad'), stat('Profit per order after ads', money(profit), profit > 0 ? 'ok' : 'bad')),
          h('div', { class: 'card', style: 'margin-top:14px' }, h('h3', {}, 'Profit per order after ads: conversion rate (rows) vs CPM (columns)'), h('div', { class: 'tw' }, h('table', {}, h('thead', {}, h('tr', {}, h('th', {}, 'CVR \\ CPM'), cpms.map((x) => h('th', {}, money(x))))), h('tbody', {}, cvrs.map((cv) => h('tr', {}, h('td', {}, h('b', {}, cv + '%')), cpms.map((cm) => { const cp = cm / 1000 / (p.ctr / 100) / (cv / 100), pr = m.contrib - cp; return h('td', { style: `background:color-mix(in srgb,${pr > 0 ? 'var(--ok)' : 'var(--bad)'} ${clamp(Math.abs(pr) / Math.max(m.contrib, 1) * 60, 6, 60)}%,transparent)` }, money(pr)); })))))), h('p', { class: 'note', style: 'margin-top:8px' }, 'Green = you keep money after ads. Red = you pay to sell. Uses your click rate and unit economics.')));
      }; grid(el, c, G.slice(0, 3), draw); el.append(out); draw();
    } },
    { id: 'scale', label: '30-day simulator', render(el, c) {
      const p = c.S.p; el.append(h('h2', {}, 'Scale simulator'), h('p', { class: 'sub' }, 'Budget rises only on profitable days. As you scale, CPM rises and conversion slips. See profit, ad spend and the cash you must have.'));
      const out = h('div'); const draw = () => { const s = sim(p);
        out.replaceChildren(h('div', { class: 'grid g4' }, stat('Total ad spend', money(s.spend)), stat('Orders', fx(s.orders, 0)), stat(p.days + '-day profit', money(s.profit), s.profit > 0 ? 'ok' : 'bad'), stat('Cash you must hold at the worst point', money(-s.minCash), 'warn')),
          h('div', { class: 'grid g2', style: 'margin-top:14px' }, h('div', { class: 'card' }, h('h3', {}, 'Cumulative profit'), h('div', { html: line([{ p: s.cum, c: '#34d399' }], { fmt: (v) => money(v, 0), x0: 'Day 1', x1: 'Day ' + p.days }) })), h('div', { class: 'card' }, h('h3', {}, 'Cash balance (ads + supplier paid now, sales paid after ' + p.delay + ' days)'), h('div', { html: line([{ p: s.cash, c: '#fbbf24' }], { fmt: (v) => money(v, 0), x0: 'Day 1', x1: 'Day ' + p.days }) }))),
          h('div', { class: 'card', style: 'margin-top:14px' }, h('h3', {}, 'Day by day'), h('div', { class: 'tw', style: 'max-height:340px' }, h('table', {}, h('thead', {}, h('tr', {}, ['Day', 'Budget', 'CPM', 'CVR', 'Orders', 'CPA', 'Profit'].map((t) => h('th', {}, t)))), h('tbody', {}, s.rows.map((r) => h('tr', {}, h('td', {}, r.d), h('td', {}, money(r.budget, 0)), h('td', {}, money(r.cpm)), h('td', {}, fx(r.cvr, 2) + '%'), h('td', {}, fx(r.orders, 1)), h('td', {}, Number.isFinite(r.cpa) ? money(r.cpa) : '-'), h('td', { style: 'color:var(--' + (r.profit > 0 ? 'ok' : 'bad') + ')' }, money(r.profit))))))), h('button', { class: 'btn s noprint', style: 'margin-top:8px', onclick: () => download('profitpilot-simulation.csv', csv([['day', 'budget', 'cpm', 'cvr', 'orders', 'cpa', 'profit'], ...s.rows.map((r) => [r.d, r.budget.toFixed(2), r.cpm.toFixed(2), r.cvr.toFixed(3), r.orders.toFixed(2), Number.isFinite(r.cpa) ? r.cpa.toFixed(2) : '', r.profit.toFixed(2)])]), 'text/csv') }, 'Export CSV')));
      }; grid(el, c, G, draw); el.append(out); draw();
    } },
    { id: 'stress', label: 'Stress test', render(el, c) {
      const p = c.S.p; el.append(h('h2', {}, 'What breaks you?'), h('p', { class: 'sub' }, 'Each row changes one thing and re-runs the 30-day simulation, so you see which risk hurts most.'));
      const base = sim(p), tests = [['Base case', {}], ['CPM +25%', { cpm: p.cpm * 1.25 }], ['Conversion rate -20%', { cvr: p.cvr * 0.8 }], ['Returns double', { ret: p.ret * 2 }], ['Disputes triple', { disp: p.disp * 3 }], ['Product cost +15%', { cogs: p.cogs * 1.15 }], ['Shipping cost +20%', { ship: p.ship * 1.2 }], ['Payout takes 14 days', { delay: 14 }], ['CPM +25%, CVR -20%, returns x2', { cpm: p.cpm * 1.25, cvr: p.cvr * 0.8, ret: p.ret * 2 }]];
      const rows = tests.map(([l, o]) => { const s = sim(p, o); return { l, s, d: s.profit - base.profit }; });
      el.append(h('div', { class: 'card', html: bars(rows.map((r) => ({ l: r.l.split(' ')[0] + ' ' + (r.l.split(' ')[1] || ''), v: r.s.profit, t: money(r.s.profit), c: r.s.profit < 0 ? '#fb7185' : '#34d399' })), { neg: true, h: 240 }) }), h('div', { class: 'tw', style: 'margin-top:14px' }, h('table', {}, h('thead', {}, h('tr', {}, ['Scenario', 'Break-even ROAS', p.days + '-day profit', 'Change vs base', 'Cash needed'].map((t) => h('th', {}, t)))), h('tbody', {}, rows.map((r) => h('tr', {}, h('td', {}, h('b', {}, r.l)), h('td', {}, Number.isFinite(r.s.m.be) ? fx(r.s.m.be, 2) + 'x' : 'never'), h('td', { style: 'color:var(--' + (r.s.profit > 0 ? 'ok' : 'bad') + ')' }, money(r.s.profit)), h('td', {}, money(r.d)), h('td', {}, money(-r.s.minCash))))))));
    } },
    { id: 'price', label: 'Price ladder', render(el, c) {
      const p = c.S.p; el.append(h('h2', {}, 'Price ladder'), h('p', { class: 'sub' }, 'How profit and break-even ROAS change if you price higher or lower. Higher prices usually lower the ROAS you need, but conversion may fall: test, do not assume.'));
      const steps = [-30, -20, -10, 0, 10, 20, 30, 50].map((x) => ({ x, price: Math.round(p.price * (1 + x / 100) * 100) / 100 }));
      el.append(h('div', { class: 'tw' }, h('table', {}, h('thead', {}, h('tr', {}, ['Change', 'Price', 'Profit before ads', 'Margin', 'Break-even ROAS', 'Break-even CPA'].map((t) => h('th', {}, t)))), h('tbody', {}, steps.map((s) => { const m = M({ ...p, price: s.price }); return h('tr', { style: s.x === 0 ? 'background:color-mix(in srgb,var(--accent) 14%,transparent)' : '' }, h('td', {}, (s.x > 0 ? '+' : '') + s.x + '%'), h('td', {}, money(s.price)), h('td', {}, money(m.contrib)), h('td', {}, pct(m.margin, 0)), h('td', {}, Number.isFinite(m.be) ? fx(m.be, 2) + 'x' : 'never'), h('td', {}, money(Math.max(0, m.contrib)))); })))));
      const a = (1 - p.ret / 100 - p.disp / 100 - p.cod / 100) - (p.payPct / 100 + p.platPct / 100) * (1 - p.cod / 100), b = p.cogs + p.ship + p.pack + p.payFixed * (1 - p.cod / 100) + p.ret / 100 * p.retCost + p.disp / 100 * p.dispFee;
      const need = h('div', { class: 'card', style: 'margin-top:14px' }, h('h3', {}, 'Lowest price that gives a break-even ROAS of ...'), h('div', { class: 'grid g4' }, [1.5, 2, 2.5, 3].map((T) => { const pr = a - 1 / T > 0 ? b / (a - 1 / T) : Infinity; return stat('ROAS ' + T + 'x', Number.isFinite(pr) ? money(pr) : 'impossible'); })));
      el.append(need);
    } },
    { id: 'scen', label: 'Scenarios', render(el, c) {
      const S = c.S; el.append(h('h2', {}, 'Scenarios'), h('p', { class: 'sub' }, 'Save the current numbers under a name, change them, save again, then compare.'));
      const nm = h('input', { placeholder: 'Name, e.g. Supplier B with faster shipping' });
      el.append(h('div', { class: 'row noprint' }, h('div', { class: 'grow' }, nm), h('button', { class: 'btn p', onclick: () => { S.scen.push({ id: uid(), name: nm.value || 'Scenario ' + (S.scen.length + 1), p: { ...S.p } }); c.save(); c.rerender(); } }, 'Save current as scenario')));
      if (!S.scen.length) { el.append(h('div', { class: 'card empty', style: 'margin-top:14px' }, 'No saved scenarios yet.')); return; }
      el.append(h('div', { class: 'tw', style: 'margin-top:14px' }, h('table', {}, h('thead', {}, h('tr', {}, ['Scenario', 'Price', 'Profit/order', 'Break-even ROAS', '30-day profit', 'Cash needed', ''].map((t) => h('th', {}, t)))), h('tbody', {}, S.scen.map((sc) => { const s = sim(sc.p); return h('tr', {}, h('td', {}, h('b', {}, sc.name)), h('td', {}, money(sc.p.price)), h('td', {}, money(s.m.contrib)), h('td', {}, Number.isFinite(s.m.be) ? fx(s.m.be, 2) + 'x' : 'never'), h('td', {}, money(s.profit)), h('td', {}, money(-s.minCash)), h('td', {}, h('button', { class: 'btn s', onclick: () => { S.p = { ...sc.p }; c.save(); toast('Loaded into the calculators'); } }, 'Load'), ' ', h('button', { class: 'btn s d', onclick: () => { S.scen = S.scen.filter((x) => x.id !== sc.id); c.save(); c.rerender(); } }, 'x'))); })))));
    } },
  ],
});
