/*META
title=Winner Radar: AI-era product research workbench
desc=Score, compare and validate dropshipping product ideas with a radar chart, red-flag detector and AI prompt generator. Offline, one file.
accent=#6d5efc
*/
const { h, field, numIn, txtIn, rangeIn, selIn, money, fx, pct, radar, meter, copy, download, csv, modal, toast, clamp, uid, esc } = K;
const AXES = [['wow', 'Wow factor', 'Would a stranger stop scrolling and say "what is that?"'], ['problem', 'Solves a problem', 'Clear pain it removes, in one sentence'], ['demand', 'Demand proof', '0 = only my opinion, 5 = trends + ads + searches I checked myself'], ['comp', 'Room to compete', '5 = few sellers or you have a clear angle, 0 = everyone sells it'], ['speed', 'Shipping speed', '5 = under 8 days with tracking, 0 = 3+ weeks'], ['repeat', 'Repeat / upsell', 'Refills, accessories, bundles, gifting'], ['risk', 'Safe to sell', '5 = low return, no claims, no brand/IP/regulation risk']];
const CHECKS = [['trends', 'Checked demand trend myself (search trend, marketplace sales)'], ['adlib', 'Looked at competitor ads and how long they ran'], ['sample', 'Ordered a sample or watched an honest unboxing'], ['margin', 'Margin and break-even ROAS work with my numbers'], ['supplier', 'Supplier answered questions, gave tracking and lead time'], ['legal', 'No trademark, health or safety claim problems']];
const FEE = { pct: 0.029, fixed: 0.3, platform: 0.0 };
const calc = (p) => {
  const fees = p.price * FEE.pct + FEE.fixed, contrib = p.price - p.cost - p.ship - fees, m = p.price ? contrib / p.price : 0;
  const be = contrib > 0 ? p.price / contrib : Infinity; // break-even ROAS
  const mScore = clamp((m - 0.15) / 0.35 * 5, 0, 5);
  const w = { wow: 14, problem: 18, demand: 18, comp: 10, speed: 8, repeat: 6, risk: 8, margin: 18 };
  const tot = Object.values(w).reduce((a, b) => a + b, 0);
  const score = Math.round((Object.keys(w).filter((k) => k !== 'margin').reduce((a, k) => a + (p[k] || 0) / 5 * w[k], 0) + mScore / 5 * w.margin) / tot * 100);
  const flags = [];
  if (contrib <= 0) flags.push(['bad', 'Loses money on every sale before ads']);
  else if (be > 3) flags.push(['bad', 'Break-even ROAS ' + fx(be, 2) + 'x is hard to hit with cold traffic']);
  else if (be > 2.2) flags.push(['warn', 'Break-even ROAS ' + fx(be, 2) + 'x leaves little room']);
  if (m < 0.3 && contrib > 0) flags.push(['warn', 'Margin under 30% (guideline, not a law)']);
  if ((p.demand || 0) <= 1) flags.push(['bad', 'No demand proof yet: do the checks first']);
  if ((p.risk || 0) <= 1) flags.push(['bad', 'High risk (returns, claims or IP)']);
  if ((p.speed || 0) <= 1) flags.push(['warn', 'Slow shipping will hurt conversion and disputes']);
  if ((p.comp || 0) <= 1) flags.push(['warn', 'Crowded: you need a sharp angle']);
  const done = CHECKS.filter(([k]) => p.checks && p.checks[k]).length;
  const verdict = flags.some((f) => f[0] === 'bad') ? ['bad', 'Fix red flags first'] : score >= 75 && done >= 5 ? ['ok', 'Test now'] : score >= 60 ? ['warn', 'Validate more'] : ['bad', 'Skip'];
  return { fees, contrib, m, be, score, flags, done, verdict, maxCpa: Math.max(0, contrib) };
};
const blank = () => ({ id: uid(), name: 'New product', niche: '', price: 29.99, cost: 7, ship: 3, src: '', notes: '', wow: 3, problem: 3, demand: 2, comp: 3, speed: 3, repeat: 2, risk: 4, checks: {} });
const SP = (n, ni, price, cost, ship, w, pr, d, c, s, r, k, ch) => ({ id: uid(), name: n + ' (SAMPLE)', niche: ni, price, cost, ship, src: 'sample', notes: 'Sample row. Replace with your own research.', wow: w, problem: pr, demand: d, comp: c, speed: s, repeat: r, risk: k, checks: ch });
const prompts = (p) => {
  const n = p.name.replace(' (SAMPLE)', ''), ni = p.niche || 'general shoppers';
  return [
    ['Audience map', `Act as a customer researcher. For the product "${n}" aimed at ${ni}, list 5 distinct buyer groups. For each: who they are, the moment they need it, what they search, what they fear. Mark anything you are not sure about as GUESS.`],
    ['Pain and words', `Give me 12 phrases real customers might use when complaining about the problem "${n}" solves. Keep them short and plain. Then group them into 3 themes.`],
    ['Angle finder', `Suggest 10 different marketing angles for "${n}" (pain, outcome, curiosity, comparison, gift, routine, status, fear of missing out, social proof to collect later, objection-handling). One line each, no claims I cannot prove.`],
    ['Objection killer', `List the 8 most likely reasons someone would not buy "${n}" at ${money(p.price)}. For each, give an honest answer I can put on the product page and one proof I can collect (photo, test, guarantee).`],
    ['Competitor gap', `I will paste 5 competitor product pages for "${n}". Compare them in a table: promise, price, proof, shipping time, return policy. Then say what nobody is doing. If I have not pasted anything yet, ask me for it instead of guessing.`],
    ['Demand check plan', `Give me a 30-minute checklist to verify demand for "${n}" without paid tools: what to search, which marketplaces to look at, which ad libraries to open, which numbers to write down. Remind me to verify with my own eyes, because you can be out of date.`],
    ['Supplier questions', `Write 10 questions to ask a supplier of "${n}" about quality, lead time, packaging, tracking, returns and stock. Add the red-flag answers to watch for.`],
    ['Honest claims', `List claims that would be unsafe or illegal to make for "${n}" (health, safety, guarantees, "as seen on", brand names). Suggest safe alternatives.`],
    ['Bundle ideas', `Suggest 5 bundles or accessories that raise order value for "${n}" without hurting margin. Show the logic for each.`],
    ['Product page outline', `Outline a product page for "${n}": headline options, 5 benefit bullets, how-it-works steps, FAQ (8), shipping and returns wording. Use plain English. Do not invent reviews or numbers.`],
    ['Test plan', `Plan a 7-day ad test for "${n}" with a break-even CPA of ${money(Math.max(0, calc(p).contrib))}: how many creatives, what to change between them, budget per ad, when to stop. Keep it simple.`],
    ['Risk review', `Play devil's advocate. Give the 8 ways "${n}" could fail as a business (quality, returns, shipping, saturation, claims, seasonality, margin, supplier). Rate each by likelihood and say how to check it cheaply.`],
  ];
};
K.app({
  id: 'winner-radar', name: 'Winner Radar', tag: 'Research, score and validate product ideas', mark: 'W',
  init: () => ({ cur: '$', products: [], sel: null, cmp: [] }),
  sample: () => ({ products: [
    SP('Foldable pet travel bottle', 'dog owners who travel', 24.9, 4.8, 3.2, 4, 4, 4, 2, 3, 3, 4, { trends: true, adlib: true, sample: false, margin: true }),
    SP('Magnetic cable organiser', 'desk setups', 14.9, 1.6, 1.8, 2, 3, 3, 2, 4, 3, 5, { trends: true, margin: true }),
    SP('Posture reminder clip', 'office workers', 29.9, 5.9, 3.0, 4, 4, 3, 3, 3, 2, 3, { trends: true, adlib: true, sample: true, margin: true, supplier: true }),
    SP('Rechargeable lint remover', 'pet and laundry', 19.9, 3.9, 2.6, 3, 4, 4, 1, 4, 2, 4, { trends: true, adlib: true }),
    SP('Collapsible silicone lunch box', 'commuters', 22.9, 4.2, 3.4, 3, 3, 3, 3, 3, 3, 4, { trends: true, margin: true, supplier: true }),
    SP('LED sunrise alarm lamp', 'bad sleepers', 49.9, 17.5, 5.5, 5, 5, 4, 3, 2, 3, 3, { trends: true, adlib: true, sample: true, margin: true, supplier: true, legal: true }),
  ] }),
  tabs: [
    { id: 'cand', label: 'Candidates', render(el, c) {
      const S = c.S; el.append(h('h2', {}, 'Candidates'), h('p', { class: 'sub' }, 'Add every idea here. Each gets a Radar Score out of 100 from your 7 ratings and real unit economics.'));
      el.append(h('div', { class: 'row noprint', style: 'margin-bottom:12px' }, h('button', { class: 'btn p', onclick: () => { const p = blank(); S.products.push(p); S.sel = p.id; c.save(); c.rerender(); } }, '+ Add product'), h('button', { class: 'btn', onclick: () => download('winner-radar.csv', csv([['name', 'niche', 'price', 'cost', 'ship', 'score', 'verdict', 'break-even ROAS'], ...S.products.map((p) => { const k = calc(p); return [p.name, p.niche, p.price, p.cost, p.ship, k.score, k.verdict[1], Number.isFinite(k.be) ? k.be.toFixed(2) : 'n/a']; })]), 'text/csv') }, 'Export CSV'), h('span', { class: 'chip' }, S.products.length + ' products')));
      if (!S.products.length) { el.append(h('div', { class: 'card empty' }, 'No products yet. Press "+ Add product" or "Load sample" at the top.')); return; }
      const rows = [...S.products].sort((a, b) => calc(b).score - calc(a).score);
      const tb = h('tbody');
      rows.forEach((p) => { const k = calc(p); tb.append(h('tr', {}, h('td', {}, h('b', {}, p.name), h('div', { class: 'sub', style: 'margin:0;font-size:12px' }, p.niche)), h('td', {}, h('div', { style: 'min-width:90px' }, h('b', {}, k.score), meter(k.score))), h('td', {}, money(p.price)), h('td', {}, money(k.contrib)), h('td', {}, Number.isFinite(k.be) ? fx(k.be, 2) + 'x' : 'n/a'), h('td', {}, h('span', { class: 'chip ' + k.verdict[0] }, k.verdict[1])), h('td', {}, h('button', { class: 'btn s', onclick: () => { S.sel = p.id; c.save(); document.querySelector('.tab[data-id=radar]').click(); } }, 'Open'), ' ', h('button', { class: 'btn s d', onclick: () => K.confirmBox('Delete "' + p.name + '"?', () => { S.products = S.products.filter((x) => x.id !== p.id); c.save(); c.rerender(); }) }, 'x')))); });
      el.append(h('div', { class: 'tw' }, h('table', {}, h('thead', {}, h('tr', {}, ['Product', 'Radar score', 'Price', 'Profit before ads', 'Break-even ROAS', 'Verdict', ''].map((t) => h('th', {}, t)))), tb)));
      el.append(h('p', { class: 'note', style: 'margin-top:12px' }, 'Break-even ROAS = price divided by profit before ads (after product, shipping and a 2.9% + 0.30 payment fee estimate). Verdict rules: red flags first; then 75+ with 5 of 6 checks = Test now; 60-74 = Validate more.'));
    } },
    { id: 'radar', label: 'Radar', render(el, c) {
      const S = c.S; if (!S.products.length) { el.append(h('div', { class: 'card empty' }, 'Add a product first.')); return; }
      const p = S.products.find((x) => x.id === S.sel) || S.products[0]; S.sel = p.id; const k = calc(p);
      const pick = selIn(S.products.map((x) => [x.id, x.name]), () => p.id, (v) => { S.sel = v; c.save(); c.rerender(); });
      el.append(h('div', { class: 'row sp' }, h('h2', {}, 'Radar'), h('div', { style: 'min-width:240px' }, pick)));
      const ed = h('div', { class: 'card' }, h('h3', {}, 'Numbers'), h('div', { class: 'grid g2' },
        field('Name', txtIn(() => p.name, (v) => { p.name = v; c.save(); })), field('Audience / niche', txtIn(() => p.niche, (v) => { p.niche = v; c.save(); })),
        field('Selling price', numIn(() => p.price, (v) => { p.price = v; c.save(); }, { step: 0.5, on: () => redraw() })), field('Product cost', numIn(() => p.cost, (v) => { p.cost = v; c.save(); }, { step: 0.1, on: () => redraw() })),
        field('Shipping cost to customer', numIn(() => p.ship, (v) => { p.ship = v; c.save(); }, { step: 0.1, on: () => redraw() })), field('Where from (link or note)', txtIn(() => p.src, (v) => { p.src = v; c.save(); }))));
      const sc = h('div', { class: 'card' }, h('h3', {}, 'Rate honestly (0-5)'), h('div', { class: 'grid' }, AXES.map(([key, lab, hint]) => field(lab, rangeIn(() => p[key] || 0, (v) => { p[key] = v; c.save(); }, { on: () => redraw() }), hint))));
      const out = h('div'); const redraw = () => { const kk = calc(p); out.replaceChildren(
        h('div', { class: 'grid g2' }, h('div', { class: 'card hi', style: 'display:grid;place-items:center' }, h('div', { html: radar(AXES.map((a) => a[1].split(' ')[0]), [{ v: AXES.map((a) => p[a[0]] || 0), l: p.name }]) }), h('div', { class: 'stat ' + kk.verdict[0], style: 'width:100%;text-align:center' }, h('small', {}, 'Radar Score'), h('b', {}, kk.score + ' / 100'), h('span', { class: 'chip ' + kk.verdict[0] }, kk.verdict[1]))),
          h('div', { class: 'grid' }, h('div', { class: 'grid g2' }, h('div', { class: 'stat' }, h('small', {}, 'Profit before ads'), h('b', {}, money(kk.contrib))), h('div', { class: 'stat' }, h('small', {}, 'Margin'), h('b', {}, pct(kk.m, 0))), h('div', { class: 'stat' }, h('small', {}, 'Break-even ROAS'), h('b', {}, Number.isFinite(kk.be) ? fx(kk.be, 2) + 'x' : 'n/a')), h('div', { class: 'stat' }, h('small', {}, 'Max CPA (break-even)'), h('b', {}, money(kk.maxCpa)))), h('div', { class: 'card' }, h('h3', {}, 'Red flags and warnings'), kk.flags.length ? h('div', { class: 'grid' }, kk.flags.map((f) => h('div', {}, h('span', { class: 'chip ' + f[0] }, f[0] === 'bad' ? 'RED' : 'WATCH'), ' ' + f[1]))) : h('p', { class: 'sub' }, 'No automatic flags. That is not proof it will sell: finish the Validate checks.')))));
      }; redraw(); el.append(h('div', { class: 'grid g2' }, h('div', { class: 'grid' }, ed, sc), out));
    } },
    { id: 'compare', label: 'Compare', render(el, c) {
      const S = c.S; el.append(h('h2', {}, 'Compare side by side'), h('p', { class: 'sub' }, 'Tick up to 4 products to overlay their radars.'));
      if (S.products.length < 2) { el.append(h('div', { class: 'card empty' }, 'Add at least 2 products.')); return; }
      const box = h('div', { class: 'pill-row', style: 'margin-bottom:12px' }, S.products.map((p) => h('button', { class: 'pill', 'aria-pressed': String(S.cmp.includes(p.id)), onclick: () => { S.cmp = S.cmp.includes(p.id) ? S.cmp.filter((x) => x !== p.id) : [...S.cmp, p.id].slice(-4); c.save(); c.rerender(); } }, p.name)));
      el.append(box); const sel = S.products.filter((p) => S.cmp.includes(p.id)); if (sel.length < 2) { el.append(h('div', { class: 'card empty' }, 'Pick 2 to 4 products above.')); return; }
      el.append(h('div', { class: 'grid g2' }, h('div', { class: 'card', html: radar(AXES.map((a) => a[1].split(' ')[0]), sel.map((p) => ({ v: AXES.map((a) => p[a[0]] || 0), l: p.name }))) + '<div class="pill-row">' + sel.map((p, i) => `<span class="chip" style="border-color:${K.palette[i]}">${esc(p.name)}</span>`).join('') + '</div>' }), h('div', { class: 'tw' }, h('table', {}, h('thead', {}, h('tr', {}, h('th', {}, ''), sel.map((p) => h('th', {}, p.name)))), h('tbody', {}, [['Radar score', (p) => calc(p).score], ['Price', (p) => money(p.price)], ['Profit before ads', (p) => money(calc(p).contrib)], ['Break-even ROAS', (p) => Number.isFinite(calc(p).be) ? fx(calc(p).be, 2) + 'x' : 'n/a'], ['Checks done', (p) => calc(p).done + ' / 6'], ['Verdict', (p) => calc(p).verdict[1]]].map(([l, f]) => h('tr', {}, h('td', {}, h('b', {}, l)), sel.map((p) => h('td', {}, String(f(p)))))))))));
    } },
    { id: 'validate', label: 'Validate', render(el, c) {
      const S = c.S; el.append(h('h2', {}, 'Validate before spending'), h('p', { class: 'sub' }, 'Tick what you have really done. A product should not get ad budget until most boxes are ticked.'));
      if (!S.products.length) { el.append(h('div', { class: 'card empty' }, 'Add a product first.')); return; }
      el.append(h('div', { class: 'grid gA' }, S.products.map((p) => { const k = calc(p); return h('div', { class: 'card' }, h('div', { class: 'row sp' }, h('b', {}, p.name), h('span', { class: 'chip ' + k.verdict[0] }, k.done + '/6')), meter(k.done, 6), h('div', { class: 'grid', style: 'margin-top:10px' }, CHECKS.map(([key, lab]) => h('label', { class: 'row', style: 'flex-wrap:nowrap;align-items:flex-start;gap:8px' }, h('input', { type: 'checkbox', checked: !!(p.checks || {})[key], onchange: (e) => { p.checks = p.checks || {}; p.checks[key] = e.target.checked; c.save(); c.rerender(); } }), h('span', { style: 'font-size:13.5px' }, lab))))); })));
    } },
    { id: 'prompts', label: 'AI prompts', render(el, c) {
      const S = c.S; el.append(h('h2', {}, 'AI prompt generator'), h('p', { class: 'sub' }, 'Twelve ready-to-paste prompts for any AI chat tool, filled with your product. AI can be out of date or wrong: use it to widen your thinking, then verify with your own eyes.'));
      if (!S.products.length) { el.append(h('div', { class: 'card empty' }, 'Add a product first.')); return; }
      const p = S.products.find((x) => x.id === S.sel) || S.products[0];
      el.append(h('div', { style: 'max-width:340px;margin-bottom:12px' }, selIn(S.products.map((x) => [x.id, x.name]), () => p.id, (v) => { S.sel = v; c.save(); c.rerender(); })));
      const list = prompts(p); el.append(h('div', { class: 'row noprint', style: 'margin-bottom:10px' }, h('button', { class: 'btn p', onclick: () => copy(list.map(([t, x]) => '### ' + t + '\n' + x).join('\n\n'), 'All 12 prompts copied') }, 'Copy all 12'), h('button', { class: 'btn', onclick: () => download('prompts-' + p.name.replace(/\W+/g, '-').toLowerCase() + '.txt', list.map(([t, x]) => '### ' + t + '\n' + x).join('\n\n')) }, 'Download .txt')));
      el.append(h('div', { class: 'grid g2' }, list.map(([t, x]) => h('div', { class: 'card' }, h('div', { class: 'row sp' }, h('h3', {}, t), h('button', { class: 'btn s', onclick: () => copy(x) }, 'Copy')), h('div', { class: 'out' }, x)))));
    } },
    { id: 'short', label: 'Shortlist', render(el, c) {
      const S = c.S; el.append(h('h2', {}, 'Shortlist'), h('p', { class: 'sub' }, 'Your top products, ranked. Print this page or save it as PDF from your browser.'));
      const top = [...S.products].map((p) => ({ p, k: calc(p) })).sort((a, b) => b.k.score - a.k.score).slice(0, 5);
      if (!top.length) { el.append(h('div', { class: 'card empty' }, 'Nothing to rank yet.')); return; }
      el.append(h('div', { class: 'grid' }, top.map(({ p, k }, i) => h('div', { class: 'card ' + (i === 0 ? 'hi' : '') }, h('div', { class: 'row sp' }, h('h3', {}, '#' + (i + 1) + ' ' + p.name), h('span', { class: 'chip ' + k.verdict[0] }, k.verdict[1] + ' - ' + k.score)), h('p', { class: 'sub', style: 'margin:0' }, `${money(p.price)} price, ${money(k.contrib)} profit before ads, break-even ROAS ${Number.isFinite(k.be) ? fx(k.be, 2) + 'x' : 'n/a'}, ${k.done}/6 checks.`), k.flags.length ? h('p', { style: 'font-size:13px;margin-top:6px' }, 'Watch: ' + k.flags.map((f) => f[1]).join('; ')) : null))));
      el.append(h('button', { class: 'btn p noprint', style: 'margin-top:14px', onclick: () => print() }, 'Print / save as PDF'));
    } },
  ],
});
