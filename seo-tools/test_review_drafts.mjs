/* Draft engine checks for /review. Run: node seo-tools/test_review_drafts.mjs */
import fs from "fs";
import { createRequire } from "module";

const require = createRequire(import.meta.url);
require("../js/review-copy.en.js");
const engine = require("../js/review-engine.js");
const COPY = globalThis.MYC_REVIEW_COPY.en;

let failed = 0;
function assert(cond, msg) {
  if (!cond) {
    failed += 1;
    console.error("FAIL:", msg);
  }
}

const DASH = /[\u2010-\u2015\u2212-]/;
const EMOJI = /\p{Extended_Pictographic}/u;
const CHIP = {
  sunset: /\bsunset\b/i,
  captain: /\bcaptain\b|\bcrew\b/i,
  skyline: /\bskyline\b/i,
  sandbar: /\bsandbar\b/i,
  swimming: /\bswims?\b|\bswimming\b|\bswam\b/i,
  music: /\bmusic\b|\bplaylist\b|\bsongs?\b/i,
  boat: /\bboat\b/i,
  friends: /\bfriends\b|\bcelebrat/i,
  booking: /\bbook(?:ing|ed)?\b/i,
  jetskis: /\bjet skis?\b/i
};

function walk(node, fn, path) {
  if (typeof node === "string") fn(node, path);
  else if (Array.isArray(node)) node.forEach((v, i) => walk(v, fn, path + "[" + i + "]"));
  else if (node && typeof node === "object") {
    Object.keys(node).forEach((k) => {
      if (k === "emoji") return;
      walk(node[k], fn, path ? path + "." + k : k);
    });
  }
}

walk(COPY, (s, path) => {
  assert(!DASH.test(s), "dash in copy " + path + ": " + s);
  assert(!s.includes("#"), "hash in copy " + path);
  assert(!/\d/.test(s), "digit in copy " + path + ": " + s);
  assert(!EMOJI.test(s), "emoji in copy " + path);
  if (!path.startsWith("ui")) {
    assert(!/\$|\bdollars?\b|\bguests?\b|\bpassengers?\b|\bpeople\b|\bdiscount|\breward|\bcoupon|\bpromo\b|\bfree\b/i.test(s), "banned word in " + path + ": " + s);
  }
});

function plain(line) {
  return line.split("{boat}").join("NAME").split("{captain}").join("PERSON");
}

for (const id of COPY.chipOrder) {
  for (const tone of ["excited", "relaxed", "sweet"]) {
    for (const line of COPY.chips[id][tone]) {
      assert(CHIP[id].test(line), id + " phrase missing its word: " + line);
    }
    if (id === "captain") {
      for (const line of COPY.captainNamed[tone]) {
        assert(/\{captain\}/.test(line) && CHIP.captain.test(line), "named captain: " + line);
        assert(!CHIP.boat.test(line) && !CHIP.sunset.test(line) && !CHIP.booking.test(line), "named captain leaks: " + line);
      }
    }
    if (id === "boat") {
      for (const line of COPY.boatNamed[tone]) {
        assert(line.includes("{boat}"), "named boat missing token: " + line);
        assert(!/\bboat\b/i.test(plain(line)), "named boat says boat: " + line);
      }
    }
  }
  assert(CHIP[id].test(COPY.chips[id].list) || id === "boat" || id === "captain", "list atom " + id);
}

const neutralBanks = [COPY.openers, COPY.generic, COPY.closers, COPY.listFrames];
for (const bank of neutralBanks) {
  for (const tone of Object.keys(bank)) {
    for (const line of bank[tone]) {
      for (const id of Object.keys(CHIP)) {
        assert(!CHIP[id].test(line), "neutral line claims " + id + ": " + line);
      }
    }
  }
}
for (const tone of Object.keys(COPY.openersBoat)) {
  for (const line of COPY.openersBoat[tone]) {
    assert(line.includes("{boat}"), "boat opener missing token: " + line);
    assert(!/\bboat\b/i.test(plain(line)), "boat opener says boat: " + line);
    for (const id of Object.keys(CHIP)) {
      if (id === "boat") continue;
      assert(!CHIP[id].test(line), "boat opener claims " + id + ": " + line);
    }
  }
}

const ia = fs.readFileSync(new URL("./ia.py", import.meta.url), "utf8");
const fleet = ia.slice(ia.indexOf("FLEET = ["), ia.indexOf("FLEET_BY_OLD"));
const pairs = [...fleet.matchAll(/slug="([^"]+)", name="([^"]+)"/g)];
assert(pairs.length === Object.keys(engine.BOATS).length, "boat count " + pairs.length);
for (const [, slug, name] of pairs) {
  assert(engine.BOATS[slug] === name, "boat mismatch " + slug + " js=" + engine.BOATS[slug] + " py=" + name);
}

function audit(text, ctx) {
  const bare = engine.bare(text);
  assert(!DASH.test(bare), "dash in draft: " + bare);
  assert(!bare.includes("#"), "hash in draft: " + bare);
  assert((bare.match(EMOJI) || []).length === 0, "emoji inside words: " + bare);
  assert((text.match(EMOJI) || []).length <= 1, "more than one emoji: " + text);
  assert(!/\$|\bdollars?\b|\bguests?\b|\bpassengers?\b|\bpeople\b|\bdiscount|\breward|\bcoupon|\bpromo\b|\bfree\b/i.test(bare), "banned word in draft: " + bare);
  let stripped = bare;
  for (const name of Object.values(engine.BOATS)) stripped = stripped.split(name).join(" ");
  if (ctx.captain) stripped = stripped.split(ctx.captain).join(" ");
  assert(!/\d/.test(stripped), "unexpected digit in draft: " + bare);
  for (const id of Object.keys(CHIP)) {
    const on = ctx.chips.includes(id);
    if (!on && CHIP[id].test(bare)) assert(false, "unselected " + id + " in: " + bare);
  }
  for (const id of ctx.chips) {
    if (id === "boat" && ctx.boat) assert(bare.includes(ctx.boat), "missing boat name: " + bare);
    else if (id === "captain" && ctx.captain) assert(bare.includes(ctx.captain) && CHIP.captain.test(bare), "missing captain: " + bare);
    else assert(CHIP[id].test(bare), "missing " + id + " in: " + bare);
  }
  if (ctx.note) {
    const note = ctx.note.charAt(0).toLocaleUpperCase() + ctx.note.slice(1);
    const withPeriod = /[.!?]$/.test(note) ? note : note + ".";
    assert(bare.includes(withPeriod), "missing note in: " + bare);
  }
  const sentences = bare.split(/(?<=[.!?])\s+/).filter(Boolean);
  assert(sentences.length >= 1 && sentences.length <= 5, "sentence count " + sentences.length + ": " + bare);
}

const ids = COPY.chipOrder.slice();
const boats = Object.values(engine.BOATS);
const seen = new Set();
const texts = new Set();
for (let i = 0; i < 400; i++) {
  const chips = ids.filter(() => Math.random() < 0.45);
  const boat = Math.random() < 0.55 ? boats[i % boats.length] : "";
  const captain = Math.random() < 0.4 ? "Leo" : "";
  const note = i % 8 === 0 ? "the water was so clear" : "";
  const ctx = { chips, boat, captain, note };
  const draft = engine.nextDraft(ctx, seen);
  assert(!seen.has(draft.id), "repeated id " + draft.id + " :: " + draft.text);
  assert(!texts.has(engine.bare(draft.text)), "repeated text: " + draft.text);
  seen.add(draft.id);
  texts.add(engine.bare(draft.text));
  audit(draft.text, ctx);
}
assert(texts.size === 400, "unique count " + texts.size);

const space = new Set();
const fixed = { chips: ["sunset", "captain", "music"], boat: "50' Flybridge", captain: "Leo", note: "" };
for (let i = 0; i < 250; i++) {
  const d = engine.nextDraft(fixed, space);
  space.add(d.id);
}
assert(space.size >= 200, "combination space too small: " + space.size);

const q = engine.readQuery("?name=%3Cimg%20src%3Dx%20onerror%3Dalert(1)%3EMaria&boat=50-flybridge&trip=sunset&captain=Leo%3Cscript%3E");
assert(q.name === "Maria", "name sanitize " + q.name);
assert(q.boatName === "50' Flybridge", "boat " + q.boatName);
assert(q.captain === "Leo", "captain " + q.captain);
assert(q.chips.includes("sunset") && q.chips.includes("boat"), "chips " + q.chips.join(","));

const broken = engine.readQuery("?name=null&boat=nope%22%3E%3Cimg&trip=not-a-real-trip&captain=%3Cscript%3E");
assert(broken.name === "" && broken.boatName === "" && broken.chips.length === 0, "broken query " + JSON.stringify(broken));
assert(engine.readQuery("?name=maria%20garcia").name === "Maria", "first name");
assert(engine.readQuery("?trip=jet-ski").chips[0] === "jetskis", "jet ski alias");
assert(engine.readQuery("?trip=birthday").chips[0] === "friends", "birthday alias");
assert(engine.readQuery("").chips.length === 0, "empty query");

const noted = engine.nextDraft({ chips: ["sunset"], boat: "", captain: "", note: "<b>the water was glassy</b>" }, new Set());
assert(noted.text.includes("The water was glassy."), "note cleaned: " + noted.text);
assert(!noted.text.includes("<"), "tag leaked: " + noted.text);

const html = fs.readFileSync(new URL("../review.html", import.meta.url), "utf8");
assert(html.includes('content="noindex, nofollow"'), "noindex");
assert(html.includes('href="https://miamiyachtcollective.com/review"'), "canonical");
assert(!html.includes("\u2013") && !html.includes("\u2014"), "html dash");
assert((html.match(/<h1\b/g) || []).length === 1, "one h1");
assert(!/\bguests?\b/i.test(html), "guest in html");
assert(html.includes(engine.GOOGLE), "google url");
assert(!html.includes("googletagmanager"), "no extra tracking");

const vercel = JSON.parse(fs.readFileSync(new URL("../vercel.json", import.meta.url), "utf8"));
const rewrite = (vercel.rewrites || []).find((r) => r.source === "/review");
assert(rewrite && rewrite.destination === "/review.html", "rewrite missing");
const redirect = (vercel.redirects || []).find((r) => r.source === "/review.html");
assert(redirect && redirect.destination === "/review" && redirect.statusCode === 301, "redirect missing");
const header = (vercel.headers || []).find((h) => h.source === "/review");
assert(header && header.headers.some((h) => h.key === "X-Robots-Tag" && h.value.includes("noindex")), "robots header");
const sm = fs.readFileSync(new URL("../sitemap.xml", import.meta.url), "utf8");
assert(!sm.includes("miamiyachtcollective.com/review"), "review leaked into sitemap");

const title = html.match(/<title>([^<]*)<\/title>/)[1];
assert(title.length <= 60 && !/\d{4}/.test(title), "title " + title.length + " " + title);

if (failed) {
  console.error(failed + " failed");
  process.exit(1);
}
console.log("ok", texts.size, "unique drafts;", space.size, "from one sunset/captain/music context");
