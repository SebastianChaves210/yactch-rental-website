/**
 * Miami Yacht Collective — shared site behaviour (2026-10-28)
 * Header dropdowns (hover + keyboard + touch), full-screen mobile menu,
 * gallery lightbox, WhatsApp booking widget, fleet filters.
 * No dependencies. Loaded with `defer` on every page.
 */
(function () {
  'use strict';
  var html = document.documentElement;
  html.classList.add('myc-js');
  var REDUCED = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var LANG = (html.getAttribute('lang') || 'en');
  function track(name, extra, el) { if (window.mycTrack) { try { return window.mycTrack(name, extra, el); } catch (e) { /* analytics never blocks */ } } }
  var WA = 'https://wa.me/17876645040?text=';

  /* ---------------- header ---------------- */
  var header = document.getElementById('myc-header');
  if (header) {
    // Homepage: the header is transparent over the hero only at the very top; as soon as the
    // page scrolls (and hero content would pass under it) it turns solid navy with a shadow.
    var hero = document.querySelector('.myc-hh, .myc-ph');
    var onScroll = function () {
      var scrolled = window.scrollY > 8;
      header.classList.toggle('is-scrolled', scrolled);
      html.classList.toggle('myc-scrolled', window.scrollY > 240);
      if (hero) header.classList.toggle('is-solid', scrolled);
    };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
    // Reload mid-page: scroll restoration can land after this script runs.
    window.addEventListener('load', onScroll);
    window.addEventListener('pageshow', onScroll);

    var items = Array.prototype.slice.call(header.querySelectorAll('.myc-has-menu'));
    function setOpen(li, open) {
      li.classList.toggle('is-open', open);
      li.querySelector('.myc-nav-toggle').setAttribute('aria-expanded', String(open));
    }
    function closeAll(except) {
      items.forEach(function (li) { if (li !== except) setOpen(li, false); });
    }
    // The label is a real link (click navigates). The arrow button toggles. Hover opens after 120 ms.
    items.forEach(function (li) {
      var btn = li.querySelector('.myc-nav-toggle');
      var link = li.querySelector('.myc-nav-link');
      var menu = li.querySelector('.myc-menu');
      var openTimer, closeTimer;
      btn.addEventListener('click', function () {
        var open = !li.classList.contains('is-open');
        closeAll(li);
        setOpen(li, open);
      });
      li.addEventListener('pointerenter', function (e) {
        if (e.pointerType !== 'mouse') return;
        clearTimeout(closeTimer);
        openTimer = setTimeout(function () { closeAll(li); setOpen(li, true); }, 120);
      });
      li.addEventListener('pointerleave', function (e) {
        if (e.pointerType !== 'mouse') return;
        clearTimeout(openTimer);
        closeTimer = setTimeout(function () { setOpen(li, false); }, 140);
      });
      li.addEventListener('focusout', function (e) {
        if (!li.contains(e.relatedTarget)) setOpen(li, false);
      });
      li.addEventListener('keydown', function (e) {
        var links = Array.prototype.slice.call(menu.querySelectorAll('a'));
        var i = links.indexOf(document.activeElement);
        if (e.key === 'Escape') {
          if (li.classList.contains('is-open')) { e.preventDefault(); setOpen(li, false); btn.focus(); }
        } else if (e.key === 'ArrowDown') {
          e.preventDefault();
          if (!li.classList.contains('is-open')) { closeAll(li); setOpen(li, true); }
          (links[i + 1] || links[0]).focus();
        } else if (e.key === 'ArrowUp') {
          e.preventDefault();
          if (i > 0) links[i - 1].focus(); else btn.focus();
        } else if (e.key === 'Home' && i >= 0) { e.preventDefault(); links[0].focus(); }
        else if (e.key === 'End' && i >= 0) { e.preventDefault(); links[links.length - 1].focus(); }
      });
      if (link) link.addEventListener('click', function () { closeAll(); });
    });
    document.addEventListener('click', function (e) { if (!header.contains(e.target)) closeAll(); });

    var burger = header.querySelector('.myc-burger');
    var panel = document.getElementById('myc-mobile');
    if (burger && panel) {
      var setMenu = function (open) {
        panel.hidden = !open;
        burger.setAttribute('aria-expanded', String(open));
        burger.setAttribute('aria-label', open ? burger.getAttribute('data-label-close') : burger.getAttribute('data-label-open'));
        html.classList.toggle('myc-menu-open', open);
        if (window.mycLenis) { if (open) window.mycLenis.stop(); else window.mycLenis.start(); }
        if (open) {
          var first = panel.querySelector('a, button');
          if (first) first.focus();
        }
      };
      burger.addEventListener('click', function () { setMenu(panel.hidden); if (!panel.hidden) return; burger.focus(); });
      panel.querySelectorAll('.myc-m-toggle').forEach(function (b) {
        b.addEventListener('click', function () {
          var sub = document.getElementById(b.getAttribute('aria-controls'));
          var open = b.getAttribute('aria-expanded') === 'true';
          b.setAttribute('aria-expanded', String(!open));
          if (sub) sub.hidden = open;
        });
      });
      document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape' && !panel.hidden) { setMenu(false); burger.focus(); }
        if (e.key === 'Tab' && !panel.hidden) {
          var f = panel.querySelectorAll('a[href], button');
          var first = burger, last = f[f.length - 1];
          if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
          else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
        }
      });
      var mq = window.matchMedia('(min-width: 992px)');
      var onMq = function (m) { if (m.matches && !panel.hidden) setMenu(false); };
      if (mq.addEventListener) mq.addEventListener('change', onMq); else mq.addListener(onMq);
    }
  }

  /* ---------------- lightbox ---------------- */
  var gal = document.querySelector('[data-lightbox]');
  if (gal && window.HTMLDialogElement) {
    var photos = Array.prototype.slice.call(gal.querySelectorAll('a[data-full]')).map(function (a) {
      return { src: a.getAttribute('href'), alt: a.getAttribute('data-alt') || '' };
    });
    var dlg = document.createElement('dialog');
    dlg.className = 'myc-lightbox';
    dlg.setAttribute('aria-label', gal.getAttribute('data-lightbox-label') || 'Photo gallery');
    dlg.innerHTML =
      '<div class="myc-lb-inner">' +
      '<div class="myc-lb-stage"><img class="myc-lb-img" alt=""></div>' +
      '<div class="myc-lb-bar"><p class="myc-lb-cap"></p><p class="myc-lb-count"></p></div>' +
      '<button type="button" class="myc-lb-btn myc-lb-close" aria-label="' + (gal.getAttribute('data-lb-close') || 'Close') + '"><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M3 3l12 12M15 3L3 15" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></button>' +
      '<button type="button" class="myc-lb-btn myc-lb-prev" aria-label="' + (gal.getAttribute('data-lb-prev') || 'Previous photo') + '"><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M11 3L5 9l6 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></button>' +
      '<button type="button" class="myc-lb-btn myc-lb-next" aria-label="' + (gal.getAttribute('data-lb-next') || 'Next photo') + '"><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M7 3l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></button>' +
      '</div>';
    document.body.appendChild(dlg);
    var img = dlg.querySelector('.myc-lb-img'), cap = dlg.querySelector('.myc-lb-cap'), count = dlg.querySelector('.myc-lb-count');
    var idx = 0, opener = null;
    function show(i) {
      idx = (i + photos.length) % photos.length;
      img.src = photos[idx].src;
      img.alt = photos[idx].alt;
      cap.textContent = photos[idx].alt;
      count.textContent = (idx + 1) + ' / ' + photos.length;
      var pre = new Image(); pre.src = photos[(idx + 1) % photos.length].src;
    }
    function openAt(i, el) {
      opener = el || null;
      show(i);
      dlg.showModal();
      if (window.mycLenis) window.mycLenis.stop();
      dlg.querySelector('.myc-lb-close').focus();
    }
    dlg.addEventListener('close', function () {
      if (window.mycLenis) window.mycLenis.start();
      if (opener && opener.focus) opener.focus();
    });
    dlg.querySelector('.myc-lb-close').addEventListener('click', function () { dlg.close(); });
    dlg.querySelector('.myc-lb-prev').addEventListener('click', function () { show(idx - 1); });
    dlg.querySelector('.myc-lb-next').addEventListener('click', function () { show(idx + 1); });
    dlg.addEventListener('click', function (e) { if (e.target === dlg || e.target.classList.contains('myc-lb-stage') || e.target.classList.contains('myc-lb-inner')) dlg.close(); });
    dlg.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { e.preventDefault(); show(idx + 1); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); show(idx - 1); }
    });
    var tx = 0;
    dlg.addEventListener('touchstart', function (e) { tx = e.changedTouches[0].clientX; }, { passive: true });
    dlg.addEventListener('touchend', function (e) {
      var dx = e.changedTouches[0].clientX - tx;
      if (Math.abs(dx) > 48) show(dx < 0 ? idx + 1 : idx - 1);
    }, { passive: true });
    gal.querySelectorAll('a[data-full]').forEach(function (a, i) {
      a.addEventListener('click', function (e) { e.preventDefault(); openAt(i, a); });
    });
    var more = document.querySelector('[data-lightbox-open]');
    if (more) more.addEventListener('click', function () { openAt(0, more); });
  }

  /* ---------------- WhatsApp booking forms ---------------- */
  // Forms marked data-lead (/book, /contact) are also e-mailed to the owner through formsubmit.co before
  // WhatsApp opens. The POST is fire-and-forget (keepalive) so a slow or failed request never blocks WhatsApp.
  var LEAD_ENDPOINT = 'https://formsubmit.co/ajax/sebastian.chaves2021@gmail.com';
  var LEAD_LABELS = { yacht: 'Yacht', date: 'Date', guests: 'Guests', name: 'Name', contact: 'Phone or email', email: 'Email', phone: 'Phone', duration: 'Duration', message: 'Message' };
  function fmtDate(v) {
    var d = new Date(v + 'T12:00:00');
    return isNaN(d) ? v : d.toLocaleDateString('en-US', { weekday: 'short', month: 'short', day: 'numeric', year: 'numeric' });
  }
  function sendLead(form, data, msg) {
    if (!window.fetch) return;
    var payload = {
      _subject: 'New charter request - miamiyachtcollective.com',
      _template: 'table',
      _captcha: 'false',
      Page: (form.getAttribute('data-page') || document.title) + ' (' + location.pathname + ')'
    };
    data.forEach(function (v, k) {
      if (k === 'company') return;  // honeypot
      v = String(v).trim();
      if (k === 'date' && v) v = fmtDate(v);
      payload[LEAD_LABELS[k] || k] = v;
    });
    var contact = payload['Phone or email'] || payload.Email || '';
    if (/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(contact)) payload._replyto = contact;
    payload['WhatsApp message'] = msg;
    try {
      fetch(LEAD_ENDPOINT, {
        method: 'POST', mode: 'cors', keepalive: true,
        headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify(payload)
      }).catch(function () { /* WhatsApp already opened; nothing else to do */ });
    } catch (err) { /* same */ }
  }
  document.querySelectorAll('form[data-wa-form]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var hp = form.querySelector('.myc-hp input, input.myc-hp');
      if (hp && hp.value) return;
      if (form.reportValidity && !form.reportValidity()) return;
      var msg = form.getAttribute('data-wa-template') || "Hi! I'd like to book a private yacht in Miami.";
      var data = new FormData(form);
      var parts = [];
      msg = msg.replace(/\{(\w+)\}/g, function (_, k) {
        var v = (data.get(k) || '').toString().trim();
        if (k === 'date' && v) v = fmtDate(v);
        return v;
      });
      msg = msg.replace(/\s{2,}/g, ' ').replace(/\s([.,])/g, '$1').trim();
      var yacht = form.querySelector('[name="yacht"]');
      if (yacht && yacht.value && msg.indexOf(yacht.value) === -1 && !/\{yacht\}/.test(form.getAttribute('data-wa-template') || '')) {
        msg = msg.replace(/^Hi!/, 'Hi! I\'m interested in the ' + yacht.value + '.');
      }
      try { msg = (window.mycAttr && window.mycAttr.tagWa) ? window.mycAttr.tagWa(msg) : msg; } catch (err) { /* never block the click */ }
      var url = WA + encodeURIComponent(msg);
      if (form.hasAttribute('data-lead')) sendLead(form, data, msg);
      // No 'noopener' feature here: with it window.open() always returns null (per spec), which made the
      // fallback below also navigate this tab to WhatsApp. Sever the opener by hand instead.
      var win = window.open(url, '_blank');
      if (win) { try { win.opener = null; } catch (err) { /* cross-origin: already detached */ } }
      var ok = form.querySelector('.myc-form-ok');
      if (ok) ok.textContent = form.getAttribute('data-ok') || "Got it, we'll reply shortly.";
      // GA4 whatsapp_click for forms that compose a WhatsApp message (handler in /js/tracking.js)
      if (window.mycTrack) window.mycTrack('whatsapp_click', {
        link_location: form.closest('.myc-fallback') ? 'booking_form' : 'booking_widget',
        link_url: url,
        yacht_name: yacht && /^\d{2}' /.test(yacht.value) ? yacht.value : undefined  // fleet names only, not "right yacht for my group"
      }, form);
      // /book only, after validation and the WhatsApp/email send above. Beacon because a blocked
      // popup navigates this tab to WhatsApp on the next line; the guard keeps a missing gtag from throwing.
      if (form.getAttribute('data-page') === 'Book' && typeof gtag === 'function') {
        try {
          gtag('event', 'generate_lead', {
            form_name: 'book',
            page_location: location.href,
            transport_type: 'beacon'
          });
        } catch (err) { /* analytics must not block the booking */ }
      }
      if (!win) location.href = url;
    });
  });
  var dateInputs = document.querySelectorAll('input[type="date"][data-min-today]');
  if (dateInputs.length) {
    var today = new Date(); var iso = today.getFullYear() + '-' + String(today.getMonth() + 1).padStart(2, '0') + '-' + String(today.getDate()).padStart(2, '0');
    dateInputs.forEach(function (i) { i.min = iso; });
  }

  /* ---------------- yachts page: filter + sort in the browser, state mirrored in the URL ---------------- */
  var grid = document.querySelector('[data-filter-grid]');
  if (grid) {
    var cards = Array.prototype.slice.call(grid.querySelectorAll('.myc-yc'));
    var ctrls = Array.prototype.slice.call(document.querySelectorAll('[data-filter]'));
    var countEl = document.querySelector('[data-filter-count]');
    var countLabel = document.querySelector('[data-filter-count-label]');
    var countWrap = countEl && countEl.closest('[data-count-one]');
    var empty = document.querySelector('[data-filter-empty]');
    var KEYS = ['size', 'budget', 'feature', 'sort'];
    var state = { size: '', budget: '', feature: '', sort: '', occasion: '' };
    var allowed = {};
    ctrls.forEach(function (c) { allowed[c.getAttribute('data-filter')] = Array.prototype.map.call(c.options, function (o) { return o.value; }); });
    var readUrl = function () {
      var q = new URLSearchParams(location.search);
      KEYS.forEach(function (k) { var v = q.get(k) || ''; state[k] = allowed[k] && allowed[k].indexOf(v) !== -1 ? v : ''; });
      ctrls.forEach(function (c) { c.value = state[c.getAttribute('data-filter')]; });
      // ?occasion= comes from the homepage search bar; there is no select for it on this page
      var oc = q.get('occasion') || '';
      state.occasion = /^[a-z0-9-]+$/.test(oc) ? oc : '';
    };
    var writeUrl = function () {
      var q = new URLSearchParams(location.search);
      KEYS.concat(['occasion']).forEach(function (k) { if (state[k]) q.set(k, state[k]); else q.delete(k); });
      var qs = q.toString();
      history.replaceState(null, '', location.pathname + (qs ? '?' + qs : '') + location.hash);
    };
    var matches = function (card) {
      var len = +card.getAttribute('data-length'), price = +card.getAttribute('data-price');
      var feats = (card.getAttribute('data-feature') || '').split(' ');
      var okSize = !state.size || (state.size === 'small' && len < 40) || (state.size === 'mid' && len >= 40 && len < 70) || (state.size === 'large' && len >= 70);
      var okBudget = !state.budget || (state.budget === 'b1' && price < 1500) || (state.budget === 'b2' && price >= 1500 && price <= 3000) || (state.budget === 'b3' && price >= 3000);
      var okFeat = !state.feature || feats.indexOf(state.feature) !== -1;
      var okOcc = !state.occasion || (card.getAttribute('data-occasions') || '').split(' ').indexOf(state.occasion) !== -1;
      return okSize && okBudget && okFeat && okOcc;
    };
    var apply = function () {
      var shown = 0;
      var sorted = cards.slice().sort(function (x, y) {
        var lx = +x.getAttribute('data-length'), ly = +y.getAttribute('data-length');
        var px = +x.getAttribute('data-price'), py = +y.getAttribute('data-price');
        if (state.sort === 'size-asc') return lx - ly || px - py;
        if (state.sort === 'price-asc') return px - py || lx - ly;
        if (state.sort === 'price-desc') return py - px || ly - lx;
        return ly - lx || py - px;
      });
      sorted.forEach(function (c) { var m = matches(c); c.hidden = !m; if (m) shown++; grid.appendChild(c); });
      if (countEl) countEl.textContent = String(shown);
      if (countLabel && countWrap) countLabel.textContent = countWrap.getAttribute(shown === 1 ? 'data-count-one' : 'data-count-many');
      if (empty) empty.hidden = shown !== 0;
      grid.hidden = shown === 0;
    };
    ctrls.forEach(function (c) {
      c.addEventListener('change', function () {
        var k = c.getAttribute('data-filter');
        state[k] = c.value;
        ctrls.forEach(function (o) { if (o !== c && o.getAttribute('data-filter') === k) o.value = c.value; });
        writeUrl(); apply();
        track('filter_change', { link_location: 'filters', filter: k, filter_value: c.value || 'any', language: LANG }, c);
      });
    });
    document.querySelectorAll('[data-filter-reset]').forEach(function (b) {
      b.addEventListener('click', function () {
        state.size = state.budget = state.feature = state.occasion = '';
        ctrls.forEach(function (c) { if (c.getAttribute('data-filter') !== 'sort') c.value = ''; });
        writeUrl(); apply();
      });
    });
    // phones: the filter column is a bottom sheet; the sort select moves into it
    var sheet = document.getElementById('myc-filters');
    var opener = document.querySelector('[data-filter-open]');
    var sortBox = document.querySelector('.myc-rbar-sort .myc-sort');
    var sortSlotM = document.querySelector('.myc-flt-sort-m');
    var sortSlotD = document.querySelector('.myc-rbar-sort');
    var mqSheet = window.matchMedia('(max-width: 991px)');
    var placeSort = function () {
      if (!sortBox) return;
      (mqSheet.matches ? sortSlotM : sortSlotD).appendChild(sortBox);
      if (!mqSheet.matches) setSheet(false);
    };
    var setSheet = function (open) {
      if (!sheet) return;
      sheet.classList.toggle('is-open', open);
      html.classList.toggle('myc-sheet-open', open);
      if (opener) opener.setAttribute('aria-expanded', String(open));
      if (window.mycLenis) { if (open) window.mycLenis.stop(); else window.mycLenis.start(); }
      if (open) { var f = sheet.querySelector('select'); if (f) f.focus(); } else if (opener && document.activeElement && sheet.contains(document.activeElement)) opener.focus();
    };
    if (opener) opener.addEventListener('click', function () { setSheet(true); });
    document.querySelectorAll('[data-filter-close]').forEach(function (b) { b.addEventListener('click', function () { setSheet(false); }); });
    if (sheet) sheet.addEventListener('click', function (e) { if (e.target === sheet) setSheet(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && sheet && sheet.classList.contains('is-open')) setSheet(false); });
    if (mqSheet.addEventListener) mqSheet.addEventListener('change', placeSort); else mqSheet.addListener(placeSort);
    placeSort();
    readUrl(); apply();
  }

  /* ---------------- homepage: search bar (empty values are left out of the URL) + showcase slider ---------------- */
  var sform = document.querySelector('form[data-search-form]');
  if (sform) sform.addEventListener('submit', function (e) {
    e.preventDefault();
    var q = new URLSearchParams();
    ['occasion', 'budget'].forEach(function (k) { var v = sform.elements[k].value; if (v) q.set(k, v); });
    track('search', { link_location: 'search', occasion: sform.elements.occasion.value || 'any', budget: sform.elements.budget.value || 'any', language: LANG }, sform);
    var qs = q.toString();
    location.href = sform.getAttribute('action') + (qs ? '?' + qs : '');
  });
  document.querySelectorAll('[data-showcase]').forEach(function (sc) {
    var slides = Array.prototype.slice.call(sc.querySelectorAll('[data-slide]'));
    var track2 = sc.querySelector('.myc-show-track');
    var thumbs = Array.prototype.slice.call(sc.querySelectorAll('[data-go]'));
    var cur = sc.querySelector('[data-cur]'), bar = sc.querySelector('[data-bar]');
    var prev = sc.querySelector('[data-car-prev]'), next = sc.querySelector('[data-car-next]');
    var i = 0;
    var go = function (n) {
      i = (n + slides.length) % slides.length;
      var first = slides[0], target = slides[i];
      track2.style.transform = 'translateX(' + (first.offsetLeft - target.offsetLeft) + 'px)';
      slides.forEach(function (s2, k) { s2.classList.toggle('is-on', k === i); });
      thumbs.forEach(function (t2, k) { t2.classList.toggle('is-on', k === i); });
      if (cur) cur.textContent = String(i + 1);
      if (bar) bar.style.width = ((i + 1) / slides.length * 100) + '%';
    };
    if (prev) prev.addEventListener('click', function () { go(i - 1); });
    if (next) next.addEventListener('click', function () { go(i + 1); });
    thumbs.forEach(function (t2, k) { t2.addEventListener('click', function () { go(k); }); });
    var sx = null;
    track2.addEventListener('touchstart', function (e) { sx = e.changedTouches[0].clientX; }, { passive: true });
    track2.addEventListener('touchend', function (e) { if (sx === null) return; var dx = e.changedTouches[0].clientX - sx; sx = null; if (Math.abs(dx) > 40) go(dx < 0 ? i + 1 : i - 1); }, { passive: true });
    window.addEventListener('resize', function () { go(i); });
  });

  /* ---------------- yacht card photo slider: later photos load on demand ---------------- */
  document.querySelectorAll('.myc-yc-media[data-slides]').forEach(function (media) {
    var track = media.querySelector('.myc-yc-track');
    var prev = media.querySelector('.myc-yc-prev'), next = media.querySelector('.myc-yc-next');
    if (!track || !next) return;
    var dots = media.querySelectorAll('.myc-yc-dot');
    var later = [];
    try { later = JSON.parse(media.getAttribute('data-slides') || '[]'); } catch (e) { later = []; }
    var built = false, i = 0, total = 1 + later.length;
    var build = function () {
      if (built) return; built = true;
      later.forEach(function (ph) {
        var d = document.createElement('div'); d.className = 'myc-yc-slide';
        var im = document.createElement('img'); im.src = ph.src; im.alt = ph.alt; im.decoding = 'async';
        d.appendChild(im); track.appendChild(d);
      });
    };
    var go = function (n) {
      build();
      i = (n + total) % total;
      track.style.transform = 'translateX(' + (-100 * i) + '%)';
      Array.prototype.forEach.call(dots, function (d, k) { d.classList.toggle('is-on', k === i); });
    };
    prev.addEventListener('click', function (e) { e.preventDefault(); e.stopPropagation(); go(i - 1); });
    next.addEventListener('click', function (e) { e.preventDefault(); e.stopPropagation(); go(i + 1); });
    var x0 = null, moved = false;
    media.addEventListener('touchstart', function (e) { x0 = e.changedTouches[0].clientX; moved = false; }, { passive: true });
    media.addEventListener('touchend', function (e) {
      if (x0 === null) return;
      var dx = e.changedTouches[0].clientX - x0; x0 = null;
      if (Math.abs(dx) > 40) { moved = true; go(dx < 0 ? i + 1 : i - 1); }
    }, { passive: true });
    media.closest('.myc-yc').addEventListener('click', function (e) { if (moved) { e.preventDefault(); moved = false; } }, true);
  });

  /* ---------------- carousels (native scroll + snap, arrows) ---------------- */
  document.querySelectorAll('[data-carousel]').forEach(function (car) {
    var track = car.querySelector('.myc-car-track');
    var root = car.closest('section') || document;
    var prev = root.querySelector('[data-car-prev]'), next = root.querySelector('[data-car-next]');
    if (!track) return;
    var step = function () { var it = track.querySelector('.myc-car-item'); return it ? it.getBoundingClientRect().width + 20 : track.clientWidth; };
    var sync = function () {
      if (prev) prev.disabled = track.scrollLeft < 4;
      if (next) next.disabled = track.scrollLeft + track.clientWidth > track.scrollWidth - 4;
    };
    if (prev) prev.addEventListener('click', function () { track.scrollBy({ left: -step(), behavior: REDUCED ? 'auto' : 'smooth' }); });
    if (next) next.addEventListener('click', function () { track.scrollBy({ left: step(), behavior: REDUCED ? 'auto' : 'smooth' }); });
    track.addEventListener('scroll', sync, { passive: true });
    window.addEventListener('resize', sync);
    sync();
  });

  /* ---------------- yacht page: Book this yacht (scroll + focus, pinned copy), share ---------------- */
  document.addEventListener('click', function (e) {
    var b = e.target.closest ? e.target.closest('[data-book-scroll]') : null;
    if (!b) return;
    var target = document.getElementById('booking');
    if (!target) return;
    e.preventDefault();
    var y = target.getBoundingClientRect().top + window.scrollY - (header ? header.offsetHeight : 0) + 1;
    if (window.mycLenis && !REDUCED) window.mycLenis.scrollTo(y, { duration: 1 }); else window.scrollTo({ top: y, behavior: REDUCED ? 'auto' : 'smooth' });
    var first = target.querySelector('input:not([type=hidden]), select, textarea');
    if (first) setTimeout(function () { first.focus({ preventScroll: true }); }, REDUCED ? 0 : 900);
  });
  var pin = document.querySelector('.myc-book-pin');
  var heroBtn = document.querySelector('.myc-ph-yacht .myc-book-btn');
  if (pin && heroBtn && 'IntersectionObserver' in window) {
    pin.hidden = false;
    var bookSec = document.getElementById('booking');
    var heroGone = false, bookIn = false;
    var syncPin = function () { pin.classList.toggle('is-on', heroGone && !bookIn); pin.tabIndex = heroGone && !bookIn ? 0 : -1; };
    new IntersectionObserver(function (en) { heroGone = !en[0].isIntersecting && en[0].boundingClientRect.top < 0; syncPin(); }).observe(heroBtn);
    if (bookSec) new IntersectionObserver(function (en) { bookIn = en[0].isIntersecting; syncPin(); }, { rootMargin: '-30% 0px -30% 0px' }).observe(bookSec);
    syncPin();
  }
  document.querySelectorAll('[data-share]').forEach(function (box) {
    var url = box.getAttribute('data-url') || location.href, title = box.getAttribute('data-title') || document.title;
    var msg = box.querySelector('.myc-share-msg');
    var copy = box.querySelector('[data-share-copy]');
    if (copy) copy.addEventListener('click', function () {
      var done = function () { if (msg) { msg.textContent = box.getAttribute('data-copied') || 'Link copied'; setTimeout(function () { msg.textContent = ''; }, 2400); } };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(url).then(done, function () {});
      else { var ta = document.createElement('textarea'); ta.value = url; document.body.appendChild(ta); ta.select(); try { document.execCommand('copy'); done(); } catch (e) { /* ignore */ } ta.remove(); }
    });
    var nat = box.querySelector('[data-share-native]');
    if (nat && navigator.share) {
      box.classList.add('has-native');
      nat.addEventListener('click', function () { navigator.share({ title: title, url: url }).catch(function () {}); });
    }
  });

  /* ---------------- scroll reveal (once) ---------------- */
  var revealEls = document.querySelectorAll('[data-reveal], [data-stagger]');
  if (revealEls.length) {
    if (REDUCED || !('IntersectionObserver' in window)) {
      revealEls.forEach(function (el) { el.classList.add('is-in'); });
    } else {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
        });
      }, { threshold: 0.15, rootMargin: '0px 0px 12% 0px' });
      revealEls.forEach(function (el) {
        // anything already on screen at load shows at once (no flash of empty space above the fold)
        var r = el.getBoundingClientRect();
        if (r.top < window.innerHeight && r.bottom > 0) el.classList.add('is-in'); else io.observe(el);
      });
    }
  }

  /* ---------------- accordions ---------------- */
  document.querySelectorAll('.myc-acc-btn').forEach(function (btn) {
    var item = btn.closest('.myc-acc-item');
    btn.addEventListener('click', function () {
      var open = !item.classList.contains('is-open');
      item.classList.toggle('is-open', open);
      btn.setAttribute('aria-expanded', String(open));
      if (open) track('accordion_open', { link_location: 'accordion', accordion: (btn.textContent || '').trim().slice(0, 60) }, btn);
    });
  });
  // a link to #faq (or any id inside a closed panel) opens that panel first
  function openForHash() {
    var id = decodeURIComponent((location.hash || '').slice(1));
    if (!id) return;
    var el = document.getElementById(id);
    var item = el && el.closest('.myc-acc-item');
    if (item && !item.classList.contains('is-open')) {
      item.classList.add('is-open');
      var b = item.querySelector('.myc-acc-btn'); if (b) b.setAttribute('aria-expanded', 'true');
    }
  }
  openForHash();
  window.addEventListener('hashchange', openForHash);

  /* ---------------- lead forms: validation + send to the existing handler ---------------- */
  var EMAIL_RE = /^[^@\s]+@[^@\s]+\.[^@\s]+$/;
  function fieldError(field, msg) {
    var wrap = field.closest('.myc-field');
    if (!wrap) return;
    var old = wrap.querySelector('.myc-field-msg');
    if (old) old.remove();
    wrap.classList.toggle('is-error', !!msg);
    field.setAttribute('aria-invalid', msg ? 'true' : 'false');
    if (msg) {
      var p = document.createElement('p');
      p.className = 'myc-field-msg'; p.id = field.id + '-err'; p.textContent = msg;
      wrap.appendChild(p);
      field.setAttribute('aria-describedby', p.id);
    } else field.removeAttribute('aria-describedby');
  }
  function validate(form, msgs) {
    var firstBad = null;
    form.querySelectorAll('input, select, textarea').forEach(function (f) {
      if (f.type === 'hidden' || f.name === 'company') return;
      var v = (f.value || '').trim(), msg = '';
      if (f.required && !v) msg = msgs.required;
      else if (v && f.type === 'email' && !EMAIL_RE.test(v)) msg = msgs.email;
      else if (v && f.type === 'tel' && v.replace(/\D/g, '').length < 7) msg = msgs.phone;
      fieldError(f, msg);
      if (msg && !firstBad) firstBad = f;
    });
    if (firstBad) firstBad.focus();
    return !firstBad;
  }
  function postLead(payload) {
    // Same inbox as the /book and /contact forms. Resolves true when the handler accepted the lead.
    if (!window.fetch) return Promise.resolve(false);
    var ctl = window.AbortController ? new AbortController() : null;
    var timer = setTimeout(function () { if (ctl) ctl.abort(); }, 12000);
    return fetch(LEAD_ENDPOINT, {
      method: 'POST', mode: 'cors', signal: ctl ? ctl.signal : undefined,
      headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
      body: JSON.stringify(payload)
    }).then(function (r) { clearTimeout(timer); return r.ok; }).catch(function () { clearTimeout(timer); return false; });
  }
  function leadPayload(form, subject) {
    var payload = { _subject: subject, _template: 'table', _captcha: 'false' };
    var data = new FormData(form);
    var labels = { name: 'Name', phone: 'Phone or WhatsApp', email: 'Email', date: 'Date', message: 'Message', context: 'Context',
                   page_url: 'Page', language: 'Language', duration: 'Duration', yacht: 'Yacht', addons: 'Add-ons', group: 'Group size' };
    var multi = {};
    data.forEach(function (v, k) {
      if (k === 'company') return;
      v = String(v).trim();
      if (!v) return;
      if (k === 'date') v = fmtDate(v);
      var label = labels[k] || k;
      if (multi[label]) multi[label] += ', ' + v; else multi[label] = v;
    });
    for (var k in multi) payload[k] = multi[k];
    if (payload.Email) payload._replyto = payload.Email;
    return payload;
  }
  function trackFormStart(form, name) {
    var started = false;
    form.addEventListener('focusin', function () {
      if (started) return; started = true;
      track('form_start', { form_name: name, language: LANG, link_location: name }, form);
    });
  }

  /* ---------------- lead pop-up ---------------- */
  var lead = document.getElementById('myc-pop');
  if (lead) {
    var panel2 = lead.querySelector('.myc-pop-panel');
    var lform = lead.querySelector('form');
    var lh = lead.querySelector('#myc-pop-h');
    var lphoto = lead.querySelector('.myc-pop-photo img');
    var ldone = lead.querySelector('.myc-pop-done');
    var lafter = lead.querySelector('.myc-pop-after');
    var lerr = lead.querySelector('.myc-form-err');
    var lastTrigger = null, startedAt = 0;
    var msgs = { required: lead.getAttribute('data-err-required'), email: lead.getAttribute('data-err-email'), phone: lead.getAttribute('data-err-phone') };
    var openLead = function (trigger) {
      lastTrigger = trigger || null;
      var heading = trigger && trigger.getAttribute('data-lead-heading');
      lh.innerHTML = heading || lh.getAttribute('data-default');   // headings come from our own markup, never from user input
      var photo = trigger && trigger.getAttribute('data-lead-photo');
      lphoto.src = photo || lphoto.getAttribute('data-default');
      var ctx = (trigger && trigger.getAttribute('data-lead-context')) || document.body.getAttribute('data-yacht') || '';
      lform.elements.context.value = ctx;
      lform.elements.page_url.value = location.href;
      lform.hidden = false; lafter.hidden = false; ldone.hidden = true; lerr.hidden = true;
      lead.hidden = false;
      html.classList.add('myc-pop-open');
      if (window.mycLenis) window.mycLenis.stop();
      startedAt = Date.now();
      requestAnimationFrame(function () {
        lead.classList.add('is-open');
        setTimeout(function () { var f = lform.querySelector('input:not([type=hidden])'); if (f) f.focus(); }, REDUCED ? 0 : 80);
      });
      track('lead_popup_open', { link_location: 'lead_popup', lead_context: ctx, language: LANG }, trigger);
    };
    var closeLead = function () {
      if (lead.hidden) return;
      lead.classList.remove('is-open');
      html.classList.remove('myc-pop-open');
      if (window.mycLenis) window.mycLenis.start();
      setTimeout(function () { lead.hidden = true; }, REDUCED ? 0 : 350);
      if (lastTrigger && lastTrigger.focus) lastTrigger.focus();
      lastTrigger = null;
    };
    window.mycOpenLead = openLead;
    document.addEventListener('click', function (e) {
      var t = e.target.closest ? e.target.closest('[data-open-lead]') : null;
      if (t) {
        if (e.metaKey || e.ctrlKey || e.shiftKey || e.button === 1) return;   // new tab still goes to /contact
        e.preventDefault();
        var mobile = document.getElementById('myc-mobile');
        var burger2 = document.querySelector('.myc-burger');
        if (mobile && !mobile.hidden && burger2) burger2.click();
        openLead(t);
        return;
      }
      if (e.target.closest && e.target.closest('[data-lead-close]')) closeLead();
    });
    document.addEventListener('keydown', function (e) {
      if (lead.hidden) return;
      if (e.key === 'Escape') { e.preventDefault(); closeLead(); return; }
      if (e.key === 'Tab') {
        var f = Array.prototype.filter.call(panel2.querySelectorAll('a[href], button, input:not([type=hidden]), select, textarea'), function (el) {
          return el.offsetParent !== null && el.tabIndex !== -1;
        });
        if (!f.length) return;
        var first = f[0], last = f[f.length - 1];
        if (!panel2.contains(document.activeElement)) { e.preventDefault(); first.focus(); }
        else if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
    trackFormStart(lform, 'lead_popup');
    lform.addEventListener('submit', function (e) {
      e.preventDefault();
      if (lform.elements.company.value) return;                 // honeypot
      if (!validate(lform, msgs)) return;
      var btn = lform.querySelector('button[type=submit]');
      var label = btn.innerHTML;
      btn.disabled = true; btn.textContent = btn.getAttribute('data-sending') || label;
      lerr.hidden = true;
      var name = lform.elements.name.value.trim();
      var first = name.split(/\s+/)[0];
      var ctx = lform.elements.context.value;
      var date = lform.elements.date.value;
      var payload = leadPayload(lform, 'New call back request - miamiyachtcollective.com');
      var wa = (lead.getAttribute('data-wa-template') || '').replace('{name}', name).replace('{context}', [ctx, date ? fmtDate(date) : ''].filter(Boolean).join(', ')).replace(/\s+/g, ' ').trim();
      postLead(payload).then(function (ok) {
        btn.disabled = false; btn.innerHTML = label;
        if (!ok) { lerr.hidden = false; track('form_error', { form_name: 'lead_popup', language: LANG }, lform); return; }
        lform.hidden = true; lafter.hidden = true; ldone.hidden = false;
        ldone.querySelector('[data-lead-thanks]').textContent = (lead.getAttribute('data-ok') || '').replace('{name}', first);
        try { wa = (window.mycAttr && window.mycAttr.tagWa) ? window.mycAttr.tagWa(wa) : wa; } catch (err) { /* never block the click */ }
        ldone.querySelector('[data-lead-wa]').href = WA + encodeURIComponent(wa);
        ldone.focus();
        lform.reset();
        track('form_submit', { form_name: 'lead_popup', lead_context: ctx, language: LANG, link_location: 'lead_popup' }, lform);
        if (typeof gtag === 'function') { try { gtag('event', 'generate_lead', { form_name: 'lead_popup', page_location: location.href, language: LANG }); } catch (err) { /* ignore */ } }
      });
    });
  }

  /* ---------------- yacht request form: save the lead first, then offer WhatsApp ---------------- */
  document.querySelectorAll('form[data-request-form]').forEach(function (form) {
    var fname = form.getAttribute('data-form-name') || 'request';
    var msgs2 = { required: form.getAttribute('data-err-required'), email: form.getAttribute('data-err-email'), phone: form.getAttribute('data-err-phone') };
    var err = form.querySelector('.myc-form-err');
    var done = form.parentNode.querySelector('.myc-bk-done');
    trackFormStart(form, fname);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (form.elements.company && form.elements.company.value) return;   // honeypot
      if (!validate(form, msgs2)) return;
      var btn = form.querySelector('button[type=submit]');
      var label = btn.innerHTML;
      btn.disabled = true; btn.textContent = btn.getAttribute('data-sending') || label;
      if (err) err.hidden = true;
      var yacht = form.elements.yacht ? form.elements.yacht.value : '';
      var payload = leadPayload(form, 'New yacht request: ' + yacht + ' - miamiyachtcollective.com');
      var vals = { name: form.elements.name.value.trim(), date: form.elements.date.value ? fmtDate(form.elements.date.value) : '', duration: form.elements.duration ? form.elements.duration.value : '' };
      var wa = (form.getAttribute('data-wa-after') || '').replace(/\{(\w+)\}/g, function (_, k) { return vals[k] || ''; }).replace(/\s+/g, ' ').replace(/\s([.,])/g, '$1').trim();
      postLead(payload).then(function (ok) {
        btn.disabled = false; btn.innerHTML = label;
        if (!ok) { if (err) err.hidden = false; track('form_error', { form_name: fname, language: LANG }, form); return; }
        form.hidden = true;
        if (done) {
          done.hidden = false;
          done.querySelector('[data-thanks]').textContent = (form.getAttribute('data-ok') || '').replace('{name}', vals.name.split(/\s+/)[0]);
          try { wa = (window.mycAttr && window.mycAttr.tagWa) ? window.mycAttr.tagWa(wa) : wa; } catch (e3) { /* never block the click */ }
          done.querySelector('[data-wa]').href = WA + encodeURIComponent(wa);
          done.focus();
        }
        track('form_submit', { form_name: fname, yacht_name: yacht, language: LANG, link_location: 'booking_form' }, form);
        if (typeof gtag === 'function') { try { gtag('event', 'generate_lead', { form_name: fname, page_location: location.href, language: LANG }); } catch (e2) { /* ignore */ } }
      });
    });
  });

  /* ---------------- newsletter: uses the existing form handler until an email tool is connected ---------------- */
  document.querySelectorAll('form[data-newsletter]').forEach(function (form) {
    var out = form.querySelector('.myc-nl-msg');
    trackFormStart(form, 'newsletter');
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (form.elements.company && form.elements.company.value) return;
      var email = form.elements.email.value.trim();
      out.classList.remove('is-error');
      if (!EMAIL_RE.test(email)) { out.textContent = form.getAttribute('data-err-email'); out.classList.add('is-error'); form.elements.email.focus(); return; }
      var btn = form.querySelector('button[type=submit]'); btn.disabled = true;
      postLead({ _subject: 'Newsletter sign-up - miamiyachtcollective.com', _template: 'table', _captcha: 'false', Email: email, Language: LANG, Page: location.href, List: 'Join the Collective' }).then(function (ok) {
        btn.disabled = false;
        if (!ok) { out.textContent = form.getAttribute('data-err-send'); out.classList.add('is-error'); return; }
        out.textContent = out.getAttribute('data-ok');
        form.reset();
        track('form_submit', { form_name: 'newsletter', language: LANG, link_location: 'newsletter' }, form);
      });
    });
  });

  /* ---------------- named buttons: one analytics event each (name, page, language) ---------------- */
  document.addEventListener('click', function (e) {
    var el = e.target.closest ? e.target.closest('[data-track-name]') : null;
    if (el) track('button_click', { button_name: el.getAttribute('data-track-name'), language: LANG }, el);
  }, true);

  /* ---------------- floating WhatsApp bubble: once per session, after 8 s ---------------- */
  var fab = document.querySelector('.myc-fab-wrap');
  if (fab && window.matchMedia('(min-width: 992px)').matches) {
    var bubble = fab.querySelector('.myc-fab-bubble');
    var seen = false;
    try { seen = sessionStorage.getItem('myc_fab_bubble') === '1'; } catch (e) { seen = true; }
    if (bubble && !seen) {
      setTimeout(function () {
        if (html.classList.contains('myc-pop-open')) return;
        bubble.hidden = false;
        try { sessionStorage.setItem('myc_fab_bubble', '1'); } catch (e) { /* ignore */ }
      }, 8000);
      bubble.querySelector('button').addEventListener('click', function () { bubble.hidden = true; });
    }
  }

  /* ---------------- flash deals popup loader (campaign ends 2026-11-10 23:30 ET) ---------------- */
  if (location.pathname.indexOf('/pay') !== 0 && !document.querySelector('.myc-404') &&
      Date.now() < new Date('2026-11-10T23:30:00-05:00').getTime()) {
    var dealScript = document.createElement('script');
    dealScript.src = '/js/deal-popup.js';
    dealScript.defer = true;
    document.head.appendChild(dealScript);
  }
})();
