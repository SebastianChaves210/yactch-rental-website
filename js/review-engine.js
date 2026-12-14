/* Post-trip review draft engine. No network, no keys.
 *
 * Query parameters for the future texting bot. All of them are optional.
 * Broken or missing values are ignored. Nothing from the query string is
 * inserted as HTML.
 *
 *   name      First name, shown only in the greeting.
 *             Example: Maria. Extra words are ignored. Max 40 characters
 *             before cleaning. The literals "null" and "undefined" are ignored.
 *   boat      Fleet slug from seo-tools/ia.py FLEET.
 *             Example: 50-flybridge. Unknown slugs are ignored.
 *             A known slug preselects the "boat" chip and may be mentioned
 *             by its display name.
 *   trip      What the charter was. Preselects one chip.
 *             Accepted values (hyphens and spaces are stripped before lookup):
 *             sunset, captain, crew, skyline, views, sandbar, swim, swimming,
 *             music, boat, yacht, friends, party, celebration, birthday,
 *             bachelorette, bachelor, booking, jetski, jetskis.
 *   captain   Captain first name, or a short name. Example: Leo.
 *             Mentioned only when the captain chip is selected. A leading
 *             word "captain" is removed so the draft does not say it twice.
 *             Max 3 words.
 *
 * Example:
 *   /review?name=Maria&boat=50-flybridge&trip=sunset&captain=Leo
 *
 * Drafts are built only from the chips the customer leaves on, plus the
 * optional note they type, plus the boat display name and captain name when
 * those are safe to mention. The same wording is not repeated in this
 * browser: seen hashes live in memory, sessionStorage, and localStorage.
 * Only hashes are stored, never the note or the name.
 */
(function (root) {
  var GOOGLE = "https://g.page/r/CU-KKQL5ef4MEBM/review";
  var SEEN_KEY = "mycReviewSeenV1";

  /* Display names copied from FLEET in seo-tools/ia.py. Keep them in sync. */
  var BOATS = {
    "50-flybridge": "50' Flybridge",
    "85-empire": "85' Empire II with Jacuzzi",
    "75-aicon": "75' Aicon",
    "65-azimut-lchaim": "65' Azimut L'chaim",
    "62-anvera": "62' Anvera",
    "55-azimut": "55' Azimut",
    "50-isabella": "50' Isabella",
    "28-axopar-brabus": "28' Axopar Brabus Edition",
    "25-yamaha-255xd": "25' Yamaha 255XD"
  };

  var TRIPS = {
    sunset: "sunset",
    sunsets: "sunset",
    captain: "captain",
    crew: "captain",
    skyline: "skyline",
    views: "skyline",
    view: "skyline",
    sandbar: "sandbar",
    swim: "swimming",
    swimming: "swimming",
    music: "music",
    boat: "boat",
    yacht: "boat",
    friends: "friends",
    friend: "friends",
    party: "friends",
    celebration: "friends",
    celebrate: "friends",
    birthday: "friends",
    bachelorette: "friends",
    bachelor: "friends",
    booking: "booking",
    booked: "booking",
    easy: "booking",
    jetski: "jetskis",
    jetskis: "jetskis"
  };

  function emptyQuery() {
    return { name: "", captain: "", boatSlug: "", boatName: "", trip: "", chips: [] };
  }

  function copy() {
    var all = root.MYC_REVIEW_COPY || (typeof globalThis !== "undefined" ? globalThis.MYC_REVIEW_COPY : null);
    if (!all || !all.en) throw new Error("review copy missing");
    return all.en;
  }

  function clip(s, n) {
    return Array.from(String(s || "")).slice(0, n).join("");
  }

  function stripTags(s) {
    return String(s || "").replace(/<[^>]*>/g, " ");
  }

  function lettersOnly(s) {
    try {
      return s.replace(/[^\p{L}\p{M}'’.\s]/gu, "");
    } catch (e) {
      return s.replace(/[^A-Za-z\u00C0-\u024F'’.\s]/g, "");
    }
  }

  function tidyPerson(raw, maxWords) {
    var s = clip(raw, 80);
    s = stripTags(s);
    s = s.replace(/[\u0000-\u001f\u007f]/g, " ");
    s = s.replace(/[\u2010-\u2015\u2212]/g, " ");
    s = s.replace(/-/g, " ");
    s = lettersOnly(s);
    s = s.replace(/\.+/g, " ").replace(/\s+/g, " ").trim();
    if (!s) return "";
    var lower = s.toLowerCase();
    if (lower === "undefined" || lower === "null" || lower === "captain") return "";
    var parts = s.split(" ").filter(Boolean).slice(0, maxWords);
    s = clip(parts.join(" "), 40);
    if (!s) return "";
    if (s === s.toLowerCase() || s === s.toUpperCase()) {
      s = s.charAt(0).toLocaleUpperCase() + s.slice(1).toLocaleLowerCase();
    }
    return s;
  }

  function tidyCaptain(raw) {
    var s = tidyPerson(raw, 4);
    if (!s) return "";
    var parts = s.split(" ");
    if (parts[0].toLowerCase() === "captain") parts.shift();
    s = parts.slice(0, 3).join(" ");
    if (!s || s.toLowerCase() === "captain") return "";
    return s;
  }

  function tidySlug(raw) {
    var s = stripTags(clip(raw, 80)).toLowerCase();
    s = s.replace(/[^a-z0-9-]/g, "");
    return s.slice(0, 40);
  }

  function tidyTrip(raw) {
    var s = stripTags(clip(raw, 80)).toLowerCase();
    s = s.replace(/[^a-z]/g, "");
    return s.slice(0, 40);
  }

  function tidyNote(raw) {
    var s = clip(raw, 240);
    s = stripTags(s);
    s = s.replace(/[\u0000-\u001f\u007f]/g, " ");
    s = s.replace(/[\u2013\u2014\u2015]/g, ",");
    s = s.replace(/\s+/g, " ").trim();
    if (s.length > 180) {
      s = s.slice(0, 180);
      s = s.replace(/\s+\S*$/, "").trim();
    }
    return s;
  }

  function readQuery(search) {
    try {
      var q = String(search || "");
      if (q.charAt(0) === "?") q = q.slice(1);
      var bag = {};
      if (q) {
        q.split("&").forEach(function (part) {
          if (!part) return;
          var i = part.indexOf("=");
          var key = i < 0 ? part : part.slice(0, i);
          var val = i < 0 ? "" : part.slice(i + 1);
          try {
            key = decodeURIComponent(key.replace(/\+/g, " "));
            val = decodeURIComponent(val.replace(/\+/g, " "));
          } catch (e) {
            return;
          }
          bag[key] = val;
        });
      }
      var name = tidyPerson(bag.name, 1);
      var captain = tidyCaptain(bag.captain);
      var slug = tidySlug(bag.boat);
      var boatName = Object.prototype.hasOwnProperty.call(BOATS, slug) ? BOATS[slug] : "";
      var trip = tidyTrip(bag.trip);
      var chip = TRIPS[trip] || "";
      var chips = [];
      if (chip) chips.push(chip);
      if (boatName && chips.indexOf("boat") === -1) chips.push("boat");
      return {
        name: name,
        captain: captain,
        boatSlug: boatName ? slug : "",
        boatName: boatName,
        trip: chip ? trip : "",
        chips: chips
      };
    } catch (e) {
      return emptyQuery();
    }
  }

  function pick(arr, rng) {
    return arr[Math.floor(rng() * arr.length)];
  }

  function shuffle(arr, rng) {
    var a = arr.slice();
    var i, j, t;
    for (i = a.length - 1; i > 0; i--) {
      j = Math.floor(rng() * (i + 1));
      t = a[i];
      a[i] = a[j];
      a[j] = t;
    }
    return a;
  }

  function fill(template, ctx) {
    return String(template).split("{boat}").join(ctx.boat || "").split("{captain}").join(ctx.captain || "");
  }

  function punctuate(s) {
    s = String(s || "").replace(/\s+/g, " ").trim();
    if (!s) return "";
    s = s.charAt(0).toLocaleUpperCase() + s.slice(1);
    if (!/[.!?]$/.test(s)) s += ".";
    return s;
  }

  function hasEmoji(s) {
    try {
      return /\p{Extended_Pictographic}/u.test(s);
    } catch (e) {
      return String(s).indexOf("\u2728") !== -1;
    }
  }

  function joinList(items) {
    if (items.length <= 1) return items[0] || "";
    if (items.length === 2) return items[0] + " and " + items[1];
    return items.slice(0, -1).join(", ") + ", and " + items[items.length - 1];
  }

  function knownChips(ids, C) {
    var out = [];
    (ids || []).forEach(function (id) {
      if (C.chips[id] && out.indexOf(id) === -1) out.push(id);
    });
    return out;
  }

  function chipSentence(id, tone, ctx, rng, used, C) {
    var bank;
    if (id === "captain" && ctx.captain) bank = C.captainNamed[tone];
    else if (id === "boat" && ctx.boat) bank = C.boatNamed[tone];
    else bank = C.chips[id][tone];
    var choice = pick(bank, rng);
    var guard = 0;
    while (used.has(choice) && guard < 8) {
      choice = pick(bank, rng);
      guard++;
    }
    used.add(choice);
    return fill(choice, ctx);
  }

  function chipAtom(id, ctx, C) {
    if (id === "captain" && ctx.captain) return "Captain " + ctx.captain + " and the crew";
    if (id === "boat" && ctx.boat) return "the " + ctx.boat;
    return C.chips[id].list;
  }

  function listSentence(ids, tone, ctx, rng, C) {
    if (ids.length === 1) return chipSentence(ids[0], tone, ctx, rng, new Set(), C);
    var atoms = ids.map(function (id) { return chipAtom(id, ctx, C); });
    var frame = pick(C.listFrames[tone], rng);
    return frame.split("{list}").join(joinList(atoms));
  }

  function chooseOpener(tone, ctx, rng, C) {
    var boatOn = ctx.chips.indexOf("boat") !== -1;
    var useBoat = ctx.boat && rng() < (boatOn ? 0.28 : 0.62);
    var bank = useBoat ? C.openersBoat[tone] : C.openers[tone];
    return fill(pick(bank, rng), ctx);
  }

  function compose(ctx, rng) {
    var C = copy();
    var tone = pick(["excited", "relaxed", "sweet"], rng);
    var longForm = rng() < 0.52;
    var chips = shuffle(knownChips(ctx.chips, C), rng);
    var note = tidyNote(ctx.note);
    var max = longForm ? 5 : 2;
    var withNote = !!note;
    var useOpener = !(!longForm && withNote);
    var useCloser = !!longForm;
    var reserve = (useOpener ? 1 : 0) + (withNote ? 1 : 0) + (useCloser ? 1 : 0);
    var room = max - reserve;
    if (room < 1) room = 1;
    var used = new Set();
    var vivid = [];

    if (!chips.length) {
      vivid.push(pick(C.generic[tone], rng));
    } else if (chips.length === 1) {
      vivid.push(chipSentence(chips[0], tone, ctx, rng, used, C));
      if (longForm && room >= 2 && rng() < 0.55) {
        vivid.push(chipSentence(chips[0], tone, ctx, rng, used, C));
      }
    } else if (longForm && chips.length <= room) {
      chips.forEach(function (id) {
        vivid.push(chipSentence(id, tone, ctx, rng, used, C));
      });
    } else if (longForm && room >= 2) {
      vivid.push(chipSentence(chips[0], tone, ctx, rng, used, C));
      vivid.push(listSentence(chips.slice(1), tone, ctx, rng, C));
    } else {
      vivid.push(listSentence(chips, tone, ctx, rng, C));
    }

    if (vivid.length > room) {
      vivid = [chips.length === 1
        ? chipSentence(chips[0], tone, ctx, rng, used, C)
        : (chips.length ? listSentence(chips, tone, ctx, rng, C) : pick(C.generic[tone], rng))];
    }

    var out = [];
    if (useOpener) out.push(chooseOpener(tone, ctx, rng, C));
    vivid.forEach(function (line) { out.push(line); });
    if (withNote) out.push(note);
    if (useCloser && out.length < max) out.push(pick(C.closers[tone], rng));
    while (longForm && out.length < 3 && out.length < max) out.push(pick(C.generic[tone], rng));
    if (!longForm && !withNote && vivid.length && rng() < 0.18) out = [vivid[0]];

    var text = out.map(punctuate).join(" ");
    if (!hasEmoji(text) && rng() < (C.emojiRate || 0)) text += " " + C.emoji;
    return text;
  }

  function bare(text) {
    var mark = "\u2728";
    try { mark = copy().emoji || mark; } catch (e) {}
    return String(text || "").split(mark).join("").replace(/\s+/g, " ").trim();
  }

  function hash(s) {
    var h = 5381;
    var i;
    for (i = 0; i < s.length; i++) h = ((h << 5) + h) ^ s.charCodeAt(i);
    return (h >>> 0).toString(36);
  }

  function normalize(ctx) {
    ctx = ctx || {};
    return {
      chips: Array.isArray(ctx.chips) ? ctx.chips.slice() : [],
      boat: typeof ctx.boat === "string" ? ctx.boat : "",
      captain: typeof ctx.captain === "string" ? ctx.captain : "",
      note: typeof ctx.note === "string" ? ctx.note : ""
    };
  }

  function nextDraft(ctx, seen, rng) {
    var rand = typeof rng === "function" ? rng : Math.random;
    var safe = normalize(ctx);
    var text = "";
    var id = "";
    var i;
    for (i = 0; i < 80; i++) {
      try {
        text = compose(safe, rand);
      } catch (e) {
        try { text = copy().ui.fallback; } catch (e2) { text = "We had a really nice time on the water."; }
      }
      id = hash(bare(text));
      if (!seen || !seen.has(id)) break;
    }
    return { text: text, id: id };
  }

  function readStore(store) {
    try {
      var raw = store.getItem(SEEN_KEY);
      var arr = raw ? JSON.parse(raw) : [];
      return Array.isArray(arr) ? arr : [];
    } catch (e) {
      return [];
    }
  }

  function loadSeen() {
    var s = new Set();
    if (typeof window === "undefined") return s;
    readStore(window.sessionStorage).forEach(function (h) { s.add(h); });
    readStore(window.localStorage).forEach(function (h) { s.add(h); });
    return s;
  }

  function remember(seen) {
    if (typeof window === "undefined" || !seen) return;
    var arr = [];
    seen.forEach(function (h) { arr.push(h); });
    if (arr.length > 400) arr = arr.slice(arr.length - 400);
    var raw = JSON.stringify(arr);
    try { window.sessionStorage.setItem(SEEN_KEY, raw); } catch (e) {}
    try { window.localStorage.setItem(SEEN_KEY, raw); } catch (e2) {}
  }

  var api = {
    GOOGLE: GOOGLE,
    BOATS: BOATS,
    readQuery: readQuery,
    compose: compose,
    nextDraft: nextDraft,
    loadSeen: loadSeen,
    remember: remember,
    hash: hash,
    bare: bare,
    tidyNote: tidyNote
  };

  root.MycReview = api;
  if (typeof module === "object" && module.exports) module.exports = api;
})(typeof globalThis !== "undefined" ? globalThis : this);
