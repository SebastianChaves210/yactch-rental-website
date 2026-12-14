/*
 * Miami Yacht Collective - /review (post-trip Google review helper).
 * Plain client-side script: no server, no AI API, no keys. Copy lives in /js/myc-review-strings.js.
 *
 * ============================================================================
 * URL PARAMETERS (for the texting bot that will send this link after a trip)
 * ============================================================================
 * All four are optional. Any of them can be missing, empty or garbage: the page then falls back to
 * the neutral version and never breaks. Values are URL-encoded as usual (encodeURIComponent).
 *
 *   /review?name=Maria&boat=50-flybridge&trip=sunset&captain=Leo
 *
 *   name     Customer's first name. Shown in the greeting only ("Thank you for sailing with us, Maria.").
 *            Never written into the draft, never stored, never sent to analytics.
 *            Letters, spaces, hyphen, apostrophe, period. Max 24 characters.
 *
 *   boat     Yacht slug, exactly as in the yacht page URL: 50-flybridge, 85-empire, 75-aicon,
 *            65-azimut-lchaim, 62-anvera, 55-azimut, 50-isabella, 28-axopar-brabus, 25-yamaha-255xd
 *            (the short keys from seo-tools/ia.py FLEET also work: flybridge, empire, aicon ...).
 *            A known slug preselects the "boat" chip, labels it with the boat's name and lets the draft
 *            say "the 50' Isabella". An unknown slug is ignored. The slug -> name map is the JSON block
 *            #rv-boats in review.html, generated from FLEET by: python3 seo-tools/build_review.py
 *
 *   trip     Preselects chips. Either chip ids or a trip type, comma-separated, e.g. trip=sunset or
 *            trip=sandbar,jetskis. Chip ids: sunset, captain, skyline, sandbar, swimming, music, boat,
 *            friends, booking, jetskis. Trip types understood: sunset-cruise (sunset), haulover (sandbar),
 *            swim (swimming), party / bachelorette / bachelor / celebration (friends), sightseeing / tour
 *            (skyline), jetski / jet-ski (jetskis). Anything else is ignored. "birthday" is deliberately
 *            not mapped: a birthday is not always "with friends". Send trip=friends when it was.
 *
 *   captain  Captain's first name. Does NOT preselect anything. If the customer taps the captain chip,
 *            the chip reads "Captain Leo and the crew" and the draft may say "Captain Leo".
 *            Same character rules as name. Max 24 characters.
 *
 *   lang     Reserved. "es" / "pt-BR" will switch the copy once those blocks exist in the strings file.
 *
 * Every value is treated as plain text: stripped to the allowed characters, length-limited and only
 * ever inserted with textContent / .value (never innerHTML).
 * ============================================================================
 */
(function (root) {
  'use strict';

  /* ------------------------------------------------------------------ sanitizers */

  var NAME_STRIP;
  try { NAME_STRIP = new RegExp("[^\\p{L}\\p{M} .'\\-]", 'gu'); }
  catch (e) { NAME_STRIP = /[^A-Za-zÀ-ɏḀ-ỿ .'\-]/g; }

  /* A person's first name: letters only, short, tidy capitals. Returns '' when nothing usable is left. */
  function cleanName(v, max) {
    if (typeof v !== 'string') return '';
    v = v.slice(0, 200).replace(/[‘’ʼ]/g, "'").replace(NAME_STRIP, ' ');
    v = v.replace(/\s+/g, ' ').replace(/([.'\-])[.'\-]+/g, '$1').replace(/^[ .'\-]+|[ .'\-]+$/g, '');
    if (v.length > (max || 24)) v = v.slice(0, max || 24).replace(/[ .'\-]+$/, '');
    if (!/[^ .'\-]/.test(v)) return '';              // only punctuation left: no usable name
    if (v === v.toLowerCase() || v === v.toUpperCase()) {
      v = v.toLowerCase().replace(/(^|[ \-])([^ \-])/g, function (m, a, b) { return a + b.toUpperCase(); });
    }
    return v;
  }

  /* A slug or a comma-separated list of slugs. */
  function cleanSlug(v, max) {
    if (typeof v !== 'string') return '';
    return v.slice(0, 200).toLowerCase().replace(/[\s_]+/g, '-').replace(/[^a-z0-9,\-]/g, '').slice(0, max || 80);
  }

  /* The customer's own words from the "Anything else?" field, tidied into one sentence. */
  function cleanExtra(v) {
    if (typeof v !== 'string') return '';
    v = v.replace(/[\u0000-\u001F\u007F<>]/g, ' ').replace(/\s+/g, ' ').replace(/^\s+|\s+$/g, '').slice(0, 160);
    if (!v) return '';
    v = v.charAt(0).toUpperCase() + v.slice(1);
    if (/[A-Za-z0-9À-ɏ)"']$/.test(v)) v += '.';
    return v;
  }

  function readParams(search) {
    var out = {}, q = String(search || '').replace(/^\?/, ''), parts = q ? q.split('&') : [], i, kv, k, v;
    for (i = 0; i < parts.length && i < 20; i++) {
      kv = parts[i].split('=');
      try {
        k = decodeURIComponent(kv[0].replace(/\+/g, ' ')).toLowerCase();
        v = decodeURIComponent(kv.slice(1).join('=').replace(/\+/g, ' '));
      } catch (e) { continue; }   // a broken %-escape just drops that one parameter
      if (!(k in out)) out[k] = v;
    }
    return out;
  }

  var TRIP_TO_CHIP = {
    'sunset-cruise': 'sunset', 'sunsets': 'sunset',
    'haulover': 'sandbar', 'sandbar-party': 'sandbar',
    'swim': 'swimming',
    'party': 'friends', 'bachelorette': 'friends', 'bachelor': 'friends', 'celebration': 'friends',
    'sightseeing': 'skyline', 'tour': 'skyline',
    'jetski': 'jetskis', 'jet-ski': 'jetskis', 'jet-skis': 'jetskis'
  };

  /* ------------------------------------------------------------------ DRAFT ENGINE
   * compose(sel, tone, shape) -> { pre: [sentences], post: [sentences], emoji: '' }
   *   sel    { chips: [chip ids], captain: '', boat: '' }
   *   tone   'excited' | 'relaxed'
   *   shape  'short' (1 to 2 sentences) | 'medium' (2 to 3) | 'long' (3 to 5)
   * Only openers, closers and lines that belong to the chosen chips are used, so a draft can never
   * mention something the customer did not tap. The customer's own sentence goes between pre and post.
   */
  function makeEngine(bank, rnd) {
    rnd = rnd || Math.random;
    function pick(a) { return a[Math.floor(rnd() * a.length)]; }
    function shuffle(a) {
      a = a.slice();
      for (var i = a.length - 1, j, t; i > 0; i--) { j = Math.floor(rnd() * (i + 1)); t = a[i]; a[i] = a[j]; a[j] = t; }
      return a;
    }
    function cap(s) { return s.charAt(0).toUpperCase() + s.slice(1); }
    function fill(s, ctx) { return s.replace(/\{c\}/g, ctx.captain || '').replace(/\{b\}/g, ctx.boat || ''); }
    function chipBank(id, ctx) {
      var c = bank.chips[id];
      if (c && c.named && ((id === 'captain' && ctx.captain) || (id === 'boat' && ctx.boat))) return c.named;
      return c;
    }
    function line(id, tone, ctx) { return fill(pick(chipBank(id, ctx)[tone]), ctx); }
    function noun(id, ctx, asSubject) {
      var c = chipBank(id, ctx);
      return fill(pick((asSubject && c.ns) || c.n), ctx);
    }
    function join(items) {
      var n = items.length;
      if (n === 1) return items[0];
      if (n === 2) return items[0] + ' ' + bank.and + ' ' + items[1];
      return items.slice(0, n - 1).join(', ') + (rnd() < 0.3 ? ',' : '') + ' ' + bank.and + ' ' + items[n - 1];
    }
    function listSentence(pool, ids, ctx) {
      var ok = [], i, t, text, subject, nouns = [];
      for (i = 0; i < pool.length; i++) {
        t = pool[i];
        if (typeof t === 'string' || !t.min || ids.length >= t.min) ok.push(t);
      }
      t = pick(ok);
      text = typeof t === 'string' ? t : t.t;
      subject = text.indexOf('{Lc}') > -1;
      for (i = 0; i < ids.length; i++) nouns.push(noun(ids[i], ctx, subject));
      var L = join(nouns);
      return text.replace(/\{Lc\}/g, cap(L)).replace(/\{L\}/g, L);
    }

    function build(sel, tone, shape) {
      var ids = [], i, n, v = rnd(), pre = [], post = [], k, rest;
      var all = shuffle(sel.chips || []);
      for (i = 0; i < all.length; i++) if (bank.chips[all[i]]) ids.push(all[i]);
      n = ids.length;
      function O() { return pick(bank.openers[tone]); }
      function K() { return pick(bank.closers[tone]); }
      function ln(id) { return line(id, tone, sel); }

      if (n === 0) {
        pre = [O()];
        if (shape !== 'short' || v < 0.5) post = [K()];
      } else if (n === 1) {
        if (shape === 'long') { pre = [O(), ln(ids[0])]; post = [K()]; }
        else if (shape === 'short' && v < 0.34) pre = [listSentence(bank.fused[tone], ids, sel)];
        else if (v < 0.67) pre = [O(), ln(ids[0])];
        else { pre = [ln(ids[0])]; post = [K()]; }
      } else if (shape === 'short') {
        ids = ids.slice(0, 4);
        if (v < 0.4) pre = [listSentence(bank.fused[tone], ids, sel)];
        else if (v < 0.7) pre = [O(), listSentence(bank.lists[tone], ids, sel)];
        else { pre = [listSentence(bank.lists[tone], ids, sel)]; post = [K()]; }
      } else if (shape === 'medium') {
        rest = ids.slice(1);
        if (v < 0.5) pre = [O(), ln(ids[0]), listSentence(bank.alsoLists[tone], rest, sel)];
        else { pre = [ln(ids[0]), listSentence(bank.alsoLists[tone], rest, sel)]; post = [K()]; }
      } else {
        k = n <= 3 ? n : 2;                 // full sentences for up to three picks, the rest in one list
        pre = [O()];
        for (i = 0; i < k; i++) pre.push(ln(ids[i]));
        rest = ids.slice(k);
        if (rest.length) pre.push(listSentence(bank.alsoLists[tone], rest, sel));
        post = [K()];
      }
      return { pre: pre, post: post, emoji: '' };
    }

    /* How many rules a draft breaks: the brand named twice, or two sentences leaning on the same word. */
    function faults(d) {
      var s = d.pre.concat(d.post), low = [], i, g, w, hits, bad = 0, brand = 0, b = bank.brand.toLowerCase();
      for (i = 0; i < s.length; i++) { low.push(s[i].toLowerCase()); brand += low[i].split(b).length - 1; }
      if (brand > 1) bad += brand - 1;
      for (g = 0; g < bank.repeatGuard.length; g++) {
        hits = 0;
        for (i = 0; i < low.length; i++) {
          for (w = 0; w < bank.repeatGuard[g].length; w++) {
            if (low[i].indexOf(bank.repeatGuard[g][w]) > -1) { hits++; break; }
          }
        }
        if (hits > 1) bad += hits - 1;
      }
      return bad;
    }

    function key(d) { return hash(d.pre.concat(d.post).join(' ')); }

    /* isSeen(key) lets the caller reject drafts this customer has already been shown. */
    function compose(sel, tone, shape, isSeen) {
      var best = null, bestScore = 1e9, tries, d, score;
      for (tries = 0; tries < 120; tries++) {
        d = build(sel, tone, shape);
        score = faults(d) + (isSeen && isSeen(key(d)) ? 100 : 0);
        if (score < bestScore) { best = d; bestScore = score; }
        if (!score) break;
      }
      if (tone === 'excited' && rnd() < 0.22) {
        var pool = bank.emoji.any;
        if ((sel.chips || []).indexOf('sunset') > -1) pool = pool.concat(bank.emoji.sunset);
        best.emoji = pick(pool);
      }
      best.key = key(best);
      return best;
    }

    return { compose: compose, faults: faults };
  }

  function render(d, extra) {
    var s = d.pre.concat(extra ? [extra] : [], d.post).join(' ');
    return d.emoji ? s + ' ' + d.emoji : s;
  }

  function hash(s) {
    var h = 5381, i;
    s = s.toLowerCase().replace(/[^a-z0-9]+/g, ' ');
    for (i = 0; i < s.length; i++) h = ((h << 5) + h + s.charCodeAt(i)) | 0;
    return (h >>> 0).toString(36);
  }

  /* Exposed for tests (seo-tools/test_review_engine.js) and for debugging in the console. */
  root.MYC_REVIEW = {
    makeEngine: makeEngine, render: render, hash: hash,
    cleanName: cleanName, cleanSlug: cleanSlug, cleanExtra: cleanExtra, readParams: readParams
  };

  /* ------------------------------------------------------------------ PAGE */

  var d = root.document;
  if (!d || !d.getElementById || !d.getElementById('rv-chips')) return;

  var params = readParams(root.location.search);
  var ALL = root.MYC_REVIEW_STRINGS || {};
  var langKey = ({ es: 'es', 'pt': 'pt-BR', 'pt-br': 'pt-BR' })[cleanSlug(params.lang || '', 8)] || 'en';
  var S = ALL[langKey] || ALL.en;
  if (!S) return;                                    // strings file failed to load: the static page still works
  var UI = S.ui;
  if (langKey !== 'en') d.documentElement.lang = langKey;

  function $(id) { return d.getElementById(id); }
  var elChips = $('rv-chips'), elMore = $('rv-more'), elDraft = $('rv-draft'), elTa = $('rv-ta'),
      elGhost = $('rv-ghost'), elStale = $('rv-stale'), elCopy = $('rv-copy'), elAnother = $('rv-another'),
      elDock = $('rv-dock'), elCue = $('rv-cue'), elPost = $('rv-post'), elPostHint = $('rv-post-hint'),
      elStatus = $('rv-status'), elH1 = $('rv-h1');

  var reduce = false;
  try { reduce = root.matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e) {}

  /* ---- link details ---- */
  var custName = cleanName(params.name, 24);
  var captain = cleanName(params.captain, 24);
  var boats = {};
  try { boats = JSON.parse($('rv-boats').textContent) || {}; } catch (e) {}
  var boatSlug = cleanSlug(params.boat, 40);
  var boatName = Object.prototype.hasOwnProperty.call(boats, boatSlug) && typeof boats[boatSlug] === 'string' ? boats[boatSlug] : '';
  if (!boatName) boatSlug = '';

  /* ---- interface text from the strings file ---- */
  (function applyStrings() {
    var i, el, list = d.querySelectorAll('[data-t]');
    for (i = 0; i < list.length; i++) { el = list[i]; if (UI[el.getAttribute('data-t')]) el.textContent = UI[el.getAttribute('data-t')]; }
    list = d.querySelectorAll('[data-t-placeholder]');
    for (i = 0; i < list.length; i++) { el = list[i]; if (UI[el.getAttribute('data-t-placeholder')]) el.setAttribute('placeholder', UI[el.getAttribute('data-t-placeholder')]); }
    list = d.querySelectorAll('[data-t-aria]');
    for (i = 0; i < list.length; i++) { el = list[i]; if (UI[el.getAttribute('data-t-aria')]) el.setAttribute('aria-label', UI[el.getAttribute('data-t-aria')]); }
    if (UI.docTitle) d.title = UI.docTitle;
    elH1.textContent = custName ? UI.greetNamed.replace('{name}', custName) : UI.greet;
  })();

  /* ---- chips ---- */
  var chipEls = {}, selected = [];
  (function setupChips() {
    var btns = elChips.querySelectorAll('[data-chip]'), i, id, j, label;
    for (i = 0; i < btns.length; i++) {
      id = btns[i].getAttribute('data-chip');
      chipEls[id] = btns[i];
      label = '';
      for (j = 0; j < S.chips.length; j++) if (S.chips[j].id === id) label = S.chips[j].label;
      if (id === 'boat' && boatName) label = UI.chipBoat.replace('{b}', boatName);
      if (id === 'captain' && captain) label = UI.chipCaptain.replace('{c}', captain);
      if (label) btns[i].querySelector('.rv-chip-t').textContent = label;
    }
  })();

  function setChip(id, on) {
    var el = chipEls[id], at = selected.indexOf(id);
    if (!el) return;
    el.setAttribute('aria-pressed', on ? 'true' : 'false');
    if (on && at < 0) selected.push(id);
    if (!on && at > -1) selected.splice(at, 1);
  }

  /* ---- what this customer has already been shown (this visit + earlier visits on this phone) ---- */
  var SEEN_KEY = 'myc_review_seen_v1', seen = {}, seenList = [];
  try {
    seenList = JSON.parse(root.localStorage.getItem(SEEN_KEY) || '[]');
    if (!(seenList instanceof Array)) seenList = [];
    for (var si = 0; si < seenList.length; si++) seen[seenList[si]] = 1;
  } catch (e) { seenList = []; }
  function markSeen(k) {
    if (seen[k]) return;
    seen[k] = 1; seenList.push(k);
    if (seenList.length > 600) seenList = seenList.slice(-600);
    try { root.localStorage.setItem(SEEN_KEY, JSON.stringify(seenList)); } catch (e) {}   // private mode: session only
  }

  /* ---- draft state ---- */
  var engine = makeEngine(S.bank);
  var DECK = [['excited', 'medium'], ['relaxed', 'short'], ['excited', 'long'], ['relaxed', 'medium'], ['excited', 'short'], ['relaxed', 'long']];
  var deckPos = Math.random() < 0.5 ? 0 : 3;         // first draft is medium length, either tone
  var cur = null, dirty = false, shown = false, draftSeen = false, posted = false;

  function extra() { return cleanExtra(elMore.value); }
  function hasInput() { return selected.length > 0 || !!extra(); }

  function say(msg) { elStatus.textContent = ''; root.setTimeout(function () { elStatus.textContent = msg; }, 60); }

  function fit(animate) {
    var from = elTa.offsetHeight, to;
    elTa.style.transition = 'none';
    elTa.style.height = 'auto';
    to = elTa.scrollHeight + 2;
    if (animate && !reduce && from && Math.abs(from - to) > 1) {
      elTa.style.height = from + 'px';
      void elTa.offsetHeight;
      elTa.style.transition = '';
      elTa.style.height = to + 'px';
    } else {
      elTa.style.height = to + 'px';
      void elTa.offsetHeight;
      elTa.style.transition = '';
    }
  }

  function restart(el, cls) { el.classList.remove(cls); void el.offsetWidth; el.classList.add(cls); }

  function setText(text, fade) {
    if (elTa.value === text) return;
    if (fade && shown && !reduce) {
      elGhost.textContent = elTa.value;              // old text fades out on top while the new text fades in
      restart(elGhost, 'is-out');
      restart(elTa, 'is-in');
    }
    elTa.value = text;
    fit(fade);
  }

  function showDraft() {
    if (shown) return;
    shown = true;
    elDraft.hidden = false;
    elDock.hidden = false;
    void elDraft.offsetWidth;
    elDraft.classList.add('is-on');
    elDock.classList.add('is-on');
    try {                                            // already on screen (desktop, short pages): no cue needed
      var r = elTa.getBoundingClientRect();
      if (r.top < (root.innerHeight || d.documentElement.clientHeight) - 160) draftSeen = true;
    } catch (e) {}
    updateCue();
    track('review_draft');
  }
  function hideDraft() {
    if (!shown) return;
    shown = false; cur = null;
    elDraft.classList.remove('is-on'); elDock.classList.remove('is-on');
    elDraft.hidden = true; elDock.hidden = true;
    elTa.value = '';
  }
  function updateCue() { elCue.hidden = draftSeen || !shown || !('IntersectionObserver' in root); }

  function generate(fade) {
    var step = DECK[deckPos % DECK.length];
    cur = engine.compose({ chips: selected, captain: captain, boat: boatName }, step[0], step[1], function (k) { return !!seen[k]; });
    markSeen(cur.key);
    var first = !shown;
    setText(render(cur, extra()), fade && !first);
    showDraft();
    if (first) fit(false);
    elStale.hidden = true;
  }

  function picksChanged() {
    if (!hasInput()) { if (!dirty) hideDraft(); else elStale.hidden = true; return; }
    if (dirty && shown) { elStale.hidden = false; return; }
    dirty = false;
    generate(true);
  }

  /* ---- events ---- */
  elChips.addEventListener('click', function (e) {
    var t = e.target;
    while (t && t !== elChips && !(t.getAttribute && t.getAttribute('data-chip'))) t = t.parentNode;
    if (!t || t === elChips) return;
    var id = t.getAttribute('data-chip');
    setChip(id, t.getAttribute('aria-pressed') !== 'true');
    try { if (root.navigator.vibrate) root.navigator.vibrate(8); } catch (err) {}
    picksChanged();
  });

  var moreTimer = 0;
  elMore.addEventListener('input', function () {
    root.clearTimeout(moreTimer);
    moreTimer = root.setTimeout(function () {
      if (dirty && shown) { elStale.hidden = false; return; }
      if (!hasInput()) { hideDraft(); return; }
      if (cur && shown) setText(render(cur, extra()), false);   // same draft, only their sentence changes
      else generate(true);
    }, 450);
  });
  elMore.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.keyCode === 13) { e.preventDefault(); elMore.blur(); } });

  elTa.addEventListener('input', function () {
    dirty = elTa.value.replace(/\s+/g, '') !== '';
    if (!dirty) elStale.hidden = true;
    fit(false);
  });

  elAnother.addEventListener('click', function () {
    dirty = false;
    deckPos++;
    if (!hasInput() && !cur) return;
    generate(true);
    say(UI.saNewDraft);
    track('review_another');
  });

  /* ---- clipboard ---- */
  function legacyCopy(text) {
    var ta = d.createElement('textarea'), ok = false, active = d.activeElement, sel, range;
    ta.value = text;
    ta.setAttribute('readonly', '');
    ta.setAttribute('aria-hidden', 'true');
    ta.style.cssText = 'position:fixed;top:0;left:0;width:1px;height:1px;padding:0;border:0;opacity:0;font-size:16px;';
    d.body.appendChild(ta);
    try {
      if (/ip(hone|ad|od)/i.test(root.navigator.userAgent)) {     // older iOS Safari needs a real selection range
        ta.contentEditable = 'true';
        ta.readOnly = true;
        range = d.createRange();
        range.selectNodeContents(ta);
        sel = root.getSelection();
        sel.removeAllRanges();
        sel.addRange(range);
        ta.setSelectionRange(0, text.length);
      } else {
        ta.select();
      }
      ok = d.execCommand('copy');
    } catch (e) { ok = false; }
    d.body.removeChild(ta);
    try { if (active && active.focus && active !== d.body) active.focus({ preventScroll: true }); } catch (e2) {}
    return ok;
  }
  function modernCopy(text, done) {
    var nav = root.navigator;
    if (nav.clipboard && nav.clipboard.writeText && root.isSecureContext !== false) {
      try { nav.clipboard.writeText(text).then(function () { done(true); }, function () { done(false); }); return true; }
      catch (e) {}
    }
    return false;
  }
  /* The synchronous copy runs first: it completes inside the tap, which is what older iOS Safari and the
     in-app browsers that open from a text message need. The async Clipboard API is the second try. */
  function copy(text, done) {
    if (legacyCopy(text)) { done(true); return; }
    if (!modernCopy(text, done)) done(false);
  }
  function copyFailed() {
    try { elTa.focus(); elTa.setSelectionRange(0, elTa.value.length); } catch (e) {}
    say(UI.saCopyFail);
    elPostHint.textContent = UI.saCopyFail;
  }

  var copiedTimer = 0;
  function flashCopied() {
    elCopy.classList.add('is-done');
    elCopy.querySelector('.rv-btn-t').textContent = UI.copied;
    say(UI.saCopied);
    root.clearTimeout(copiedTimer);
    copiedTimer = root.setTimeout(function () {
      elCopy.classList.remove('is-done');
      elCopy.querySelector('.rv-btn-t').textContent = UI.copy;
    }, 2200);
  }

  elCopy.addEventListener('click', function () {
    var text = elTa.value;
    if (!text.replace(/\s+/g, '')) return;
    track('review_copy');
    copy(text, function (ok) { if (ok) flashCopied(); else copyFailed(); });
  });

  /* "Post on Google" is a real link (target=_blank), so no pop-up blocker or in-app browser can stop it.
     The copy has to finish before the new tab takes focus, so the synchronous path runs first. */
  elPost.addEventListener('click', function () {
    var text = elTa.value.replace(/^\s+|\s+$/g, '');
    track('review_post');
    posted = true;
    if (!text) return;
    copy(text, function (ok) { elPostHint.textContent = ok ? UI.postHintCopied : UI.postHint; });
  });
  d.addEventListener('visibilitychange', function () {
    if (posted && !d.hidden) { elPostHint.textContent = UI.postThanks; posted = false; }
  });

  /* ---- "your draft is ready" cue in the dock, until the draft has been on screen once ---- */
  elCue.addEventListener('click', function () {
    try { elDraft.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'center' }); }
    catch (e) { elDraft.scrollIntoView(); }
  });
  if ('IntersectionObserver' in root) {
    var io = new root.IntersectionObserver(function (entries) {
      for (var i = 0; i < entries.length; i++) {
        if (entries[i].isIntersecting && shown) { draftSeen = true; updateCue(); io.disconnect(); }
      }
    }, { threshold: 0.6 });
    io.observe(elTa);
  }

  /* ---- analytics: the site's own GA4 only. No name, no captain, no review text. ---- */
  function track(name) {
    if (typeof root.gtag !== 'function') return;
    try {
      root.gtag('event', name, {
        link_location: 'review',
        page_path: root.location.pathname,
        chips: selected.join(','),
        chip_count: selected.length,
        edited: dirty ? 'yes' : 'no',
        yacht_name: boatName || '(none)',
        transport_type: 'beacon'
      });
    } catch (e) {}
  }

  /* ---- preselect from the link ---- */
  (function preselect() {
    var i, t, list = cleanSlug(params.trip, 120).split(',');
    if (boatName) setChip('boat', true);
    for (i = 0; i < list.length && i < 12; i++) {
      t = list[i].replace(/^-+|-+$/g, '');
      if (TRIP_TO_CHIP[t]) t = TRIP_TO_CHIP[t];
      if (chipEls[t] && Object.prototype.hasOwnProperty.call(chipEls, t)) setChip(t, true);
    }
    if (selected.length) generate(false);
  })();

  root.addEventListener('resize', function () { if (shown) fit(false); });
  if (d.fonts && d.fonts.ready && d.fonts.ready.then) d.fonts.ready.then(function () { if (shown) fit(false); });
  d.documentElement.className += ' rv-js';
})(typeof window !== 'undefined' ? window : this);
