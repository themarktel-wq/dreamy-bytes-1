/* Digi Vault — site behaviour (no dependencies) */
(function () {
  'use strict';
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  /* header + sticky buy bar */
  var hd = $('.hd'), sticky = $('#sticky'), buy = $('#buy');
  function onScroll() { if (hd) hd.classList.toggle('on', scrollY > 6); if (sticky && buy) sticky.classList.toggle('on', buy.getBoundingClientRect().bottom < 0); }
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  /* reveal on scroll (staggered) + highlighter marks */
  var io = 'IntersectionObserver' in window && !reduce ? new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' }) : null;
  $$('.rv').forEach(function (el) {
    var sib = $$(':scope > .rv', el.parentElement);
    el.style.transitionDelay = Math.min(sib.indexOf(el), 5) * 70 + 'ms';
    if (io) io.observe(el); else el.classList.add('in');
  });
  $$('.mk-hi').forEach(function (m) { if (!m.closest('.rv') && !m.closest('.hero')) { if (io) io.observe(m); else m.classList.add('in'); } });

  /* run panels: lines appear one by one; the home demo cycles through agents */
  function play(panel, done) {
    var lis = $$('.run-l li', panel);
    if (reduce) { panel.classList.add('done'); if (done) done(); return; }
    panel.classList.add('play'); panel.classList.remove('done', 'ok');
    lis.forEach(function (li) { li.classList.remove('sh'); });
    lis.forEach(function (li, i) { setTimeout(function () { li.classList.add('sh'); if (i === lis.length - 1) { panel.classList.add('done'); if (done) done(); } }, 350 + i * 650); });
  }
  function render(panel, d) {
    var tile = $('.run-h .tile', panel); tile.style.setProperty('--bg', d.bg); tile.style.setProperty('--fg', d.fg);
    tile.innerHTML = '<svg class="gl" viewBox="0 0 24 24" aria-hidden="true">' + d.glyph + '</svg>';
    $('.run-n', panel).textContent = d.name; $('.run-code', panel).textContent = d.code;
    $('.run-l', panel).innerHTML = d.run.map(function (r) { return '<li class="' + (r[2] ? '' : 'wait') + '"><span class="t">' + esc(r[0]) + '</span><i></i><span>' + esc(r[1]) + '</span></li>'; }).join('');
    $('.run-q', panel).textContent = 'Waiting for your approval';
  }
  var demo = $('#demo');
  if (demo) {
    var runs = JSON.parse(demo.getAttribute('data-runs')), k = 0, timer = null;
    var next = function () { k = (k + 1) % runs.length; render(demo, runs[k]); play(demo, schedule); };
    var schedule = function () { clearTimeout(timer); if (!reduce) timer = setTimeout(function () { if (!document.hidden) next(); else schedule(); }, 5200); };
    $('.run-ok', demo).addEventListener('click', function () { demo.classList.add('ok'); $('.run-q', demo).textContent = 'Approved — sent by you ✓'; clearTimeout(timer); timer = setTimeout(next, 1800); });
    play(demo, schedule);
  }
  $$('.run').forEach(function (panel) {
    if (panel === demo) return;
    var ok = $('.run-ok', panel);
    if (ok) ok.addEventListener('click', function () { panel.classList.add('ok'); $('.run-q', panel).textContent = 'Approved — sent by you ✓'; });
    if (reduce || !('IntersectionObserver' in window)) { panel.classList.add('done'); return; }
    panel.classList.add('play');
    new IntersectionObserver(function (es, o) { es.forEach(function (e) { if (e.isIntersecting) { play(panel); o.disconnect(); } }); }, { threshold: 0.3 }).observe(panel);
  });

  /* product gallery: image / live run */
  $$('[data-gal]').forEach(function (g) {
    var bs = $$('.gal-t button', g), vs = $$('.gal-v', g);
    bs.forEach(function (b) { b.addEventListener('click', function () {
      var i = b.getAttribute('data-i');
      bs.forEach(function (x) { x.classList.toggle('on', x === b); }); vs.forEach(function (v) { v.classList.toggle('on', v.getAttribute('data-v') === i); });
      var r = $('.run', vs[+i]); if (r && !reduce) play(r);
    }); });
  });

  /* roster filter (chips + team links, across pages) */
  var grid = $('#roster-grid'), chips = $$('.chips .chip');
  function filter(t) {
    if (!grid) return;
    chips.forEach(function (c) { c.classList.toggle('on', c.getAttribute('data-team') === t); });
    $$('.ag', grid).forEach(function (a) {
      var show = t === 'all' || a.getAttribute('data-team') === t;
      a.classList.toggle('hide', !show);
      if (show && !reduce) { a.classList.remove('in'); requestAnimationFrame(function () { requestAnimationFrame(function () { a.classList.add('in'); }); }); }
    });
  }
  chips.forEach(function (c) { c.addEventListener('click', function () { filter(c.getAttribute('data-team')); }); });
  $$('a[data-team]:not(.ag)').forEach(function (a) {
    a.addEventListener('click', function (e) {
      if (!grid) { try { sessionStorage.setItem('dv-team', a.getAttribute('data-team')); } catch (_) {} return; }
      e.preventDefault(); filter(a.getAttribute('data-team')); $('#roster').scrollIntoView({ behavior: reduce ? 'auto' : 'smooth' });
    });
  });
  try { var t = sessionStorage.getItem('dv-team'); if (t && grid) { sessionStorage.removeItem('dv-team'); filter(t); setTimeout(function () { $('#roster').scrollIntoView(); }, 60); } } catch (_) {}
})();
