/* AP1: shared behaviour. All content is visible and usable without JS. Scroll is altitude.
   Motion is added only in Full climb and when prefers-reduced-motion is off (.has-motion).
   Quick view (data-view="quick") = same content, no Lenis, no GSAP choreography. */
(function () {
  'use strict';
  var doc = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  var hasGsap = typeof window.gsap !== 'undefined';
  var quick = doc.dataset.view === 'quick';
  var motion = !reduce && hasGsap && !quick;
  if (motion) doc.classList.add('has-motion');
  var SUMMIT = +(document.body.dataset.summit || 10000);
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var fmt = function (n) { return Math.round(n).toLocaleString('en-US'); };
  var pageElev = +(document.body.dataset.pageElev || 0);

  /* ---------- theme: Dawn (light) / Night (dark) ---------- */
  var themeBtns = $$('[data-theme-toggle]');
  function syncTheme() {
    var night = doc.dataset.theme !== 'light';
    themeBtns.forEach(function (b) {
      b.setAttribute('aria-label', night ? 'Switch to Dawn' : 'Switch to Night');
      b.setAttribute('aria-pressed', night ? 'true' : 'false');
    });
    $$('[data-theme-label]').forEach(function (l) { l.textContent = night ? 'Night' : 'Dawn'; });
  }
  syncTheme();
  themeBtns.forEach(function (b) { b.addEventListener('click', function () {
    var next = doc.dataset.theme === 'light' ? 'dark' : 'light';
    doc.dataset.theme = next;
    try { localStorage.setItem('pine-theme', next); } catch (e) {}
    syncTheme();
  }); });

  /* ---------- local sky label ---------- */
  var skyNames = { dawn: 'Dawn', day: 'Day', dusk: 'Dusk', night: 'Night' };
  $$('[data-local-sky]').forEach(function (el) {
    var t = new Date(), hh = ('0' + t.getHours()).slice(-2), mm = ('0' + t.getMinutes()).slice(-2);
    el.textContent = (skyNames[doc.dataset.hour] || 'Now') + ', ' + hh + ':' + mm;
  });

  /* ---------- Full climb / Quick view switch (remembered; quick wipe on flip) ---------- */
  var wipe = $('[data-wipe]');
  function syncView() { $$('[data-view-set]').forEach(function (b) { if (b.closest('.vsw')) b.setAttribute('aria-pressed', b.dataset.viewSet === doc.dataset.view ? 'true' : 'false'); }); }
  syncView();
  function setView(v) {
    try { localStorage.setItem('pine-view', v); sessionStorage.setItem('pine-wipe', '1'); sessionStorage.setItem('pine-pre', '1'); } catch (e) {}
    if (v === doc.dataset.view && !doc.classList.contains('is-preloading')) return;
    var go = function () { location.reload(); };
    if (wipe && !reduce) {
      var l = $('[data-wipe-l]'); if (l) l.textContent = v === 'quick' ? 'Quick view' : 'Full climb';
      doc.classList.remove('is-wiped');
      wipe.classList.add('is-in');
      setTimeout(go, 360);
    } else go();
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-view-set]');
    if (!b) return;
    e.preventDefault();
    if (b.dataset.viewSet === doc.dataset.view && !b.closest('.preload')) return;
    setView(b.dataset.viewSet);
  });

  /* ---------- smooth scroll ---------- */
  var lenis = null;
  if (hasGsap && window.ScrollTrigger) gsap.registerPlugin(ScrollTrigger);
  if ((motion || (quick && hasGsap)) && typeof window.Lenis !== 'undefined') {
    lenis = new window.Lenis({ lerp: 0.12, duration: 1.1, smoothWheel: true });
    window.__lenis = lenis;
    if (window.ScrollTrigger) lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add(function (t) { lenis.raf(t * 1000); });
    gsap.ticker.lagSmoothing(0);
  }
  function headOffset() { var h = $('[data-head]'); return h ? -(h.offsetHeight + 12) : 0; }
  function scrollToEl(el) {
    if (lenis) lenis.scrollTo(el, { offset: headOffset(), duration: 1.4 });
    else el.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a[href^="#"], [data-scroll]');
    if (!a) return;
    var sel = a.getAttribute('data-scroll') || a.getAttribute('href');
    if (!sel || sel === '#') return;
    var el = $(sel);
    if (!el) return;
    e.preventDefault();
    closeMenu();
    scrollToEl(el);
    if (sel === '#main') { el.setAttribute('tabindex', '-1'); el.focus({ preventScroll: true }); }
  });

  /* ---------- header ---------- */
  var head = $('[data-head]'), lastY = 0;
  function onScroll(y) {
    if (!head) return;
    head.classList.toggle('is-solid', y > 40);
    var open = menu && !menu.hidden;
    if (!open && y > 600 && y > lastY + 14) head.classList.add('is-hidden');
    else if (y < lastY - 10 || y < 400) head.classList.remove('is-hidden');
    lastY = y;
  }
  if (lenis) lenis.on('scroll', function (l) { onScroll(l.scroll); });
  else window.addEventListener('scroll', function () { onScroll(window.scrollY); }, { passive: true });
  onScroll(window.scrollY);
  head && head.addEventListener('focusin', function () { head.classList.remove('is-hidden'); });

  /* ---------- menu ---------- */
  var menu = $('#menu'), openBtn = $('[data-menu-open]'), closeBtn = $('[data-menu-close]');
  function openMenu() {
    if (!menu) return;
    menu.hidden = false; openBtn.setAttribute('aria-expanded', 'true');
    if (lenis) lenis.stop();
    closeBtn.focus();
    if (motion) gsap.from($$('.menu-sheet nav li'), { yPercent: 40, opacity: 0, duration: 0.7, stagger: 0.05, ease: 'expo.out' });
  }
  function closeMenu() {
    if (!menu || menu.hidden) return;
    menu.hidden = true; openBtn.setAttribute('aria-expanded', 'false');
    if (lenis) lenis.start();
    openBtn.focus({ preventScroll: true });
  }
  openBtn && openBtn.addEventListener('click', openMenu);
  closeBtn && closeBtn.addEventListener('click', closeMenu);
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') closeMenu();
    if (e.key === 'Tab' && menu && !menu.hidden) { // keep focus inside the open menu
      var f = $$('a, button', menu), first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });
  window.addEventListener('resize', function () { if (window.innerWidth > 980) closeMenu(); });

  /* ---------- placeholders ---------- */
  var toast = $('[data-toast]'), toastT;
  function say(msg) {
    if (!toast) return;
    toast.textContent = msg; toast.classList.add('is-on');
    clearTimeout(toastT); toastT = setTimeout(function () { toast.classList.remove('is-on'); }, 2600);
  }
  $$('[data-noop]').forEach(function (b) {
    b.addEventListener('click', function (e) { e.preventDefault(); say((b.getAttribute('data-noop') || 'This channel') + ' profile link is being updated \u2014 send an SOS anytime.'); });
  });

  /* ---------- clock (IST) ---------- */
  var clocks = $$('[data-clock], [data-clock-only]');
  function tick() {
    var t;
    try { t = new Date().toLocaleTimeString('en-GB', { hour: '2-digit', minute: '2-digit', timeZone: 'Asia/Kolkata' }); } catch (e) { return; }
    clocks.forEach(function (c) { c.textContent = (c.hasAttribute('data-clock') ? 'Lamka \u2194 Pune ' : '') + t + ' IST'; });
  }
  if (clocks.length) { tick(); setInterval(tick, 30000); }

  /* ---------- work index filters ---------- */
  var chips = $$('[data-filter]');
  if (chips.length) {
    var items = $$('.wl-item'), status = $('[data-filter-status]');
    var apply = function (k, push) {
      chips.forEach(function (c) { c.setAttribute('aria-pressed', c.dataset.filter === k ? 'true' : 'false'); });
      var shown = [];
      items.forEach(function (it) { var on = k === 'all' || it.dataset.cat === k; it.hidden = !on; if (on) shown.push(it); });
      if (status) status.textContent = shown.length + ' projects shown';
      if (motion) gsap.fromTo(shown, { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.6, stagger: 0.03, ease: 'expo.out', clearProps: 'all' });
      if (push) history.replaceState(null, '', k === 'all' ? location.pathname : '#' + k);
      if (window.ScrollTrigger) ScrollTrigger.refresh();
    };
    chips.forEach(function (c) { c.addEventListener('click', function () { apply(c.dataset.filter, true); }); });
    var h = location.hash.slice(1);
    if (h && $('[data-filter="' + h + '"]')) apply(h, false);
  }

  /* ---------- quick view filters ---------- */
  var qvFilters = $$('[data-qv-filter]');
  if (qvFilters.length) {
    var qvGroups = $$('[data-qv-group]');
    qvFilters.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var k = btn.dataset.qvFilter;
        qvFilters.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.qvFilter === k ? 'true' : 'false'); });
        qvGroups.forEach(function (g) {
          g.hidden = !(k === 'all' || g.dataset.qvGroup === k);
        });
      });
    });
  }

  /* ---------- demo contact form: validates, shows success, sends nothing ---------- */
  var form = $('[data-demo-form]');
  if (form) {
    var ok = $('[data-form-ok]'), err = $('[data-form-err]');
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var bad = [];
      ['name', 'email', 'message'].forEach(function (n) {
        var f = form.elements[n], v = f.value.trim();
        var invalid = !v || (n === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v));
        f.setAttribute('aria-invalid', invalid ? 'true' : 'false');
        if (invalid) bad.push(f);
      });
      if (bad.length) { err.textContent = 'Please add your name, a valid email and a message.'; bad[0].focus(); return; }
      err.textContent = '';
      $('[data-ok-name]').textContent = form.elements.name.value.trim().split(' ')[0];
      var card = $('[data-form-card]');
      var show = function () {
        form.hidden = true; ok.hidden = false; ok.focus();
        if (motion) gsap.from(ok.children, { y: 20, opacity: 0, duration: 0.8, stagger: 0.08, ease: 'expo.out' });
      };
      if (motion && card) { // flare goes up from the button, bursts, then the beacon answers
        card.style.setProperty('--fh', Math.max(240, card.offsetHeight - 40) + 'px');
        card.classList.remove('is-firing'); void card.offsetWidth; card.classList.add('is-firing');
        setTimeout(show, 1500);
      } else show();
    });
    $('[data-form-reset]').addEventListener('click', function () {
      form.reset(); $$('[aria-invalid]', form).forEach(function (f) { f.removeAttribute('aria-invalid'); });
      ok.hidden = true; form.hidden = false; form.elements.name.focus();
      var card = $('[data-form-card]'); if (card) card.classList.remove('is-firing');
    });
  }

  /* ---------- page transition: ridge veil rises, then navigate ---------- */
  var veilEl = $('[data-veil]');
  document.addEventListener('click', function (e) {
    if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    var a = e.target.closest('a[href]');
    if (!a || a.target === '_blank' || a.hasAttribute('download')) return;
    var url = new URL(a.href, location.href);
    if (url.origin !== location.origin) return;
    if (url.pathname === location.pathname) return;
    if (reduce || quick || !veilEl) return;
    e.preventDefault();
    var name = a.dataset.toName || (a.textContent || '').trim().slice(0, 40);
    var elev = a.dataset.toElev;
    var verb = 'Heading to';
    if (elev !== undefined && elev !== '') verb = +elev > pageElev ? 'Climbing to' : (+elev < pageElev ? 'Descending to' : 'Crossing to');
    $('[data-veil-verb]').textContent = verb;
    $('[data-veil-to]').textContent = name;
    $('[data-veil-elev]').textContent = elev !== undefined && elev !== '' ? fmt(+elev) + ' ft' : '';
    doc.classList.remove('is-arriving');
    doc.classList.add('is-leaving');
    try { sessionStorage.setItem('pine-veil', '1'); } catch (err) {}
    setTimeout(function () { location.href = url.href; }, 640);
  });
  window.addEventListener('pageshow', function (e) { if (e.persisted) doc.classList.remove('is-leaving', 'is-arriving'); });

  /* ---------- precision pointer + fluid dissolving ink trail ---------- */
  var cur = $('[data-cursor-el]'), curDot = $('[data-cursor-dot]'), curView = $('[data-cursor-view]'), canvas = $('[data-cursor-canvas]');
  if (cur && curDot && canvas && motion && fine) {
    doc.classList.add('cursor-on');
    var ctx = canvas.getContext('2d');
    var dpr = Math.min(window.devicePixelRatio || 1, 2);
    var cw = window.innerWidth, ch = window.innerHeight;

    function resizeCanvas() {
      cw = window.innerWidth;
      ch = window.innerHeight;
      canvas.width = Math.round(cw * dpr);
      canvas.height = Math.round(ch * dpr);
      canvas.style.width = cw + 'px';
      canvas.style.height = ch + 'px';
      if (ctx) ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }
    resizeCanvas();
    window.addEventListener('resize', resizeCanvas, { passive: true });

    var trailColor = 'rgba(224, 242, 254, 0.7)';
    function updateTrailColor() {
      var isDark = doc.dataset.theme !== 'light';
      trailColor = isDark ? 'rgba(224, 242, 254, 0.7)' : 'rgba(26, 21, 16, 0.55)';
    }
    updateTrailColor();
    var themeBtn = $('[data-theme-toggle]');
    if (themeBtn) themeBtn.addEventListener('click', function () { setTimeout(updateTrailColor, 50); });

    var dotX = gsap.quickTo(curDot, 'x', { duration: 0.05, ease: 'power3' });
    var dotY = gsap.quickTo(curDot, 'y', { duration: 0.05, ease: 'power3' });
    var viewX = curView ? gsap.quickTo(curView, 'x', { duration: 0.2, ease: 'power3' }) : null;
    var viewY = curView ? gsap.quickTo(curView, 'y', { duration: 0.2, ease: 'power3' }) : null;
    var curInit = false;

    var points = [];
    var MAX_LIFETIME = 240; // milliseconds before a point fully dissolves
    var rafId = null;

    function clearCanvasNow() {
      if (!ctx) return;
      ctx.save();
      ctx.setTransform(1, 0, 0, 1, 0, 0);
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      ctx.restore();
    }

    function renderLoop() {
      var now = performance.now();

      // Prune expired points
      while (points.length && (now - points[0].t > MAX_LIFETIME)) {
        points.shift();
      }

      // Always clear the backing store cleanly
      clearCanvasNow();

      var len = points.length;
      if (len >= 2) {
        for (var i = 0; i < len - 1; i++) {
          var p0 = points[i];
          var p1 = points[i + 1];
          var pNext = (i < len - 2) ? points[i + 2] : p1;

          var mid1X = (p0.x + p1.x) * 0.5;
          var mid1Y = (p0.y + p1.y) * 0.5;
          var mid2X = (p1.x + pNext.x) * 0.5;
          var mid2Y = (p1.y + pNext.y) * 0.5;

          // Normalized age: 1 = newest (head), 0 = oldest (tail tip)
          var age = (now - p1.t) / MAX_LIFETIME;
          var life = Math.max(0, Math.min(1, 1 - age));
          var alpha = Math.pow(life, 1.3);
          var strokeW = 0.8 + life * 2.8;

          ctx.beginPath();
          ctx.moveTo(mid1X, mid1Y);
          ctx.quadraticCurveTo(p1.x, p1.y, mid2X, mid2Y);
          ctx.strokeStyle = trailColor;
          ctx.lineWidth = strokeW;
          ctx.lineCap = 'round';
          ctx.lineJoin = 'round';
          ctx.globalAlpha = alpha;
          ctx.stroke();
        }
      }

      // Continue animating while any points still have life
      if (points.length > 0) {
        rafId = requestAnimationFrame(renderLoop);
      } else {
        clearCanvasNow();
        rafId = null;
      }
    }

    function ensureLoop() {
      if (!rafId) {
        rafId = requestAnimationFrame(renderLoop);
      }
    }

    window.addEventListener('pointermove', function (e) {
      var mx = e.clientX, my = e.clientY;
      if (!curInit) {
        gsap.set([curDot, curView].filter(Boolean), { x: mx, y: my });
        curInit = true;
      }
      dotX(mx); dotY(my);
      if (viewX) { viewX(mx); viewY(my); }

      cur.classList.remove('is-out');
      cur.classList.add('is-active');

      points.push({ x: mx, y: my, t: performance.now() });
      if (points.length > 25) points.shift();
      ensureLoop();
    }, { passive: true });

    function purgeAll() {
      points = [];
      if (rafId) {
        cancelAnimationFrame(rafId);
        rafId = null;
      }
      clearCanvasNow();
    }

    document.addEventListener('pointerleave', function () {
      cur.classList.add('is-out');
      purgeAll();
    });

    window.addEventListener('blur', purgeAll);
    window.addEventListener('pageshow', purgeAll);

    document.addEventListener('pointerdown', function () {
      cur.classList.add('is-down');
    });
    document.addEventListener('pointerup', function () {
      cur.classList.remove('is-down');
    });

    document.addEventListener('pointerover', function (e) {
      var isView = !!(e.target.closest && e.target.closest('[data-cursor="view"]'));
      var isClickable = !!(e.target.closest && e.target.closest('a, button, .btn, [role="button"], [data-magnetic], .vsw-b, .theme-btn, .rchip, .alti-tick, .alti-bar, .alti-track, [tabindex="0"]'));
      cur.classList.toggle('is-view', isView);
      cur.classList.toggle('is-hover', isClickable && !isView);
    });
  }
  var peek = $('[data-peek]'), rowsPeek = $$('.wl-row[data-peek-src]');
  if (peek && motion && fine && rowsPeek.length) {
    var pimg = $('[data-peek-img]');
    var px = gsap.quickTo(peek, 'x', { duration: 0.6, ease: 'power3' }), py = gsap.quickTo(peek, 'y', { duration: 0.6, ease: 'power3' });
    window.addEventListener('pointermove', function (e) { px(e.clientX + 28); py(e.clientY - 120); }, { passive: true });
    rowsPeek.forEach(function (r) {
      r.addEventListener('pointerenter', function () { pimg.src = r.dataset.peekSrc; gsap.to(peek, { opacity: 1, scale: 1, rotate: -2, duration: 0.45, ease: 'expo.out' }); });
      r.addEventListener('pointerleave', function () { gsap.to(peek, { opacity: 0, scale: 0.85, rotate: 0, duration: 0.3, ease: 'power3.out' }); });
    });
  }

  /* ---------- trail map hover (works without motion too) ---------- */
  var tmPeek = $('[data-tm-peek]');
  $$('[data-wp-link]').forEach(function (l) {
    var wp = $('[data-wp="' + l.dataset.wpLink + '"]');
    var on = function () {
      if (wp) wp.classList.add('is-on');
      if (tmPeek) { $('[data-tm-img]').src = l.dataset.peekSrc; $('[data-tm-cap]').textContent = l.querySelector('.tl-t').textContent + ' · ' + l.querySelector('.tl-e').textContent; tmPeek.classList.add('is-on'); }
    };
    var off = function () { if (wp) wp.classList.remove('is-on'); if (tmPeek) tmPeek.classList.remove('is-on'); };
    l.addEventListener('pointerenter', on); l.addEventListener('focus', on);
    l.addEventListener('pointerleave', off); l.addEventListener('blur', off);
  });

  /* ---------- altimeter: scroll is altitude (feet). Ticks per section = in-page nav. ---------- */
  var alti = $('[data-alti]');
  if (alti && !quick) {
    var anchors = $$('[data-elev][data-camp]').filter(function (el) { return !alti.contains(el); });
    var tickList = $('[data-alti-ticks]'), markList = $('[data-alti-marks]'), fill = $('[data-alti-fill]');
    var rNum = $('[data-alti-num]'), rCamp = $('[data-alti-camp]'), rTemp = $('[data-alti-temp]'), rAir = $('[data-alti-air]'), heroAlt = $('[data-hero-alt]');
    var marksDef = (alti.dataset.marks || '').split(';').map(function (m) { var a = m.split('|'); return { e: +a[0], name: a[1] }; }).filter(function (m) { return m.name; });
    var pts = [], maxS = 1, lastLow = -1, raf = 0, ticks = [];
    var scrollY = function () { return window.scrollY || doc.scrollTop || 0; };
    var altAt = function (y) {
      if (!pts.length) return 0;
      if (y <= pts[0].y) return pts[0].e;
      for (var i = 0; i < pts.length - 1; i++) {
        var a = pts[i], b = pts[i + 1];
        if (y <= b.y) return a.e + (b.e - a.e) * ((y - a.y) / Math.max(1, b.y - a.y));
      }
      return pts[pts.length - 1].e;
    };
    var yFor = function (e) { // inverse: first scroll position where the route passes elevation e
      for (var i = 0; i < pts.length - 1; i++) {
        var a = pts[i], b = pts[i + 1], lo = Math.min(a.e, b.e), hi = Math.max(a.e, b.e);
        if (e >= lo && e <= hi && a.e !== b.e) return a.y + (b.y - a.y) * ((e - a.e) / (b.e - a.e));
        if (a.e === e) return a.y;
      }
      var last = pts[pts.length - 1];
      return last && last.e === e ? last.y : null;
    };
    var goTo = function (y) {
      if (lenis) lenis.scrollTo(y, { duration: 1.6 });
      else window.scrollTo({ top: y, behavior: reduce ? 'auto' : 'smooth' });
    };
    var measure = function () {
      var vh = window.innerHeight, sy = scrollY();
      maxS = Math.max(1, doc.scrollHeight - vh);
      pts = anchors.filter(function (el) { return el.getClientRects().length; }).map(function (el) {
        var top = el.getBoundingClientRect().top + sy;
        return { el: el, y: Math.min(Math.max(top - vh * 0.35, 0), maxS), e: +el.dataset.elev, name: el.dataset.camp };
      });
      if (!pts.length) return;
      pts[0].y = 0; pts[pts.length - 1].y = maxS;
      for (var i = 1; i < pts.length; i++) if (pts[i].y <= pts[i - 1].y) pts[i].y = Math.min(maxS, pts[i - 1].y + 1);
      if (!ticks.length && tickList) {
        // Enforce minimum vertical separation between waypoint ticks to prevent any overlapping elements
        var validPts = [];
        pts.forEach(function (p) {
          var tooClose = validPts.some(function (v) {
            return Math.abs(v.y - p.y) / maxS * 360 < 22;
          });
          if (!tooClose) validPts.push(p);
        });

        validPts.forEach(function (p) {
          var li = document.createElement('li'), b = document.createElement('button');
          b.type = 'button'; b.className = 'alti-tick';
          b.setAttribute('aria-label', p.name + ', ' + fmt(p.e) + ' ft');
          b.setAttribute('title', p.name + ' · ' + fmt(p.e) + ' ft');
          b.innerHTML = '<i></i>';
          b.addEventListener('click', function (e) { e.stopPropagation(); goTo(p.y); });
          li.style.top = (p.y / maxS * 100) + '%';
          li.appendChild(b); tickList.appendChild(li);
          ticks.push({ el: li, btn: b, y: p.y });
        });
      }
      ticks.forEach(function (t) { t.el.style.top = (t.y / maxS * 100) + '%'; });
      if (markList) {
        markList.innerHTML = '';
        marksDef.forEach(function (m) {
          var y = yFor(m.e);
          if (y === null) return;
          var li = document.createElement('li'), sp = document.createElement('span');
          sp.textContent = m.name + ' \u00b7 ' + fmt(m.e) + ' ft';
          li.appendChild(sp); li.style.top = (y / maxS * 100) + '%'; markList.appendChild(li);
        });
      }
    };
    var elHi = $('.atmos-hi'), elJungle = $('.atmos-jungle'), elLo = $('.atmos-lo'), elFog = $('.atmos-fog'), elTopo = $('.topo-field');
    var update = function () {
      raf = 0;
      var y = scrollY(), e = Math.max(0, altAt(y)), idx = 0;
      for (var i = 0; i < pts.length; i++) if (y + 2 >= pts[i].y) idx = i;
      var txt = fmt(e);
      if (rNum) rNum.textContent = txt;
      if (heroAlt) heroAlt.textContent = txt;
      if (rCamp && pts[idx]) rCamp.textContent = pts[idx].name;
      if (rTemp) rTemp.textContent = Math.round(31 - 2 * e / 1000) + '\u00b0C';
      if (rAir) rAir.textContent = Math.round(100 * Math.exp(-e / 27500)) + '%';
      var ratio = Math.min(y / maxS, 1);
      if (fill) fill.style.height = (ratio * 100) + '%';
      var thumb = $('[data-alti-thumb]', alti);
      if (thumb) thumb.style.top = (ratio * 100) + '%';
      ticks.forEach(function (t) { t.btn.classList.toggle('is-active', Math.abs(t.y - y) < maxS * 0.08); });

      var low = Math.min(1, Math.max(0, 1 - e / SUMMIT));
      var high = 1 - low;
      var jungle = Math.sin(low * Math.PI);
      if (Math.abs(low - lastLow) > 0.008) {
        lastLow = low;
        if (elHi) elHi.style.opacity = (high * 0.95).toFixed(3);
        if (elJungle) elJungle.style.opacity = (jungle * 0.85).toFixed(3);
        if (elLo) elLo.style.opacity = (low * 0.85).toFixed(3);
        if (elFog) elFog.style.opacity = ((low * 0.65 + jungle * 0.35) * 0.85).toFixed(3);
        if (elTopo) elTopo.style.opacity = (0.28 + low * 0.42).toFixed(3);
      }
    };
    var queue = function () { if (!raf) raf = requestAnimationFrame(update); };

    /* Ultra-fluid 1:1 altitude scrubber */
    var altiBar = $('[data-alti-bar]', alti);
    if (altiBar) {
      var isDragging = false;
      var hasMoved = false;
      var startY = 0;
      var getScrollFromEvent = function (e) {
        var r = altiBar.getBoundingClientRect();
        var ratio = Math.max(0, Math.min(1, (e.clientY - r.top) / r.height));
        return ratio * maxS;
      };

      altiBar.addEventListener('pointerdown', function (e) {
        if (e.target.closest('.alti-tick')) return;
        e.preventDefault();
        isDragging = true;
        hasMoved = false;
        startY = e.clientY;
        alti.classList.add('is-dragging');
        document.body.style.userSelect = 'none';
        document.body.style.cursor = 'grabbing';
        try { altiBar.setPointerCapture(e.pointerId); } catch (err) {}

        if (lenis) lenis.stop();
        var targetY = getScrollFromEvent(e);
        window.scrollTo(0, targetY);
        update();
      });

      altiBar.addEventListener('pointermove', function (e) {
        if (!isDragging) return;
        if (Math.abs(e.clientY - startY) > 2) hasMoved = true;
        e.preventDefault();
        var targetY = getScrollFromEvent(e);
        window.scrollTo(0, targetY);
        update();
      });

      var endDrag = function (e) {
        if (!isDragging) return;
        isDragging = false;
        alti.classList.remove('is-dragging');
        document.body.style.userSelect = '';
        document.body.style.cursor = '';
        try { altiBar.releasePointerCapture(e.pointerId); } catch (err) {}

        if (lenis) lenis.start();

        if (!hasMoved) {
          var clickY = getScrollFromEvent(e);
          goTo(clickY);
        }
      };
      altiBar.addEventListener('pointerup', endDrag);
      altiBar.addEventListener('pointercancel', endDrag);
    }

    measure(); update(); alti.classList.add('is-on');
    window.addEventListener('scroll', queue, { passive: true });
    window.addEventListener('resize', function () { measure(); queue(); });
    window.addEventListener('load', function () { measure(); queue(); });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { measure(); queue(); });
    if (window.ScrollTrigger) ScrollTrigger.addEventListener('refresh', function () { measure(); queue(); });
  }

  function initQuickV2Motion() {
    var qv = $('.qv2');
    if (qv) {
      /* 1. Hero entrance (starts just as wipe clears) */
      var hTl = gsap.timeline({ delay: 0.22, defaults: { ease: 'power3.out' } });
      hTl.from($$('.qv2-echo-main', qv), { y: 48, opacity: 0, duration: 0.9, stagger: 0.1 })
         .fromTo($$('.qv2-echo-out', qv), { y: 0, opacity: 0 }, { y: function (i, el) {
           return el.classList.contains('_1') ? 10 : el.classList.contains('_2') ? 20 : el.classList.contains('_3') ? 30 : 40;
         }, opacity: function (i, el) {
           return el.classList.contains('_3') ? 0.65 : el.classList.contains('_4') ? 0.48 : 1;
         }, duration: 0.85, stagger: 0.03 }, '-=0.6')
         .from($('.qv2-hero-sub', qv), { y: 22, opacity: 0, duration: 0.75 }, '-=0.5')
         .from($('.qv2-portrait-wrap', qv), { scale: 0.82, opacity: 0, duration: 0.95 }, '-=0.55');

      /* Ambient float on portrait cutout */
      var cutout = $('.qv2-cutout-bg', qv), portrait = $('.qv2-portrait', qv);
      if (cutout) gsap.to(cutout, { y: -8, rotation: 3, duration: 3.6, yoyo: true, repeat: -1, ease: 'sine.inOut' });

      /* 2. Hero Follow Scroll (a-113): 4 outlined echo layers scrub up & scale as you scroll */
      var qHero = $('.qv2-hero', qv);
      if (qHero && window.ScrollTrigger) {
        var echoLayers = [
          { cls: '._1', fromY: 10, toY: -14, fromS: 0.96, toS: 0.94 },
          { cls: '._2', fromY: 20, toY: -28, fromS: 0.92, toS: 0.88 },
          { cls: '._3', fromY: 30, toY: -42, fromS: 0.88, toS: 0.82 },
          { cls: '._4', fromY: 40, toY: -56, fromS: 0.84, toS: 0.76 }
        ];
        echoLayers.forEach(function (l) {
          var els = $$('.qv2-echo-out' + l.cls, qHero);
          if (!els.length) return;
          gsap.fromTo(els,
            { y: l.fromY, scale: l.fromS },
            { y: l.toY, scale: l.toS, ease: 'none', immediateRender: false, scrollTrigger: { trigger: qHero, start: 'top top', end: 'bottom top', scrub: 0.3 } }
          );
        });
        if (portrait) gsap.fromTo(portrait, { y: 0 }, { y: -18, ease: 'none', scrollTrigger: { trigger: qHero, start: 'top top', end: 'bottom top', scrub: 0.35 } });
      }

      /* 3. About Me: Fade In & Scale On Scroll (a-13: opacity 0, scale 0.8 -> 1, 1.0s, delay 0.1s) */
      $$('.qv2-about-h, .qv2-about-copy', qv).forEach(function (el) {
        gsap.fromTo(el, { opacity: 0, scale: 0.8 }, {
          opacity: 1, scale: 1, duration: 1.0, delay: 0.1, ease: 'power2.out',
          scrollTrigger: { trigger: el, start: 'top 88%', once: true }
        });
      });

      /* 4. Section heads (a-172: opacity 0 -> 1, 0.7s, delay 0.1s) */
      $$('.qv2-sec-head, .qv2-cta .wrap', qv).forEach(function (el) {
        gsap.fromTo(el, { opacity: 0, y: 24 }, {
          opacity: 1, y: 0, duration: 0.7, delay: 0.1, ease: 'power2.out',
          scrollTrigger: { trigger: el, start: 'top 88%', once: true }
        });
      });

      /* 5. Featured 2x2 cards stagger */
      var projCards = $$('.qv2-proj', qv);
      if (projCards.length) {
        gsap.from(projCards, {
          opacity: 0, y: 36, scale: 0.95, duration: 0.85, stagger: 0.12, ease: 'power3.out',
          scrollTrigger: { trigger: '.qv2-proj-grid', start: 'top 86%', once: true }
        });
      }

      /* 6. Bento cards stagger + media scroll-in (a-161) + continuous parallax (a-162) */
      var bCards = $$('.qv2-bcard', qv);
      if (bCards.length) {
        gsap.from(bCards, {
          opacity: 0, y: 28, duration: 0.75, stagger: 0.08, ease: 'power2.out',
          scrollTrigger: { trigger: '.qv2-bento', start: 'top 86%', once: true }
        });
      }
      $$('.qv2-bcard--media', qv).forEach(function (wrap) {
        var img = $('img', wrap);
        if (!img) return;
        gsap.fromTo(img, { opacity: 0, scale: 1.1 }, {
          opacity: 1, scale: 1, duration: 1.2, ease: 'power2.out',
          scrollTrigger: { trigger: wrap, start: 'top 90%', once: true }
        });
        gsap.fromTo(img, { yPercent: 0 }, {
          yPercent: -16, ease: 'none',
          scrollTrigger: { trigger: wrap, start: 'top bottom', end: 'bottom top', scrub: true }
        });
      });

      /* 7. Smooth Accordion open/close */
      $$('.qv2-acc', qv).forEach(function (det) {
        var sum = $('summary', det), body = $('.qv2-acc-body', det);
        if (!sum || !body) return;
        sum.addEventListener('click', function (e) {
          e.preventDefault();
          if (det.open) {
            gsap.to(body, {
              height: 0, opacity: 0, paddingBottom: 0, duration: 0.32, ease: 'power2.inOut',
              onComplete: function () { det.open = false; gsap.set(body, { clearProps: 'all' }); }
            });
          } else {
            det.open = true;
            var h = body.scrollHeight;
            gsap.fromTo(body,
              { height: 0, opacity: 0, paddingBottom: 0, overflow: 'hidden' },
              { height: h, opacity: 1, paddingBottom: 20, duration: 0.38, ease: 'power2.out', onComplete: function () { gsap.set(body, { clearProps: 'all' }); } }
            );
          }
        });
      });
    }

    /* Inner pages in Quick View: clean fade-up reveals */
    $$('.phero-in, .fr, .pc, .stage, .camp-card, .ct, .logbook').forEach(function (el) {
      gsap.from(el, { y: 24, opacity: 0, duration: 0.75, ease: 'power2.out', scrollTrigger: { trigger: el, start: 'top 90%', once: true } });
    });

    window.addEventListener('load', function () { if (window.ScrollTrigger) ScrollTrigger.refresh(); });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { if (window.ScrollTrigger) ScrollTrigger.refresh(); });
  }

  if (!motion) {
    doc.classList.remove('is-preloading');
    if (quick && hasGsap) initQuickV2Motion();
    return;
  }

  /* ---------- magnetic buttons ---------- */
  if (fine) $$('[data-magnetic]').forEach(function (b) {
    var mx = gsap.quickTo(b, 'x', { duration: 0.5, ease: 'power3' }), my = gsap.quickTo(b, 'y', { duration: 0.5, ease: 'power3' });
    b.addEventListener('pointermove', function (e) { var r = b.getBoundingClientRect(); mx((e.clientX - r.left - r.width / 2) * 0.28); my((e.clientY - r.top - r.height / 2) * 0.35); });
    b.addEventListener('pointerleave', function () { mx(0); my(0); });
  });

  /* ---------- summit preloader: count 0 -> summit, settle, then the descent begins ---------- */
  var hero = $('.hero');
  var mw = $('[data-mountain-world]');
  function heroIntro(delay) {
    var tl = gsap.timeline({ defaults: { ease: 'expo.out' }, delay: delay });
    if (mw) {
      tl.from($$('[data-ridge]', mw), { yPercent: 22, duration: 2.4, stagger: { each: 0.09, from: 'end' } }, 0)
        .from($$('[data-sun]', mw), { y: 140, opacity: 0, duration: 2.6 }, 0.1)
        .from($$('.stars', mw), { opacity: 0, duration: 2 }, 0.3);
    }
    if (hero) {
      tl.from('.hero-title .line > span', { yPercent: 108, duration: 1.4, stagger: 0.12 }, 0.35)
        .from('.hero-meta, .hero-lede, .hero-actions, .descend, .hero-spot', { opacity: 0, y: 16, duration: 1.1, stagger: 0.07 }, 0.9);
    }
  }
  var pre = $('[data-preload]');
  if (pre && doc.classList.contains('is-preloading')) {
    if (lenis) lenis.stop();
    var pn = $('[data-pre-num]'), pa = $('[data-pre-air]'), po = { v: 0 };
    var done = function () {
      try { sessionStorage.setItem('pine-pre', '1'); } catch (e) {}
      pre.classList.add('is-done');
      setTimeout(function () { doc.classList.remove('is-preloading'); if (lenis) lenis.start(); }, 800);
      heroIntro(0.15);
    };
    gsap.to(po, { v: SUMMIT, duration: 1.9, ease: 'power2.inOut', onUpdate: function () {
      pn.textContent = fmt(po.v);
      pa.textContent = Math.round(31 - 2 * po.v / 1000) + '\u00b0C \u00b7 air ' + Math.round(100 * Math.exp(-po.v / 27500)) + '%';
    }, onComplete: function () { gsap.delayedCall(0.45, done); } });
    gsap.from('.pre-name', { opacity: 0, y: 20, duration: 1.2, ease: 'expo.out' });
  } else {
    doc.classList.remove('is-preloading');
    heroIntro(doc.classList.contains('is-arriving') ? 0.5 : 0.1);
  }
  if (mw) {
    gsap.to(mw.querySelectorAll('[data-mist="1"]'), { x: -140, duration: 24, ease: 'sine.inOut', yoyo: true, repeat: -1 });
    gsap.to(mw.querySelectorAll('[data-mist="3"]'), { x: 160, duration: 30, ease: 'sine.inOut', yoyo: true, repeat: -1 });

    var mwRange = $('[data-mw-range]', mw);
    var ridges = $$('[data-ridge]', mw);
    var sun = $('[data-sun]', mw);
    var starsEl = $('.stars', mw);

    // 1. Mountain differential scroll parallax (as climber descends from summit)
    if (window.ScrollTrigger) {
      var scrollTarget = $('#main') || document.body;
      ridges.forEach(function (r) {
        var depth = parseFloat(r.dataset.depth) || 0.5;
        // Near ridges (depth 1.0) shift up faster than far ridges (depth 0.2)
        gsap.to(r, {
          y: -170 * depth,
          ease: 'none',
          scrollTrigger: {
            trigger: scrollTarget,
            start: 'top top',
            end: 'bottom bottom',
            scrub: 0.5,
            invalidateOnRefresh: true
          }
        });
      });

      if (sun) {
        gsap.to(sun, {
          y: 95,
          opacity: 0.18,
          ease: 'none',
          scrollTrigger: {
            trigger: scrollTarget,
            start: 'top top',
            end: 'bottom bottom',
            scrub: 0.6
          }
        });
      }

      if (starsEl) {
        gsap.to(starsEl, {
          y: -45,
          opacity: 0.08,
          ease: 'none',
          scrollTrigger: {
            trigger: scrollTarget,
            start: 'top top',
            end: '40% top',
            scrub: 0.5
          }
        });
      }

      // Hero exit depth float
      if (hero) {
        var heroST = { trigger: hero, start: 'top top', end: 'bottom top', scrub: 0.4 };
        gsap.to('.hero-spot', { yPercent: 40, opacity: 0, ease: 'none', scrollTrigger: heroST });
        gsap.to('.hero-top', { yPercent: -42, opacity: 0, ease: 'none', scrollTrigger: heroST });
        gsap.to('.hero-foot', { y: 35, opacity: 0, ease: 'none', scrollTrigger: heroST });
      }
    }

    // 2. Interactive 3D Cursor Gyro Parallax (desktop pointer)
    // Lateral differential shifts on X for individual ridges + subtle Y tilt on container
    if (fine) {
      var ridgeXSetters = ridges.map(function (r) {
        var depth = parseFloat(r.dataset.depth) || 0.5;
        return {
          setX: gsap.quickTo(r, 'x', { duration: 1.0, ease: 'power2.out' }),
          amp: depth * 55
        };
      });
      var sunX = sun ? gsap.quickTo(sun, 'x', { duration: 1.4, ease: 'power2.out' }) : null;
      var starsX = starsEl ? gsap.quickTo(starsEl, 'x', { duration: 1.6, ease: 'power2.out' }) : null;
      var rangeY = mwRange ? gsap.quickTo(mwRange, 'y', { duration: 1.2, ease: 'power2.out' }) : null;

      window.addEventListener('pointermove', function (e) {
        var nx = (e.clientX / window.innerWidth) - 0.5;
        var ny = (e.clientY / window.innerHeight) - 0.5;

        ridgeXSetters.forEach(function (item) {
          item.setX(-nx * item.amp);
        });
        if (sunX) sunX(nx * 22);
        if (starsX) starsX(-nx * 12);
        if (rangeY) rangeY(-ny * 16);
      }, { passive: true });
    }
  }
  /* inner page heroes */
  $$('main .phero, main .darkroom, main .lost-sec, main .mhero, main section.contact').forEach(function (h) {
    var d = doc.classList.contains('is-arriving') ? 0.45 : 0.05;
    gsap.from($$('.line > span', h), { yPercent: 108, duration: 1.3, ease: 'expo.out', stagger: 0.1, delay: d });
    gsap.from($$('.phero-k, .phero-sub, .dr-text, .hero-actions, .ah-lead, .ah-sub, .ct-lead, .ct-links, .form-card, .compass, .descend', h), { opacity: 0, y: 18, duration: 1, ease: 'expo.out', stagger: 0.07, delay: d + 0.3 });
    gsap.from($$('[data-ridge]', h), { yPercent: 18, duration: 2, ease: 'expo.out', stagger: { each: 0.08, from: 'end' }, delay: d });
  });
  var ch = $('.chero');
  if (ch) {
    var d2 = doc.classList.contains('is-arriving') ? 0.45 : 0.05;
    gsap.from('.chero-title .line > span', { yPercent: 108, duration: 1.3, ease: 'expo.out', delay: d2 });
    gsap.from('.chero .status, .chero-tag, .grade-chip, .facts > div, .crumbs', { opacity: 0, y: 16, duration: 1, ease: 'expo.out', stagger: 0.05, delay: d2 + 0.25 });
  }

  /* ---------- marquee ---------- */
  var mq = $('[data-marquee]');
  if (mq) {
    var set = mq.children[0];
    var loop = gsap.to(mq, { x: function () { return -set.offsetWidth; }, duration: 38, ease: 'none', repeat: -1, invalidateOnRefresh: true });
    if (lenis) lenis.on('scroll', function (l) { loop.timeScale(1 + Math.min(Math.abs(l.velocity) / 10, 4)); });
  }

  if (!window.ScrollTrigger) return;

  /* ---------- image reveals: the frame opens like fog lifting; the image settles ---------- */
  $$('[data-reveal]').forEach(function (box) {
    var inner = box.querySelector('.pc-img, .gi-box, .browser, .phone') || box.firstElementChild;
    gsap.fromTo(box, { clipPath: 'inset(14% 8% 14% 8% round 20px)' }, { clipPath: 'inset(0% 0% 0% 0% round 0px)', duration: 1.5, ease: 'expo.out', clearProps: 'clipPath',
      scrollTrigger: { trigger: box, start: 'top 90%', once: true } });
    if (inner && inner.hasAttribute('data-parallax')) gsap.fromTo(inner, { opacity: 0.3 }, { opacity: 1, duration: 1.6, ease: 'expo.out', clearProps: 'opacity', scrollTrigger: { trigger: box, start: 'top 90%', once: true } });
    else if (inner) gsap.fromTo(inner, { scale: 1.18, opacity: 0.4 }, { scale: 1, opacity: 1, duration: 1.8, ease: 'expo.out', clearProps: 'transform,opacity',
      scrollTrigger: { trigger: box, start: 'top 90%', once: true } });
  });
  /* ---------- tactile card & showcase image parallax ---------- */
  var parallaxMedia = $$('[data-parallax], .fs-frame img, .cc-media img, .bf-visual img, .bdc-visual img, .cdb-media img, .pc-img img');
  parallaxMedia.forEach(function (el) {
    var img = el.tagName === 'IMG' ? el : el.querySelector('img');
    var wrap = el.closest('.fs-frame, .cc-media, .bf-visual, .bdc-visual, .cdb-media, .pc-img, .fr-media, [data-parallax]') || el.parentNode;
    if (!wrap || !img) return;

    wrap.style.overflow = 'hidden';
    gsap.fromTo(img, 
      { yPercent: -12 }, 
      { 
        yPercent: 12, 
        ease: 'none', 
        scrollTrigger: { 
          trigger: wrap, 
          start: 'top bottom', 
          end: 'bottom top', 
          scrub: 0.5 
        } 
      }
    );
  });

  /* ---------- manifesto pillars staggered depth ---------- */
  var pillars = $$('.pillars-grid .pillar-card');
  if (pillars.length === 3 && window.innerWidth > 880) {
    gsap.to(pillars[0], { y: -16, ease: 'none', scrollTrigger: { trigger: '.pillars-grid', start: 'top bottom', end: 'bottom top', scrub: 0.5 } });
    gsap.to(pillars[1], { y: -36, ease: 'none', scrollTrigger: { trigger: '.pillars-grid', start: 'top bottom', end: 'bottom top', scrub: 0.5 } });
    gsap.to(pillars[2], { y: -58, ease: 'none', scrollTrigger: { trigger: '.pillars-grid', start: 'top bottom', end: 'bottom top', scrub: 0.5 } });
  }

  /* ---------- secondary floating showcase card float ---------- */
  var subFrame = $('.fs-frame--sub');
  if (subFrame) {
    gsap.to(subFrame, { y: -45, ease: 'none', scrollTrigger: { trigger: '.flagship-spotlight', start: 'top bottom', end: 'bottom top', scrub: 0.6 } });
  }

  /* ---------- number tickers ---------- */
  $$('[data-count]').forEach(function (el) {
    var end = parseFloat(el.dataset.count), o = { v: 0 };
    el.textContent = '0';
    ScrollTrigger.create({ trigger: el, start: 'top 92%', once: true, onEnter: function () {
      gsap.to(o, { v: end, duration: 1.8, ease: 'power3.out', onUpdate: function () { el.textContent = fmt(o.v); } });
    } });
  });

  /* ---------- word reveal ---------- */
  $$('[data-words]').forEach(function (el) {
    var words = el.textContent.trim().split(/\s+/);
    el.setAttribute('aria-label', el.textContent.trim());
    el.innerHTML = words.map(function (w) { return '<span class="w" aria-hidden="true">' + w.replace(/</g, '&lt;') + '</span>'; }).join(' ');
    gsap.fromTo($$('.w', el), { opacity: 0.12 }, { opacity: 1, stagger: 0.08, ease: 'none', scrollTrigger: { trigger: el, start: 'top 80%', end: 'bottom 45%', scrub: true } });
  });

  /* ---------- horizontal galleries (pinned on desktop, native scroll elsewhere) ---------- */
  var mm = gsap.matchMedia();
  mm.add('(min-width: 981px)', function () {
    $$('[data-hs]').forEach(function (hs) {
      var vp = $('[data-hs-viewport]', hs), track = $('[data-hs-track]', hs);
      var dist = function () { return Math.max(0, track.scrollWidth - window.innerWidth); };
      if (dist() < 40) return;
      doc.classList.add('hs-pin');
      vp.setAttribute('tabindex', '-1');
      gsap.to(track, { x: function () { return -dist(); }, ease: 'none',
        scrollTrigger: { trigger: hs, start: 'top top+=' + (head ? head.offsetHeight - 20 : 60), end: function () { return '+=' + dist(); }, pin: true, scrub: 0.6, invalidateOnRefresh: true, anticipatePin: 1 } });
      return function () { doc.classList.remove('hs-pin'); vp.setAttribute('tabindex', '0'); };
    });
  });

  /* ---------- stacked camps: earlier cards recede ---------- */
  var sps = $$('.sp');
  sps.forEach(function (sp, i) {
    var next = sps[i + 1];
    if (!next) return;
    gsap.to($('[data-sp]', sp), { scale: 0.94, opacity: 0.55, ease: 'none', scrollTrigger: { trigger: next, start: 'top bottom', end: 'top top+=120', scrub: true } });
  });

  /* ---------- trail draws as you descend ---------- */
  var trail = $('[data-trail]');
  if (trail) {
    var L = trail.getTotalLength();
    trail.style.strokeDasharray = '6 7';
    var mask = trail.cloneNode(); mask.removeAttribute('data-trail'); mask.setAttribute('class', 'trail-cover');
    mask.style.cssText = 'fill:none;stroke:var(--bg-2);stroke-width:5;vector-effect:non-scaling-stroke;stroke-dasharray:' + L + ' ' + L + ';stroke-dashoffset:0';
    trail.parentNode.insertBefore(mask, trail.nextSibling);
    gsap.to(mask, { strokeDashoffset: -L, ease: 'none', scrollTrigger: { trigger: '.tm', start: 'top 70%', end: 'bottom 70%', scrub: true } });
    gsap.from('.wp', { scale: 0, transformOrigin: 'center', duration: 0.6, stagger: 0.04, ease: 'back.out(2)', scrollTrigger: { trigger: '.tm', start: 'top 70%', once: true } });
  }

  /* ---------- contour + profile draw ---------- */
  $$('[data-draw-path]').forEach(function (p) {
    var L = p.getTotalLength(); p.style.strokeDasharray = L; p.style.strokeDashoffset = L;
    gsap.to(p, { strokeDashoffset: 0, duration: 2.4, ease: 'power2.inOut', scrollTrigger: { trigger: p.closest('.profile') || p, start: 'top 85%', once: true },
      onComplete: function () { p.style.strokeDasharray = ''; p.style.strokeDashoffset = ''; } });
  });
  $$('.pf-dots circle').forEach(function (c, i) {
    gsap.from(c, { scale: 0, transformOrigin: 'center', duration: 0.6, ease: 'back.out(2)', delay: 0.4 + i * 0.35, scrollTrigger: { trigger: c.closest('.profile'), start: 'top 85%', once: true } });
  });
  $$('.stage, .fr-body, .pc-meta, .hs-meta, .pouch, .ap, .proc li, .dg li, .log, .camp-card, .logbook').forEach(function (el) {
    gsap.from(el, { y: 28, opacity: 0, duration: 1.1, ease: 'expo.out', scrollTrigger: { trigger: el, start: 'top 92%', once: true } });
  });

  /* ---------- topo field: draws in, then morphs and thickens as you descend ---------- */
  var topoPaths = $$('.topo-field path[data-morph]');
  if (topoPaths.length) {
    topoPaths.forEach(function (p, i) {
      var L = p.getTotalLength(); p.style.strokeDasharray = L; p.style.strokeDashoffset = L;
      gsap.to(p, { strokeDashoffset: 0, duration: 2.2, delay: 0.2 + i * 0.05, ease: 'power2.inOut', onComplete: function () { p.style.strokeDasharray = ''; p.style.strokeDashoffset = ''; } });
    });
    gsap.to(topoPaths, { attr: { d: function (i, el) { return el.getAttribute('data-morph'); } }, ease: 'none',
      scrollTrigger: { trigger: document.body, start: 'top top', end: 'bottom bottom', scrub: 1.2 } });
  }

  /* ---------- Me: switchback trail draws itself; a marker climbs along it ---------- */
  var sbPath = $('[data-sb-path]'), sbSvg = $('[data-switchback]'), sbMark = $('[data-sb-marker]'), climbIn = $('.climb-in');
  if (sbPath && sbSvg && climbIn) {
    /* the stroke is non-scaling, so dash lengths live in screen px: measure the path on screen */
    var sbL = sbPath.getTotalLength(), vb = sbSvg.viewBox.baseVal, sbScr = 1;
    var measure = function () {
      var r = sbSvg.getBoundingClientRect(), sx = r.width / vb.width, sy = r.height / vb.height, tot = 0, prev = null;
      for (var k = 0; k <= 160; k++) {
        var q = sbPath.getPointAtLength(sbL * k / 160), c = { x: q.x * sx, y: q.y * sy };
        if (prev) tot += Math.hypot(c.x - prev.x, c.y - prev.y);
        prev = c;
      }
      sbScr = tot + 4;
      sbPath.style.strokeDasharray = sbScr + ' ' + sbScr;
    };
    measure();
    var place = function (prog) {
      sbPath.style.strokeDashoffset = sbScr * (1 - prog);
      if (!sbMark) return;
      var pt = sbPath.getPointAtLength(sbL * prog), r = sbSvg.getBoundingClientRect(), base = climbIn.getBoundingClientRect();
      gsap.set(sbMark, { x: r.left - base.left + pt.x / vb.width * r.width, y: r.top - base.top + pt.y / vb.height * r.height });
    };
    ScrollTrigger.create({ trigger: climbIn, start: 'top 55%', end: 'bottom 55%', onUpdate: function (st) { place(st.progress); }, onRefresh: function (st) { measure(); place(st.progress); } });
    place(0);
  }

  /* ---------- case route ---------- */
  var routeLinks = $$('[data-route]');
  routeLinks.forEach(function (l) {
    var sec = document.getElementById(l.dataset.route);
    if (!sec) return;
    ScrollTrigger.create({ trigger: sec, start: 'top 45%', end: 'bottom 45%',
      onToggle: function (s) { if (s.isActive) routeLinks.forEach(function (o) { o.classList.toggle('is-active', o === l); }); } });
  });

  /* ---------- darkroom timecode ---------- */
  var tc = $('[data-timecode]');
  if (tc) { var t0 = Date.now(); setInterval(function () { var s = (Date.now() - t0) / 1000, p = function (n) { return ('0' + Math.floor(n)).slice(-2); }; tc.textContent = p(s / 3600) + ':' + p(s / 60 % 60) + ':' + p(s % 60) + ':' + p(s * 24 % 24); }, 1000 / 24); }

  window.addEventListener('load', function () { ScrollTrigger.refresh(); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { ScrollTrigger.refresh(); });
})();
