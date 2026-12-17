'use strict';
/**
 * POST /api/ref-log
 * Stores the attribution behind a reference code (MYC-XXXXX) when a visitor taps WhatsApp, taps
 * a phone link or submits a form. Called by the beacon in js/tracking.js (logRef).
 *
 * One private JSON blob per code: ref-log/<production|preview>/<code>.json. The first values are
 * kept; later events only update last_seen and append to clicks.
 *
 * Vercel Node.js serverless function (CommonJS). Never stores or logs the IP, user agent, cookies,
 * form values or the request body.
 *
 * Rate limit: best effort, in memory per function instance, keyed by a salted hash of the IP.
 */

const crypto = require('crypto');

const MAX_BODY = 2048;
const MAX_CLICKS = 20;
const RATE_LIMIT = 30;
const RATE_WINDOW_MS = 10 * 60 * 1000;
const IP_SALT = crypto.randomBytes(16); // the hash only lives in memory, so a per instance salt is enough

const ALLOWED_ORIGINS = [
  /^https:\/\/miamiyachtcollective\.com$/,
  /^https:\/\/www\.miamiyachtcollective\.com$/,
  /^https:\/\/yactch-rental-website(-[a-z0-9-]+)?\.vercel\.app$/,
  /^http:\/\/localhost(:\d+)?$/,
  /^http:\/\/127\.0\.0\.1(:\d+)?$/,
];

const CODE_RE = /^MYC-[A-HJ-NP-Z2-9]{4,6}$/;
const SOURCE_TYPES = ['paid_search', 'gbp', 'organic', 'ai', 'hotel', 'partner', 'social', 'referral', 'direct', 'repeat', 'unknown'];
const EVENTS = ['whatsapp_click', 'phone_click', 'form_submit'];
const CLICK_ID_TYPES = ['gclid', 'gbraid', 'wbraid', 'msclkid'];

// Injectable for tests: default to @vercel/blob's put() and get() on first use.
const deps = { put: null, get: null };
function getPut() {
  if (!deps.put) deps.put = require('@vercel/blob').put;
  return deps.put;
}
function getGet() {
  if (!deps.get) deps.get = require('@vercel/blob').get;
  return deps.get;
}

const hits = new Map(); // hashed ip -> [timestamps]
function rateLimited(key) {
  const now = Date.now();
  const arr = (hits.get(key) || []).filter((t) => now - t < RATE_WINDOW_MS);
  const limited = arr.length >= RATE_LIMIT;
  if (!limited) arr.push(now);
  hits.set(key, arr);
  if (hits.size > 5000) {
    for (const [k, v] of hits) if (now - v[v.length - 1] >= RATE_WINDOW_MS) hits.delete(k);
  }
  return limited;
}

function send(res, status, body, extraHeaders) {
  res.statusCode = status;
  res.setHeader('Cache-Control', 'no-store');
  if (extraHeaders) for (const k of Object.keys(extraHeaders)) res.setHeader(k, extraHeaders[k]);
  if (!body) return res.end();
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.end(JSON.stringify(body));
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

function httpError(code) { return Object.assign(new Error('body'), { code }); }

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

// Drops every character outside the allowed set, then caps the length.
function clean(v, disallowed, max) {
  return typeof v === 'string' ? v.replace(disallowed, '').trim().slice(0, max) : '';
}
function cleanUtm(v) { return clean(v, /[^A-Za-z0-9 _.~:/|{}+-]/g, 150); }
function cleanPath(v) {
  const p = typeof v === 'string' ? clean(v.split(/[?#]/)[0], /[^A-Za-z0-9/_.~%-]/g, 300) : '';
  return p.charAt(0) === '/' ? p : '';
}

// The touch time comes from the browser; a missing, invalid or future value falls back to now.
function cleanTs(v, now) {
  const t = typeof v === 'string' && v.length <= 40 ? Date.parse(v) : NaN;
  return new Date(t > 0 && t <= now.getTime() ? t : now.getTime()).toISOString();
}

// Whitelist: anything not listed here is dropped.
function buildRecord(data, now) {
  const cid = clean(data.cid, /[^A-Za-z0-9_-]/g, 200);
  const hasClickId = CLICK_ID_TYPES.includes(data.cit) && cid !== '';
  return {
    code: data.code,
    created: cleanTs(data.ts, now),
    last_seen: now.toISOString(),
    st: data.st,
    first_st: data.first_st,
    lp: cleanPath(data.lp),
    rh: clean(data.rh, /[^A-Za-z0-9.-]/g, 253).toLowerCase(),
    us: cleanUtm(data.us),
    um: cleanUtm(data.um),
    uc: cleanUtm(data.uc),
    uct: cleanUtm(data.uct),
    utr: cleanUtm(data.utr),
    cit: hasClickId ? data.cit : '',
    cid: hasClickId ? cid : '',
    ps: typeof data.ps === 'string' && /^[a-z0-9-]{2,40}$/.test(data.ps) ? data.ps : '',
    lang: clean(data.lang, /[^A-Za-z0-9-]/g, 20),
    clicks: [],
  };
}

// Returns the stored record, or null when there is none. Storage errors throw, so a failed read
// never ends in overwriting the first values.
async function readRecord(pathname) {
  const found = await getGet()(pathname, { access: 'private', useCache: false });
  if (!found) return null;
  if (!found.stream) throw new Error('unreadable blob');
  const rec = JSON.parse(await new Response(found.stream).text());
  if (!rec || typeof rec !== 'object' || Array.isArray(rec)) throw new Error('unreadable blob');
  return rec;
}

async function handler(req, res) {
  if (req.method !== 'POST') {
    return send(res, 405, { ok: false, error: 'method_not_allowed' }, { Allow: 'POST' });
  }
  const origin = header(req, 'origin');
  if (!ALLOWED_ORIGINS.some((re) => re.test(origin))) {
    return send(res, 403, { ok: false, error: 'forbidden' });
  }
  const ctype = header(req, 'content-type').split(';')[0].trim().toLowerCase();
  if (ctype !== 'text/plain' && ctype !== 'application/json') {
    return send(res, 415, { ok: false, error: 'unsupported_media_type' });
  }
  if (rateLimited(ipKey(req))) {
    return send(res, 429, { ok: false, error: 'rate_limited' }, { 'Retry-After': '600' });
  }
  if (parseInt(header(req, 'content-length'), 10) > MAX_BODY) {
    return send(res, 413, { ok: false, error: 'payload_too_large' });
  }

  let data;
  try {
    const raw = await readBody(req);
    data = typeof raw === 'string' ? JSON.parse(raw) : raw;
  } catch (e) {
    if (e && e.code === 413) return send(res, 413, { ok: false, error: 'payload_too_large' });
    return send(res, 400, { ok: false, error: 'bad_request' });
  }
  if (!data || typeof data !== 'object' || Array.isArray(data) ||
      typeof data.code !== 'string' || !CODE_RE.test(data.code) ||
      !SOURCE_TYPES.includes(data.st) || !SOURCE_TYPES.includes(data.first_st) ||
      !EVENTS.includes(data.event)) {
    return send(res, 400, { ok: false, error: 'bad_request' });
  }

  const now = new Date();
  const env = process.env.VERCEL_ENV === 'production' ? 'production' : 'preview';
  const pathname = 'ref-log/' + env + '/' + data.code + '.json';

  try {
    const record = (await readRecord(pathname)) || buildRecord(data, now);
    record.last_seen = now.toISOString();
    // data.ts is the time of the touch and repeats on every event, so each click gets the server time.
    record.clicks = (Array.isArray(record.clicks) ? record.clicks : [])
      .concat({ event: data.event, click_page: cleanPath(data.click_page), ts: now.toISOString() })
      .slice(-MAX_CLICKS);
    await getPut()(pathname, JSON.stringify(record), {
      access: 'private',
      addRandomSuffix: false,
      allowOverwrite: true,
      contentType: 'application/json',
    });
  } catch (e) {
    // No error message here: it can contain the pathname, and with it the code.
    console.error('ref-log: storage failed');
    return send(res, 500, { ok: false, error: 'storage_failed' });
  }

  return send(res, 204);
}

module.exports = handler;
module.exports.deps = deps;
module.exports._reset = () => hits.clear();
