/* Shared kit for the AI-dropship product family. No network, no tracking. */
const K = (() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const h = (tag, a = {}, ...kids) => {
    const e = document.createElement(tag);
    for (const [k, v] of Object.entries(a || {})) {
      if (v === false || v == null) continue;
      if (k === 'class') e.className = v; else if (k === 'html') e.innerHTML = v; else if (k.startsWith('on')) e.addEventListener(k.slice(2), v); else if (k === 'value') e.value = v; else e.setAttribute(k, v === true ? '' : v);
    }
    for (const c of kids.flat()) if (c != null && c !== false) e.append(c.nodeType ? c : document.createTextNode(c));
    return e;
  };
  const esc = (s) => String(s ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const uid = () => Math.random().toString(36).slice(2, 9);
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
  const num = (v, d = 0) => { const n = parseFloat(String(v).replace(/,/g, '')); return Number.isFinite(n) ? n : d; };
  let CUR = '$';
  const money = (n, dec) => { if (!Number.isFinite(n)) return '-'; const d = dec ?? (Math.abs(n) >= 100 ? 0 : 2); return (n < 0 ? '-' : '') + CUR + Math.abs(n).toLocaleString('en-US', { minimumFractionDigits: d, maximumFractionDigits: d }); };
  const fx = (n, d = 1) => Number.isFinite(n) ? n.toLocaleString('en-US', { minimumFractionDigits: d, maximumFractionDigits: d }) : '-';
  const pct = (n, d = 1) => Number.isFinite(n) ? fx(n * 100, d) + '%' : '-';
  let toastT;
  const toast = (m) => { let t = $('.toast'); if (!t) { t = h('div', { class: 'toast', role: 'status' }); document.body.append(t); } t.textContent = m; t.classList.add('on'); clearTimeout(toastT); toastT = setTimeout(() => t.classList.remove('on'), 2200); };
  const copy = async (text, msg = 'Copied') => { try { await navigator.clipboard.writeText(text); } catch (e) { const t = h('textarea', { value: text }); document.body.append(t); t.select(); try { document.execCommand('copy'); } catch (_) {} t.remove(); } toast(msg); };
  const download = (name, text, mime = 'text/plain') => { const a = h('a', { href: URL.createObjectURL(new Blob([text], { type: mime })), download: name }); document.body.append(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 500); };
  const csv = (rows) => rows.map((r) => r.map((c) => { c = String(c ?? ''); return /[",\n]/.test(c) ? '"' + c.replace(/"/g, '""') + '"' : c; }).join(',')).join('\n');
  const modal = (title, body, buttons = []) => {
    const bg = h('div', { class: 'modal-bg', role: 'dialog', 'aria-modal': 'true', 'aria-label': title });
    const close = () => bg.remove();
    const m = h('div', { class: 'modal' }, h('div', { class: 'row sp' }, h('h2', {}, title), h('button', { class: 'btn s', onclick: close, 'aria-label': 'Close' }, 'Close')), body, h('div', { class: 'row', style: 'margin-top:14px' }, buttons.map((b) => h('button', { class: 'btn ' + (b.p ? 'p' : ''), onclick: () => { b.fn && b.fn(); if (!b.keep) close(); } }, b.label))));
    bg.addEventListener('click', (e) => { if (e.target === bg) close(); });
    document.addEventListener('keydown', function esc_(e) { if (e.key === 'Escape') { close(); document.removeEventListener('keydown', esc_); } });
    document.body.append(bg); return { close, el: m };
  };
  const confirmBox = (msg, fn) => modal('Please confirm', h('p', {}, msg), [{ label: 'Yes', p: true, fn }, { label: 'Cancel' }]);

  /* ---- charts (inline SVG) ---- */
  const svg = (w, hgt, inner) => `<svg class="ch" viewBox="0 0 ${w} ${hgt}" role="img" aria-label="chart" preserveAspectRatio="xMidYMid meet">${inner}</svg>`;
  const palette = ['#6d5efc', '#22d3ee', '#34d399', '#fbbf24', '#fb7185', '#a78bfa', '#f97316'];
  const bars = (data, o = {}) => {
    const w = 640, hgt = o.h || 220, pad = 30, max = Math.max(1e-9, ...data.map((d) => Math.abs(d.v))), n = data.length, bw = (w - pad * 2) / n;
    const zero = o.neg ? hgt - pad - (hgt - pad * 2) / 2 : hgt - pad, scale = o.neg ? (hgt - pad * 2) / 2 / max : (hgt - pad * 2) / max;
    let s = `<line class="g" x1="${pad}" x2="${w - pad}" y1="${zero}" y2="${zero}"/>`;
    data.forEach((d, i) => { const bh = Math.abs(d.v) * scale, x = pad + i * bw + bw * .15, y = d.v >= 0 ? zero - bh : zero; s += `<rect x="${x}" y="${y}" width="${bw * .7}" height="${Math.max(1, bh)}" rx="4" fill="${d.c || (d.v < 0 ? '#fb7185' : palette[0])}"><title>${esc(d.l)}: ${d.t ?? d.v}</title></rect><text x="${x + bw * .35}" y="${hgt - 10}" text-anchor="middle">${esc(String(d.l).slice(0, 10))}</text>`; });
    return svg(w, hgt, s);
  };
  const line = (series, o = {}) => {
    const w = 640, hgt = o.h || 240, pad = 38, all = series.flatMap((s) => s.p), mx = Math.max(1e-9, ...all), mn = Math.min(0, ...all), n = Math.max(...series.map((s) => s.p.length));
    const X = (i) => pad + (n <= 1 ? 0 : i * (w - pad * 2) / (n - 1)), Y = (v) => hgt - pad - ((v - mn) / (mx - mn || 1)) * (hgt - pad * 2);
    let s = '';
    for (let k = 0; k <= 4; k++) { const v = mn + (mx - mn) * k / 4, y = Y(v); s += `<line class="g" x1="${pad}" x2="${w - pad}" y1="${y}" y2="${y}"/><text x="4" y="${y + 4}">${o.fmt ? o.fmt(v) : Math.round(v)}</text>`; }
    if (mn < 0) s += `<line x1="${pad}" x2="${w - pad}" y1="${Y(0)}" y2="${Y(0)}" stroke="#fb7185" stroke-dasharray="4 4"/>`;
    series.forEach((se, k) => { const c = se.c || palette[k % palette.length]; s += `<polyline fill="none" stroke="${c}" stroke-width="2.6" stroke-linejoin="round" points="${se.p.map((v, i) => X(i) + ',' + Y(v)).join(' ')}"/>`; });
    s += `<text x="${pad}" y="${hgt - 8}">${esc(o.x0 || '')}</text><text x="${w - pad}" y="${hgt - 8}" text-anchor="end">${esc(o.x1 || '')}</text>`;
    return svg(w, hgt, s);
  };
  const radar = (axes, series, o = {}) => {
    const w = 360, c = w / 2, R = c - 52, n = axes.length, ang = (i) => -Math.PI / 2 + i * 2 * Math.PI / n;
    let s = '';
    for (let ring = 1; ring <= 5; ring++) s += `<polygon fill="none" class="g" points="${axes.map((_, i) => (c + R * ring / 5 * Math.cos(ang(i))) + ',' + (c + R * ring / 5 * Math.sin(ang(i)))).join(' ')}"/>`;
    axes.forEach((a, i) => { s += `<line class="g" x1="${c}" y1="${c}" x2="${c + R * Math.cos(ang(i))}" y2="${c + R * Math.sin(ang(i))}"/><text x="${c + (R + 24) * Math.cos(ang(i))}" y="${c + (R + 18) * Math.sin(ang(i)) + 4}" text-anchor="middle">${esc(a)}</text>`; });
    series.forEach((se, k) => { const col = se.c || palette[k % palette.length]; s += `<polygon fill="${col}" fill-opacity=".22" stroke="${col}" stroke-width="2" points="${se.v.map((v, i) => (c + R * clamp(v, 0, 5) / 5 * Math.cos(ang(i))) + ',' + (c + R * clamp(v, 0, 5) / 5 * Math.sin(ang(i)))).join(' ')}"><title>${esc(se.l || '')}</title></polygon>`; });
    return svg(w, w, s);
  };
  const donut = (parts, o = {}) => {
    const tot = parts.reduce((a, p) => a + Math.max(0, p.v), 0) || 1; let a0 = -Math.PI / 2, s = ''; const R = 80, r = 52, c = 110;
    parts.forEach((p, i) => { const a1 = a0 + Math.max(0, p.v) / tot * Math.PI * 2 - 1e-4, big = a1 - a0 > Math.PI ? 1 : 0, col = p.c || palette[i % palette.length]; s += `<path fill="${col}" d="M${c + R * Math.cos(a0)} ${c + R * Math.sin(a0)} A${R} ${R} 0 ${big} 1 ${c + R * Math.cos(a1)} ${c + R * Math.sin(a1)} L${c + r * Math.cos(a1)} ${c + r * Math.sin(a1)} A${r} ${r} 0 ${big} 0 ${c + r * Math.cos(a0)} ${c + r * Math.sin(a0)}Z"><title>${esc(p.l)}</title></path>`; a0 = a1; });
    s += `<text x="${c}" y="${c + 5}" text-anchor="middle" style="font-size:15px;font-weight:700;fill:var(--ink)">${esc(o.center || '')}</text>`;
    return svg(220, 220, s);
  };
  const meter = (v, max = 100) => h('div', { class: 'bar' }, h('i', { style: `width:${clamp(v / max * 100, 0, 100)}%` }));

  /* ---- form helpers ---- */
  const field = (label, input, hint) => h('label', { class: 'f' }, h('span', {}, label), input, hint ? h('small', {}, hint) : null);
  const numIn = (get, set, o = {}) => { const i = h('input', { type: 'number', step: o.step ?? 'any', min: o.min, max: o.max, inputmode: 'decimal', value: get() }); i.addEventListener('input', () => { set(num(i.value, 0)); o.on && o.on(); }); return i; };
  const txtIn = (get, set, o = {}) => { const i = h('input', { type: 'text', value: get(), placeholder: o.ph || '' }); i.addEventListener('input', () => { set(i.value); o.on && o.on(); }); return i; };
  const selIn = (opts, get, set, o = {}) => { const s = h('select', {}, opts.map((x) => { const [v, l] = Array.isArray(x) ? x : [x, x]; return h('option', { value: v, selected: String(v) === String(get()) }, l); })); s.addEventListener('change', () => { set(s.value); o.on && o.on(); }); return s; };
  const rangeIn = (get, set, o = {}) => { const out = h('output', { style: 'font-weight:700;color:var(--ink)' }, get()); const i = h('input', { type: 'range', min: o.min ?? 0, max: o.max ?? 5, step: o.step ?? 1, value: get() }); i.addEventListener('input', () => { out.textContent = i.value; set(num(i.value)); o.on && o.on(); }); return h('div', { class: 'row', style: 'flex-wrap:nowrap' }, i, out); };
  const pills = (opts, get, set, on) => { const box = h('div', { class: 'pill-row' }); const draw = () => { box.replaceChildren(...opts.map((o) => h('button', { class: 'pill', type: 'button', 'aria-pressed': String(get() === o), onclick: () => { set(o); draw(); on && on(); } }, o))); }; draw(); return box; };

  /* ---- app shell ---- */
  function app(def) {
    const KEY = 'dsp_' + def.id;
    let S; try { S = JSON.parse(localStorage.getItem(KEY)) || null; } catch (e) { S = null; }
    S = Object.assign(def.init(), S || {});
    const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { toast('Storage full or blocked: export your data'); } };
    const ctx = { S, save, $, $$, h, rerender: () => draw(), toast };
    CUR = S.cur || '$';
    const root = $('#app');
    const tabs = h('div', { class: 'tabs', role: 'tablist', 'aria-label': 'Sections' });
    const main = h('main', { class: 'wrap' });
    let active = (def.tabs[0] || {}).id, built = {};
    const panes = {};
    def.tabs.forEach((t) => { panes[t.id] = h('section', { class: 'pane', id: 'pane-' + t.id, role: 'tabpanel', hidden: true }); main.append(panes[t.id]); });
    const show = (id) => { active = id; $$('.tab', tabs).forEach((b) => b.setAttribute('aria-selected', String(b.dataset.id === id))); def.tabs.forEach((t) => { panes[t.id].hidden = t.id !== id; }); draw(); try { history.replaceState(null, '', '#' + id); } catch (e) {} };
    const draw = () => { const t = def.tabs.find((x) => x.id === active); if (!t) return; const p = panes[active]; const y = scrollY; p.replaceChildren(); t.render(p, ctx); scrollTo(0, y); };
    def.tabs.forEach((t) => tabs.append(h('button', { class: 'tab', role: 'tab', 'data-id': t.id, 'aria-selected': 'false', onclick: () => show(t.id) }, t.label)));
    tabs.addEventListener('keydown', (e) => { const ids = def.tabs.map((t) => t.id), i = ids.indexOf(active); if (e.key === 'ArrowRight') { show(ids[(i + 1) % ids.length]); $(`.tab[data-id="${active}"]`, tabs).focus(); } if (e.key === 'ArrowLeft') { show(ids[(i + ids.length - 1) % ids.length]); $(`.tab[data-id="${active}"]`, tabs).focus(); } });
    const curSel = selIn(['$', '€', '£', 'Rs', 'AED', 'C$', 'A$'], () => S.cur || '$', (v) => { S.cur = v; CUR = v; save(); draw(); });
    const imp = h('input', { type: 'file', accept: '.json,application/json', hidden: true });
    imp.addEventListener('change', () => { const f = imp.files[0]; if (!f) return; f.text().then((t) => { try { const o = JSON.parse(t); if (o.__app !== def.id) throw new Error('This file belongs to another product'); delete o.__app; for (const k of Object.keys(S)) delete S[k]; Object.assign(S, def.init(), o); save(); CUR = S.cur || '$'; draw(); toast('Imported'); } catch (e) { toast('Import failed: ' + e.message); } }); });
    const top = h('header', { class: 'top' }, h('div', { class: 'wrap top-in' },
      h('div', { class: 'brand' }, h('div', { class: 'mark' }, def.mark || def.name[0]), h('div', {}, h('b', {}, def.name), h('small', {}, def.tag))),
      h('div', { class: 'tools noprint' }, h('div', { style: 'width:78px' }, curSel),
        h('button', { class: 'btn s', onclick: () => download(def.id + '-data.json', JSON.stringify(Object.assign({ __app: def.id }, S), null, 1), 'application/json') }, 'Export'),
        h('button', { class: 'btn s', onclick: () => imp.click() }, 'Import'), imp,
        h('button', { class: 'btn s', onclick: () => { const r = document.documentElement; const n = r.dataset.theme === 'light' ? 'dark' : 'light'; r.dataset.theme = n; try { localStorage.setItem('dsp_theme', n); } catch (e) {} } }, 'Theme'),
        def.sample ? h('button', { class: 'btn s', onclick: () => confirmBox('Load the SAMPLE data? This replaces what you have now.', () => { for (const k of Object.keys(S)) delete S[k]; Object.assign(S, def.init(), def.sample()); save(); draw(); toast('Sample data loaded'); }) }, 'Load sample') : null,
        h('button', { class: 'btn s d', onclick: () => confirmBox('Erase all data of this tool from this browser?', () => { for (const k of Object.keys(S)) delete S[k]; Object.assign(S, def.init()); save(); draw(); toast('Cleared'); }) }, 'Reset'))),
      h('div', { class: 'wrap' }, tabs));
    root.replaceChildren(top, main, h('div', { class: 'wrap' }, h('p', { class: 'disc' }, def.disclaimer || 'Your data stays in this browser. Nothing is sent anywhere. Figures are estimates from the numbers you enter; they are not financial, legal or tax advice and no income is promised.')));
    try { const th = localStorage.getItem('dsp_theme'); if (th) document.documentElement.dataset.theme = th; } catch (e) {}
    if (def.sample && def.autoSample !== false && !localStorage.getItem(KEY)) { Object.assign(S, def.sample()); S.__sample = true; save(); }
    show((location.hash || '').slice(1) && def.tabs.some((t) => t.id === location.hash.slice(1)) ? location.hash.slice(1) : active);
    return ctx;
  }
  return { $, $$, h, esc, uid, clamp, num, money, fx, pct, toast, copy, download, csv, modal, confirmBox, bars, line, radar, donut, meter, field, numIn, txtIn, selIn, rangeIn, pills, app, setCur: (c) => { CUR = c; }, palette };
})();
