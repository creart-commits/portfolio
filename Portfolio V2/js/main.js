/* Portfolio V2 — Lenis + GSAP + ScrollTrigger (az-warsaw.webflow.io IX2 parity) */
(function () {
  'use strict';
  var doc = document.documentElement;
  var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  /* ---------- Theme Toggle (Dark / Light) ---------- */
  var themeBtn = $('[data-theme-toggle]');
  function syncTheme() {
    var light = doc.dataset.theme === 'light';
    if (themeBtn) {
      themeBtn.setAttribute('aria-pressed', light ? 'true' : 'false');
      themeBtn.textContent = light ? 'Light' : 'Dark';
    }
  }
  syncTheme();
  if (themeBtn) {
    themeBtn.addEventListener('click', function () {
      var next = doc.dataset.theme === 'light' ? 'dark' : 'light';
      doc.dataset.theme = next;
      try { localStorage.setItem('v2-theme', next); } catch (e) {}
      syncTheme();
    });
  }

  /* ---------- Lenis + ScrollTrigger ---------- */
  var lenis = null;
  var hasGsap = typeof window.gsap !== 'undefined';
  if (hasGsap && window.ScrollTrigger) gsap.registerPlugin(ScrollTrigger);
  if (hasGsap && typeof window.Lenis !== 'undefined') {
    lenis = new window.Lenis({ lerp: 0.12, duration: 1.1, smoothWheel: true });
    if (window.ScrollTrigger) lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add(function (t) { lenis.raf(t * 1000); });
    gsap.ticker.lagSmoothing(0);
  }

  var head = $('[data-head]'), lastY = 0;
  function onScroll(y) {
    if (!head) return;
    if (y > 420 && y > lastY + 14) head.classList.add('is-hidden');
    else if (y < lastY - 10 || y < 280) head.classList.remove('is-hidden');
    lastY = y;
  }
  if (lenis) lenis.on('scroll', function (l) { onScroll(l.scroll); });
  else window.addEventListener('scroll', function () { onScroll(window.scrollY); }, { passive: true });

  /* ---------- Mobile Burger (Modular Navbar -> OPEN/CLOSE) ---------- */
  var burger = $('[data-burger]'), drawer = $('[data-drawer]');
  if (burger && drawer) {
    var open = false;
    var toggleDrawer = function (force) {
      open = typeof force === 'boolean' ? force : !open;
      drawer.hidden = !open;
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
      if (lenis) { if (open) lenis.stop(); else lenis.start(); }
      if (!hasGsap) return;
      var top = $('.v2-mline._t', burger), mid = $('.v2-mline._m', burger), bot = $('.v2-mline._b', burger);
      if (open) {
        gsap.to(top, { y: 7, duration: 0.25, ease: 'power2.out' });
        gsap.to(bot, { y: -7, duration: 0.25, ease: 'power2.out' });
        gsap.to(mid, { opacity: 0, duration: 0.15, delay: 0.15 });
        gsap.to(top, { rotation: -45, duration: 0.3, delay: 0.22, ease: 'power2.out' });
        gsap.to(bot, { rotation: 45, duration: 0.3, delay: 0.22, ease: 'power2.out' });
        gsap.from($$('a', drawer), { y: 20, opacity: 0, duration: 0.45, stagger: 0.05, ease: 'power3.out' });
      } else {
        gsap.to([top, bot], { rotation: 0, duration: 0.22, ease: 'power2.out' });
        gsap.to(mid, { opacity: 1, duration: 0.15, delay: 0.18 });
        gsap.to([top, bot], { y: 0, duration: 0.25, delay: 0.18, ease: 'power2.out' });
      }
    };
    burger.addEventListener('click', function () { toggleDrawer(); });
    $$('a', drawer).forEach(function (a) { a.addEventListener('click', function () { toggleDrawer(false); }); });
    window.addEventListener('resize', function () { if (window.innerWidth > 780 && open) toggleDrawer(false); });
  }

  /* ---------- Work Page Category Filter ---------- */
  var filterBtns = $$('[data-filter]');
  var filterCards = $$('[data-cat]');
  if (filterBtns.length && filterCards.length) {
    filterBtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var k = btn.dataset.filter;
        filterBtns.forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
        var shown = [];
        filterCards.forEach(function (c) {
          var on = k === 'all' || c.dataset.cat === k;
          c.hidden = !on;
          if (on) shown.push(c);
        });
        if (hasGsap && shown.length) {
          gsap.fromTo(shown, { opacity: 0, y: 24, scale: 0.96 }, { opacity: 1, y: 0, scale: 1, duration: 0.55, stagger: 0.06, ease: 'power3.out', clearProps: 'transform' });
        }
        if (window.ScrollTrigger) ScrollTrigger.refresh();
      });
    });
  }

  /* ---------- Contact Form ---------- */
  var form = $('[data-contact-form]'), formOk = $('[data-form-ok]');
  if (form && formOk) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      form.hidden = true;
      formOk.hidden = false;
      if (hasGsap) gsap.from(formOk, { opacity: 0, y: 18, duration: 0.5, ease: 'power2.out' });
    });
    var resetBtn = $('[data-form-reset]');
    if (resetBtn) {
      resetBtn.addEventListener('click', function () {
        form.reset();
        formOk.hidden = true;
        form.hidden = false;
      });
    }
  }

  /* ---------- Live IST Clock ---------- */
  var clockEl = $('[data-ist-clock]');
  if (clockEl) {
    var tick = function () {
      var t = new Date().toLocaleTimeString('en-IN', { timeZone: 'Asia/Kolkata', hour: '2-digit', minute: '2-digit', hour12: false });
      clockEl.textContent = 'Lamka / Pune · ' + t + ' IST';
    };
    tick();
    setInterval(tick, 15000);
  }

  if (!hasGsap) return;

  /* ---------- 1. Home Hero Entrance & 4-Layer Follow Scroll ---------- */
  var hero = $('.v2-hero');
  if (hero) {
    var hTl = gsap.timeline({ delay: 0.08, defaults: { ease: 'power3.out' } });
    hTl.from($$('.v2-echo-main', hero), { y: 48, opacity: 0, duration: 0.9, stagger: 0.1 })
       .fromTo($$('.v2-echo-out', hero), { y: 0, opacity: 0 }, {
         y: function (i, el) {
           return el.classList.contains('_1') ? 10 : el.classList.contains('_2') ? 20 : el.classList.contains('_3') ? 30 : 40;
         },
         opacity: function (i, el) {
           return el.classList.contains('_3') ? 0.65 : el.classList.contains('_4') ? 0.48 : 1;
         },
         duration: 0.85, stagger: 0.03
       }, '-=0.6')
       .from('.v2-hero-sub, .v2-hero-actions', { y: 22, opacity: 0, duration: 0.75, stagger: 0.08 }, '-=0.5')
       .from('.v2-portrait-wrap', { scale: 0.82, opacity: 0, duration: 0.95 }, '-=0.55');

    [
      { cls: '._1', fromY: 10, toY: -14, fromS: 0.96, toS: 0.94 },
      { cls: '._2', fromY: 20, toY: -28, fromS: 0.92, toS: 0.88 },
      { cls: '._3', fromY: 30, toY: -42, fromS: 0.88, toS: 0.82 },
      { cls: '._4', fromY: 40, toY: -56, fromS: 0.84, toS: 0.76 }
    ].forEach(function (l) {
      var els = $$('.v2-echo-out' + l.cls, hero);
      if (!els.length) return;
      gsap.fromTo(els, { y: l.fromY, scale: l.fromS }, {
        y: l.toY, scale: l.toS, ease: 'none', immediateRender: false,
        scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom top', scrub: 0.3 }
      });
    });
    var pBox = $('.v2-portrait', hero);
    if (pBox) {
      gsap.fromTo(pBox, { y: 0 }, { y: -18, ease: 'none', scrollTrigger: { trigger: hero, start: 'top top', end: 'bottom top', scrub: 0.35 } });
    }

    /* Apple-level fluid cursor reaction on Hero Title & 4-Layer Echo Stack */
    var heroTitle = $('.v2-hero-title', hero);
    if (heroTitle && fine) {
      var mains = $$('.v2-echo-main', heroTitle);
      var l1 = $$('.v2-echo-out._1', heroTitle);
      var l2 = $$('.v2-echo-out._2', heroTitle);
      var l3 = $$('.v2-echo-out._3', heroTitle);
      var l4 = $$('.v2-echo-out._4', heroTitle);

      var tRx = gsap.quickTo(heroTitle, 'rotationX', { duration: 0.75, ease: 'power3.out' });
      var tRy = gsap.quickTo(heroTitle, 'rotationY', { duration: 0.75, ease: 'power3.out' });

      var makeLayerQuick = function (els, dur) {
        return els.map(function (el) {
          return {
            x: gsap.quickTo(el, 'x', { duration: dur, ease: 'power3.out' }),
            y: gsap.quickTo(el, 'y', { duration: dur, ease: 'power3.out' })
          };
        });
      };
      var qMain = makeLayerQuick(mains, 0.55);
      var q1 = makeLayerQuick(l1, 0.72);
      var q2 = makeLayerQuick(l2, 0.86);
      var q3 = makeLayerQuick(l3, 1.0);
      var q4 = makeLayerQuick(l4, 1.15);

      var driveLayers = function (arr, xVal, yVal) {
        for (var i = 0; i < arr.length; i++) {
          arr[i].x(xVal);
          if (yVal !== null) arr[i].y(yVal);
        }
      };

      hero.addEventListener('pointermove', function (e) {
        var r = heroTitle.getBoundingClientRect();
        var cx = r.left + r.width / 2;
        var cy = r.top + r.height / 2;
        var nx = Math.max(-1.4, Math.min(1.4, (e.clientX - cx) / Math.max(r.width * 0.65, 180)));
        var ny = Math.max(-1.4, Math.min(1.4, (e.clientY - cy) / Math.max(r.height * 0.9, 140)));

        tRx(-ny * 4.5);
        tRy(nx * 5.5);
        driveLayers(qMain, nx * 10, ny * 6);
        driveLayers(q1, nx * 18, null);
        driveLayers(q2, nx * 26, null);
        driveLayers(q3, nx * 35, null);
        driveLayers(q4, nx * 44, null);
      });

      hero.addEventListener('pointerleave', function () {
        tRx(0); tRy(0);
        driveLayers(qMain, 0, 0);
        driveLayers(q1, 0, null);
        driveLayers(q2, 0, null);
        driveLayers(q3, 0, null);
        driveLayers(q4, 0, null);
      });

      $$('.v2-echo-line', heroTitle).forEach(function (line) {
        line.addEventListener('pointerenter', function () {
          gsap.to(line, { scale: 1.022, duration: 0.45, ease: 'power3.out' });
        });
        line.addEventListener('pointerleave', function () {
          gsap.to(line, { scale: 1, duration: 0.55, ease: 'power3.out' });
        });
      });
    }
  }

  /* Magnetic pill buttons */
  if (fine) {
    $$('.mod-btn').forEach(function (btn) {
      var mx = gsap.quickTo(btn, 'x', { duration: 0.45, ease: 'power3.out' });
      var my = gsap.quickTo(btn, 'y', { duration: 0.45, ease: 'power3.out' });
      btn.addEventListener('pointermove', function (e) {
        var r = btn.getBoundingClientRect();
        mx((e.clientX - r.left - r.width / 2) * 0.22);
        my((e.clientY - r.top - r.height / 2) * 0.28);
      });
      btn.addEventListener('pointerleave', function () { mx(0); my(0); });
    });
  }

  /* Ambient cutout float (Home & About) */
  $$('.v2-cutout-bg').forEach(function (c) {
    gsap.to(c, { y: -8, rotation: 3, duration: 3.6, yoyo: true, repeat: -1, ease: 'sine.inOut' });
  });

  /* ---------- 2. Inner Page Load Stagger (Work / About / Case / Contact) ---------- */
  var loadEls = $$('[data-load]');
  if (loadEls.length) {
    gsap.from(loadEls, { y: 32, opacity: 0, duration: 0.85, stagger: 0.1, delay: 0.08, ease: 'power3.out' });
  }

  /* ---------- 3. Fade In & Scale On Scroll (a-13: 0.8 -> 1.0) ---------- */
  $$('.v2-about-h, .v2-about-copy, .v2-pillar, .v2-client-chip, .v2-who-lead p').forEach(function (el) {
    gsap.fromTo(el, { opacity: 0, scale: 0.86 }, {
      opacity: 1, scale: 1, duration: 0.95, delay: 0.08, ease: 'power2.out',
      scrollTrigger: { trigger: el, start: 'top 88%', once: true }
    });
  });

  /* Vibrant Asymmetric Bento + Ribbon Feature Card */
  $$('.v2-vib').forEach(function (card, idx) {
    gsap.fromTo(card, { opacity: 0, y: 32, scale: 0.96 }, {
      opacity: 1, y: 0, scale: 1, duration: 0.85, delay: idx * 0.1, ease: 'power3.out',
      scrollTrigger: { trigger: card, start: 'top 88%', once: true }
    });
  });
  var ribSvg = $('.v2-rib-svg');
  if (ribSvg) {
    gsap.to(ribSvg, { y: -10, rotation: 2.5, duration: 3.4, yoyo: true, repeat: -1, ease: 'sine.inOut' });
  }
  var badge404 = $('.v2-404-badge');
  if (badge404) {
    gsap.from(badge404, { scale: 0.6, rotation: -12, opacity: 0, duration: 0.9, ease: 'back.out(1.7)' });
    gsap.to(badge404, { y: -8, duration: 2.8, yoyo: true, repeat: -1, ease: 'sine.inOut', delay: 0.9 });
  }

  /* ---------- 4. Section Heads & Case Stages (a-172) ---------- */
  $$('.v2-sec-head, .v2-stage, .v2-career-row, .v2-gshot').forEach(function (el) {
    gsap.fromTo(el, { opacity: 0, y: 24 }, {
      opacity: 1, y: 0, duration: 0.75, delay: 0.08, ease: 'power2.out',
      scrollTrigger: { trigger: el, start: 'top 88%', once: true }
    });
  });

  /* ---------- 5. Portfolio Grid Cards Stagger ---------- */
  $$('.v2-proj-grid').forEach(function (grid) {
    var cards = $$('.v2-proj', grid);
    if (!cards.length) return;
    gsap.from(cards, {
      opacity: 0, y: 36, scale: 0.95, duration: 0.85, stagger: 0.1, ease: 'power3.out',
      scrollTrigger: { trigger: grid, start: 'top 86%', once: true }
    });
  });

  /* ---------- 6. Bento Grid + Parallax Media (a-161 + a-162) ---------- */
  var bCards = $$('.v2-bcard');
  if (bCards.length) {
    gsap.from(bCards, {
      opacity: 0, y: 28, duration: 0.75, stagger: 0.08, ease: 'power2.out',
      scrollTrigger: { trigger: '.v2-bento', start: 'top 86%', once: true }
    });
  }
  $$('.v2-bcard--media').forEach(function (wrap) {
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

  /* ---------- 7. Modular CTA 06 Parallax Images (a-148) ---------- */
  $$('.v2-cta06').forEach(function (sec) {
    var mImg = $('.v2-cta06-main', sec), fImg = $('.v2-cta06-float', sec);
    if (mImg) gsap.fromTo(mImg, { yPercent: 8 }, { yPercent: -4, ease: 'none', scrollTrigger: { trigger: sec, start: 'top bottom', end: 'bottom top', scrub: true } });
    if (fImg) gsap.fromTo(fImg, { yPercent: -16 }, { yPercent: 16, ease: 'none', scrollTrigger: { trigger: sec, start: 'top bottom', end: 'bottom top', scrub: true } });
  });

  /* ---------- 8. Smooth Accordion ---------- */
  $$('.v2-acc').forEach(function (det) {
    var sum = $('summary', det), body = $('.v2-acc-body', det);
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

  /* ---------- 9. Link Underline Hover In/Out (a / a-2) ---------- */
  $$('[data-underline-link]').forEach(function (holder) {
    var line = $('.v2-underline', holder);
    if (!line) return;
    gsap.set(line, { xPercent: -101 });
    holder.addEventListener('mouseenter', function () {
      gsap.killTweensOf(line);
      gsap.fromTo(line, { xPercent: -101 }, { xPercent: 0, duration: 0.5, ease: 'power3.out' });
    });
    holder.addEventListener('mouseleave', function () {
      gsap.killTweensOf(line);
      gsap.to(line, { xPercent: 101, duration: 0.45, ease: 'power2.in', onComplete: function () { gsap.set(line, { xPercent: -101 }); } });
    });
  });

  window.addEventListener('load', function () { if (window.ScrollTrigger) ScrollTrigger.refresh(); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { if (window.ScrollTrigger) ScrollTrigger.refresh(); });
})();
