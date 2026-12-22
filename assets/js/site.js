/* Ali Fathy — portfolio: language, motion, scroll */
(function () {
  'use strict';
  var root = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- language ---------- */
  var btn = document.getElementById('lang');
  function applyLang(l) {
    root.lang = l;
    root.dir = l === 'ar' ? 'rtl' : 'ltr';
    var t = root.getAttribute('data-title-' + l);
    if (t) document.title = t;
    var d = root.getAttribute('data-desc-' + l);
    var md = document.querySelector('meta[name="description"]');
    if (d && md) md.setAttribute('content', d);
    if (btn) {
      btn.textContent = l === 'ar' ? 'English' : 'العربية';
      btn.setAttribute('aria-label', l === 'ar' ? 'Switch to English' : 'التبديل إلى العربية');
    }
  }
  var saved = null;
  try { saved = localStorage.getItem('af-lang'); } catch (e) {}
  var q = location.search;
  if (/[?&]lang=ar\b/.test(q)) saved = 'ar';
  if (/[?&]lang=en\b/.test(q)) saved = 'en';
  if (saved === 'ar' || saved === 'en') applyLang(saved);
  if (btn) btn.addEventListener('click', function () {
    var next = root.lang === 'ar' ? 'en' : 'ar';
    applyLang(next);
    try { localStorage.setItem('af-lang', next); } catch (e) {}
  });

  /* ---------- header + progress ---------- */
  var header = document.querySelector('.site-header');
  var bar = document.getElementById('progress');
  function onScroll() {
    var y = window.pageYOffset || root.scrollTop;
    if (header) header.classList.toggle('scrolled', y > 30);
    if (bar) {
      var h = document.body.scrollHeight - window.innerHeight;
      bar.style.width = (h > 0 ? Math.min(100, (y / h) * 100) : 0) + '%';
    }
    parallax();
  }

  /* ---------- reveal ---------- */
  var items = [].slice.call(document.querySelectorAll('.reveal, .reveal-s'));
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -12% 0px', threshold: 0.08 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  /* ---------- parallax ---------- */
  var px = [].slice.call(document.querySelectorAll('[data-parallax]'));
  function parallax() {
    if (reduce || !px.length) return;
    var vh = window.innerHeight;
    px.forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (r.bottom < -200 || r.top > vh + 200) return;
      var speed = parseFloat(el.getAttribute('data-parallax')) || 0.05;
      var mid = r.top + r.height / 2 - vh / 2;
      el.style.transform = 'translate3d(0,' + (-mid * speed).toFixed(2) + 'px,0)';
    });
  }

  /* ---------- hero pointer glow (desktop only) ---------- */
  var hero = document.querySelector('.hero-glow');
  if (hero && window.matchMedia('(pointer:fine)').matches && !reduce) {
    var raf = null;
    window.addEventListener('pointermove', function (e) {
      if (raf) return;
      raf = requestAnimationFrame(function () {
        raf = null;
        var x = (e.clientX / window.innerWidth - 0.5) * 26;
        var y = (e.clientY / window.innerHeight - 0.5) * 22;
        hero.style.transform = 'translate3d(' + x + 'px,' + y + 'px,0)';
      });
    }, { passive: true });
  }

  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  onScroll();

  /* ---------- year ---------- */
  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
})();
