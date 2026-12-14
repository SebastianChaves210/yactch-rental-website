/*
 * Checks the /review draft engine and its phrase bank against the owner's writing rules.
 *   node seo-tools/test_review_engine.js
 * Exits 1 on any failure. No dependencies.
 */
'use strict';
const path = require('path');
const fs = require('fs');
const vm = require('vm');

const root = path.join(__dirname, '..');
const sandbox = { window: {} };
sandbox.window.window = sandbox.window;
vm.createContext(sandbox);
for (const f of ['js/myc-review-strings.js', 'js/myc-review.js']) {
  vm.runInContext(fs.readFileSync(path.join(root, f), 'utf8'), sandbox, { filename: f });
}
const R = sandbox.window.MYC_REVIEW;
const S = sandbox.window.MYC_REVIEW_STRINGS.en;
const bank = S.bank;

let failures = 0;
function fail(msg) { failures++; if (failures <= 40) console.log('FAIL  ' + msg); }
function ok(msg) { console.log('ok    ' + msg); }

/* seeded random so a failure can be reproduced */
function rng(seed) { let s = seed >>> 0; return () => { s = (s + 0x6D2B79F5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }

/* built from code points so this file itself stays free of dashes and arrows */
const ch = String.fromCharCode;
const DASH = new RegExp('[' + ch(0x2012) + '-' + ch(0x2015) + ch(0x2212) + ']');       // figure, en, em, bar, minus
const ARROW = new RegExp('[' + ch(0x2190) + '-' + ch(0x21FF) + ch(0x27A1) + ']');

/* ---------------------------------------------------------------- 1. every phrase in the bank */
const EMOJI = /[\u{1F000}-\u{1FAFF}\u{2600}-\u{27BF}\u{FE0F}]/u;
function allStrings(node, trail, out) {
  if (typeof node === 'string') out.push([trail, node]);
  else if (Array.isArray(node)) node.forEach((v, i) => allStrings(v, trail + '[' + i + ']', out));
  else if (node && typeof node === 'object') Object.keys(node).forEach(k => allStrings(node[k], trail + '.' + k, out));
  return out;
}
const phrases = allStrings({ ui: S.ui, chips: S.chips, bank: Object.assign({}, bank, { emoji: null }) }, 'en', []);
for (const [where, s] of phrases) {
  if (DASH.test(s)) fail(where + ' has an em or en dash: ' + s);
  if (ARROW.test(s) || /->|=>/.test(s)) fail(where + ' has an arrow: ' + s);
  if (/#/.test(s)) fail(where + ' has a hashtag: ' + s);
  if (/\$|\bUSD\b|\bdollars?\b|\bprice|\bcheap|\bafford|\bbargain|\bdiscount|\breward|\bfree\b|\bcoupon|\bpromo/i.test(s)) fail(where + ' mentions price, discount or reward: ' + s);
  if (/\b(guests?|people|persons?)\b|\b(\d+|two|three|four|five|six|seven|eight|nine|ten|twelve|dozen) of us\b/i.test(s)) fail(where + ' mentions a guest count or headcount: ' + s);
  if (where.indexOf('.bank.') > -1 && /\d/.test(s.replace('10/10', ''))) fail(where + ' has a number: ' + s);
  if (where.indexOf('.bank.') > -1 && EMOJI.test(s)) fail(where + ' has an emoji inside a phrase: ' + s);
}
ok(phrases.length + ' strings checked for dashes, arrows, hashtags, prices, headcounts, numbers, emoji');

/* a chip's lines must not talk about another chip */
const TOPIC = {
  sunset: /sunset/i, captain: /captain|crew/i, skyline: /skyline/i, sandbar: /sandbar/i,
  swimming: /swim|in the water|out of the water/i, music: /music|tunes|playlist/i,
  friends: /friend|celebrat/i, booking: /booking|to book|booked|setting (it|everything)/i, jetskis: /jet ?ski/i
};
const ids = S.chips.map(c => c.id);
for (const id of ids) {
  if (!bank.chips[id]) { fail('chip ' + id + ' has no phrase bank entry'); continue; }
  const own = allStrings(bank.chips[id], id, []);
  for (const [where, s] of own) {
    for (const other of Object.keys(TOPIC)) {
      if (other !== id && TOPIC[other].test(s)) fail(where + ' (chip ' + id + ') also talks about ' + other + ': ' + s);
    }
  }
}
for (const [where, s] of allStrings({ o: bank.openers, c: bank.closers, f: bank.fused, l: bank.lists, a: bank.alsoLists }, 'general', [])) {
  for (const other of Object.keys(TOPIC)) if (TOPIC[other].test(s)) fail(where + ' is a general line but talks about ' + other + ': ' + s);
  if (/\bboat was\b|\byacht was\b|\bweather\b|\bfood\b|\bdrinks?\b|\bchampagne\b/i.test(s)) fail(where + ' claims something specific: ' + s);
}
ok('chip lines stay on their own topic; general lines claim nothing specific');

/* ---------------------------------------------------------------- 2. generated drafts */
const TONES = ['excited', 'relaxed'], SHAPES = ['short', 'medium', 'long'];
const CAPTAIN = 'Zedekiah', BOAT = "50' Isabella";
function subsets(r, n) { const a = ids.slice().sort(() => r() - 0.5); return a.slice(0, n); }
function sentences(t) { return (t.match(/[^.!?]+[.!?]+/g) || [t]).length; }

let total = 0, withEmoji = 0, excited = 0;
const lens = { short: [], medium: [], long: [] };
for (let seed = 1; seed <= 6000; seed++) {
  const r = rng(seed);
  const eng = R.makeEngine(bank, r);
  const n = seed % 11;                               // 0..10 chips
  const chips = subsets(r, n);
  const tone = TONES[seed % 2], shape = SHAPES[seed % 3];
  const sel = { chips, captain: seed % 4 < 2 ? CAPTAIN : '', boat: seed % 5 < 3 ? BOAT : '' };
  const d = eng.compose(sel, tone, shape);
  const text = R.render(d, '');
  const where = 'seed ' + seed + ' [' + tone + '/' + shape + '/' + chips.join('+') + ']: ' + text;
  total++;
  if (tone === 'excited') excited++;
  if (!text.trim()) fail('empty draft, ' + where);
  if (/\{|\}|undefined|null|\s{2,}|\s[.,!]/.test(text)) fail('broken text, ' + where);
  if (DASH.test(text) || /[#$]/.test(text)) fail('dash, hashtag or price, ' + where);
  const em = (text.match(/[\u{1F000}-\u{1FAFF}\u{2600}-\u{27BF}]/gu) || []).length;
  if (em > 1) fail('more than one emoji, ' + where);
  if (em) { withEmoji++; if (tone !== 'excited') fail('emoji on a relaxed draft, ' + where); }
  if ((text.split(bank.brand).length - 1) > 1) fail('brand named twice, ' + where);
  for (const id of Object.keys(TOPIC)) {
    if (chips.indexOf(id) < 0 && TOPIC[id].test(text)) fail('mentions ' + id + ' which was not picked, ' + where);
  }
  if (chips.indexOf('captain') < 0 && text.indexOf(CAPTAIN) > -1) fail('captain named without the captain chip, ' + where);
  if (chips.indexOf('boat') < 0 && text.indexOf(BOAT) > -1) fail('boat named without the boat chip, ' + where);
  if (chips.indexOf('boat') < 0 && /(^|[.!?] )(The|That) boat\b|beautiful boat|nice boat|[Ww]ith the boat\b|the boat itself|that boat\b/.test(text)) fail('praises the boat without the boat chip, ' + where);
  if (shape !== 'short') for (const id of chips) {
    if (id !== 'boat' && !TOPIC[id].test(text)) fail(shape + ' draft dropped the pick ' + id + ', ' + where);
  }
  if (n >= 1) lens[shape].push(sentences(text));
  if (eng.faults(d) > 0 && n <= 4) fail('repeats a word across sentences (' + eng.faults(d) + '), ' + where);
}
ok(total + ' drafts generated across 0 to 10 picks, both tones, all three lengths');
for (const s of SHAPES) {
  const a = lens[s], min = Math.min.apply(null, a), max = Math.max.apply(null, a), avg = a.reduce((x, y) => x + y, 0) / a.length;
  console.log('      ' + s + ': ' + min + ' to ' + max + ' sentences, average ' + avg.toFixed(1));
  if (s === 'short' && max > 2) fail('short drafts run to ' + max + ' sentences');
  if (s === 'medium' && max > 3) fail('medium drafts run to ' + max + ' sentences');
  if (s === 'long' && (min < 3 || max > 5)) fail('long drafts run from ' + min + ' to ' + max + ' sentences');
}
const share = withEmoji / excited;
console.log('      emoji on ' + (share * 100).toFixed(0) + '% of excited drafts, never more than one');
if (share > 0.4 || share === 0) fail('emoji share out of range: ' + share);

/* ---------------------------------------------------------------- 3. variety and "never the same text twice" */
function distinct(chips, tries) {
  const seenTexts = new Set(), seenKeys = {};
  const eng = R.makeEngine(bank, rng(99 + chips.length));
  let repeats = 0;
  for (let i = 0; i < tries; i++) {
    const d = eng.compose({ chips, captain: '', boat: '' }, TONES[i % 2], SHAPES[i % 3], k => !!seenKeys[k]);
    if (seenKeys[d.key]) repeats++;
    seenKeys[d.key] = 1;
    seenTexts.add(R.render(d, ''));
  }
  return { size: seenTexts.size, repeats };
}
for (const [chips, tries] of [[['sunset'], 150], [['sunset', 'captain'], 2000], [['sunset', 'captain', 'music', 'sandbar'], 4000], [ids, 4000]]) {
  const res = distinct(chips, tries);
  console.log('      ' + chips.length + ' pick(s): ' + tries + ' taps on "Try another version" gave ' + res.size + ' different drafts, ' + res.repeats + ' repeats');
  if (res.repeats) fail('a draft repeated for ' + chips.join('+'));
}
ok('no draft repeats while unseen ones remain');

/* ---------------------------------------------------------------- 4. link parameters */
const P = R.readParams, N = R.cleanName;
const cases = [
  [N('Maria'), 'Maria'], [N('maria jose'), 'Maria Jose'], [N('JOSÉ'), 'José'], [N("O'Neil"), "O'Neil"],
  [N('<script>alert(1)</script>'), 'Script Alert Script'], [N('<img src=x onerror=alert(1)>'), 'Img Src X Onerror Alert'],
  [N('   '), ''], [N(''), ''], [N(undefined), ''], [N(null), ''], [N('12345'), ''], [N('!!!'), ''],
  [N('Maria' + ch(0x2014) + 'Jose'), 'Maria Jose'], [N('A'.repeat(500)).length <= 24, true],
  [N('Ana-María'), 'Ana-María'], [N('Leo\u0000\n\t'), 'Leo'], [N('javascript:alert(1)'), 'Javascript Alert'],
  [R.cleanSlug('50-Flybridge'), '50-flybridge'], [R.cleanSlug('../../etc/passwd'), 'etcpasswd'], [R.cleanSlug('sunset, sandbar'), 'sunset,-sandbar'],
  [P('?name=Maria&boat=50-flybridge&trip=sunset&captain=Leo').name, 'Maria'],
  [P('?name=%E0%A4%A&boat=50-isabella').name, undefined], [P('?name=%E0%A4%A&boat=50-isabella').boat, '50-isabella'],
  [P('?name=Mar%C3%ADa+Jos%C3%A9').name, 'María José'], [P('').name, undefined], [P('?&&=&name').name, ''],
  [P('?name=A&name=B').name, 'A'],
  [R.cleanExtra('  the crew   brought out a cake  '), 'The crew brought out a cake.'], [R.cleanExtra('so fun!'), 'So fun!'],
  [R.cleanExtra('<b>hi</b>'), 'B hi /b.'], [R.cleanExtra('x'.repeat(999)).length <= 161, true], [R.cleanExtra(''), '']
];
cases.forEach(([got, want], i) => { if (got !== want) fail('parameter case ' + (i + 1) + ': got ' + JSON.stringify(got) + ', want ' + JSON.stringify(want)); });
ok(cases.length + ' parameter and sanitizer cases');

/* ---------------------------------------------------------------- 5. samples, for a human read */
console.log('\nSamples:');
const demo = R.makeEngine(bank, rng(2026));
[[['sunset'], 'relaxed', 'short'], [['captain', 'music'], 'excited', 'short'], [['sunset', 'skyline', 'boat'], 'relaxed', 'medium'],
 [['sandbar', 'swimming', 'jetskis', 'friends'], 'excited', 'long'], [['booking', 'captain'], 'relaxed', 'long'], [ids, 'excited', 'medium']]
  .forEach(([chips, tone, shape]) => console.log('  [' + tone + ', ' + shape + ', ' + chips.length + ' picks] ' + R.render(demo.compose({ chips, captain: 'Leo', boat: BOAT }, tone, shape), '')));

console.log(failures ? '\n' + failures + ' FAILURE(S)' : '\nAll checks passed.');
process.exit(failures ? 1 : 0);
