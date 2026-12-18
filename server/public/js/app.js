/* Ooz IG student app: trial, account requests, sign-in, subjects, practice of every question type, tests, mistakes and progress. */
(function () {
'use strict';
const VERSION = '1.1.1';
const CUR = window.IG_CURRICULUM, I18N = window.IG_I18N, API = window.IG_API;
const N = window.N || { openUrl: u => window.open(u, '_blank'), copy: t => navigator.clipboard.writeText(t), deviceName: () => 'Browser', native: false };
const Snd = window.Snd || { tap() {}, ok() {}, no() {}, done() {}, on: false };
const app = document.getElementById('app');

// ---------- fit any screen: phones as designed; tablets and computers scale the layout up and use the extra width ----------
(function fit() {
  const de = document.documentElement, canZoom = window.CSS && CSS.supports && CSS.supports('zoom', '1');
  const apply = () => {
    const vw = de.clientWidth || innerWidth, vh = innerHeight;
    let z = canZoom ? Math.max(1, Math.min(vw / 480, vh / 780, 1.7)) : 1;
    z = Math.round(z * 100) / 100;
    de.style.setProperty('--z', z); de.style.setProperty('--vw', vw + 'px'); de.style.setProperty('--vh', vh + 'px');
    const lw = vw / z;
    de.classList.toggle('wide', lw >= 680); de.classList.toggle('xwide', lw >= 1000); de.classList.toggle('short', vh / z < 560);
  };
  apply(); addEventListener('resize', apply); addEventListener('orientationchange', () => setTimeout(apply, 200));
  if (window.visualViewport) visualViewport.addEventListener('resize', apply);
})();

// ---------- storage ----------
const LS = {
  get(k, d) { try { const v = localStorage.getItem('ig.' + k); return v == null ? d : JSON.parse(v); } catch (e) { return d; } },
  set(k, v) { try { localStorage.setItem('ig.' + k, JSON.stringify(v)); } catch (e) { } },
  del(k) { try { localStorage.removeItem('ig.' + k); } catch (e) { } }
};
const S = {
  lang: LS.get('lang', /^ar/i.test(navigator.language || '') ? 'ar' : 'en'),
  board: LS.get('board', null), stage: LS.get('stage', null), tier: LS.get('tier', 'ext'),
  token: LS.get('token', null), user: LS.get('user', null),
  cfg: LS.get('cfg', { whatsapp: '', price: { en: '', ar: '' }, payInfo: { en: '', ar: '' }, freeUnits: 1 }),
  counts: LS.get('counts', {}), reqCode: LS.get('reqCode', null), online: navigator.onLine !== false
};
const banks = {};
let P = null; // progress of the current learner

// ---------- helpers ----------
const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
const t = (k, v) => { let s = (I18N[S.lang] && I18N[S.lang][k]) ?? I18N.en[k] ?? k; if (typeof s === 'string' && v) s = s.replace(/\{(\w+)\}/g, (_, x) => v[x] ?? ''); return s; };
const nl = s => esc(s).replace(/\n/g, '<br>');
const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const today = (d = new Date()) => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
const subName = (id, board) => { const r = CUR.BOARDS[board || S.board] && CUR.BOARDS[board || S.board].rename && CUR.BOARDS[board || S.board].rename[id]; return (r || CUR.SUBJECTS[id])[S.lang] || CUR.SUBJECTS[id].en; };
const stageLabel = (st, board) => CUR.stageName(board || S.board || 'cam', st, S.lang);
const subsOf = (board, st) => CUR.subjectsFor(board || S.board, st || S.stage);
const tiered = (st) => CUR.hasTiers(S.board, st || S.stage);
const coreOnly = (st) => tiered(st) && S.tier === 'core';
function tierView(r) {
  if (!r || !r.bank || !tiered()) return r;
  if (!coreOnly()) return S.board === 'edx' ? { ...r, bank: { ...r.bank, exams: (r.bank.exams || []).filter(e => e.tier !== 'core') } } : r;
  return { ...r, bank: { ...r.bank, questions: r.bank.questions.filter(q => q.tier !== 'ext'), exams: (r.bank.exams || []).filter(e => e.tier !== 'ext') } };
}
const bkey = (st, sub) => (S.board === 'edx' && S.counts && S.counts['edx/s' + st + '/' + sub] ? 'edx/' : '') + 's' + st + '/' + sub;
let toastT = 0;
function toast(msg) { const el = document.getElementById('toast'); el.textContent = msg; el.classList.add('on'); clearTimeout(toastT); toastT = setTimeout(() => el.classList.remove('on'), 2600); }
function waLink(text) { if (!S.cfg.whatsapp) { toast(t('noWa')); return; } N.openUrl('https://wa.me/' + S.cfg.whatsapp + '?text=' + encodeURIComponent(text)); }
function applyLang() { document.documentElement.lang = S.lang; document.documentElement.dir = S.lang === 'ar' ? 'rtl' : 'ltr'; }
applyLang();

// ---------- icons ----------
const IC = {
  back: 'M15 6l-6 6 6 6', close: 'M6 6l12 12M18 6L6 18', arrow: 'M5 12h14M13 6l6 6-6 6', chev: 'M9 6l6 6-6 6', play: '',
  home: 'M4 11l8-7 8 7v9h-5v-6H9v6H4z', book: 'M4 5.5A1.5 1.5 0 0 1 5.5 4H11v16H5.5A1.5 1.5 0 0 1 4 18.5zM13 4h5.5A1.5 1.5 0 0 1 20 5.5v13a1.5 1.5 0 0 1-1.5 1.5H13z',
  chart: 'M4 20V10M10 20V4M16 20v-7M21 20H3', user: 'M12 4a4 4 0 1 1 0 8 4 4 0 0 1 0-8zM4 21a8 8 0 0 1 16 0',
  lock: 'M6 11h12v9H6zM8.5 11V8a3.5 3.5 0 0 1 7 0v3', clock: 'M12 5a8 8 0 1 1 0 16 8 8 0 0 1 0-16zM12 9v4l2.5 2', flag: 'M5 21V4h11l-2 4 2 4H5',
  fire: '', check: 'M5 12.5l4.5 4.5L19 7.5', wa: 'M3 21l1.7-5A8.5 8.5 0 1 1 8 19.4z', key: 'M14 10a4 4 0 1 1-1.2-2.8M12.8 7.2L20 14.4V18h-3v-2h-2v-2', globe: 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18',
  sound: 'M4 9v6h4l5 4V5L8 9zM16 9a4 4 0 0 1 0 6', out: 'M15 4h4v16h-4M10 8l-4 4 4 4M6 12h10', swap: 'M7 7h11l-3-3M17 17H6l3 3', target: 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8z',
  wifi: 'M2 8.5a15 15 0 0 1 20 0M5 12a10 10 0 0 1 14 0M8.5 15.5a5 5 0 0 1 7 0M12 19h.01M3 3l18 18', bell: 'M6 9a6 6 0 1 1 12 0c0 6 2.5 7.5 2.5 7.5h-17S6 15 6 9zM10 20a2.2 2.2 0 0 0 4 0',
  copy: 'M9 9h10v11H9zM5 15V4h10', refresh: 'M4 12a8 8 0 0 1 14-5.3L20 8M20 4v4h-4M20 12a8 8 0 0 1-14 5.3L4 16M4 20v-4h4', star: 'M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z',
  // subjects
  maths: 'M4 7h16M4 12h16M4 17h10M17 15l3 3-3 3', english: 'M5 19L12 5l7 14M8 13h8', esl: 'M4 6h9M8.5 4v2M6 6c0 4 3 7 6 8M11 6c-1 4-4 7-7 8M13 20l4-9 4 9M14.5 17h5',
  science: 'M9 3v6L4 19a1.5 1.5 0 0 0 1.3 2h13.4A1.5 1.5 0 0 0 20 19l-5-10V3M8 3h8M7 15h10', computing: 'M4 5h16v11H4zM2 20h20M9 9l-2 2 2 2M15 9l2 2-2 2',
  digital: 'M7 3h10a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2zM11 18h2', global: 'M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zM3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18',
  humanities: 'M3 10l9-6 9 6M5 10v8M9.5 10v8M14.5 10v8M19 10v8M3 20h18', art: 'M12 3a9 9 0 1 0 0 18c1.5 0 2-1 2-2s-1-1.5-1-2.5 1-1.5 2-1.5h2a4 4 0 0 0 4-4c0-4.5-4-8-9-8zM7.5 11h.01M10 7h.01M15 7h.01',
  music: 'M9 18V5l11-2v13M9 18a3 3 0 1 1-6 0 3 3 0 0 1 6 0zM20 16a3 3 0 1 1-6 0 3 3 0 0 1 6 0z', pe: 'M13 4a2 2 0 1 1 0 4 2 2 0 0 1 0-4zM8 21l3-6 3 2v5M6 12l4-3h4l2 4 3 1M11 15l1-6',
  wellbeing: 'M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z',
  addmaths: 'M4 18c4 0 4-12 8-12s4 12 8 12M4 12h16', physics: 'M12 10.5a1.5 1.5 0 1 1 0 3 1.5 1.5 0 0 1 0-3zM12 3c4.5 0 4.5 18 0 18S7.5 3 12 3zM3.5 7.5c2.2-3.9 17 5.1 17 9s-14.8-5.1-17-9z',
  chemistry: 'M9 3h6M10 3v5l-5 10a2 2 0 0 0 1.8 3h10.4a2 2 0 0 0 1.8-3l-5-10V3M7.5 14h9', biology: 'M7 3c0 6 10 6 10 12s-10 6-10 6M17 3c0 6-10 6-10 12M8 7h8M8 17h8',
  cs: 'M8 8l-4 4 4 4M16 8l4 4-4 4M14 4l-4 16', business: 'M4 8h16v11H4zM9 8V5h6v3M4 13h16', economics: 'M4 20V10M10 20V4M16 20v-7M3 20h18M4 10l6-5 6 6 5-4',
  accounting: 'M6 3h12v18H6zM9 7h6M9 11h1M12 11h1M15 11h0M9 15h1M12 15h1M9 18h6'
};
IC.ict = IC.computing; IC.geography = IC.global;
Object.assign(IC, { arabic: 'M4 5h16v11H9l-5 4zM9 9.5c1 2 5 2 6 0M12 12.5h.01', french: 'M12 3L7 21M12 3l5 18M8.6 15h6.8M10 9h4', history: 'M7 3h10M7 21h10M8 3c0 5 8 5 8 9s-8 4-8 9M16 3c0 5-8 5-8 9',
  envman: 'M5 19C5 10 11 5 20 5c0 9-5 15-14 15zM5 19l8-8', islamic: 'M14 4a8 8 0 1 0 6 12.5A6.5 6.5 0 0 1 14 4zM18 6l.7 1.6 1.8.2-1.3 1.2.4 1.8-1.6-.9-1.6.9.4-1.8-1.3-1.2 1.8-.2z',
  sociology: 'M8 5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM16 5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 19a5 5 0 0 1 10 0M11 19a5 5 0 0 1 10 0' });
IC.combined = IC.science; IC.furthermaths = IC.addmaths;
const SUBC = { addmaths: '#F3D697', physics: '#A9B7FF', chemistry: '#9FE0D4', biology: '#9BE38A', ict: '#A9B7FF', cs: '#C9A7FF', business: '#FFB36B', economics: '#E3C07A', accounting: '#7FD3C4', geography: '#7FD3C4', maths: '#E3C07A', english: '#7FD3C4', esl: '#9FE0D4', science: '#FFB36B', computing: '#A9B7FF', clickstart: '#A9B7FF', digital: '#E3C07A', global: '#7FD3C4', humanities: '#F3D697', art: '#FF9FB0', music: '#C9A7FF', pe: '#FFB36B', wellbeing: '#9FE0B0' };
const svg = (k, w) => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="${w || 2}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${IC[k] || ''}"/></svg>`;
const fillSvg = d => `<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="${d}"/></svg>`;
const PLAY = fillSvg('M8 5v14l11-7z'), FIRE = fillSvg('M12 2c1 4 5 5.5 5 10.5a5 5 0 0 1-10 0c0-2 1-3.5 2-4.5 0 2 1 3 2 3 0-3-1-5 1-9z');
const IMG = n => 'img/' + n + '.webp';

// ---------- server ----------
async function api(op, body = {}, opts = {}) {
  const b = { op, ...body };
  if (S.token && !('token' in body)) b.token = S.token;
  let r;
  try {
    r = await fetch(API, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(b) });
  } catch (e) { S.online = false; const x = new Error('net'); x.code = 'net'; throw x; }
  S.online = true;
  let j = {};
  try { j = await r.json(); } catch (e) { }
  if (!j.ok) {
    const x = new Error(j.error || 'server'); x.code = j.error || 'server';
    if (!opts.quiet && ['session_replaced', 'no_session', 'disabled'].includes(x.code) && S.token) signedOut(x.code);
    throw x;
  }
  return j;
}
function signedOut(code) {
  S.token = null; S.user = null; LS.del('token'); LS.del('user');
  for (const k in banks) delete banks[k];
  loadProgress();
  modal(`<img class="pose" src="${IMG('support')}" alt=""><h3>${esc(t('signIn'))}</h3><p>${esc(t(code === 'disabled' ? 'disabled' : code === 'session_replaced' ? 'replaced' : 'sessionEnd'))}</p>
    <button class="btn" data-m="login">${esc(t('signIn'))}</button>`, { login: () => go('login') });
}
async function refreshConfig() {
  try {
    const [c, cu] = await Promise.all([api('config'), api('curriculum')]);
    S.cfg = c; LS.set('cfg', c); S.counts = cu.counts || {}; LS.set('counts', S.counts);
    if (S.token) { try { const m = await api('me'); S.user = m.user; LS.set('user', m.user); } catch (e) { } }
    if (cur && cur.name === 'home') render();
  } catch (e) { }
}

// ---------- progress ----------
function pkey() { return 'prog.' + (S.user ? S.user.username : 'anon'); }
function loadProgress() { P = LS.get(pkey(), null) || { q: {}, wrong: {}, days: {}, xp: 0, sub: {}, last: null, at: 0 }; }
let syncT = 0;
function saveProgress() {
  P.at = Date.now(); LS.set(pkey(), P);
  if (S.token) { clearTimeout(syncT); syncT = setTimeout(() => api('saveProgress', { data: P }, { quiet: true }).catch(() => { }), 2500); }
}
async function pullProgress() {
  if (!S.token) return;
  try {
    const r = await api('loadProgress', {}, { quiet: true });
    if (r.data && (r.data.at || 0) > (P.at || 0)) { P = r.data; LS.set(pkey(), P); }
    else if (!r.data && !(P.at > 0)) { const anon = LS.get('prog.anon', null); if (anon && anon.at) { P = anon; saveProgress(); } } // keep what was practised in the free trial
    else if ((P.at || 0) > 0) saveProgress();
  } catch (e) { }
}
function record(st, sub, q, score) {
  const k = bkey(st, sub), id = q.id;
  const e = P.q[id] || [0, 0]; e[0]++; if (score >= 0.999) e[1]++; P.q[id] = e;
  const s = P.sub[k] || { a: 0, c: 0 }; s.a++; s.c += score; P.sub[k] = s;
  const w = new Set(P.wrong[k] || []);
  if (score < 0.999) w.add(id); else w.delete(id);
  P.wrong[k] = [...w];
  P.days[today()] = (P.days[today()] || 0) + 1;
  P.xp += Math.round(score * 10);
  saveProgress();
}
function streak() {
  let n = 0; const d = new Date();
  if (!P.days[today(d)]) d.setDate(d.getDate() - 1);
  while (P.days[today(d)]) { n++; d.setDate(d.getDate() - 1); }
  return n;
}
function unitPct(st, sub, bank, uid) {
  const qs = bank.questions.filter(x => x.unit === uid); if (!qs.length) return 0;
  return Math.round(100 * qs.filter(x => P.q[x.id] && P.q[x.id][1] > 0).length / qs.length);
}
function subjectPct(st, sub) {
  const c = S.counts[bkey(st, sub)]; if (!c || !c.questions) return 0;
  const pre = Object.keys(P.q).length ? null : 0; if (pre === 0) return 0;
  const b = banks[bkey(st, sub)] || LS.get('bank.' + bkey(st, sub), null);
  if (!b) return 0;
  const done = b.bank.questions.filter(x => P.q[x.id] && P.q[x.id][1] > 0).length;
  return Math.round(100 * done / c.questions);
}

// ---------- banks ----------
async function getBank(st, sub) {
  const k = bkey(st, sub);
  if (banks[k]) return banks[k];
  try {
    let r = await api('bank', { board: S.board, stage: st, subject: sub });
    if (!r.ready) return null;
    LS.set('bank.' + k + (r.full ? '' : '.trial'), r); r = tierView(r); banks[k] = r;
    if (r.full) LS.del('bank.' + k + '.trial');
    return r;
  } catch (e) {
    if (e.code !== 'net') throw e;
    const saved = (S.token && LS.get('bank.' + k, null)) || LS.get('bank.' + k + '.trial', null);
    if (saved) { banks[k] = tierView(saved); return banks[k]; }
    throw e;
  }
}
const isFull = () => !!(S.user && !S.user.expired && S.user.stage === Number(S.stage) && S.user.board === S.board);

// ---------- router ----------
let cur = null; const stack = [];
function go(name, args, opts = {}) {
  if (cur && !opts.replace && name !== cur.name) stack.push(cur);
  if (opts.reset) stack.length = 0;
  cur = { name, args: args || {} };
  render();
}
function back() {
  if (document.querySelector('.modal-bg')) { closeModal(); return true; }
  if (cur && cur.name === 'quiz' && cur.args.run && !cur.args.run.done) { window.IGApp.askQuit(); return true; }
  if (!stack.length) return false;
  cur = stack.pop(); render(); return true;
}
window.D = { back };
window.addEventListener('popstate', () => { });
function render() {
  stopTimers();
  const f = SCREENS[cur.name] || SCREENS.home;
  const html = f(cur.args);
  if (html == null) return;
  app.innerHTML = `<div class="scr">${html}</div>`;
  bind(app);
  if (AFTER[cur.name]) AFTER[cur.name](cur.args);
}
let ACT = {};
function bind(root) {
  root.querySelectorAll('[data-a]').forEach(el => el.addEventListener('click', ev => {
    const a = el.getAttribute('data-a'), fn = ACT[a];
    if (fn) { Snd.tap(); fn(el.getAttribute('data-v'), el, ev); }
  }));
}
function modal(html, acts = {}) {
  closeModal();
  const bg = document.createElement('div'); bg.className = 'modal-bg';
  bg.innerHTML = `<div class="modal" role="dialog" aria-modal="true">${html}</div>`;
  bg.addEventListener('click', e => { if (e.target === bg) closeModal(); });
  bg.querySelectorAll('[data-m]').forEach(el => el.addEventListener('click', () => { const f = acts[el.getAttribute('data-m')]; closeModal(); if (f) f(el); }));
  app.appendChild(bg);
  return bg;
}
function closeModal() { const m = app.querySelector('.modal-bg'); if (m) m.remove(); }
const timers = [];
function stopTimers() { while (timers.length) clearInterval(timers.pop()); }
const top = (title, backable = true, extra = '') => `<div class="top">${backable ? `<button class="ib" data-a="back" aria-label="Back">${svg('back', 2.4).replace('<svg', '<svg class="flip"')}</button>` : ''}<h2>${esc(title)}</h2>${extra}</div>`;
ACT.back = () => { if (!back()) go('home', {}, { reset: true }); };
const nav = on => `<nav class="nav">${[['home', 'home'], ['subjects', 'book'], ['progress', 'chart'], ['account', 'user']].map(([n, i]) => `<button data-a="nav" data-v="${n}" class="${on === n ? 'on' : ''}" aria-label="${esc(t(n))}">${svg(i, on === n ? 2.2 : 2)}</button>`).join('')}</nav>`;
ACT.nav = v => go(v, {}, { reset: true });
const SCREENS = {}, AFTER = {};
// ---------- subjects tab ----------
SCREENS.subjects = () => {
  if (!S.board || !S.stage) { cur = { name: 'welcome', args: {} }; return SCREENS.welcome(); }
  const st = S.stage, subs = subsOf();
  const ready = subs.filter(s => S.counts[bkey(st, s)]).length;
  return `${top(t('subjects'), false, `<button class="chip gold" data-a="changeStage">${esc(CUR.BOARDS[S.board].short)} · ${esc(stageLabel(st))}</button>`)}
  <div class="scroll"><div class="muted" style="padding:10px 20px 0;font-size:12.5px;font-weight:700">${esc(t('nSubjects', { n: ready }))}</div>
   <div class="list">${subs.map(s => {
     const c = S.counts[bkey(st, s)], col = SUBC[s] || '#E3C07A';
     if (!c) return `<div class="li" style="opacity:.55;cursor:default"><span class="rg" style="background:rgba(255,255,255,.06);color:${col}"><span>${svg(s)}</span></span><span class="tx"><b>${esc(subName(s))}</b><em>${esc(t('notReady'))}</em></span></div>`;
     const p = subjectPct(st, s), n = (coreOnly(st) && c.qc != null ? c.qc : c.questions);
     return `<button class="li" data-a="openSub" data-v="${s}"><span class="rg" style="background:conic-gradient(${col} ${p * 3.6}deg,rgba(255,255,255,.1) 0);color:${col}"><span style="background:var(--bg2,#0d2a26);border-radius:50%;width:40px;height:40px;display:grid;place-items:center">${svg(s)}</span></span>
       <span class="tx"><small>${c.units.length} ${esc(t('units'))} · ${esc(t('nq', { n }))}</small><b>${esc(subName(s))}</b></span><span class="ltr" style="font-weight:800;color:${col}">${p}%</span>${svg('chev', 2.4)}</button>`;
   }).join('')}</div>
  </div>${nav('subjects')}`;
};


// ---------- welcome ----------
SCREENS.welcome = () => `
  <div class="halo"></div><div class="ring"><i></i></div>
  <div class="scroll nonav welcome" style="display:flex;flex-direction:column">
  <div class="pill-top"><span>${esc(t('intl'))}</span></div>
  <div class="hero-bird"><img class="fl" src="${IMG('waving')}" alt="Ooz IG mascot waving hello"></div>
  <div class="w-text upa"><img src="img/wordmark.webp" alt="Ooz IG" style="width:150px">
    <h1>${esc(t('welcomeH1'))}<br><span class="sh">${esc(t('welcomeH2'))}</span></h1><p>${esc(t('welcomeP'))}</p></div>
  <div style="flex:1"></div>
  <div class="w-acts upa" style="animation-delay:.2s">
    <button class="btn" data-a="begin">${esc(t('begin'))} ${svg('arrow', 2.4).replace('<svg', '<svg class="flip"')}</button>
    <div class="row"><button class="btn ghost" data-a="toLogin">${esc(t('haveAccount'))}</button><button class="btn ghost lang-b" data-a="lang" aria-label="Language">${S.lang === 'ar' ? 'EN' : 'ع'}</button></div>
  </div></div>`;
ACT.begin = () => go('choose', { step: 1 });
ACT.toLogin = () => go('login');
ACT.lang = () => { S.lang = S.lang === 'ar' ? 'en' : 'ar'; LS.set('lang', S.lang); applyLang(); render(); };

// ---------- choose curriculum ----------
SCREENS.choose = a => {
  const board = a.board || S.board || 'cam', stage = a.stage || S.stage || null;
  a.board = board; a.stage = stage;
  const B = CUR.BOARDS[board];
  return `<div class="top"><button class="ib" data-a="back" aria-label="Back">${svg('back', 2.4).replace('<svg', '<svg class="flip"')}</button>
    <div class="steps"><b style="width:${stage ? 100 : 50}%"></b></div><span class="muted" style="font-size:12px;font-weight:700">${esc(t('step', { a: stage ? 2 : 1, b: 2 }))}</span></div>
  <div class="scroll nonav">
   <div class="pad" style="display:flex;gap:14px;align-items:flex-end;padding-top:14px">
    <div style="flex:1"><h1 class="disp" style="margin:0;font-size:27px;line-height:1.2">${nl(t('whichBoard'))}</h1><p class="muted" style="margin:8px 0 0;font-size:13px">${esc(t('addLater'))}</p></div>
    <img src="${IMG('head')}" alt="" style="width:96px;margin-bottom:-6px">
   </div>
   <div class="boards">
    ${Object.entries(CUR.BOARDS).map(([id, b]) => `<button class="bd ${board === id ? 'on' : ''}" data-a="pickBoard" data-v="${id}"><span class="mono">${b.short[0]}</span><span style="flex:1"><b>${esc(b[S.lang])}</b><small class="ltr">${esc(t('boardSub')[id])}</small></span><span class="dot"></span></button>`).join('')}
    <div class="bd soon"><span class="mono">O</span><span style="flex:1"><b>Oxford AQA</b><small>International GCSE · AS &amp; A Level — ${esc(t('soon'))}</small></span></div>
   </div>
   ${B.phases.map(ph => `<div class="phase">${esc(ph[S.lang])}</div><div class="stg" style="padding-top:8px">${ph.stages.map(n => `<button class="${Number(stage) === n ? 'on' : ''}" data-a="pickStage" data-v="${n}"${ph.label || ph.labels ? ' style="grid-column:1/-1"' : ''}>${ph.labels ? esc(ph.labels[n][S.lang]) : ph.label ? esc(ph.label[S.lang]) : n}</button>`).join('')}</div>`).join('')}
   <div class="chips">${CUR.SOON.map(x => `<span class="chip lock">${esc(x[S.lang])} · ${esc(t('soon'))}</span>`).join('')}</div>
   <div class="pad" style="padding-top:22px"><button class="btn" data-a="chosen" ${stage ? '' : 'disabled'}>${esc(t('continue'))}${stage ? ' · ' + esc(B.short + ' · ' + stageLabel(stage, board)) : ''}</button></div>
  </div>`;
};
ACT.pickBoard = v => { cur.args.board = v; render(); };
ACT.pickStage = v => { cur.args.stage = Number(v); render(); };
ACT.chosen = () => {
  S.board = cur.args.board; S.stage = cur.args.stage; LS.set('board', S.board); LS.set('stage', S.stage);
  for (const k in banks) delete banks[k];
  go('home', {}, { reset: true });
};

// ---------- home ----------
function greet() { const h = new Date().getHours(); return t(h < 12 ? 'morning' : h < 18 ? 'afternoon' : 'evening'); }
SCREENS.home = () => {
  if (!S.board || !S.stage) { cur = { name: 'welcome', args: {} }; return SCREENS.welcome(); }
  const B = CUR.BOARDS[S.board], subs = subsOf(), st = S.stage;
  const name = S.user ? S.user.name.split(/\s+/)[0] : t('student');
  const todayN = P.days[today()] || 0, sk = streak();
  const last = P.last && P.last.stage === st && subs.includes(P.last.subject) ? P.last : null;
  const firstReady = subs.find(s => S.counts[bkey(st, s)]);
  let card = '';
  const lk = last ? bkey(st, last.subject) : null;
  const target = last || (firstReady ? { subject: firstReady, unit: (S.counts[bkey(st, firstReady)].units[0] || {}).id } : null);
  if (target) {
    const c = S.counts[bkey(st, target.subject)];
    const u = c && c.units.find(x => x.id === target.unit) || (c && c.units[0]);
    const b = banks[bkey(st, target.subject)];
    const pct = b && u ? unitPct(st, target.subject, b.bank, u.id) : 0;
    const left = u ? Math.max(0, u.n - Math.round(u.n * pct / 100)) : 0;
    card = `<button class="cont fl" style="animation-duration:7s" data-a="openUnit" data-v="${esc(target.subject)}|${esc(u ? u.id : '')}">
      <div class="shine"></div><div class="tx"><div class="t1">${esc(t(last ? 'continueLbl' : 'startLbl'))}</div>
      <div class="t2 ltr" style="text-align:start">${esc(u ? u.name : subName(target.subject))}</div><div class="t3">${esc(subName(target.subject))}</div></div>
      <div class="go"><i>${PLAY}</i><span>${esc(t('qLeft', { p: pct, n: left }))}</span></div>
      <img src="${IMG(S.lang === 'ar' ? 'head-rtl' : 'head')}" alt=""></button>`;
  }
  const banner = S.user && S.user.expired ? `<button class="banner warn" data-a="renew">${svg('clock')}<span>${esc(t('expired'))}</span><b>${esc(t('renew'))}</b></button>`
    : !isFull() ? `<button class="banner gold" data-a="upsell">${svg('star')}<span>${esc(t('trial'))} · ${esc(t('trialP'))}</span><b>${esc(t('requestAcc'))}</b></button>` : '';
  return `<div class="hello"><div style="flex:1"><div class="kick">${esc(B.short)} · ${esc(stageLabel(st))}</div><h1>${esc(greet())}${S.lang === 'ar' ? ' ' : ', '}${esc(name)}</h1></div>
    <button class="ib" data-a="nav" data-v="account" aria-label="${esc(t('account'))}">${svg('user')}</button></div>
  <div class="scroll">
   <div class="chips">${sk ? `<span class="chip fire">${FIRE}${esc(t('streak', { n: sk }))}</span>` : ''}<span class="chip gold">${esc(t('today', { a: todayN, b: 20 }))}</span></div>
   ${banner}
   <div style="perspective:900px">${card}</div>
   <div class="sec-h"><h3>${esc(t('yourSubjects'))}</h3><span class="muted" style="font-size:12px;font-weight:700">${esc(t('nSubjects', { n: subs.length }))}</span></div>
   <div class="subs">${subs.map((s, i) => {
     const c = S.counts[bkey(st, s)], col = SUBC[s] || '#E3C07A', pct = c ? subjectPct(st, s) : 0;
     return `<button class="sb ${c ? '' : 'off'}" data-a="openSub" data-v="${s}" style="animation-delay:${i * 0.05}s;transform:rotateX(10deg) rotateY(${((i % 3) - 1) * (S.lang === 'ar' ? 6 : -6)}deg)">
       <span class="ico" style="color:${col}">${svg(s)}</span><span class="nm">${esc(subName(s))}</span>
       ${c ? `<span class="bar"><b style="width:${pct}%;background:${col}"></b></span>` : `<span class="soon">${esc(t('notReady'))}</span>`}</button>`;
   }).join('')}</div>
   <div class="foot">${esc(t('design'))} · ${esc(t('version', { v: VERSION }))}</div>
  </div>${nav('home')}`;
};
AFTER.home = () => {
  // fetch banks of subjects in view quietly so progress bars and the continue card fill in
  const st = S.stage;
  subsOf().filter(s => S.counts[bkey(st, s)] && !banks[bkey(st, s)]).slice(0, 3).forEach(s => getBank(st, s).then(() => { }).catch(() => { }));
};
ACT.openSub = v => { if (!S.counts[bkey(S.stage, v)]) { toast(t('comingSoonSubj')); return; } go('subject', { sub: v, tab: 'units' }); };
ACT.openUnit = v => { const [sub, unit] = v.split('|'); startQuiz({ sub, mode: 'unit', unit }); };
ACT.upsell = () => upsell();
// prices in currencies (US dollar, Egyptian pound, Sudanese pound) set per stage in the admin app
const CURS = ['usd', 'egp', 'sdg'];
const CURN = { usd: { ar: 'دولار أمريكي', en: 'US dollar' }, egp: { ar: 'جنيه مصري', en: 'Egyptian pound' }, sdg: { ar: 'جنيه سوداني', en: 'Sudanese pound' } };
function fmtFee(c, n) { const v = Number(n).toLocaleString('en-US', { maximumFractionDigits: 2 }); return c === 'usd' ? '$' + v : S.lang === 'ar' ? v + ' ' + (c === 'egp' ? 'ج.م' : 'ج.س') : (c === 'egp' ? 'EGP ' : 'SDG ') + v; }
function feesFor(stage) { const f = (S.cfg.fees || {})[stage] || {}; return CURS.filter(c => f[c] > 0).map(c => ({ c, n: f[c], txt: fmtFee(c, f[c]), name: CURN[c][S.lang] || CURN[c].en })); }
// a phone number with its country code: a leading 00 means the same as + (00249… = +249…)
function normPhone(p) { p = String(p || '').replace(/[^\d+]/g, ''); if (p.startsWith('00')) p = '+' + p.slice(2); return p.replace(/(?!^)\+/g, ''); }
// the currency a student most likely pays in, from the country code of their number
function guessCur(phone) { const d = normPhone(phone).replace(/\D/g, ''); return d.startsWith('249') ? 'sdg' : d.startsWith('20') ? 'egp' : 'usd'; }
// the price for a stage (set per stage in the admin app), else the general price
function priceFor(stage) { const p = (S.cfg.prices || {})[stage]; return (p && (p[S.lang] || p.en || p.ar)) || (S.cfg.price && S.cfg.price[S.lang]) || ''; }
ACT.renew = () => waLink(t('waRenew', { u: S.user ? S.user.username : '' }));
function upsell() {
  modal(`<img class="pose" src="${IMG('reading')}" alt=""><h3>${esc(t('lockedT'))}</h3><p>${esc(t('lockedP'))}</p>
    ${priceFor(S.stage) ? `<p style="color:var(--gold1);font-weight:700">${esc(priceFor(S.stage))}</p>` : ''}
    <div style="display:flex;flex-direction:column;gap:10px"><button class="btn" data-m="req">${esc(t('requestAcc'))}</button>
    <button class="btn ghost" data-m="login">${esc(t('haveAccount'))}</button><button class="btn ghost" data-m="x">${esc(t('later'))}</button></div>`,
    { req: () => go('request'), login: () => go('login') });
}

// ---------- subject ----------
SCREENS.subject = a => {
  const st = S.stage, sub = a.sub, k = bkey(st, sub), b = banks[k];
  if (!b) {
    getBank(st, sub).then(r => { if (cur.name === 'subject' && cur.args.sub === sub) { if (!r) { toast(t('comingSoonSubj')); back(); } else render(); } })
      .catch(e => { if (cur.name === 'subject') { if (e.code === 'net') go('offline', {}, { replace: true }); else toast(t('err')); } });
    return `${top(subName(sub))}<div class="spinner"></div>`;
  }
  const bank = b.bank, c = S.counts[k] || {};
  const total = (coreOnly() && c.qc != null ? c.qc : c.questions) || bank.questions.length, pctAll = subjectPct(st, sub);
  const unitsAll = (c.units && c.units.length ? c.units.map(u => coreOnly() && u.nc != null ? { ...u, n: u.nc } : u) : bank.units.map(u => ({ ...u, n: bank.questions.filter(x => x.unit === u.id).length })));
  const lockedSet = new Set((b.locked && b.locked.units) || []);
  const wrong = (P.wrong[k] || []).filter(id => bank.questions.some(x => x.id === id));
  const tab = a.tab || 'units';
  let body = '';
  if (tab === 'units') {
    body = `<button class="li" data-a="mix"><span class="rg" style="background:conic-gradient(var(--gold) 360deg,transparent 0)"><span>${svg('refresh')}</span></span><span class="tx"><b>${esc(t('allUnits'))}</b><em>${esc(t('allUnitsSub'))}</em></span>${svg('chev', 2.4)}</button>` +
      unitsAll.map((u, i) => {
        const lk = lockedSet.has(u.id) || (!b.full && !bank.units.some(x => x.id === u.id));
        const p = lk ? 0 : unitPct(st, sub, bank, u.id);
        return `<button class="li" data-a="unit" data-v="${esc(u.id)}" style="${lk ? 'opacity:.6' : ''}">
          <span class="rg" style="background:conic-gradient(${p === 100 ? 'var(--mint)' : 'var(--gold)'} ${p * 3.6}deg,rgba(255,255,255,.1) 0)"><span>${lk ? svg('lock') : p + '%'}</span></span>
          <span class="tx"><small>${esc(t('unit', { n: i + 1 }))} · ${esc(t('nq', { n: u.n }))}</small><b class="ltr" style="text-align:start">${esc(u.name)}</b></span>${lk ? `<span class="chip lock">${esc(t('locked'))}</span>` : svg('chev', 2.4)}</button>`;
      }).join('');
  } else if (tab === 'cs') {
    const ck = bkey(st, 'clickstart'), cb = banks[ck];
    if (!cb) {
      getBank(st, 'clickstart').then(() => { if (cur.name === 'subject' && cur.args.tab === 'cs') render(); }).catch(() => toast(t('err')));
      body = '<div class="spinner"></div>';
    } else {
      const cl = new Set((cb.locked && cb.locked.units) || []), cc = S.counts[ck] || {};
      const cu = cc.units && cc.units.length ? cc.units : cb.bank.units.map(u => ({ ...u, n: cb.bank.questions.filter(x => x.unit === u.id).length }));
      body = `<button class="li" data-a="csmix"><span class="rg" style="background:conic-gradient(var(--gold) 360deg,transparent 0)"><span>${svg('refresh')}</span></span><span class="tx"><b>Click Start · ${esc(t('allUnits'))}</b><em>${esc(t('nq', { n: cc.questions || cb.bank.questions.length }))}</em></span>${svg('chev', 2.4)}</button>` +
        cu.map((u, i) => {
          const lk = cl.has(u.id) || (!cb.full && !cb.bank.units.some(x => x.id === u.id));
          const p = lk ? 0 : unitPct(st, 'clickstart', cb.bank, u.id);
          return `<button class="li" data-a="csunit" data-v="${esc(u.id)}" style="${lk ? 'opacity:.6' : ''}">
          <span class="rg" style="background:conic-gradient(${p === 100 ? 'var(--mint)' : 'var(--gold)'} ${p * 3.6}deg,rgba(255,255,255,.1) 0)"><span>${lk ? svg('lock') : p + '%'}</span></span>
          <span class="tx"><small>${esc(t('unit', { n: i + 1 }))} · ${esc(t('nq', { n: u.n }))}</small><b class="ltr" style="text-align:start">${esc(u.name)}</b></span>${lk ? `<span class="chip lock">${esc(t('locked'))}</span>` : svg('chev', 2.4)}</button>`;
        }).join('');
    }
  } else if (tab === 'tests') {
    const exams = bank.exams || [];
    const lockedN = (b.locked && b.locked.exams) || 0;
    body = exams.length ? exams.map(e => `<button class="li" data-a="exam" data-v="${esc(e.id)}"><span class="rg" style="background:rgba(227,192,122,.15)"><span>${svg('clock')}</span></span>
      <span class="tx"><b class="ltr" style="text-align:start">${esc(e.title)}</b><em>${esc(t('nq', { n: e.questions.length }))}${e.minutes ? ' · ' + esc(t('mins', { n: e.minutes })) : ''}</em></span>${svg('chev', 2.4)}</button>`).join('')
      : lockedN ? `<button class="li" data-a="upsell"><span class="rg" style="background:rgba(255,255,255,.06)"><span>${svg('lock')}</span></span><span class="tx"><b>${esc(t('tests'))} · ${lockedN}</b><em>${esc(t('lockedT'))}</em></span><span class="chip lock">${esc(t('locked'))}</span></button>`
      : `<div class="empty"><img src="${IMG('reading')}" alt="">${esc(t('noTests'))}</div>`;
  } else {
    body = wrong.length ? `<button class="btn" data-a="mistakes" style="margin-top:4px">${esc(t('reviewN', { n: wrong.length }))}</button>` +
      wrong.slice(0, 30).map(id => { const q = bank.questions.find(x => x.id === id); return `<div class="li" style="cursor:default"><span class="rg" style="background:rgba(242,138,30,.15)"><span style="color:var(--peach)">${svg('flag')}</span></span><span class="tx"><b class="q-text" style="font-size:14px">${esc(q.q.slice(0, 90))}</b></span></div>`; }).join('')
      : `<div class="empty"><img src="${IMG('celebrate')}" alt=""><b style="color:var(--ivory)">${esc(t('noMistakes'))}</b><br>${esc(t('noMistakesSub'))}</div>`;
  }
  return `<div class="s-hero">
    <div class="cubew" aria-hidden="true"><div>
      <i style="background:linear-gradient(135deg,rgba(243,214,151,.95),rgba(200,150,62,.85));transform:translateZ(48px)"></i><i style="background:linear-gradient(135deg,#C8963E,#8A6224);transform:rotateY(90deg) translateZ(48px)"></i>
      <i style="background:linear-gradient(135deg,#E3C07A,#A97A30);transform:rotateY(180deg) translateZ(48px)"></i><i style="background:linear-gradient(135deg,#F3D697,#C8963E);transform:rotateY(-90deg) translateZ(48px)"></i>
      <i style="background:#FFF0C8;transform:rotateX(90deg) translateZ(48px)"></i><i style="background:#6E4D1C;transform:rotateX(-90deg) translateZ(48px)"></i></div></div>
    <div class="orb fl" style="inset-inline-end:150px;top:150px;width:34px;height:34px;background:radial-gradient(circle at 35% 30%,#BFF3EA,#2FA697 60%,#0E5C54)"></div>
    <img class="bird" src="${IMG('reading')}" alt="">
    <button class="ib" data-a="back" aria-label="Back">${svg('back', 2.4).replace('<svg', '<svg class="flip"')}</button>
    <div class="tx"><div class="kick">${esc(stageLabel(st))} · ${esc(CUR.BOARDS[S.board].short)}</div><h1>${esc(subName(sub))}</h1>
     <div class="meta"><span><b>${unitsAll.length}</b> ${esc(t('units'))}</span><span><b>${total}</b> ${esc(t('questions'))}</span><span><b class="ltr">${pctAll}%</b></span></div></div>
  </div>
  <div class="tabs" role="tablist">${[['units', t('units')]].concat(sub === 'computing' && S.counts[bkey(st, 'clickstart')] ? [['cs', 'Click Start']] : [], [['tests', t('tests')], ['mistakes', t('mistakes') + (wrong.length ? ' · ' + wrong.length : '')]]).map(([id, l]) => `<button role="tab" class="${tab === id ? 'on' : ''}" data-a="tab" data-v="${id}">${esc(l)}</button>`).join('')}</div>
  <div class="scroll nonav">${tiered() && c.qc != null ? `<div class="chips" style="padding:12px 20px 0">${[['core', t(S.board === 'edx' ? 'foundation' : 'core')], ['ext', t(S.board === 'edx' ? 'higher' : 'extended')]].map(([id, l]) => `<button class="chip ${S.tier === id ? 'gold' : ''}" data-a="setTier" data-v="${id}">${esc(l)}</button>`).join('')}</div>` : ''}<div class="list">${body}</div></div>`;
};
ACT.tab = v => { cur.args.tab = v; render(); };
ACT.setTier = v => { S.tier = v === 'core' ? 'core' : 'ext'; LS.set('tier', S.tier); Object.keys(banks).forEach(k => { if (k.includes('s' + S.stage + '/')) delete banks[k]; }); toast(t(S.board === 'edx' ? (S.tier === 'core' ? 'foundation' : 'higher') : (S.tier === 'core' ? 'core' : 'extended'))); render(); };
ACT.unit = v => {
  const b = banks[bkey(S.stage, cur.args.sub)];
  if (b && ((b.locked && b.locked.units.includes(v)) || !b.bank.units.some(x => x.id === v))) { upsell(); return; }
  startQuiz({ sub: cur.args.sub, mode: 'unit', unit: v });
};
ACT.mix = () => startQuiz({ sub: cur.args.sub, mode: 'mix' });
ACT.csunit = v => {
  const b = banks[bkey(S.stage, 'clickstart')];
  if (b && ((b.locked && b.locked.units.includes(v)) || !b.bank.units.some(x => x.id === v))) { upsell(); return; }
  startQuiz({ sub: 'clickstart', mode: 'unit', unit: v });
};
ACT.csmix = () => startQuiz({ sub: 'clickstart', mode: 'mix' });
ACT.exam = v => startQuiz({ sub: cur.args.sub, mode: 'exam', exam: v });
ACT.mistakes = () => startQuiz({ sub: cur.args.sub, mode: 'mistakes' });

window.IGApp = { priceFor, feesFor, fmtFee, normPhone, guessCur, CURS, S, LS, t, esc, nl, svg, IMG, api, go, back, render, modal, closeModal, toast, waLink, banks, getBank, record, shuffle, SCREENS, AFTER, ACT, timers, stopTimers, top, nav, upsell, isFull,
  get P() { return P; }, set P(v) { P = v; }, saveProgress, streak, subName, stageLabel, bkey, unitPct, subjectPct, loadProgress, pullProgress, refreshConfig, VERSION, FIRE, PLAY, IC, SUBC, signedOut, applyLang, get cur() { return cur; } };
function startQuiz(o) { window.IGQuiz.start(o); }

// ---------- start ----------
loadProgress();
window.addEventListener('online', () => { S.online = true; });
window.addEventListener('offline', () => { S.online = false; });
window.IGBoot = () => {
  cur = { name: S.board && S.stage ? 'home' : 'welcome', args: {} };
  render();
  refreshConfig().then(() => pullProgress()).then(() => { if (cur.name === 'home') render(); });
};
})();
