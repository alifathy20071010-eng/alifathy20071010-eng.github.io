(function () {
  'use strict';

  var root = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var FLIP_MS = 620;

  /* ---------------- language ---------------- */
  var langBtn = document.getElementById('lang');
  var langLabel = langBtn ? langBtn.querySelector('span') : null;

  function applyLang(lang, remember) {
    root.lang = lang;
    root.dir = lang === 'ar' ? 'rtl' : 'ltr';
    document.querySelectorAll('[data-en]').forEach(function (el) {
      var v = el.getAttribute('data-' + lang);
      if (v !== null) el.textContent = v;
    });
    document.querySelectorAll('[data-en-dir]').forEach(function (el) {
      var d = el.getAttribute('data-' + lang + '-dir');
      if (d) el.setAttribute('dir', d);
    });
    if (langLabel) langLabel.textContent = lang === 'ar' ? 'EN' : 'العربية';
    if (langBtn) langBtn.setAttribute('aria-label', lang === 'ar' ? 'Switch to English' : 'التبديل للعربية');
    document.title = lang === 'ar' ? 'علي فتحي — متاجر ليها حركة' : 'Ali Fathy — Stores that move';
    if (remember) { try { localStorage.setItem('af-lang', lang); } catch (e) {} }
    measureRails();
  }

  var saved = null;
  try { saved = localStorage.getItem('af-lang'); } catch (e) {}
  var urlLang = /[?&]lang=(ar|en)/.exec(location.search);
  if (urlLang) applyLang(urlLang[1], false);
  else if (saved === 'ar') applyLang('ar', false);

  if (langBtn) {
    langBtn.addEventListener('click', function () {
      applyLang(root.lang === 'ar' ? 'en' : 'ar', true);
    });
  }

  /* ---------------- rails ---------------- */
  var railsBox = document.getElementById('rails');
  var rails = railsBox ? Array.prototype.slice.call(railsBox.querySelectorAll('.rail')) : [];

  rails.forEach(function (rail) {
    var originals = Array.prototype.slice.call(rail.children);
    originals.forEach(function (card) {
      var copy = card.cloneNode(true);
      copy.setAttribute('aria-hidden', 'true');
      copy.setAttribute('tabindex', '-1');
      rail.appendChild(copy);
    });
    rail.dataset.dir = rail.dataset.rail === 'down' ? 'down' : 'up';
  });

  function measureRails() {
    rails.forEach(function (rail) {
      var kids = rail.children;
      var half = Math.floor(kids.length / 2);
      var gap = parseFloat(getComputedStyle(rail).columnGap || getComputedStyle(rail).gap) || 0;
      var h = 0;
      for (var i = 0; i < half; i++) h += kids[i].offsetHeight + gap;
      rail.dataset.h = h || 1;
    });
  }
  measureRails();
  window.addEventListener('resize', measureRails, { passive: true });
  window.addEventListener('load', measureRails);

  var paused = false;
  if (railsBox) {
    railsBox.addEventListener('pointerenter', function () { paused = true; });
    railsBox.addEventListener('pointerleave', function () { paused = false; });
    railsBox.addEventListener('focusin', function () { paused = true; });
    railsBox.addEventListener('focusout', function () { paused = false; });
  }

  /* ---------------- scroll response ---------------- */
  var sheen = null;
  var panel = document.querySelector('.panel');
  if (panel && !reduce) {
    sheen = document.createElement('div');
    sheen.className = 'sheen';
    sheen.setAttribute('aria-hidden', 'true');
    panel.insertBefore(sheen, panel.querySelector('.rails'));
  }

  var hero = document.querySelector('.hero');
  var tick = document.querySelector('.tick .t');
  var lastY = window.scrollY || 0;
  var vel = 1;
  var offA = 0;
  var offB = 0;
  var visible = true;

  if (railsBox && 'IntersectionObserver' in window) {
    new IntersectionObserver(function (entries) {
      visible = entries[0].isIntersecting;
    }, { rootMargin: '120px' }).observe(railsBox);
  }

  function frame(ts) {
    var prev = frame.last || ts;
    var dt = Math.min((ts - prev) / 1000, 0.05);
    frame.last = ts;

    var y = window.scrollY || 0;
    var dy = y - lastY;
    lastY = y;

    var target = 1 + Math.min(Math.abs(dy) * 0.6, 5);
    vel += (target - vel) * 0.1;
    if (vel < 0.001) vel = 1;

    if (!reduce && visible && !paused) {
      var speed = 12 * vel;
      offA += speed * dt;
      offB += speed * dt;
      rails.forEach(function (rail) {
        var h = parseFloat(rail.dataset.h) || 1;
        var o = rail.dataset.dir === 'down' ? offB : offA;
        var m = o % h;
        rail.style.transform = rail.dataset.dir === 'down'
          ? 'translate3d(0,' + (m - h) + 'px,0)'
          : 'translate3d(0,' + (-m) + 'px,0)';
      });
    }

    if (!reduce) {
      var p = Math.min(y / 900, 1);
      if (hero) hero.style.transform = 'translate3d(0,' + (-y * 0.06).toFixed(2) + 'px,0)';
      if (sheen) sheen.style.transform = 'translate3d(' + (-110 + p * 210).toFixed(1) + '%,0,0)';
      if (tick) tick.style.transform = 'translate3d(' + (-y * 0.08).toFixed(1) + 'px,0)';
    }

    requestAnimationFrame(frame);
  }
  if (!reduce) requestAnimationFrame(frame);

  /* ---------------- headline reveal ---------------- */
  if (!reduce) {
    document.body.classList.add('reveal');
    requestAnimationFrame(function () {
      requestAnimationFrame(function () { document.body.classList.add('ready'); });
    });
  }

  /* ---------------- card flip ---------------- */
  var flipping = null;

  function resetFlips() {
    document.querySelectorAll('.shot.flipping').forEach(function (el) {
      el.classList.remove('flipping');
    });
    flipping = null;
  }

  document.querySelectorAll('[data-flip]').forEach(function (card) {
    card.addEventListener('click', function (e) {
      if (reduce) return;
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      if (e.button !== 0 && e.button !== undefined) return;
      if (flipping) { e.preventDefault(); return; }

      var url = card.href;
      e.preventDefault();
      flipping = card;
      card.classList.add('flipping');

      window.setTimeout(function () {
        var win = window.open(url, '_blank');
        if (win) { try { win.opener = null; } catch (err) {} }
        else { window.location.href = url; }
        window.setTimeout(resetFlips, 900);
      }, FLIP_MS);
    });
  });

  window.addEventListener('focus', function () {
    window.setTimeout(function () {
      if (flipping) resetFlips();
    }, 400);
  });
  window.addEventListener('pageshow', resetFlips);
  document.addEventListener('visibilitychange', function () {
    if (!document.hidden) window.setTimeout(resetFlips, 400);
  });

  /* ---------------- reduced motion ---------------- */
  var mq = window.matchMedia('(prefers-reduced-motion: reduce)');
  if (mq.addEventListener) {
    mq.addEventListener('change', function (e) {
      if (e.matches) {
        document.body.classList.remove('reveal', 'ready');
        rails.forEach(function (r) { r.style.transform = ''; });
        resetFlips();
      }
    });
  }
})();
