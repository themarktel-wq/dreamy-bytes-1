/*META
title=AdForge Studio: hooks, scripts, copy and AI image prompts for ads
desc=Turn one product brief into 48 hooks, UGC scripts, ad copy, image prompts, a test matrix and a claim checker. Offline, one file.
accent=#f97316
accent2=#fbbf24
*/
const { h, field, numIn, txtIn, selIn, money, fx, copy, download, csv, toast, uid, esc, pills } = K;
const V = (t, b) => t.replace(/\{(\w+)\}/g, (_, k) => (b[k] && String(b[k]).trim()) || '[' + k + ']');
const HOOKS = {
  'Pain call-out': ['Still dealing with {pain}?', '{audience}: if {pain} sounds familiar, watch this.', 'I was done with {pain}. Here is what I tried.', 'Nobody warns you how annoying {pain} gets.'],
  'Outcome first': ['Imagine {benefit} without the hassle.', 'This is how {audience} get {benefit}.', '{benefit}. That is the whole point of the {product}.', 'What if {benefit} took two minutes?'],
  'Curiosity': ['I did not expect this tiny thing to fix {pain}.', 'Why is nobody talking about the {product}?', 'The strange reason {audience} are switching to this.', 'Wait for the end: it solves {pain}.'],
  'Myth buster': ['You do not need to put up with {pain}.', 'Stop believing that {pain} is just normal.', 'Everyone says {pain} cannot be fixed. Here is a simple try.', 'The common fix for {pain} is the wrong one.'],
  'Comparison': ['Before the {product} vs after the {product}.', 'The old way of handling {pain} vs this.', 'Compare this to what you use now for {pain}.', 'Three reasons this beats the usual fix for {pain}.'],
  'Gift / occasion': ['The gift {audience} actually use.', 'Looking for a gift for someone who has {pain}? Start here.', 'A small gift that solves a daily annoyance.', 'Gift idea for {audience} that is not another candle.'],
  'Objection first': ['"{objection}" Fair. Here is what I found.', 'I thought "{objection}" too, until I tried it.', 'If you worry that {objection}, read this before you decide.', 'Honest answer to "{objection}".'],
  'Demo / show': ['Watch the {product} in 10 seconds.', 'Real use, no edits: the {product}.', 'This is the {product} doing its job.', 'Here is exactly how the {product} works.'],
  'Offer / price': ['{offer} on the {product}, this week only.', 'For {price}: {benefit}.', 'Try it with a clear refund promise. {offer}.', 'Small price, {benefit}.'],
  'Routine / habit': ['My two-minute routine for {benefit}.', 'Add this to your day if you hate {pain}.', 'Morning routine upgrade for {audience}.', 'The habit that made {pain} easier.'],
  'Question': ['What do {audience} do about {pain}?', 'How do you handle {pain}? Genuinely asking.', 'Is {benefit} really this simple?', 'Do you also hate {pain}?'],
  'List / count': ['3 signs you need the {product}.', '5 things {audience} wish they knew about {pain}.', '4 simple ways to get {benefit}.', '2 minutes to {benefit}: here is how.'],
};
const SCRIPTS = {
  'Problem to solution (15s)': [['0-3s', 'HOOK', 'Talk to camera: "{hook}"'], ['3-7s', 'PROBLEM', 'Show {pain} happening, real and relatable. One sentence.'], ['7-12s', 'DEMO', 'Show the {product} fixing it. Keep one clean shot.'], ['12-15s', 'CTA', 'Say the benefit: "{benefit}". Then: "{offer}. Link below."']],
  'Demo-led (30s)': [['0-3s', 'HOOK', 'Open on the product in use. Text on screen: "{hook}"'], ['3-10s', 'SETUP', 'Who it is for: {audience}. What bothered them: {pain}.'], ['10-22s', 'DEMO', 'Three quick shots: unbox, use, result. Voice: "{benefit}."'], ['22-27s', 'PROOF', 'Show only proof you really have: your own test, a real customer photo with permission, or the measurement.'], ['27-30s', 'CTA', '"{offer}. Tap to see it."']],
  'Honest review style (45s)': [['0-4s', 'HOOK', '"{hook}"'], ['4-12s', 'CONTEXT', 'Why you looked for a fix for {pain}.'], ['12-25s', 'TEST', 'Use the product for real. Say what is good and one honest limit.'], ['25-38s', 'OBJECTION', 'Answer: "{objection}" with a real fact.'], ['38-45s', 'CTA', 'Price {price}. {offer}. Mention the refund and shipping time truthfully.']],
};
const COPY = (b, hook) => ({
  short: [`${hook}\n\n${V('{product}: {benefit}.', b)}\n${V('{offer}', b)} Shop now.`, `${V('{pain}? Meet the {product}.', b)}\n${V('{benefit}.', b)}\n${V('{offer}', b)}`],
  medium: [`${hook}\n\n${V('If you are one of the {audience} who deals with {pain}, the {product} was made for you.', b)}\n\n- ${V('{benefit}', b)}\n- Simple to use\n- Clear shipping time and returns\n\n${V('{offer}', b)} ${V('Only {price}.', b)}`],
  long: [`${hook}\n\n${V('We kept hearing the same thing from {audience}: "{pain}".', b)}\n\n${V('So we sourced the {product}.', b)} Here is what to know:\n\n1) ${V('What it does: {benefit}.', b)}\n2) ${V('Who it is for: {audience}.', b)}\n3) ${V('The honest part: "{objection}" - we answer this on the page.', b)}\n\n${V('{offer}', b)} ${V('Price: {price}.', b)}\nQuestions? Reply and a person answers.`],
});
const HEADS = ['{benefit}', 'Meet the {product}', 'Goodbye {pain}', '{offer}', 'Made for {audience}', 'See how it works', '{product}: simple, useful', 'Try it with a refund promise'];
const IMG = [
  ['Clean product shot', 'Studio photo of {product} on a plain light background, soft shadow, sharp focus, realistic materials, centered, commercial product photography'],
  ['In-use lifestyle', 'Candid photo of a person from the {audience} group using {product} at home, natural window light, shallow depth of field, authentic, not staged'],
  ['Problem scene', 'Realistic photo showing the everyday problem "{pain}" in a normal home setting, muted colours, no text'],
  ['Before / after split', 'Side-by-side comparison photo layout: left shows {pain}, right shows relief, same room and light, no text, realistic'],
  ['Close-up detail', 'Macro close-up of the key feature of {product}, high detail, soft studio light, shows texture and build quality'],
  ['Flat lay', 'Top-down flat lay with {product} and 3 small related everyday objects on a neutral surface, tidy composition'],
  ['Gift scene', 'Warm photo of {product} being unwrapped as a gift, hands in frame, soft evening light, no faces'],
  ['Size reference', '{product} next to a hand for scale on a neutral background, honest proportions, no distortion'],
  ['Packaging', 'Simple unbranded kraft box with {product} inside, tissue paper, tidy, bright natural light'],
  ['Mood / routine', 'Calm morning routine scene featuring {product} on a counter, soft light, cozy, uncluttered'],
  ['Infographic base', 'Clean minimal background with empty space on the left for text, {product} on the right, soft gradient, no text'],
  ['Social proof frame', 'Blank polaroid-style frame on a table with {product} beside it, empty space for a real customer photo, no people, no text'],
];
const NEG = 'Negative prompt / avoid: text, watermarks, logos or brand names, fake reviews, extra fingers, distorted hands, unrealistic claims, medical imagery, before/after body shots.';
const RISK = [[/guarante(e|ed)/i, 'Guarantees: say what you actually promise (for example "30-day refund") and put the terms on the page.'], [/\b(cure|cures|treat|treats|heal|heals)\b/i, 'Health claims: avoid cure/treat/heal. Describe what the product is, not a medical outcome.'], [/lose weight|burn fat|fat loss|slim/i, 'Body and weight claims are tightly restricted in ads. Do not promise body results.'], [/#1|number one|best in the world|world.?s best/i, 'Superlatives need proof you can show. Use specific, true facts instead.'], [/\b(fda|ce|clinically|doctor|dentist|scientists?)\b/i, 'Authority claims (FDA, doctors, clinical) are risky unless you have real documentation.'], [/as seen on|featured in|trusted by \d/i, '"As seen on" and "trusted by" need real, checkable proof. Do not invent them.'], [/\b(you are|are you) (fat|ugly|poor|sick|depressed|old)\b/i, 'Do not address personal attributes ("are you ...?"). Talk about the product and the situation.'], [/limited stock|only \d+ left|selling out|hurry|last chance/i, 'Fake urgency can mislead. Only say it if it is literally true.'], [/\b(amazon|nike|apple|disney|samsung|gucci|rolex)\b/i, 'Brand names: do not imply you sell or are linked to a brand you do not.'], [/(\d+)\s?(%|percent) (of|more|better)/i, 'Statistics: only use numbers you measured or can source.'], [/(thousands|millions) of (happy|satisfied)/i, 'Customer counts and reviews must be real. Never invent testimonials.']];
const blank = () => ({ product: '', benefit: '', pain: '', audience: '', objection: '', offer: '', price: '', platform: 'Meta feed / reels', stars: [], angles: [], hookPick: [], be: 20, budget: 25, text: '' });
const sample = () => ({ product: 'foldable travel pet bottle (SAMPLE)', benefit: 'fresh water for your dog on every walk', pain: 'a dripping, bulky bottle in your bag', audience: 'dog owners', objection: 'will it leak', offer: 'Free shipping this week', price: '$24.90', platform: 'Meta feed / reels', stars: [], angles: ['Pain call-out', 'Demo / show', 'Objection first'], hookPick: [], be: 21, budget: 25, text: 'Guaranteed to cure your dog\'s thirst! #1 bottle, only 3 left!' });
const hooksOf = (b) => Object.entries(HOOKS).flatMap(([cat, arr]) => arr.map((t, i) => ({ id: cat + i, cat, text: V(t, b) })));
K.app({
  id: 'adforge', name: 'AdForge Studio', tag: 'One brief in, a whole ad test out', mark: 'A',
  init: blank, sample,
  tabs: [
    { id: 'brief', label: 'Brief', render(el, c) {
      const S = c.S; el.append(h('h2', {}, 'Your product brief'), h('p', { class: 'sub' }, 'Fill in plain facts. Every other tab uses these words. Leave unknown fields empty: they show as [field] so you notice.'));
      el.append(h('div', { class: 'grid g2' }, [['product', 'Product name (what it is)', 'foldable travel bottle'], ['benefit', 'Main benefit (what the buyer gets)', 'fresh water on every walk'], ['pain', 'Pain it removes (in their words)', 'a leaking, bulky bottle'], ['audience', 'Who it is for', 'dog owners'], ['objection', 'Biggest doubt they have', 'will it leak'], ['offer', 'Your offer (true and specific)', '30-day refund, free shipping'], ['price', 'Price', '$24.90']].map(([k, l, ph]) => field(l, txtIn(() => S[k], (v) => { S[k] = v; c.save(); }, { ph })))), h('div', { style: 'margin-top:12px;max-width:360px' }, field('Platform', selIn(['Meta feed / reels', 'TikTok', 'YouTube Shorts', 'Google / search', 'Email / WhatsApp'], () => S.platform, (v) => { S.platform = v; c.save(); }))));
      el.append(h('p', { class: 'note', style: 'margin-top:14px' }, 'AdForge writes drafts from templates. It does not know your product, so it cannot know what is true: you decide, and you collect real proof (your own tests, real customer photos with permission).'));
    } },
    { id: 'hooks', label: 'Hooks (48)', render(el, c) {
      const S = c.S; el.append(h('h2', {}, '48 hooks from 12 frameworks'), h('p', { class: 'sub' }, 'Star the ones you like. Starred hooks flow into scripts, copy and the test matrix.'));
      const hs = hooksOf(S);
      el.append(h('div', { class: 'row noprint', style: 'margin-bottom:10px' }, h('button', { class: 'btn', onclick: () => copy(hs.map((x) => x.text).join('\n'), '48 hooks copied') }, 'Copy all'), h('button', { class: 'btn', onclick: () => { S.hookPick = hs.sort(() => Math.random() - 0.5).slice(0, 6).map((x) => x.id); c.save(); c.rerender(); } }, 'Pick 6 at random'), h('span', { class: 'chip' }, S.hookPick.length + ' starred')));
      for (const cat of Object.keys(HOOKS)) el.append(h('div', { class: 'card', style: 'margin-bottom:12px' }, h('h3', {}, cat), h('div', { class: 'grid g2' }, hs.filter((x) => x.cat === cat).map((x) => h('div', { class: 'row', style: 'flex-wrap:nowrap;justify-content:space-between;gap:8px' }, h('span', {}, x.text), h('span', { class: 'row', style: 'flex-wrap:nowrap' }, h('button', { class: 'btn s', onclick: () => copy(x.text) }, 'Copy'), h('button', { class: 'btn s ' + (S.hookPick.includes(x.id) ? 'p' : ''), 'aria-pressed': String(S.hookPick.includes(x.id)), onclick: () => { S.hookPick = S.hookPick.includes(x.id) ? S.hookPick.filter((i) => i !== x.id) : [...S.hookPick, x.id]; c.save(); c.rerender(); } }, S.hookPick.includes(x.id) ? 'Starred' : 'Star')))))));
    } },
    { id: 'scripts', label: 'UGC scripts', render(el, c) {
      const S = c.S; const hs = hooksOf(S), pick = hs.filter((x) => S.hookPick.includes(x.id)); const hook = (pick[0] || hs[0]).text;
      el.append(h('h2', {}, 'Video scripts'), h('p', { class: 'sub' }, 'Three formats with timings and shot notes. Your first starred hook is used (' + hook + '). Film real people with permission; never script fake testimonials.'));
      for (const [name, beats] of Object.entries(SCRIPTS)) { const txt = beats.map(([t, k, x]) => `${t}  ${k}: ${V(x, { ...S, hook })}`).join('\n'); el.append(h('div', { class: 'card', style: 'margin-bottom:12px' }, h('div', { class: 'row sp' }, h('h3', {}, name), h('button', { class: 'btn s', onclick: () => copy(txt) }, 'Copy')), h('table', {}, h('tbody', {}, beats.map(([t, k, x]) => h('tr', {}, h('td', { style: 'width:80px;white-space:nowrap' }, h('span', { class: 'chip' }, t)), h('td', { style: 'width:100px' }, h('b', {}, k)), h('td', {}, V(x, { ...S, hook })))))))); }
    } },
    { id: 'copy', label: 'Ad copy', render(el, c) {
      const S = c.S; const hs = hooksOf(S), pick = hs.filter((x) => S.hookPick.includes(x.id)); const hook = (pick[0] || hs[0]).text; const cp = COPY(S, hook);
      el.append(h('h2', {}, 'Ad copy drafts'), h('p', { class: 'sub' }, 'Short, medium and long primary text, plus headlines. Edit before use. Character counts are shown because long text gets cut off on many placements (check each platform for its current limits).'));
      el.append(h('div', { class: 'grid g2' }, Object.entries(cp).flatMap(([len, arr]) => arr.map((t) => h('div', { class: 'card' }, h('div', { class: 'row sp' }, h('h3', {}, len[0].toUpperCase() + len.slice(1) + ' text'), h('span', { class: 'chip' }, t.length + ' chars')), h('div', { class: 'out' }, t), h('button', { class: 'btn s', style: 'margin-top:8px', onclick: () => copy(t) }, 'Copy'))))));
      el.append(h('div', { class: 'card', style: 'margin-top:12px' }, h('h3', {}, 'Headlines'), h('div', { class: 'pill-row' }, HEADS.map((t) => { const x = V(t, S); return h('button', { class: 'pill', onclick: () => copy(x) }, x + ' (' + x.length + ')'); }))));
    } },
    { id: 'images', label: 'AI image prompts', render(el, c) {
      const S = c.S; el.append(h('h2', {}, '12 image prompts'), h('p', { class: 'sub' }, 'Paste into any AI image tool. Use them to plan shots or make mood images. Do not present AI images as photos of your real product or real customers.'));
      const all = IMG.map(([n, t]) => [n, V(t, S) + '. ' + NEG]);
      el.append(h('div', { class: 'row noprint', style: 'margin-bottom:10px' }, h('button', { class: 'btn p', onclick: () => copy(all.map(([n, t]) => n + ': ' + t).join('\n\n'), 'All prompts copied') }, 'Copy all 12')));
      el.append(h('div', { class: 'grid g2' }, all.map(([n, t]) => h('div', { class: 'card' }, h('div', { class: 'row sp' }, h('h3', {}, n), h('button', { class: 'btn s', onclick: () => copy(t) }, 'Copy')), h('div', { class: 'out' }, t)))));
    } },
    { id: 'matrix', label: 'Test matrix', render(el, c) {
      const S = c.S; el.append(h('h2', {}, 'Creative test matrix'), h('p', { class: 'sub' }, 'Pick angles and formats. AdForge builds a named test grid with a budget and kill / scale lines based on your break-even CPA. Starting numbers are common rules of thumb, not guarantees: adjust to your account.'));
      const cats = Object.keys(HOOKS), fmts = ['UGC video 15s', 'Demo video 30s', 'Static image', 'Carousel'];
      el.append(h('div', { class: 'card' }, h('h3', {}, 'Angles to test'), h('div', { class: 'pill-row' }, cats.map((a) => h('button', { class: 'pill', 'aria-pressed': String(S.angles.includes(a)), onclick: () => { S.angles = S.angles.includes(a) ? S.angles.filter((x) => x !== a) : [...S.angles, a]; c.save(); c.rerender(); } }, a))), h('div', { class: 'grid g3', style: 'margin-top:12px' }, field('Break-even CPA (from ProfitPilot)', K.numIn(() => S.be, (v) => { S.be = v; c.save(); }, { on: () => c.rerender() })), field('Daily budget per ad', K.numIn(() => S.budget, (v) => { S.budget = v; c.save(); }, { on: () => c.rerender() })), field('Test length (days)', h('input', { value: '7', disabled: true })))));
      if (!S.angles.length) { el.append(h('div', { class: 'card empty', style: 'margin-top:12px' }, 'Pick at least one angle.')); return; }
      const slug = (s) => String(s || 'product').toLowerCase().replace(/[^a-z0-9]+/g, '-').slice(0, 18);
      const rows = S.angles.flatMap((a) => fmts.slice(0, 3).map((f, i) => ({ name: `${slug(S.product)}_${slug(a)}_${slug(f)}_v1`, angle: a, fmt: f })));
      el.append(h('div', { class: 'grid g4', style: 'margin:12px 0' }, h('div', { class: 'stat' }, h('small', {}, 'Ads in the test'), h('b', {}, rows.length)), h('div', { class: 'stat' }, h('small', {}, 'Budget per day'), h('b', {}, money(rows.length * S.budget))), h('div', { class: 'stat' }, h('small', {}, '7-day budget'), h('b', {}, money(rows.length * S.budget * 7))), h('div', { class: 'stat' }, h('small', {}, 'Kill line / scale line'), h('b', {}, money(S.be * 1.5) + ' / ' + money(S.be)))));
      el.append(h('div', { class: 'tw' }, h('table', {}, h('thead', {}, h('tr', {}, ['Ad name', 'Angle', 'Format', 'Daily budget'].map((t) => h('th', {}, t)))), h('tbody', {}, rows.map((r) => h('tr', {}, h('td', {}, h('code', {}, r.name)), h('td', {}, r.angle), h('td', {}, r.fmt), h('td', {}, money(S.budget))))))));
      el.append(h('div', { class: 'card', style: 'margin-top:12px' }, h('h3', {}, 'Rules to start with (edit them)'), h('ul', { style: 'padding-left:18px;color:var(--mut);display:grid;gap:4px' }, [`Kill an ad that has spent ${money(S.be * 1.5)} (about 1.5x break-even CPA) with no purchase.`, `Hold an ad with at least one purchase until it has spent about ${money(S.be * 2)}, then judge CPA.`, `Consider scaling after about 5 purchases at or under ${money(S.be)}; raise budget in steps of about 20%.`, 'If an ad has a weak opening (low hook rate), change only the first 3 seconds and re-test.', 'Do not judge on CTR alone.'].map((t) => h('li', {}, t)))), h('button', { class: 'btn', style: 'margin-top:10px', onclick: () => download('ad-test-matrix.csv', csv([['ad name', 'angle', 'format', 'daily budget'], ...rows.map((r) => [r.name, r.angle, r.fmt, S.budget])]), 'text/csv') }, 'Export CSV'));
    } },
    { id: 'guard', label: 'Claim guard', render(el, c) {
      const S = c.S; el.append(h('h2', {}, 'Claim guard'), h('p', { class: 'sub' }, 'Paste ad copy. AdForge flags phrases that often cause rejected ads, refunds or legal trouble. It is a helper, not legal advice, and it cannot know every platform rule.'));
      const ta = h('textarea', { rows: 6, placeholder: 'Paste your ad text here' }); ta.value = S.text || '';
      const out = h('div', { style: 'margin-top:12px' });
      const run = () => { S.text = ta.value; c.save(); const hits = RISK.filter(([r]) => r.test(ta.value)); out.replaceChildren(hits.length ? h('div', { class: 'grid' }, hits.map(([r, msg]) => h('div', { class: 'card' }, h('span', { class: 'chip bad' }, 'Check'), ' ', h('b', {}, '"' + (ta.value.match(r) || [''])[0] + '"'), h('p', { class: 'sub', style: 'margin:6px 0 0' }, msg)))) : h('div', { class: 'card empty' }, ta.value.trim() ? 'No known risky phrases found. That does not make the ad safe: check the platform policies and your proof.' : 'Paste some text to check.')); };
      ta.addEventListener('input', run); el.append(ta, out); run();
    } },
  ],
});
