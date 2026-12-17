/**
 * GA4 lead tracking for Miami Yacht Collective.
 * gtag.js (G-TRVB7SJPJY) is loaded in the <head> of every page; this file is loaded sitewide
 * right after the booking modal and before /js/myc-site.js.
 *
 * Events (sent with transport_type: 'beacon' so they survive navigation):
 *   whatsapp_click  any wa.me / api.whatsapp.com link, plus the booking widget and forms that
 *                   compose a WhatsApp message (myc-site.js calls window.mycTrack when it opens WhatsApp)
 *   phone_click     any tel: link
 *   email_click     any mailto: link
 *   modal_open      a [data-modal] trigger opened the Call/WhatsApp booking modal
 *
 * Params on every event:
 *   link_location   header | mobile_menu | sticky_bar | hero | booking_widget | booking_form | modal |
 *                   card | cta_band | footer_cta | footer | faq | related | yacht_page | inline
 *                   (override anywhere with data-track-location="..." on the link or an ancestor)
 *   page_path       location.pathname (clean URL, e.g. /yachts/50-isabella)
 *   link_url        the href (or the composed WhatsApp URL)
 *   link_text       trimmed visible text of the link (max 80 chars)
 *   yacht_name      only when known: <body data-yacht> on yacht pages, the fleet card's data-yacht,
 *                   or the yacht chosen in a booking form
 *   ref_code, source_type, first_source_type
 *                   on the lead events listed in ATTR_EVENTS, from the attribution block below
 */
(function () {
  'use strict';

  /* ------------------------------------------------------------------
   * Google Ads conversions - the ONLY place to configure them. OFF by default.
   * Nothing is sent to Google Ads unless enabled is true AND the event has a conversion label:
   *   - gtag('config', ADS.id) runs when enabled is true and at least one label is set
   *   - a lead event with a label also sends gtag('event', 'conversion', { send_to: ADS.id + '/' + label })
   * Keep enabled false until the conversion actions exist in Google Ads and the switch is approved.
   * ------------------------------------------------------------------ */
  var ADS = { enabled: false, id: 'AW-17993160799', labels: { whatsapp_click: '', phone_click: '', email_click: '', form_submit: '' } };

  /* ------------------------------------------------------------------
   * Attribution: classifies the visit, keeps first and last touch for 90 days, and gives each last
   * touch a neutral reference code (MYC-XXXXX) that carries no channel meaning. Form values are never
   * read or stored. Exposed as window.mycAttr = { get, code, tagWa, fields }.
   * ------------------------------------------------------------------ */
  var AI = ['chatgpt.com', 'chat.openai.com', 'openai.com', 'perplexity.ai', 'claude.ai', 'gemini.google.com', 'bard.google.com', 'copilot.microsoft.com', 'grok.com', 'x.ai', 'meta.ai', 'you.com', 'phind.com', 'poe.com', 'deepseek.com', 'chat.deepseek.com', 'chat.mistral.ai'];
  var SOCIAL = ['facebook.com', 'm.facebook.com', 'l.facebook.com', 'lm.facebook.com', 'instagram.com', 'l.instagram.com', 't.co', 'x.com', 'twitter.com', 'tiktok.com', 'linkedin.com', 'lnkd.in', 'pinterest.com', 'youtube.com', 'reddit.com', 'threads.net', 'snapchat.com',
    'facebook', 'fb', 'instagram', 'ig', 'tiktok', 'x', 'twitter', 'linkedin', 'pinterest', 'youtube', 'reddit', 'threads'];
  var SEARCH = ['bing.com', 'duckduckgo.com', 'search.yahoo.com', 'yahoo.com', 'ecosia.org', 'search.brave.com', 'baidu.com', 'startpage.com', 'qwant.com'];
  var SEARCH_RE = /(^|\.)(google|yandex)\.[a-z]{2,3}(\.[a-z]{2})?$/;
  var NOT_SEARCH = ['gemini.google.com', 'bard.google.com', 'mail.google.com', 'docs.google.com'];
  var OWN_RE = /(^|\.)miamiyachtcollective\.com$/;
  var IGNORED_RE = /(^|\.)vercel\.app$|^(wa\.me|((api|web)\.)?whatsapp\.com|(checkout|buy)\.stripe\.com|formsubmit\.co)$/;
  var CLICK_IDS = ['gclid', 'gbraid', 'wbraid', 'msclkid'];
  var CODE_CHARS = '23456789ABCDEFGHJKMNPQRSTUVWXYZ';
  var CODE_RE = /^MYC-[A-HJ-NP-Z2-9]{4,6}$/;
  var MAX_AGE = 90 * 864e5;
  // Events that carry the code and source types in GA4; the ones set to 1 also go to the private ref log.
  var ATTR_EVENTS = { whatsapp_click: 1, phone_click: 1, form_submit: 1, email_click: 0, modal_open: 0, lead_popup_open: 0 };
  var attr = null, logged = {};

  function has(list, v) { return list.indexOf(v) > -1; }

  function newCode() {
    var r = [], out = 'MYC-', i;
    try { r = window.crypto.getRandomValues(new Uint32Array(5)); } catch (e) { for (i = 0; i < 5; i++) r[i] = Math.floor(Math.random() * 4294967296); }
    for (i = 0; i < 5; i++) out += CODE_CHARS.charAt(r[i] % 31);
    return out;
  }

  // First match wins; the order of the rules matters.
  function classify(host) {
    var q = {};
    new URLSearchParams(window.location.search).forEach(function (v, k) { k = k.toLowerCase(); if (!q[k]) q[k] = v; });
    function utm(k) { return String(q['utm_' + k] || '').replace(/[^A-Za-z0-9 _.~:\/|{}+-]/g, '').trim().slice(0, 150); }
    function id(k) { return String(q[k] || '').replace(/[^A-Za-z0-9_-]/g, '').slice(0, 200); }
    var t = { st: 'direct', code: newCode(), ts: new Date().toISOString(), lp: window.location.pathname, rh: host, us: utm('source'), um: utm('medium'), uc: utm('campaign'), uct: utm('content'), utr: utm('term'), cit: '', cid: '', ps: '' };
    var us = t.us.toLowerCase(), um = t.um.toLowerCase();
    var ref = /^(hotel|partner)-([a-z0-9-]{2,40})$/.exec(String(q.ref || '').trim().toLowerCase());
    var click = CLICK_IDS.filter(id)[0];
    if (ref) { t.st = ref[1]; t.ps = ref[2]; }
    else if (us === 'gbp' || /^gbp([_-]|$)/i.test(t.uc)) t.st = 'gbp';
    else if (click) { t.st = 'paid_search'; t.cit = click; t.cid = id(click); }
    else if (has(['cpc', 'ppc', 'paid_search', 'paidsearch'], um) && !has(SOCIAL, us)) t.st = 'paid_search';
    else if (um === 'hotel') { t.st = 'hotel'; t.ps = us; }
    else if (um === 'partner' || um === 'affiliate') { t.st = 'partner'; t.ps = us; }
    else if (has(AI, us) || has(AI, host)) t.st = 'ai';
    else if (id('fbclid') || id('ttclid') || has(['social', 'paid_social', 'paidsocial'], um) || has(SOCIAL, us) || has(SOCIAL, host)) t.st = 'social';
    else if (um === 'organic' || has(SEARCH, host) || (SEARCH_RE.test(host) && !has(NOT_SEARCH, host))) t.st = 'organic';
    else if (us || host) t.st = 'referral';
    return t;
  }

  function readStore(store, key) { try { return JSON.parse(window[store].getItem(key)); } catch (e) { return null; } }
  function writeStore(store, key, v) { try { window[store].setItem(key, JSON.stringify(v)); } catch (e) { /* storage blocked: memory only */ } }
  function fresh(t) { return t && t.st && CODE_RE.test(t.code) && Date.now() - Date.parse(t.ts) < MAX_AGE ? t : null; }

  function initAttr() {
    var host = '', revisit = false;
    try { host = new URL(document.referrer).hostname.toLowerCase().replace(/^www\./, ''); } catch (e) { /* no referrer */ }
    // Reload and back/forward repeat the original referrer and query: same touch, same code.
    try { revisit = /^(reload|back_forward)$/.test(performance.getEntriesByType('navigation')[0].type); } catch (e) { /* not supported */ }
    var internal = !!host && (OWN_RE.test(host) || host === window.location.hostname.replace(/^www\./, ''));
    var saved = readStore('localStorage', 'myc_attr_v1') || {};
    var lt = fresh(saved.lt) || fresh(readStore('sessionStorage', 'myc_attr_s'));
    if (!lt || !(internal || revisit)) {
      var t = classify(internal || IGNORED_RE.test(host) ? '' : host);
      if (!lt || t.st !== 'direct') lt = t;
    }
    attr = { v: 1, ft: fresh(saved.ft) || lt, lt: lt };
    writeStore('localStorage', 'myc_attr_v1', attr);
    writeStore('sessionStorage', 'myc_attr_s', lt);
  }

  function tagWa(msg) {
    msg = msg == null ? '' : String(msg);
    if (!attr) return msg;
    var line = 'Ref: ' + attr.lt.code, re = /Ref:\s*MYC-[A-Z0-9]*/i;
    return re.test(msg) ? msg.replace(re, line) : (msg ? msg + '\n\n' : '') + line;
  }

  function fields() {
    var out = {};
    if (!attr) return out;
    var l = attr.lt, all = { ref_code: l.code, source_type: l.st, source_page: window.location.pathname, landing_page: l.lp, first_source_type: attr.ft.st, utm_source: l.us, utm_medium: l.um, utm_campaign: l.uc, partner_slug: l.ps };
    for (var k in all) if (all[k]) out[k] = all[k];
    return out;
  }

  // Works on the raw href so every byte outside the Ref line stays as it was.
  function tagHref(href) {
    var line = 'Ref%3A%20' + attr.lt.code, re = /Ref(:|%3A)(\s|%20|\+)*MYC-[A-Z0-9]*/i, text = /([?&]text=)([^&#]*)/i;
    if (re.test(href)) return href.replace(re, line);
    if (text.test(href)) return href.replace(text, function (m, key, v) { return key + v + (v ? '%0A%0A' : '') + line; });
    var base = href.split('#')[0];
    return base + (base.indexOf('?') < 0 ? '?' : '&') + 'text=' + line + href.slice(base.length);
  }

  function tagLinks() {
    try {
      if (!attr) return;
      Array.prototype.forEach.call(document.querySelectorAll('a[href]'), function (a) {
        var href = a.getAttribute('href');
        if (!/^\s*((https?:)?\/\/(www\.)?(wa\.me\/|api\.whatsapp\.com\/send)|whatsapp:\/\/send)/i.test(href)) return;
        var next = tagHref(href);
        if (next !== href) a.setAttribute('href', next);
      });
    } catch (e) { /* analytics never blocks */ }
  }

  function tagForms() {
    try {
      var f = fields();
      Array.prototype.forEach.call(document.querySelectorAll('form[data-wa-form], form[data-request-form], form[data-lead-form]'), function (form) {
        for (var k in f) {
          var input = form.querySelector('input[name="' + k + '"]');
          if (!input) {
            input = document.createElement('input');
            input.type = 'hidden';
            input.name = k;
            form.appendChild(input);
          }
          input.value = f[k];
        }
      });
    } catch (e) { /* analytics never blocks */ }
  }

  // Private ref log: once per code and event type per page view. ts is the time of the touch.
  function logRef(name) {
    try {
      if (!attr || ATTR_EVENTS[name] !== 1 || logged[name + attr.lt.code]) return;
      logged[name + attr.lt.code] = true;
      var l = attr.lt, body = JSON.stringify({ code: l.code, st: l.st, first_st: attr.ft.st, ts: l.ts, click_page: window.location.pathname, lp: l.lp, rh: l.rh, us: l.us, um: l.um, uc: l.uc, uct: l.uct, utr: l.utr, cit: l.cit, cid: l.cid, ps: l.ps, lang: document.documentElement.lang || '', event: name });
      if (navigator.sendBeacon && navigator.sendBeacon('/api/ref-log', body)) return;
      window.fetch('/api/ref-log', { method: 'POST', body: body, keepalive: true }).catch(function () {});
    } catch (e) { /* analytics never blocks */ }
  }

  try { initAttr(); } catch (e) { attr = null; }
  window.mycAttr = {
    get: function () { return attr; },
    code: function () { return attr ? attr.lt.code : ''; },
    tagWa: tagWa,
    fields: fields
  };
  function tagPage() { tagLinks(); tagForms(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', tagPage);
  else tagPage();
  document.addEventListener('submit', tagForms, true); // covers forms added after load

  var LOCATIONS = [
    ['.modal-booking', 'modal'],
    ['.myc-sticky-cta', 'sticky_bar'],
    ['.myc-m-foot', 'mobile_menu'],
    ['.myc-header', 'header'],
    ['.myc-footer-cta', 'footer_cta'],
    ['.myc-footer', 'footer'],
    ['.myc-fallback', 'booking_form'],   // nested inside .myc-widget, so it must come first
    ['.myc-widget', 'booking_widget'],
    ['.myc-card', 'card'],
    ['.myc-hero, .myc-yhero, .myc-contact-hero, .hero-block, .home-hero-section, .about-hero-section, .gallery-hero-section, .services-hero-section', 'hero'],
    ['.myc-cta-band, .contact-cta-stack', 'cta_band'],
    ['.myc-faq-item, .myc-faq-group, .home-faq-section', 'faq'],
    ['.myc-related', 'related']
  ];

  function hasGtag() { return typeof window.gtag === 'function'; }

  function closest(el, sel) {
    return el && el.closest ? el.closest(sel) : null;
  }

  function locationOf(el) {
    var o = closest(el, '[data-track-location]');
    if (o) return o.getAttribute('data-track-location');
    for (var i = 0; i < LOCATIONS.length; i++) {
      if (closest(el, LOCATIONS[i][0])) return LOCATIONS[i][1];
    }
    return document.body.hasAttribute('data-yacht') ? 'yacht_page' : 'inline';
  }

  function yachtOf(el) {
    var y = closest(el, '[data-yacht]');
    return y ? y.getAttribute('data-yacht') : (document.body.getAttribute('data-yacht') || '');
  }

  function textOf(el) {
    var t = (el.textContent || '').replace(/\s+/g, ' ').trim() || el.getAttribute('aria-label') || '';
    return t.length > 80 ? t.slice(0, 80) : t;
  }

  /**
   * Send a lead event. Exposed as window.mycTrack(name, extra, el) so other scripts
   * (the WhatsApp booking forms in myc-site.js) can report with the same params.
   */
  function track(name, extra, el) {
    var params = {
      link_location: (extra && extra.link_location) || locationOf(el),
      page_path: window.location.pathname,
      transport_type: 'beacon'
    };
    if (el && el.href) params.link_url = el.href;
    if (el) params.link_text = textOf(el);
    var yacht = (extra && extra.yacht_name) || yachtOf(el);
    if (yacht) params.yacht_name = yacht;
    if (attr && name in ATTR_EVENTS) {
      params.ref_code = attr.lt.code;
      params.source_type = attr.lt.st;
      params.first_source_type = attr.ft.st;
    }
    logRef(name);
    if (extra) {
      for (var k in extra) if (Object.prototype.hasOwnProperty.call(extra, k) && extra[k] != null && extra[k] !== '') params[k] = extra[k];
    }
    if (!hasGtag()) return params;
    window.gtag('event', name, params);
    if (ADS.enabled && ADS.labels[name]) {
      window.gtag('event', 'conversion', { send_to: ADS.id + '/' + ADS.labels[name], transport_type: 'beacon' });
    }
    return params;
  }
  window.mycTrack = track;

  try {
    if (ADS.enabled && hasGtag() && Object.keys(ADS.labels).some(function (k) { return ADS.labels[k]; })) window.gtag('config', ADS.id);
  } catch (e) { /* analytics never blocks */ }

  function eventFor(a) {
    var href = a.getAttribute('href') || '';
    if (/^tel:/i.test(href)) return 'phone_click';
    if (/^mailto:/i.test(href)) return 'email_click';
    if (/(^|\/\/)(www\.)?(wa\.me|api\.whatsapp\.com|whatsapp\.com)\//i.test(href) || /^whatsapp:/i.test(href)) {
      // [data-modal] links carry the WhatsApp URL only as a no-JS fallback: with JS they open the modal
      // (reported as modal_open) and the modal's own WhatsApp button reports the real whatsapp_click.
      return a.hasAttribute('data-modal') ? 'modal_open' : 'whatsapp_click';
    }
    if (a.hasAttribute('data-modal')) return 'modal_open';
    return null;
  }

  function onClick(e) {
    if (e.type === 'auxclick' && e.button !== 1) return;
    var a = closest(e.target, 'a[href]');
    if (!a) return;
    tagLinks();
    try {
      var name = eventFor(a);
      if (name) track(name, null, a);
    } catch (err) { /* analytics never blocks */ }
  }

  // Capture phase: fires before any handler that might stop propagation.
  document.addEventListener('click', onClick, true);
  document.addEventListener('auxclick', onClick, true);
})();
