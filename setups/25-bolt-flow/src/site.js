/* Bolt Flow — site behaviour (no dependencies) */
(function () {
  'use strict';
  var INDEX = /*INDEX*/[];
  var doc = document.documentElement;
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  /* ---------- market (PKR / USD) ---------- */
  function market() { return doc.getAttribute('data-market') === 'pk' ? 'pk' : 'us'; }
  function setMarket(m) {
    doc.setAttribute('data-market', m);
    try { localStorage.setItem('bf-market', m); } catch (e) {}
    $$('[data-set-market]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-set-market') === m)); });
    document.dispatchEvent(new CustomEvent('bf:market'));
  }
  $$('[data-set-market]').forEach(function (b) { b.addEventListener('click', function () { setMarket(b.getAttribute('data-set-market')); }); });
  setMarket(market());

  /* ---------- header ---------- */
  var hd = $('.hd');
  var sticky = $('#sticky'), buy = $('#buy');
  function onScroll() {
    var y = window.scrollY;
    if (hd) hd.classList.toggle('on', y > 6);
    if (sticky && buy) sticky.classList.toggle('on', buy.getBoundingClientRect().bottom < 0);
  }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  var burger = $('.burger');
  if (burger) burger.addEventListener('click', function () {
    var open = !doc.classList.contains('menu-open');
    doc.classList.toggle('menu-open', open);
    burger.setAttribute('aria-expanded', String(open));
    document.body.style.overflow = open ? 'hidden' : '';
  });
  $$('.drawer a').forEach(function (a) { a.addEventListener('click', function () { doc.classList.remove('menu-open'); document.body.style.overflow = ''; }); });

  /* ---------- reveal on scroll ---------- */
  var io = 'IntersectionObserver' in window && !reduce ? new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' }) : null;
  $$('.rv').forEach(function (el) {
    var sib = $$(':scope > .rv', el.parentElement);
    el.style.transitionDelay = Math.min(sib.indexOf(el), 5) * 70 + 'ms';
    if (io) io.observe(el); else el.classList.add('in');
  });

  /* ---------- spotlight follows the pointer ---------- */
  if (!reduce && window.matchMedia('(hover:hover)').matches) {
    document.addEventListener('pointermove', function (e) {
      var t = e.target.closest && e.target.closest('.spot');
      if (!t) return;
      var r = t.getBoundingClientRect();
      t.style.setProperty('--x', (e.clientX - r.left) + 'px');
      t.style.setProperty('--y', (e.clientY - r.top) + 'px');
    }, { passive: true });
  }

  /* ---------- hero console log ---------- */
  var clog = $('#clog');
  if (clog && !reduce) {
    var lines = JSON.parse(clog.getAttribute('data-log')), k = 0, sec = 1;
    var pad = function (n) { return (n < 10 ? '0' : '') + n; };
    setInterval(function () {
      if (document.hidden) return;
      k = (k + 1) % lines.length; sec += 2 + (k % 3);
      var li = document.createElement('li');
      li.innerHTML = '<span class="t">00:' + pad(Math.floor(sec / 60) % 60) + ':' + pad(sec % 60) + '</span><span class="s"></span><b></b>';
      li.children[1].textContent = lines[k][0]; li.children[2].textContent = lines[k][1];
      clog.insertBefore(li, clog.firstChild);
      while (clog.children.length > 4) clog.removeChild(clog.lastChild);
    }, 2600);
  }

  /* ---------- featured carousel ---------- */
  var car = $('#car');
  $$('[data-car]').forEach(function (b) {
    b.addEventListener('click', function () {
      if (!car) return;
      var card = car.firstElementChild, step = card ? card.getBoundingClientRect().width + 18 : 300;
      car.scrollBy({ left: step * Number(b.getAttribute('data-car')), behavior: reduce ? 'auto' : 'smooth' });
    });
  });

  /* ---------- SaaS tabs ---------- */
  var tabs = $$('.saas-tabs [role="tab"]');
  function showTab(i) {
    tabs.forEach(function (t, j) { t.setAttribute('aria-selected', String(i === j)); t.tabIndex = i === j ? 0 : -1; });
    $$('.pane').forEach(function (p, j) { p.classList.toggle('on', i === j); });
  }
  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () { showTab(i); });
    if (window.matchMedia('(hover:hover)').matches) t.addEventListener('mouseenter', function () { showTab(i); });
    t.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); var n = (i + (e.key === 'ArrowDown' ? 1 : -1) + tabs.length) % tabs.length; showTab(n); tabs[n].focus(); }
    });
  });

  /* ---------- shop: filter / search / sort ---------- */
  var grid = $('#grid');
  if (grid && $('#toolbar')) {
    var cards = $$('.card', grid), state = { cat: 'all', bill: 'all', q: '', sort: 'feat' };
    var params = new URLSearchParams(location.search);
    if (params.get('cat')) state.cat = params.get('cat');
    if (params.get('q')) state.q = params.get('q').toLowerCase();
    var q = $('#q'), sortSel = $('#sort');
    if (q && state.q) q.value = state.q;
    function apply(animate) {
      var n = 0;
      var sorted = cards.slice().sort(function (a, b) {
        var m = market(), pa = Number(a.getAttribute('data-' + m)), pb = Number(b.getAttribute('data-' + m));
        if (state.sort === 'low') return pa - pb;
        if (state.sort === 'high') return pb - pa;
        if (state.sort === 'az') return a.getAttribute('data-name').localeCompare(b.getAttribute('data-name'));
        return Number(a.getAttribute('data-i')) - Number(b.getAttribute('data-i'));
      });
      sorted.forEach(function (c) {
        var hay = c.getAttribute('data-name') + ' ' + c.textContent.toLowerCase();
        var show = (state.cat === 'all' || c.getAttribute('data-cat') === state.cat) && (state.bill === 'all' || c.getAttribute('data-bill') === state.bill) && (!state.q || hay.indexOf(state.q) > -1);
        c.hidden = !show; grid.appendChild(c);
        if (show) { n++; if (animate && !reduce) { c.classList.remove('show'); void c.offsetWidth; c.classList.add('show'); c.style.animationDelay = Math.min(n, 12) * 25 + 'ms'; } }
      });
      $('#count').textContent = n;
      $('#empty').hidden = n > 0;
      $$('.chips .chip').forEach(function (b) { b.classList.toggle('on', b.getAttribute('data-cat') === state.cat); });
      $$('.seg [data-bill]').forEach(function (b) { b.classList.toggle('on', b.getAttribute('data-bill') === state.bill); });
      var u = new URL(location.href);
      state.cat === 'all' ? u.searchParams.delete('cat') : u.searchParams.set('cat', state.cat);
      state.q ? u.searchParams.set('q', state.q) : u.searchParams.delete('q');
      history.replaceState(null, '', u.pathname + u.search);
    }
    $$('.chips .chip').forEach(function (b) { b.addEventListener('click', function () { state.cat = b.getAttribute('data-cat'); apply(true); }); });
    $$('.seg [data-bill]').forEach(function (b) { b.addEventListener('click', function () { state.bill = b.getAttribute('data-bill'); apply(true); }); });
    if (q) q.addEventListener('input', function () { state.q = q.value.trim().toLowerCase(); apply(false); });
    if (sortSel) sortSel.addEventListener('change', function () { state.sort = sortSel.value; apply(true); });
    document.addEventListener('bf:market', function () { if (state.sort === 'low' || state.sort === 'high') apply(false); });
    $('#clear').addEventListener('click', function () { state = { cat: 'all', bill: 'all', q: '', sort: state.sort }; if (q) q.value = ''; apply(true); });
    apply(false);
  }

  /* ---------- search palette ( / or ⌘K ) ---------- */
  var sx = $('#sx'), sq = $('#sx-q'), list = $('#sx-list'), sel = 0, results = [];
  var root = (function () { var s = $('script[src*="assets/site.js"]'); return s ? s.getAttribute('src').replace('assets/site.js', '') : ''; })();
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function render() {
    var v = sq.value.trim().toLowerCase(), words = v.split(/\s+/).filter(Boolean);
    results = INDEX.filter(function (p) { return words.every(function (w) { return p.k.indexOf(w) > -1; }); }).slice(0, v ? 12 : 8);
    sel = 0;
    if (!results.length) { list.innerHTML = '<li class="none">No products match “' + esc(v) + '”.</li>'; return; }
    var m = market();
    list.innerHTML = results.map(function (p, i) {
      return '<li role="option"' + (i === 0 ? ' class="on" aria-selected="true"' : '') + '><a href="' + root + 'products/' + p.s + '.html"><b><span class="c">' + esc(p.c) + '</span>' + esc(p.n) + '</b><small>' + esc(p.t) + '</small><span>' + esc(m === 'pk' ? p.pk : p.us) + '</span></a></li>';
    }).join('');
  }
  function move(d) {
    var items = $$('li[role="option"]', list); if (!items.length) return;
    items[sel].classList.remove('on'); items[sel].removeAttribute('aria-selected');
    sel = (sel + d + items.length) % items.length;
    items[sel].classList.add('on'); items[sel].setAttribute('aria-selected', 'true'); items[sel].scrollIntoView({ block: 'nearest' });
  }
  var lastFocus = null;
  function openSearch() { if (!sx) return; lastFocus = document.activeElement; sx.hidden = false; document.body.style.overflow = 'hidden'; sq.value = ''; render(); setTimeout(function () { sq.focus(); }, 10); }
  function closeSearch() { if (!sx || sx.hidden) return; sx.hidden = true; document.body.style.overflow = ''; if (lastFocus) lastFocus.focus(); }
  $$('[data-open-search]').forEach(function (b) { b.addEventListener('click', openSearch); });
  $$('[data-close-search]').forEach(function (b) { b.addEventListener('click', closeSearch); });
  if (sq) {
    sq.addEventListener('input', render);
    sq.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') { e.preventDefault(); move(1); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); move(-1); }
      else if (e.key === 'Enter') { var a = $('li.on a', list); if (a) location.href = a.href; }
    });
  }
  document.addEventListener('keydown', function (e) {
    var tag = (e.target.tagName || '').toLowerCase(), typing = tag === 'input' || tag === 'textarea' || tag === 'select' || e.target.isContentEditable;
    if ((e.key === '/' && !typing) || ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k')) { e.preventDefault(); openSearch(); }
    if (e.key === 'Escape') { closeSearch(); if (doc.classList.contains('menu-open') && burger) burger.click(); }
  });
})();
