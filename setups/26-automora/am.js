/* Automora — site behaviour (no dependencies) */
(function () {
  'use strict';
  var doc = document.documentElement;
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  /* market rocker (PKR / USD) */
  function setMarket(m) {
    doc.setAttribute('data-market', m);
    try { localStorage.setItem('am-market', m); } catch (e) {}
    $$('[data-set-market]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-set-market') === m)); });
  }
  $$('[data-set-market]').forEach(function (b) { b.addEventListener('click', function () { setMarket(b.getAttribute('data-set-market')); }); });
  setMarket(doc.getAttribute('data-market') === 'pk' ? 'pk' : 'us');

  /* header + sticky buy bar */
  var hd = $('.hd'), sticky = $('#sticky'), buy = $('#buy');
  function onScroll() {
    if (hd) hd.classList.toggle('on', scrollY > 6);
    if (sticky && buy) sticky.classList.toggle('on', buy.getBoundingClientRect().bottom < 0);
  }
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  /* reveal on scroll (staggered) */
  var io = 'IntersectionObserver' in window && !reduce ? new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' }) : null;
  $$('.rv').forEach(function (el) {
    var sib = $$(':scope > .rv', el.parentElement);
    el.style.transitionDelay = Math.min(sib.indexOf(el), 5) * 70 + 'ms';
    if (io) io.observe(el); else el.classList.add('in');
  });

  /* Full Rack LEDs light up when seen */
  var leds = $('.plan-leds');
  if (leds) {
    if (reduce || !('IntersectionObserver' in window)) leds.classList.add('go');
    else new IntersectionObserver(function (es, o) { es.forEach(function (e) { if (e.isIntersecting) { leds.classList.add('go'); o.disconnect(); } }); }, { threshold: 0.4 }).observe(leds);
  }

  /* hero rack: modules switch on in sequence; visitors can flip them */
  var lcd = $('#lcd'), t0 = Date.now();
  function stamp() { var s = Math.floor((Date.now() - t0) / 1000); return '00:' + (s < 10 ? '0' : '') + (s % 60); }
  function log(text, cls) {
    if (!lcd) return;
    var li = document.createElement('li'); if (cls) li.className = cls;
    li.innerHTML = '<span>' + stamp() + '</span>'; li.appendChild(document.createTextNode(text));
    lcd.insertBefore(li, lcd.firstChild);
  }
  var EVENTS = {
    'lead-router': 'new lead · scored 5/5 · row added · alert sent',
    'inbox-triage': '14 emails labelled · 4 reply drafts ready',
    'invoice-chaser': '2 overdue invoices · reminder drafts in Gmail'
  };
  function flip(btn, on, quiet) {
    btn.setAttribute('aria-checked', String(on));
    var led = btn.parentElement.querySelector('.led'); if (led) led.classList.toggle('on', on);
    var mod = btn.getAttribute('data-mod').split(' ');
    if (!quiet) log(mod[0] + ' ' + mod[1] + (on ? ' · running' : ' · stopped'), on ? 'ok' : 'off');
    if (on && !quiet) setTimeout(function () { if (btn.getAttribute('aria-checked') === 'true') log(mod[0] + ' ' + EVENTS[mod[1]], 'ok'); }, 1300);
  }
  var tgs = $$('.dmod .tg');
  tgs.forEach(function (b) { b.addEventListener('click', function () { flip(b, b.getAttribute('aria-checked') !== 'true'); }); });
  if (tgs.length) {
    if (reduce) tgs.forEach(function (b) { flip(b, true, true); });
    else tgs.forEach(function (b, i) { setTimeout(function () { flip(b, true); }, 1700 + i * 900); });
  }

  /* catalogue filter (push buttons + department links, across pages) */
  var grid = $('#grid'), pbs = $$('.pbs .pb');
  function filter(f) {
    if (!grid) return;
    pbs.forEach(function (b) { b.classList.toggle('on', b.getAttribute('data-f') === f); });
    $$('.mod', grid).forEach(function (c) {
      var show = f === 'all' || c.getAttribute('data-cat') === f;
      c.classList.toggle('hide', !show);
      if (show && !reduce) { c.classList.remove('in'); requestAnimationFrame(function () { requestAnimationFrame(function () { c.classList.add('in'); }); }); }
    });
  }
  pbs.forEach(function (b) { b.addEventListener('click', function () { filter(b.getAttribute('data-f')); }); });
  $$('a[data-f]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      if (!grid) { try { sessionStorage.setItem('am-f', a.getAttribute('data-f')); } catch (_) {} return; }
      e.preventDefault(); filter(a.getAttribute('data-f')); $('#catalogue').scrollIntoView({ behavior: reduce ? 'auto' : 'smooth' });
    });
  });
  try { var f = sessionStorage.getItem('am-f'); if (f && grid) { sessionStorage.removeItem('am-f'); filter(f); setTimeout(function () { $('#catalogue').scrollIntoView(); }, 60); } } catch (_) {}
})();
