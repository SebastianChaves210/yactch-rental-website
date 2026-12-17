'use strict';
/**
 * GET  /api/ref-lookup?code=MYC-XXXXX
 * POST /api/ref-lookup   { "code": "MYC-XXXXX" }
 * Header: Authorization: Bearer <ATTRIBUTION_LOOKUP_TOKEN>
 *
 * Returns the single attribution record stored by api/ref-log.js for that exact code, from this
 * deployment's own environment only. There is no list, search, prefix or batch lookup.
 *
 * Server to server only: no CORS headers are sent. Fails closed (503) when the token env var is
 * missing. The token, the code and the record are never logged.
 *
 * Rate limits: best effort, in memory per function instance, keyed by a salted hash of the IP.
 */

const crypto = require('crypto');

const MAX_BODY = 256;
const RATE_WINDOW_MS = 10 * 60 * 1000;
const LOOKUP_LIMIT = 60;
const AUTH_FAIL_LIMIT = 10;
const IP_SALT = crypto.randomBytes(16); // the hash only lives in memory, so a per instance salt is enough

const CODE_RE = /^MYC-[A-HJ-NP-Z2-9]{4,6}$/;
const FIELDS = ['code', 'created', 'last_seen', 'st', 'first_st', 'lp', 'rh', 'us', 'um', 'uc', 'uct', 'utr', 'cit', 'cid', 'ps', 'lang'];

// Injectable for tests: defaults to @vercel/blob's get() on first use.
const deps = { get: null };
function getGet() {
  if (!deps.get) deps.get = require('@vercel/blob').get;
  return deps.get;
}

const lookups = new Map(); // hashed ip -> [timestamps]
const authFails = new Map();
function recent(map, key) {
  const now = Date.now();
  const arr = (map.get(key) || []).filter((t) => now - t < RATE_WINDOW_MS);
  if (arr.length) map.set(key, arr); else map.delete(key);
  return arr.length;
}
function hit(map, key) {
  const now = Date.now();
  map.set(key, (map.get(key) || []).concat(now));
  if (map.size > 5000) {
    for (const [k, v] of map) if (now - v[v.length - 1] >= RATE_WINDOW_MS) map.delete(k);
  }
}

function send(res, status, body, extraHeaders) {
  res.statusCode = status;
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.setHeader('Cache-Control', 'no-store');
  res.setHeader('X-Robots-Tag', 'noindex');
  if (extraHeaders) for (const k of Object.keys(extraHeaders)) res.setHeader(k, extraHeaders[k]);
  res.end(JSON.stringify(body || {}));
}

function header(req, name) {
  const v = req.headers && req.headers[name];
  return Array.isArray(v) ? v[0] : (v || '');
}

function ipKey(req) {
  const ip = header(req, 'x-forwarded-for').split(',')[0].trim() ||
    header(req, 'x-real-ip') || (req.socket && req.socket.remoteAddress) || 'unknown';
  return crypto.createHash('sha256').update(IP_SALT).update(ip).digest('hex');
}

function sha256(v) { return crypto.createHash('sha256').update(v).digest(); }

// Compares fixed length digests, so neither the content nor the length of the token leaks.
function authorized(req, secret) {
  const m = /^Bearer +(\S+)$/i.exec(header(req, 'authorization'));
  return crypto.timingSafeEqual(sha256(m ? m[1] : ''), sha256(secret)) && !!m;
}

function httpError(code) { return Object.assign(new Error('request'), { code }); }

// Resolves to the raw text, or to an object when Vercel's Node helper already parsed the JSON.
async function readBody(req) {
  const body = req.body; // Vercel's getter throws on malformed JSON: the caller answers 400
  if (body !== undefined && body !== null) {
    const text = typeof body === 'string' ? body : Buffer.isBuffer(body) ? body.toString('utf8') : JSON.stringify(body);
    if (Buffer.byteLength(text) > MAX_BODY) throw httpError(413);
    return typeof body === 'object' && !Buffer.isBuffer(body) ? body : text;
  }
  return new Promise((resolve, reject) => {
    let size = 0;
    let done = false;
    const chunks = [];
    const fail = (code) => { if (done) return; done = true; reject(httpError(code)); };
    req.on('data', (c) => {
      if (done) return; // over the limit: drain without keeping anything
      size += c.length;
      if (size > MAX_BODY) return fail(413);
      chunks.push(Buffer.from(c));
    });
    req.on('end', () => { if (!done) { done = true; resolve(Buffer.concat(chunks).toString('utf8')); } });
    req.on('error', () => fail(400));
  });
}

// Accepts exactly one "code" and nothing else; throws an httpError otherwise.
async function readCode(req) {
  const query = Array.from(new URL(req.url, 'http://localhost').searchParams);
  let pairs = query;
  if (req.method === 'POST') {
    if (query.length) throw httpError(400);
    if (header(req, 'content-type').split(';')[0].trim().toLowerCase() !== 'application/json') throw httpError(415);
    if (parseInt(header(req, 'content-length'), 10) > MAX_BODY) throw httpError(413);
    const raw = await readBody(req);
    const data = typeof raw === 'string' ? JSON.parse(raw) : raw;
    if (!data || typeof data !== 'object' || Array.isArray(data)) throw httpError(400);
    pairs = Object.entries(data);
  }
  if (pairs.length !== 1 || pairs[0][0] !== 'code' || typeof pairs[0][1] !== 'string') throw httpError(400);
  const code = pairs[0][1].trim().toUpperCase();
  if (!CODE_RE.test(code)) throw httpError(400);
  return code;
}

async function handler(req, res) {
  if (req.method !== 'GET' && req.method !== 'POST') {
    return send(res, 405, { error: 'method_not_allowed' }, { Allow: 'GET, POST' });
  }
  const secret = process.env.ATTRIBUTION_LOOKUP_TOKEN;
  if (!secret || !secret.trim()) return send(res, 503, { error: 'unavailable' });

  // Checked before the token, so a blocked client cannot keep guessing.
  const key = ipKey(req);
  if (recent(authFails, key) >= AUTH_FAIL_LIMIT || recent(lookups, key) >= LOOKUP_LIMIT) {
    return send(res, 429, { error: 'rate_limited' }, { 'Retry-After': '600' });
  }
  if (!authorized(req, secret)) {
    hit(authFails, key);
    return send(res, 401);
  }
  hit(lookups, key);

  let code;
  try {
    code = await readCode(req);
  } catch (e) {
    const status = e && (e.code === 413 || e.code === 415) ? e.code : 400;
    return send(res, status, { error: 'bad_request' });
  }

  const env = process.env.VERCEL_ENV === 'production' ? 'production' : 'preview';
  try {
    const found = await getGet()('ref-log/' + env + '/' + code + '.json', { access: 'private', useCache: false });
    if (!found) return send(res, 404, { error: 'not_found' });
    const rec = JSON.parse(await new Response(found.stream).text());
    const out = {};
    for (const k of FIELDS) out[k] = typeof rec[k] === 'string' ? rec[k] : '';
    out.clicks = (Array.isArray(rec.clicks) ? rec.clicks : [])
      .map((c) => ({ event: c.event, click_page: c.click_page, ts: c.ts }));
    return send(res, 200, out);
  } catch (e) {
    // Status only: the error message can contain the pathname, and with it the code.
    console.error('ref-lookup: 500');
    return send(res, 500, { error: 'storage_failed' });
  }
}

module.exports = handler;
module.exports.deps = deps;
module.exports._reset = () => { lookups.clear(); authFails.clear(); };
