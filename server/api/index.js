// Ooz IG API: POST /api with JSON {op, ...}. Students, account requests, question banks and the admin app.
const crypto = require('crypto');
const fs = require('fs');
const path = require('path');
const { q, init } = require('./_db');
const C = require('./_curriculum');

const DATA = path.join(__dirname, '..', 'data');
const DEFAULTS = {
  whatsapp: '', price: { en: '', ar: '' }, prices: {}, payInfo: { en: '', ar: '' },
  // a price per stage in each currency, and how to pay in each currency (the automatic reply to a new request)
  fees: {}, payBy: { usd: { en: '', ar: '' }, egp: { en: '', ar: '' }, sdg: { en: '', ar: '' } },
  freeUnits: 1, years: 1, minVersion: '1.0.0', latest: '1.0.0', downloads: { android: '', windows: '' }
};
const err = (code, status = 200) => Object.assign(new Error(code), { code, status });
const now = () => new Date();
const sha = s => crypto.createHash('sha256').update(String(s)).digest('hex');
// a phone number with its country code: spaces and dashes dropped, a leading 00 is the same as + (00249… = +249…)
const normPhone = s => { let p = String(s == null ? '' : s).replace(/[^\d+]/g, ''); if (p.startsWith('00')) p = '+' + p.slice(2); return p.replace(/(?!^)\+/g, ''); };
const CURS = ['usd', 'egp', 'sdg'];
const clean = (s, n = 120) => String(s == null ? '' : s).replace(/[\u0000-\u001f]/g, ' ').trim().slice(0, n);

// ---------- helpers ----------
function hashPass(p, salt) { return crypto.scryptSync(String(p), salt, 32).toString('hex'); }
function newPassword() { const A = 'abcdefghjkmnpqrstuvwxyz23456789'; let s = ''; for (const b of crypto.randomBytes(8)) s += A[b % A.length]; return s; }
function sameKey(a, b) { const x = Buffer.from(sha(a)), y = Buffer.from(sha(b)); return crypto.timingSafeEqual(x, y); }
async function settings() {
  await init();
  const r = await q('select k, v from settings');
  const s = JSON.parse(JSON.stringify(DEFAULTS));
  for (const row of r) s[row.k] = row.v;
  return s;
}
async function limit(key, max, minutes) {
  const r = await q('select n, since from attempts where k=$1', [key]);
  const fresh = !r.length || (now() - new Date(r[0].since)) > minutes * 60000;
  if (fresh) { await q('insert into attempts(k,n,since) values($1,1,now()) on conflict (k) do update set n=1, since=now()', [key]); return; }
  if (r[0].n >= max) throw err('too_many');
  await q('update attempts set n=n+1 where k=$1', [key]);
}
const bankCache = {};
function readBank(stage, subject, board) {
  const edx = board === 'edx' && fs.existsSync(path.join(DATA, 'edx', 's' + stage, subject + '.json'));
  const k = (edx ? 'edx/' : '') + 's' + stage + '/' + subject;
  if (!(k in bankCache)) {
    const f = edx ? path.join(DATA, 'edx', 's' + stage, subject + '.json') : path.join(DATA, 's' + stage, subject + '.json');
    bankCache[k] = fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, 'utf8')) : null;
  }
  return bankCache[k];
}
function readIndex() {
  const f = path.join(DATA, 'index.json');
  return fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, 'utf8')) : {};
}
async function session(b, need = true) {
  const t = b && b.token;
  if (!t) { if (need) throw err('no_session', 401); return null; }
  await init();
  const r = await q('select * from users where token_hash=$1', [sha(t)]);
  if (!r.length) { if (need) throw err('session_replaced', 401); return null; }
  const u = r[0];
  if (u.disabled) throw err('disabled', 401);
  await q('update users set last_seen=now() where id=$1', [u.id]);
  return u;
}
const pubUser = u => ({ username: u.username, name: u.name, board: u.board, stage: u.stage, contact: u.contact, email: u.email,
  country: u.country, expiresAt: u.expires_at, expired: new Date(u.expires_at) < now(), mustChange: u.must_change,
  daysLeft: Math.max(0, Math.ceil((new Date(u.expires_at) - now()) / 86400000)) });
function admin(b) {
  const key = process.env.ADMIN_KEY;
  if (!key || key.length < 12) throw err('admin_not_configured', 500);
  if (!b.adminKey || !sameKey(b.adminKey, key)) throw err('bad_admin_key', 401);
}
async function uniqueUsername() {
  for (;;) {
    const u = 'ig' + (10000 + crypto.randomInt(90000));
    const r = await q('select 1 from users where username=$1', [u]);
    if (!r.length) return u;
  }
}
async function createUser(o) {
  const username = await uniqueUsername(), password = newPassword(), salt = crypto.randomBytes(12).toString('hex');
  const days = Math.round((Number(o.years) || 1) * 365);
  await q(`insert into users(username,pass_hash,salt,name,contact,email,country,board,stage,expires_at)
           values($1,$2,$3,$4,$5,$6,$7,$8,$9, now() + ($10 || ' days')::interval)`,
    [username, hashPass(password, salt), salt, o.name, o.contact || '', o.email || '', o.country || '', o.board, o.stage, String(days)]);
  return { username, password };
}

// ---------- operations ----------
const OPS = {
  // public
  async config() {
    let s = DEFAULTS;
    try { s = await settings(); } catch (e) { console.error('settings', e.message); }
    return { whatsapp: s.whatsapp, price: s.price, prices: s.prices || {}, payInfo: s.payInfo, fees: s.fees || {}, payBy: s.payBy || DEFAULTS.payBy, freeUnits: s.freeUnits, minVersion: s.minVersion, latest: s.latest, downloads: s.downloads };
  },
  async curriculum() {
    const idx = readIndex();
    return { boards: C.BOARDS, subjects: C.SUBJECTS, soon: C.SOON, stages: C.STAGES, counts: idx };
  },
  async bank(b) {
    const stage = Number(b.stage), subject = String(b.subject || ''), board = String(b.board || 'cam');
    if (!C.okStage(stage) || !C.okSubject(board, subject, stage)) throw err('bad_request', 400);
    const bank = readBank(stage, subject, board);
    if (!bank) return { ready: false };
    let u = null;
    if (b.token) u = await session(b, false);
    const full = !!(u && u.stage === stage && new Date(u.expires_at) >= now() && C.okSubject(u.board, subject, stage));
    if (full) return { ready: true, full: true, bank };
    let s = DEFAULTS;
    try { s = await settings(); } catch (e) { console.error('settings', e.message); }
    const free = new Set(bank.units.slice(0, Math.max(0, Number(s.freeUnits) || 0)).map(x => x.id));
    return { ready: true, full: false, bank: { ...bank, questions: bank.questions.filter(x => free.has(x.unit)), exams: [] },
      locked: { units: bank.units.filter(x => !free.has(x.id)).map(x => x.id), questions: bank.questions.length, exams: (bank.exams || []).length } };
  },
  async requestAccount(b, ctx) {
    const name = clean(b.name, 80), contact = normPhone(clean(b.contact, 30)), email = clean(b.email, 120), country = clean(b.country, 60);
    const board = String(b.board), stage = Number(b.stage);
    if (name.split(/\s+/).length < 2) throw err('name');
    if (!/^\+?\d{7,15}$/.test(contact)) throw err('contact');
    if (email && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) throw err('email');
    if (!C.okBoard(board) || !C.okStage(stage)) throw err('bad_request', 400);
    await limit('req:' + ctx.ip, 5, 60);
    const code = crypto.randomBytes(9).toString('base64url');
    await q('insert into requests(code,name,contact,email,country,board,stage) values($1,$2,$3,$4,$5,$6,$7)', [code, name, contact, email, country, board, stage]);
    return { code };
  },
  async requestStatus(b) {
    const r = await q('select status, note, username, name from requests where code=$1', [String(b.code || '')]);
    if (!r.length) throw err('not_found');
    return { status: r[0].status, note: r[0].note || '', username: r[0].status === 'approved' ? r[0].username : '' };
  },
  async login(b, ctx) {
    const username = clean(b.username, 40).toLowerCase(), password = String(b.password || '');
    await limit('login:' + ctx.ip, 20, 15);
    await limit('login:' + username, 8, 15);
    const r = await q('select * from users where username=$1', [username]);
    if (!r.length || hashPass(password, r[0].salt) !== r[0].pass_hash) throw err('bad_login');
    const u = r[0];
    if (u.disabled) throw err('disabled');
    // one account = one device: bound to the first device that signs in; the admin frees it with "reset device"
    const did = clean(b.deviceId, 80);
    if (u.device_id && did !== u.device_id) throw err('device_locked', 403);
    const token = crypto.randomBytes(32).toString('base64url');
    await q('update users set token_hash=$1, device=$2, device_id=coalesce(device_id, $4), last_seen=now() where id=$3', [sha(token), clean(b.device, 80), u.id, did || null]);
    await q('delete from attempts where k=$1', ['login:' + username]);
    return { token, user: pubUser(u) };
  },
  async report(b) {
    const u = await session(b, false);
    const text = clean(b.text, 600);
    if (text.length < 3) throw err('text');
    await q('insert into reports(user_id,stage,subject,qid,text) values($1,$2,$3,$4,$5)', [u ? u.id : null, Number(b.stage) || null, clean(b.subject, 20), clean(b.qid, 20), text]);
    return {};
  },
  // signed in
  async me(b) { const u = await session(b); return { user: pubUser(u) }; },
  async logout(b) { const u = await session(b, false); if (u) await q('update users set token_hash=null where id=$1', [u.id]); return {}; },
  async changePassword(b) {
    const u = await session(b);
    if (hashPass(String(b.old || ''), u.salt) !== u.pass_hash) throw err('bad_password');
    const p = String(b.password || '');
    if (p.length < 6 || p.length > 64) throw err('short_password');
    const salt = crypto.randomBytes(12).toString('hex');
    await q('update users set pass_hash=$1, salt=$2, must_change=false where id=$3', [hashPass(p, salt), salt, u.id]);
    return {};
  },
  async saveProgress(b) {
    const u = await session(b);
    const data = b.data && typeof b.data === 'object' ? b.data : {};
    if (JSON.stringify(data).length > 400000) throw err('too_big');
    await q('insert into progress(user_id,data,updated_at) values($1,$2,now()) on conflict (user_id) do update set data=$2, updated_at=now()', [u.id, JSON.stringify(data)]);
    return {};
  },
  async loadProgress(b) {
    const u = await session(b);
    const r = await q('select data, updated_at from progress where user_id=$1', [u.id]);
    return r.length ? { data: r[0].data, at: r[0].updated_at } : { data: null };
  },
  // admin
  async aStats(b) {
    admin(b);
    const one = async (s, p = []) => Number((await q(s, p))[0].n);
    return {
      pending: await one("select count(*) n from requests where status='pending'"),
      users: await one('select count(*) n from users'),
      active: await one('select count(*) n from users where expires_at > now() and not disabled'),
      expiring: await one("select count(*) n from users where expires_at between now() and now() + interval '30 days'"),
      seenWeek: await one("select count(*) n from users where last_seen > now() - interval '7 days'"),
      reports: await one('select count(*) n from reports where not resolved'),
      byStage: await q('select board, stage, count(*)::int n, count(*) filter (where expires_at > now() and not disabled)::int a from users group by board, stage order by board, stage'),
      banks: readIndex()
    };
  },
  async aRequests(b) {
    admin(b);
    const st = ['pending', 'approved', 'rejected'].includes(b.status) ? b.status : 'pending';
    return { list: await q('select id,name,contact,email,country,board,stage,status,note,username,created_at,decided_at from requests where status=$1 order by created_at desc limit 300', [st]) };
  },
  async aApprove(b) {
    admin(b);
    const r = await q("select * from requests where id=$1 and status='pending'", [Number(b.id)]);
    if (!r.length) throw err('not_found');
    const x = r[0], s = await settings();
    const acc = await createUser({ ...x, stage: Number(b.stage) || x.stage, board: C.okBoard(b.board) ? b.board : x.board, years: Number(b.years) || s.years });
    await q("update requests set status='approved', username=$1, decided_at=now() where id=$2", [acc.username, x.id]);
    return { ...acc, name: x.name, contact: x.contact };
  },
  async aReject(b) {
    admin(b);
    await q("update requests set status='rejected', note=$1, decided_at=now() where id=$2 and status='pending'", [clean(b.note, 200), Number(b.id)]);
    return {};
  },
  async aCreateUser(b) {
    admin(b);
    const name = clean(b.name, 80);
    if (!name || !C.okBoard(b.board) || !C.okStage(b.stage)) throw err('bad_request', 400);
    const acc = await createUser({ name, contact: normPhone(clean(b.contact, 30)), email: clean(b.email, 120), country: clean(b.country, 60), board: b.board, stage: Number(b.stage), years: Number(b.years) || 1 });
    return { ...acc, name };
  },
  async aUsers(b) {
    admin(b);
    const s = '%' + clean(b.q, 60).toLowerCase() + '%', page = Math.max(0, Number(b.page) || 0);
    const list = await q(`select id,username,name,contact,email,country,board,stage,expires_at,disabled,device,created_at,last_seen from users
      where lower(name) like $1 or lower(username) like $1 or contact like $1 order by created_at desc limit 100 offset $2`, [s, page * 100]);
    return { list };
  },
  async aUserUpdate(b) {
    admin(b);
    const id = Number(b.id), out = {};
    const r = await q('select * from users where id=$1', [id]);
    if (!r.length) throw err('not_found');
    if (b.extendDays) await q("update users set expires_at = greatest(expires_at, now()) + ($1 || ' days')::interval where id=$2", [String(Math.round(Number(b.extendDays))), id]);
    if (C.okStage(b.stage)) await q('update users set stage=$1 where id=$2', [Number(b.stage), id]);
    if (C.okBoard(b.board)) await q('update users set board=$1 where id=$2', [b.board, id]);
    if (typeof b.disabled === 'boolean') await q('update users set disabled=$1, token_hash=case when $1 then null else token_hash end where id=$2', [b.disabled, id]);
    if (b.resetDevice) await q('update users set token_hash=null, device=null, device_id=null where id=$1', [id]);
    if (b.resetPassword) {
      const p = newPassword(), salt = crypto.randomBytes(12).toString('hex');
      await q('update users set pass_hash=$1, salt=$2, must_change=true, token_hash=null where id=$3', [hashPass(p, salt), salt, id]);
      out.password = p; out.username = r[0].username;
    }
    return out;
  },
  async aDeleteUser(b) { admin(b); await q('delete from users where id=$1', [Number(b.id)]); return {}; },
  async aReports(b) {
    admin(b);
    return { list: await q('select r.id,r.stage,r.subject,r.qid,r.text,r.created_at,u.username from reports r left join users u on u.id=r.user_id where not r.resolved order by r.created_at desc limit 300') };
  },
  async aResolve(b) { admin(b); await q('update reports set resolved=true where id=$1', [Number(b.id)]); return {}; },
  async aSettings(b) { admin(b); return { settings: await settings() }; },
  async aSaveSettings(b) {
    admin(b);
    const s = b.settings || {};
    const put = (k, v) => q('insert into settings(k,v) values($1,$2) on conflict (k) do update set v=$2', [k, JSON.stringify(v)]);
    if ('whatsapp' in s) await put('whatsapp', normPhone(s.whatsapp).replace(/\D/g, '').slice(0, 15));
    if (s.fees && typeof s.fees === 'object') {  // numbers only: { stage: { usd, egp, sdg } }
      const F = {};
      for (const st of C.STAGES) { const v = s.fees[st] || {}, o = {}; for (const c of CURS) { const n = Number(String(v[c] == null ? '' : v[c]).replace(/[^\d.]/g, '')); if (n > 0 && n < 1e9) o[c] = Math.round(n * 100) / 100; } if (Object.keys(o).length) F[st] = o; }
      await put('fees', F);
    }
    if (s.payBy && typeof s.payBy === 'object') { const B = {}; for (const c of CURS) { const v = s.payBy[c] || {}; const ml = x => String(x == null ? '' : x).replace(/[\u0000-\u0009\u000b-\u001f]/g, ' ').trim().slice(0, 600); B[c] = { en: ml(v.en), ar: ml(v.ar) }; } await put('payBy', B); }
    for (const k of ['price', 'payInfo']) if (s[k]) await put(k, { en: clean(s[k].en, 400), ar: clean(s[k].ar, 400) });
    if (s.prices && typeof s.prices === 'object') {  // a price per stage (1–12); an empty stage uses the general price
      const P = {};
      for (const st of C.STAGES) { const v = s.prices[st]; if (v && (clean(v.en, 200) || clean(v.ar, 200))) P[st] = { en: clean(v.en, 200), ar: clean(v.ar, 200) }; }
      await put('prices', P);
    }
    if ('freeUnits' in s) await put('freeUnits', Math.max(0, Math.min(5, Number(s.freeUnits) || 0)));
    if ('years' in s) await put('years', Math.max(0.1, Math.min(5, Number(s.years) || 1)));
    for (const k of ['minVersion', 'latest']) if (s[k]) await put(k, clean(s[k], 20));
    if (s.downloads) await put('downloads', { android: clean(s.downloads.android, 300), windows: clean(s.downloads.windows, 300) });
    return { settings: await settings() };
  }
};

const NO_DB = new Set(['curriculum', 'config', 'bank']); // these still answer when the database is unreachable
async function handle(body, ctx = {}) {
  const op = body && body.op;
  if (!op || !Object.prototype.hasOwnProperty.call(OPS, op)) throw err('bad_op', 400);
  if (/^a[A-Z]/.test(op)) admin(body); // check the admin key before touching the database
  if (!NO_DB.has(op)) await init();
  return OPS[op](body, ctx);
}

module.exports = async (req, res) => {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Headers', 'content-type');
  res.setHeader('Access-Control-Allow-Methods', 'POST, OPTIONS');
  res.setHeader('Cache-Control', 'no-store');
  if (req.method === 'OPTIONS') return res.status(204).end();
  if (req.method !== 'POST') return res.status(405).json({ ok: false, error: 'method' });
  let body = req.body;
  if (typeof body === 'string') { try { body = JSON.parse(body); } catch { body = {}; } }
  const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'local';
  try {
    const out = await handle(body || {}, { ip });
    res.status(200).json({ ok: true, ...out });
  } catch (e) {
    if (!e.code || typeof e.code !== 'string' || e.code.length > 40) console.error(e);
    const out = { ok: false, error: e.status ? e.code : 'server' };
    // the admin app sees the real reason of an unexpected failure (never shown to students)
    try { if (!e.status && body && body.adminKey && process.env.ADMIN_KEY && sameKey(body.adminKey, process.env.ADMIN_KEY)) out.detail = String(e.message || e).slice(0, 300); } catch (x) { }
    res.status(e.status || 500).json(out);
  }
};
module.exports.handle = handle;
