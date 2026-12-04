/*META
title=Dropship Tycoon: the 30-day practice sandbox
desc=Run a virtual dropshipping store for 30 days with $1,000 of pretend money. Learn margins, ad costs, cash flow, refunds and scaling without losing a rupee. Offline, one file.
accent=#22c55e
accent2=#eab308
*/
const { h, field, numIn, txtIn, selIn, money, fx, pct, bars, line, meter, copy, download, toast, uid, esc, clamp } = K;
const START = 1000, DAYS = 30, PAYOUT = 3, REFUND_DELAY = 5;
const mulberry = (a) => () => { a |= 0; a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
const PRODS = [
  { id: 'p0', name: 'Foldable pet bottle', cost: 4.8, ship: 3.2, base: 24.9, lo: 17, hi: 34, demand: 1.9, ret: 5, desc: 'Solves a daily annoyance, easy to demo.', cre: [['Problem opener', 0.7], ['Plain product shot', 0.3], ['Customer-style demo', 0.85]] },
  { id: 'p1', name: 'LED sunrise alarm lamp', cost: 17.5, ship: 5.5, base: 49.9, lo: 35, hi: 70, demand: 1.5, ret: 8, desc: 'Higher price, higher cost, strong gift angle.', cre: [['Before and after morning', 0.8], ['Feature list', 0.35], ['Gift angle', 0.6]] },
  { id: 'p2', name: 'Magnetic cable organiser', cost: 1.6, ship: 1.8, base: 14.9, lo: 9, hi: 22, demand: 2.2, ret: 3, desc: 'Cheap, easy to buy, thin profit per order.', cre: [['Messy desk fix', 0.55], ['Satisfying demo', 0.8], ['Static photo', 0.25]] },
  { id: 'p3', name: 'Posture reminder clip', cost: 5.9, ship: 3.0, base: 29.9, lo: 20, hi: 42, demand: 1.4, ret: 9, desc: 'Needs careful claims. Good hook, moderate returns.', cre: [['Desk worker story', 0.65], ['Honest test', 0.7], ['Big health claims', 0.9]] },
  { id: 'p4', name: 'Rechargeable lint remover', cost: 3.9, ship: 2.6, base: 19.9, lo: 13, hi: 28, demand: 1.7, ret: 7, desc: 'Crowded. Everyone sells it; angle matters.', cre: [['Pet hair demo', 0.8], ['Price drop', 0.4], ['Laundry hack', 0.6]] },
  { id: 'p5', name: 'Silicone lunch box', cost: 4.2, ship: 3.4, base: 22.9, lo: 15, hi: 32, demand: 1.1, ret: 6, desc: 'Low excitement, steady need, small audience.', cre: [['Commuter routine', 0.45], ['Colour options', 0.35], ['Leak test', 0.7]] },
];
const HANDBOOK = [['Profit per order', 'Price minus product cost, shipping, payment fees and the share lost to refunds. Know this number before you run ads.'], ['Break-even CPA', 'The most you can pay for one order without losing money. It equals your profit per order before ads.'], ['Break-even ROAS', 'Price divided by profit per order before ads. If it is 2x, you need to earn at least 2 for every 1 spent on ads.'], ['CPM, CTR, CVR', 'CPM is the price of 1,000 views. CTR is the share who click. CVR is the share of clickers who buy. CPA = CPM / 1000 / CTR / CVR.'], ['Creative matters most', 'The same product and budget can give very different results with a different opening. Test several, kill the weak.'], ['Scaling is not free', 'More budget raises CPM and usually lowers conversion. Scale in steps and watch the CPA.'], ['Cash flow', 'You pay for ads and supplier up front. Customer money arrives days later. Many profitable stores run out of cash first.'], ['Refunds arrive late', 'Refunds hit after the sale, so a good-looking week can turn bad. Keep a buffer.'], ['Price changes conversion', 'Higher prices reduce conversion but raise profit per order. Find the price that earns most in total.'], ['Events happen', 'Suppliers delay, costs spike, a post goes viral. Plan for surprises with spare cash and a calm routine.']];
const newGame = (seed) => ({ seed, day: 1, cash: START, queue: [], refunds: [], pid: 'p0', cre: 0, budget: 50, price: PRODS[0].base, store: 0, known: {}, log: [], hist: [{ d: 0, cash: START }], orders: 0, rev: 0, spend: 0, refundsTot: 0, over: false, ev: '' });
const stepDay = (G) => {
  const rnd = mulberry(G.seed * 7919 + G.day * 104729), p = PRODS.find((x) => x.id === G.pid), cr = p.cre[G.cre], budget = clamp(G.budget, 0, 300);
  const cpm = (9 + 3.5 * Math.sin(G.day / 4.5)) * (1 + Math.max(0, (budget - 60) / 380)) * (1 + (rnd() - 0.5) * 0.2);
  let ev = '', evm = { cpm: 1, cvr: 1, ship: 0 };
  const r = rnd();
  if (r < 0.06) { ev = 'A post about your product went viral: extra traffic today.'; evm.cvr = 1.5; } else if (r < 0.12) { ev = 'Ad costs spiked today (CPM +40%).'; evm.cpm = 1.4; } else if (r < 0.17) { ev = 'Supplier delay: some customers will ask for refunds.'; evm.ship = 1; } else if (r < 0.2) { ev = 'Payment processor held part of your balance for review (delay +2 days on today\'s payout).'; evm.hold = 2; }
  const imps = budget / (cpm * evm.cpm) * 1000, ctr = (0.008 + cr[1] * 0.012) * (1 + (rnd() - 0.5) * 0.3), clicks = imps * ctr;
  const cvr = p.demand / 100 * Math.pow(p.base / Math.max(1, G.price), 1.6) * (1 + 0.1 * G.store) * Math.max(0.5, 1 - 0.006 * G.day) * evm.cvr * (1 + (rnd() - 0.5) * 0.3);
  const exp = clicks * cvr, orders = budget > 0 ? Math.max(0, Math.round(exp + (rnd() - 0.5) * Math.sqrt(Math.max(exp, 0.5)) * 1.6)) : 0;
  const rev = orders * G.price, cogs = orders * (p.cost + p.ship), fees = rev * 0.029 + orders * 0.3;
  G.cash -= budget + cogs + fees; G.spend += budget; G.orders += orders; G.rev += rev;
  G.queue.push({ d: G.day + PAYOUT + (evm.hold || 0), v: rev }); const rr = (p.ret + (evm.ship ? 8 : 0)) / 100; G.refunds.push({ d: G.day + REFUND_DELAY, v: rev * rr, n: orders * rr });
  const cpa = orders ? budget / orders : null, unit = G.price - p.cost - p.ship - (G.price * 0.029 + 0.3) - G.price * p.ret / 100;
  let tip = '';
  if (budget === 0) tip = 'No ad budget: no traffic, no sales. Fixed costs are zero here, but nothing grows either.';
  else if (!orders) tip = 'No orders today. With small budgets this is normal: judge over several days, not one.';
  else if (cpa > unit) tip = `You paid ${money(cpa)} per order but each order earns only ${money(unit)} before ads. That loses money: raise price, improve the creative, or cut the budget.`;
  else tip = `CPA ${money(cpa)} is under your ${money(unit)} profit per order: this day was profitable on paper.`;
  const bits = [`Day ${G.day}: spent ${money(budget)}, ${orders} orders, revenue ${money(rev)}.`, tip]; if (ev) bits.push('Event: ' + ev);
  G.ev = ev; G.log.unshift({ d: G.day, text: bits.join(' '), orders, budget, rev, cpa });
  // payouts and refunds due today
  G.queue = G.queue.filter((x) => { if (x.d <= G.day) { G.cash += x.v; return false; } return true; });
  G.refunds = G.refunds.filter((x) => { if (x.d <= G.day) { G.cash -= x.v; G.refundsTot += x.v; return false; } return true; });
  G.hist.push({ d: G.day, cash: G.cash }); G.day++;
  if (G.day > DAYS) { G.queue.forEach((x) => { G.cash += x.v; }); G.refunds.forEach((x) => { G.cash -= x.v; G.refundsTot += x.v; }); G.queue = []; G.refunds = []; G.over = true; G.hist.push({ d: DAYS + 1, cash: G.cash }); }
};
const gradeOf = (profit) => profit >= 1500 ? ['A', 'Excellent: strong, steady scaling'] : profit >= 600 ? ['B', 'Good: you found something that works'] : profit >= 100 ? ['C', 'Okay: a small profit'] : profit >= -300 ? ['D', 'Break-even-ish: tighten your numbers'] : ['F', 'Lost money: check CPA against profit per order'];
const stat = (l, v, cls = '') => h('div', { class: 'stat ' + cls }, h('small', {}, l), h('b', {}, v));
K.app({
  id: 'dropship-tycoon', name: 'Dropship Tycoon', tag: '30 days. Pretend money. Real lessons.', mark: 'T', disclaimer: 'This is a game for learning. The numbers are simulated and simplified; real results depend on your product, market and execution. No income is promised.',
  init: () => ({ cur: '$', seed: 2026, g: newGame(2026), scores: [] }),
  tabs: [
    { id: 'play', label: 'Play', render(el, c) {
      const S = c.S, G = S.g; if (!G.log) S.g = newGame(S.seed);
      const p = PRODS.find((x) => x.id === G.pid), unit = G.price - p.cost - p.ship - (G.price * 0.029 + 0.3) - G.price * p.ret / 100;
      const pend = G.queue.reduce((a, x) => a + x.v, 0) - G.refunds.reduce((a, x) => a + x.v, 0);
      el.append(h('div', { class: 'row sp' }, h('div', {}, h('h2', {}, G.over ? 'Game over' : 'Day ' + G.day + ' of ' + DAYS), h('p', { class: 'sub' }, G.over ? 'Here is how you did.' : 'Choose a product, creative, price and budget. Then press Next day. Seed ' + S.seed + ' always gives the same world, so you can replay and improve.'))));
      el.append(h('div', { class: 'grid g4', style: 'margin-bottom:12px' }, stat('Cash', money(G.cash, 0), G.cash >= START ? 'ok' : 'warn'), stat('Money on its way (net)', money(pend, 0)), stat('Orders so far', G.orders), stat('Net profit so far', money(G.cash + pend - START, 0), G.cash + pend - START >= 0 ? 'ok' : 'bad')));
      if (G.over) {
        const profit = G.cash - START, gr = gradeOf(profit);
        el.append(h('div', { class: 'card hi', style: 'text-align:center' }, h('div', { style: 'font-size:64px;font-weight:800;color:var(--accent)', id: 'grade' }, gr[0]), h('h3', {}, gr[1]), h('p', {}, 'Final cash ' + money(G.cash, 0) + ' (' + (profit >= 0 ? '+' : '') + money(profit, 0) + '). Orders ' + G.orders + ', ad spend ' + money(G.spend, 0) + ', revenue ' + money(G.rev, 0) + ', refunds ' + money(G.refundsTot, 0) + '.'), h('div', { class: 'row', style: 'justify-content:center' }, h('button', { class: 'btn p', id: 'again', onclick: () => { S.scores.unshift({ seed: S.seed, profit: Math.round(profit), grade: gr[0], date: new Date().toISOString().slice(0, 10) }); S.scores = S.scores.slice(0, 20); S.g = newGame(S.seed); c.save(); c.rerender(); } }, 'Save score and play again (same seed)'), h('button', { class: 'btn', onclick: () => { S.scores.unshift({ seed: S.seed, profit: Math.round(profit), grade: gr[0], date: new Date().toISOString().slice(0, 10) }); S.seed = Math.floor(Math.random() * 9000) + 1000; S.g = newGame(S.seed); c.save(); c.rerender(); } }, 'Save score, new world'))), h('div', { class: 'card', style: 'margin-top:12px', html: line([{ p: G.hist.map((x) => x.cash), c: '#34d399' }], { fmt: (v) => money(v, 0), x0: 'Start', x1: 'End' }) }));
        el.append(h('div', { class: 'card', style: 'margin-top:12px' }, h('h3', {}, 'What to learn from this run'), h('ul', { style: 'padding-left:18px;display:grid;gap:6px;color:var(--mut)' }, [G.spend > 0 && G.orders === 0 ? 'You spent on ads but got no orders: product, creative or price did not work. Test two products briefly next time.' : null, G.refundsTot > G.rev * 0.1 ? 'Refunds were over 10% of revenue: pick products with lower return risk and check supplier delays.' : null, G.cash < START ? 'You ended below your starting cash. Check each day\'s tip: was CPA above profit per order?' : 'You ended above starting cash. Try the same seed with a higher budget on your best day and see where scaling breaks.', 'Replay this seed with a different product to compare.'].filter(Boolean).map((t) => h('li', {}, t)))));
        return;
      }
      el.append(h('div', { class: 'grid g2' }, h('div', { class: 'card' }, h('h3', {}, 'Your decisions'), h('div', { class: 'grid' },
        field('Product', selIn(PRODS.map((x) => [x.id, x.name]), () => G.pid, (v) => { G.pid = v; const q = PRODS.find((x) => x.id === v); G.cre = 0; G.price = q.base; c.save(); c.rerender(); })),
        field('Creative (the ad)', selIn(p.cre.map((x, i) => [i, x[0]]), () => G.cre, (v) => { G.cre = +v; c.save(); })),
        field('Daily ad budget ($0-300)', K.rangeIn(() => G.budget, (v) => { G.budget = v; c.save(); }, { min: 0, max: 300, step: 5, on: () => {} })),
        field('Selling price ($' + p.lo + '-' + p.hi + ')', K.rangeIn(() => G.price, (v) => { G.price = v; c.save(); }, { min: p.lo, max: p.hi, step: 0.5, on: () => c.rerender() }))),
        h('div', { class: 'row', style: 'margin-top:12px' }, h('button', { class: 'btn p', id: 'next', style: 'font-size:16px;padding:10px 22px', onclick: () => { stepDay(G); c.save(); c.rerender(); } }, 'Next day'), h('button', { class: 'btn', id: 'upgrade', disabled: G.store >= 3 || G.cash < 150, onclick: () => { G.cash -= 150; G.store++; G.log.unshift({ d: G.day, text: 'You spent $150 improving the store (better photos, trust pages). Store level ' + G.store + '. Conversion is now higher.' }); c.save(); c.rerender(); } }, 'Improve store $150 (level ' + G.store + '/3)'))), h('div', { class: 'card' }, h('h3', {}, p.name), h('p', { class: 'sub' }, p.desc), h('div', { class: 'grid g2' }, stat('Product + shipping cost', money(p.cost + p.ship)), stat('Profit per order before ads', money(unit), unit > 0 ? 'ok' : 'bad'), stat('Break-even CPA', money(Math.max(0, unit))), stat('Break-even ROAS', unit > 0 ? fx(G.price / unit, 2) + 'x' : 'never')), h('p', { class: 'note', style: 'margin-top:10px' }, 'Profit per order includes payment fees and the average refund rate. Customer money reaches you ' + PAYOUT + ' days after the sale; refunds hit ' + REFUND_DELAY + ' days after.'))));
      if (G.ev) el.append(h('p', { class: 'note w', style: 'margin-top:10px' }, 'Yesterday: ' + G.ev));
      el.append(h('div', { class: 'grid g2', style: 'margin-top:12px' }, h('div', { class: 'card' }, h('h3', {}, 'Cash'), h('div', { html: line([{ p: G.hist.map((x) => x.cash), c: '#34d399' }], { fmt: (v) => money(v, 0), x0: 'Day 0', x1: 'Day ' + (G.day - 1) }) })), h('div', { class: 'card' }, h('h3', {}, 'Daily log'), h('div', { style: 'max-height:260px;overflow:auto', id: 'dlog' }, G.log.length ? G.log.map((l) => h('p', { class: 'sub', style: 'margin:0 0 8px' }, l.text)) : h('p', { class: 'sub' }, 'Press Next day to begin.')))));
    } },
    { id: 'book', label: 'Handbook', render(el) { el.append(h('h2', {}, 'Handbook'), h('p', { class: 'sub' }, 'Ten ideas the game teaches. Read one, play a few days, read the next.'), h('div', { class: 'grid g2' }, HANDBOOK.map(([t, b], i) => h('div', { class: 'card' }, h('span', { class: 'chip' }, i + 1), ' ', h('b', {}, t), h('p', { class: 'sub', style: 'margin:6px 0 0' }, b))))); } },
    { id: 'scores', label: 'Scores', render(el, c) {
      const S = c.S; el.append(h('h2', {}, 'Your scores'), h('p', { class: 'sub' }, 'Saved on this device only.'));
      if (!S.scores.length) { el.append(h('div', { class: 'card empty' }, 'No finished games yet.')); return; }
      el.append(h('div', { class: 'tw' }, h('table', {}, h('thead', {}, h('tr', {}, ['Date', 'Seed', 'Profit', 'Grade'].map((t) => h('th', {}, t)))), h('tbody', {}, [...S.scores].sort((a, b) => b.profit - a.profit).map((s) => h('tr', {}, h('td', {}, s.date), h('td', {}, s.seed), h('td', {}, money(s.profit, 0)), h('td', {}, h('b', {}, s.grade))))))));
    } },
    { id: 'set', label: 'World', render(el, c) {
      const S = c.S; el.append(h('h2', {}, 'World seed'), h('p', { class: 'sub' }, 'The same number always creates the same ad prices, luck and events. Share a seed with a friend and compare scores.'));
      el.append(h('div', { class: 'row' }, h('div', { style: 'width:200px' }, field('Seed', numIn(() => S.seed, (v) => { S.seed = Math.floor(v) || 1; }))), h('button', { class: 'btn p', style: 'align-self:end', onclick: () => { S.g = newGame(S.seed); c.save(); toast('New game started'); } }, 'Start new game with this seed'), h('button', { class: 'btn', style: 'align-self:end', onclick: () => { S.seed = Math.floor(Math.random() * 9000) + 1000; S.g = newGame(S.seed); c.save(); c.rerender(); } }, 'Random world')));
    } },
  ],
});
