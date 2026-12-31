/* Progress, account, sign-in, account requests and the offline screen. */
(function () {
'use strict';
const A = window.IGApp;
const { S, LS, t, esc, nl, svg, IMG, SCREENS, AFTER, ACT } = A;
const N = window.N || { openUrl: u => window.open(u, '_blank'), copy: x => navigator.clipboard.writeText(x), deviceName: () => 'Browser' };

// ---------- progress ----------
SCREENS.progress = a => {
  const P = A.P, range = a.range || 'week';
  const xp = P.xp || 0, lvl = Math.floor(Math.sqrt(xp / 60)) + 1, lo = 60 * (lvl - 1) ** 2, hi = 60 * lvl ** 2;
  const titles = t('titles'), title = titles[Math.min(titles.length - 1, Math.floor((lvl - 1) / 2))];
  const days = [], key = d => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
  const back = n => { const d = new Date(); d.setDate(d.getDate() - n); return d; };
  if (range === 'week') for (let i = 6; i >= 0; i--) days.push([back(i).toLocaleDateString(S.lang === 'ar' ? 'ar' : 'en', { weekday: 'narrow' }), P.days[key(back(i))] || 0]);
  else for (let w = 3; w >= 0; w--) { let n = 0; for (let i = 0; i < 7; i++) n += P.days[key(back(w * 7 + i))] || 0; const f = back(w * 7 + 6); days.push([f.getDate() + '/' + (f.getMonth() + 1), n]); }
  const total = days.reduce((x, y) => x + y[1], 0), max = Math.max(1, ...days.map(d => d[1]));
  const subs = (A.S.board ? window.IG_CURRICULUM.subjectsFor(S.board, S.stage) : []).map(s => { const r = P.sub[A.bkey(S.stage, s)]; return r && r.a ? [s, Math.round(100 * r.c / r.a), r.a] : null; }).filter(Boolean);
  const weak = subs.slice().sort((x, y) => x[1] - y[1])[0];
  const noun = S.lang === 'ar' ? A.cnt('q', total).replace(/^\d+\s*/, '') + ' ' : '';
  return `${A.top(t('yourProgress'), false)}
  <div class="scroll col g32"><div class="tabs">${['week', 'month'].map(r => `<button class="${range === r ? 'on' : ''}" data-a="range" data-v="${r}">${esc(t(r))}</button>`).join('')}</div>
   <div class="col g24"><div><div class="big">${total}</div><p class="muted">${esc(noun + t(range === 'week' ? 'weekQ' : 'monthQ'))}</p></div>
    <div class="week">${days.map(([l, n], i) => `<div class="${i === days.length - 1 ? 'on' : ''}"><i style="height:${Math.round(120 * n / max)}px"></i><span>${esc(l)}</span></div>`).join('')}</div></div>
   <div class="col g8"><h2 class="t17">${esc(t('accBy'))}</h2>
    ${subs.length ? subs.map(([s, p]) => `<div class="acc"><span>${esc(A.subName(s))}</span><span class="bar"><b style="width:${p}%"></b></span><em>${p}%</em></div>`).join('') : `<p class="muted">${esc(t('noData'))}</p>`}</div>
   ${weak && subs.length > 1 ? `<div class="card row"><div class="grow"><b class="t15">${esc(t('focusT', { s: A.subName(weak[0]) }))}</b><div class="sm muted">${esc(t('focusP'))}</div></div><button class="btn n s" data-a="openSub" data-v="${weak[0]}">${esc(t('startNow'))}</button></div>` : ''}
   <div class="card col g8"><b class="t15">${esc(t('level', { n: lvl, t: title }))}</b><div class="bar"><b style="width:${Math.round(100 * (xp - lo) / (hi - lo))}%"></b></div><span class="sm muted">${esc(t('toNext', { a: xp, b: hi, n: lvl + 1 }))}</span></div>
  </div>${A.nav('progress')}`;
};
ACT.range = v => { A.cur.args.range = v; A.render(); };

// ---------- account ----------
const mi = (act, icon, label, end, chev = true) => `<button data-a="${act}">${svg(icon)}<span class="tx"><b>${esc(label)}</b></span>${end ? `<span class="end">${esc(end)}</span>` : ''}${chev ? A.CHEV() : ''}</button>`;
SCREENS.account = () => {
  const u = S.user, sound = window.Snd && window.Snd.on;
  const prefs = `<div class="rows">${mi('changeStage', 'swap', t('changeStage'), S.board ? A.boardName() + A.sep() + A.stageLabel(S.stage) : '')}${mi('lang', 'globe', t('language'), S.lang === 'ar' ? 'العربية' : 'English')}${mi('theme', 'sun', t('theme'), t(S.theme === 'dark' ? 'dark' : 'light'))}${mi('sound', 'sound', t('sounds'), t(sound ? 'on' : 'off'))}</div>`;
  const foot = `<div class="foot">${esc(t('design'))}<br>${esc(t('version', { v: A.VERSION }))}</div>`;
  if (!u) return `<div class="scroll col g24"><h1 class="t24">${esc(t('account'))}</h1>
     <div class="hero col g24"><div class="col g4"><h2 class="t20">${esc(t('trial'))}</h2><span class="sm">${esc(t('lockedP'))}</span></div><button class="btn" data-a="${S.reqCode ? 'toStatus' : 'toReq'}">${esc(t(S.reqCode ? 'pendingReq' : 'requestAcc'))}</button></div>
     <div class="rows">${mi('toLogin', 'user', t('haveAccount'))}${S.reqCode ? mi('toReq', 'key', t('requestAcc')) : ''}${mi('contact', 'wa', t('contactUs'))}</div>${prefs}${foot}</div>${A.nav('account')}`;
  const until = new Date(u.expiresAt).toLocaleDateString(S.lang === 'ar' ? 'ar-EG-u-nu-latn' : 'en-GB', { day: 'numeric', month: 'long', year: 'numeric' });
  return `<div class="scroll col g24"><div><h1 class="t24">${esc(u.name)}</h1><p class="muted"><bdi>${esc(u.username)}</bdi>${A.sep()}${esc(A.boardName(u.board))}${A.sep()}${esc(A.stageLabel(u.stage, u.board))}</p></div>
    ${u.expired ? `<div class="hero col g24"><h2 class="t20">${esc(t('expired'))}</h2><button class="btn" data-a="renew">${esc(t('renew'))}</button></div>`
      : `<div class="hero"><div class="t32">${esc(A.cnt('d', u.daysLeft))}</div><span class="sm">${esc(t('daysIn', { d: until }))}</span></div>`}
    ${u.mustChange ? `<div class="card row"><b class="t15 grow">${esc(t('mustChange'))}</b><button class="btn n s" data-a="pass">${esc(t('changePass'))}</button></div>` : ''}
    ${prefs}<div class="rows">${mi('pass', 'key', t('changePass'))}${mi('contact', 'wa', t('contactUs'))}${mi('logout', 'out', t('logout'), '', false)}</div>${foot}</div>${A.nav('account')}`;
};
ACT.sound = () => { if (window.Snd) window.Snd.on = !window.Snd.on; A.render(); };
ACT.changeStage = () => A.go('choose', { step: 1 });
ACT.contact = () => A.waLink(t('waHello') + (S.user ? ' (' + S.user.username + ')' : ''));
ACT.toReq = () => A.go('request');
ACT.toStatus = () => A.go('status');
ACT.logout = () => A.modal(`<h3>${esc(t('logoutQ'))}</h3><p>${esc(t('logoutP'))}</p><div class="btns"><button class="btn" data-m="out">${esc(t('logout'))}</button><button class="btn q" data-m="x">${esc(t('stay'))}</button></div>`, {
  out: async () => { try { await A.api('logout', {}, { quiet: true }); } catch (e) { } S.token = null; S.user = null; LS.del('token'); LS.del('user'); for (const k in A.banks) delete A.banks[k]; A.loadProgress(); A.go('home', {}, { reset: true }); }
});
ACT.pass = () => {
  const m = A.modal(`<h3>${esc(t('changePass'))}</h3><div><label class="lbl" for="p0">${esc(t('currentPass'))}</label><input class="inp ltr" id="p0" type="password" autocomplete="current-password"></div>
    <div><label class="lbl" for="p1">${esc(t('newPass'))}</label><input class="inp ltr" id="p1" type="password" autocomplete="new-password"></div><div class="btns"><button class="btn" id="psave">${esc(t('save'))}</button><button class="btn q" data-m="x">${esc(t('later'))}</button></div>`);
  m.querySelector('#psave').addEventListener('click', async () => {
    const old = m.querySelector('#p0').value, np = m.querySelector('#p1').value;
    if (np.length < 6) { A.toast(t('shortPass')); return; }
    try { await A.api('changePassword', { old, password: np }); S.user.mustChange = false; LS.set('user', S.user); A.closeModal(); A.toast(t('passChanged')); A.render(); }
    catch (e) { A.toast(e.code === 'bad_password' ? t('badPass') : e.code === 'net' ? t('netErr') : t('err')); }
  });
};

// ---------- sign in ----------
const field = (id, label, extra, hint) => `<div><label class="lbl" for="${id}">${esc(label)}</label><input class="inp" id="${id}" ${extra}>${hint ? `<div class="hint" style="margin-top:8px">${esc(hint)}</div>` : ''}</div>`;
SCREENS.login = () => `${A.top(t('signIn'))}<div class="scroll nonav slim col g24"><p class="muted">${esc(t('loginP'))}</p>
  ${field('lu', t('username'), 'dir="ltr" autocomplete="username" autocapitalize="off" spellcheck="false"')}
  ${field('lp', t('password'), 'dir="ltr" type="password" autocomplete="current-password"')}
  <button class="btn" data-a="doLogin">${esc(t('go'))}</button>
  <div class="col g8"><button class="btn q" data-a="forgot">${esc(t('forgot'))}</button><button class="btn q" data-a="toReq">${esc(t('requestAcc'))}</button></div></div>`;
AFTER.login = () => { const p = document.getElementById('lp'); if (p) p.addEventListener('keydown', e => { if (e.key === 'Enter') ACT.doLogin(); }); };
ACT.doLogin = async () => {
  const u = document.getElementById('lu').value.trim(), p = document.getElementById('lp').value;
  if (!u || !p) return;
  try {
    const r = await A.api('login', { username: u, password: p, device: N.deviceName ? N.deviceName() : '', deviceId: N.deviceId ? N.deviceId() : '' }, { quiet: true });
    S.token = r.token; S.user = r.user; LS.set('token', r.token); LS.set('user', r.user);
    S.board = r.user.board; S.stage = r.user.stage; LS.set('board', S.board); LS.set('stage', S.stage);
    for (const k in A.banks) delete A.banks[k];
    S.reqCode = null; LS.del('reqCode');
    A.loadProgress(); await A.pullProgress();
    A.go('home', {}, { reset: true });
    if (r.user.mustChange) setTimeout(ACT.pass, 400);
  } catch (e) { A.toast(e.code === 'bad_login' ? t('badLogin') : e.code === 'too_many' ? t('tooMany') : e.code === 'device_locked' ? t('deviceLocked') : e.code === 'disabled' ? t('disabled') : e.code === 'net' ? t('netErr') : t('err')); }
};
ACT.forgot = () => { const u = (document.getElementById('lu') || {}).value || ''; A.waLink(t('waForgot', { u })); };

// ---------- request an account ----------
SCREENS.request = a => {
  const board = a.board || S.board || 'cam', stage = a.stage || S.stage || 1, F = A.feesFor(stage);
  a.board = board; a.stage = stage;
  const price = F.length ? F.map(f => '<bdi>' + esc(f.txt) + '</bdi>').join(A.sep()) : esc(A.priceFor(stage));
  return `${A.top(t('reqTitle'))}<div class="scroll nonav slim col g24">
   ${field('rn', t('fullName'), `placeholder="${esc(t('fullNameP'))}" value="${esc(a.name || '')}" autocomplete="name"`)}
   ${field('rc', t('whatsapp'), `dir="ltr" inputmode="tel" placeholder="+20 100 123 4567" value="${esc(a.contact || '')}" autocomplete="tel"`, t('whatsappP'))}
   ${field('re', t('email'), `dir="ltr" inputmode="email" value="${esc(a.email || '')}" autocomplete="email"`)}
   ${field('rco', t('country'), `value="${esc(a.country || '')}" autocomplete="country-name"`)}
   <div><span class="lbl">${esc(t('board'))}</span>${A.boardTabs(board, 'rBoard')}</div>
   ${A.stageCells(board, stage, 'rStage')}
   ${price ? `<div class="card"><span class="sm muted">${esc(t('price'))}${A.sep()}${esc(window.IG_CURRICULUM.stageName(board, stage, S.lang))}</span><div class="t20">${price}</div></div>` : ''}</div>
   <div class="acts slimb"><button class="btn" data-a="sendReq">${esc(t('sendReq'))}</button></div>`;
};
function keepForm() { const a = A.cur.args; a.name = document.getElementById('rn').value; a.contact = document.getElementById('rc').value; a.email = document.getElementById('re').value; a.country = document.getElementById('rco').value; }
ACT.rBoard = v => { keepForm(); A.cur.args.board = v; A.render(); };
ACT.rStage = v => { keepForm(); A.cur.args.stage = Number(v); A.render(); };
ACT.sendReq = async () => {
  keepForm(); const a = A.cur.args;
  if (a.name.trim().split(/\s+/).length < 2) { A.toast(t('nameErr')); return; }
  a.contact = A.normPhone(a.contact);
  if (!/^\+?\d{7,15}$/.test(a.contact)) { A.toast(t('contactErr')); return; }
  try {
    const r = await A.api('requestAccount', { name: a.name, contact: a.contact, email: a.email, country: a.country, board: a.board, stage: a.stage });
    S.reqCode = r.code; LS.set('reqCode', r.code); LS.set('reqName', a.name); LS.set('reqStage', a.stage); LS.set('reqBoard', a.board); LS.set('reqContact', a.contact); LS.set('reqCur', A.guessCur(a.contact));
    A.go('status', { fresh: true }, { replace: true });
  } catch (e) { A.toast(t(e.code === 'name' ? 'nameErr' : e.code === 'contact' ? 'contactErr' : e.code === 'email' ? 'emailErr' : e.code === 'too_many' ? 'tooMany' : e.code === 'net' ? 'netErr' : 'err')); }
};
SCREENS.status = a => {
  const code = S.reqCode, st = a.status, stage = LS.get('reqStage', S.stage), fees = A.feesFor(stage), pay = st !== 'approved' && st !== 'rejected' && st !== 'missing';
  const first = String(LS.get('reqName', '')).trim().split(/\s+/)[0] || '';
  const msg = st === 'approved' ? t('statusApproved', { u: a.username }) : st === 'rejected' ? t('statusRejected') + (a.note ? ' ' + a.note : '') : st === 'missing' ? t('notFound') : t('accNote');
  const title = st === 'approved' ? t('autoHi', { n: first }) : pay && first ? t('reqSentTo', { n: first }) : t(pay ? 'reqSent' : 'pendingReq');
  return `${A.top(t('request'))}<div class="scroll nonav slim col g24"><div><h1 class="t24">${esc(title)}</h1><p class="muted">${esc(msg)}</p>${st === 'pending' ? `<p class="t15" style="margin-top:8px">${esc(t('statusPending'))}</p>` : ''}</div>
   ${pay ? autoReply(stage, fees) : ''}
   <div class="rows"><button data-a="copyCode" aria-label="${esc(t('copy'))}"><span class="tx"><small>${esc(t('yourCode'))}</small><b class="t17"><bdi dir="ltr">${esc(code || '')}</bdi></b></span>${svg('copy')}</button></div></div>
   <div class="acts slimb">${st === 'approved' ? `<button class="btn" data-a="toLogin">${esc(t('signIn'))}</button>` : pay ? `<button class="btn" data-a="waReq">${svg('wa')}${esc(t('sendWa'))}</button>` : `<button class="btn" data-a="toReq">${esc(t('requestAcc'))}</button>`}
    ${st === 'approved' ? '' : `<button class="btn q" data-a="checkReq">${esc(t('checkStatus'))}</button>`}</div>`;
};
// the automatic reply to a new request: the price of the stage in each currency and how to pay in it
function autoReply(stage, fees) {
  const where = t('yearFull', { s: window.IG_CURRICULUM.stageName(LS.get('reqBoard', S.board || 'cam'), stage, S.lang) });
  const how = x => `<div class="card"><span class="sm muted">${esc(t('payHow'))}</span><div class="t15" style="white-space:pre-line;-webkit-user-select:text;user-select:text">${esc(x || t('noPayHow'))}</div></div>`;
  if (!fees.length) { const p = A.priceFor(stage); return p ? `<div><div class="t24"><bdi>${esc(p)}</bdi></div><p class="muted">${esc(where)}</p></div>${how(S.cfg.payInfo && S.cfg.payInfo[S.lang])}` : ''; }
  let cur = LS.get('reqCur', 'usd'); if (!fees.some(f => f.c === cur)) cur = fees[0].c;
  const f = fees.find(x => x.c === cur), by = (S.cfg.payBy || {})[cur] || {};
  return `${fees.length > 1 ? `<div class="tabs">${fees.map(x => `<button class="${x.c === cur ? 'on' : ''}" data-a="pickCur" data-v="${x.c}">${esc(x.name)}</button>`).join('')}</div>` : ''}
   <div><div class="big"><bdi>${esc(f.txt)}</bdi></div><p class="muted">${esc(where)}</p></div>${how(by[S.lang] || by.ar || by.en)}`;
}
ACT.pickCur = v => { LS.set('reqCur', v); A.render(); };
ACT.copyCode = () => { Promise.resolve(N.copy(S.reqCode || '')).then(() => A.toast(t('copied'))); };
ACT.waReq = () => {
  const stage = LS.get('reqStage', S.stage), fees = A.feesFor(stage);
  if (!fees.length) { A.waLink(t('waReq', { c: S.reqCode, n: LS.get('reqName', '') })); return; }
  let cur = LS.get('reqCur', 'usd'); if (!fees.some(f => f.c === cur)) cur = fees[0].c; const f = fees.find(x => x.c === cur);
  A.waLink(t('waPaid', { c: S.reqCode, n: LS.get('reqName', ''), s: window.IG_CURRICULUM.stageName(LS.get('reqBoard', S.board || 'cam'), stage, S.lang), a: f.txt, cur: f.name }));
};
ACT.checkReq = async () => {
  try { const r = await A.api('requestStatus', { code: S.reqCode }); Object.assign(A.cur.args, { status: r.status, note: r.note, username: r.username, fresh: false }); A.render(); }
  catch (e) { if (e.code === 'not_found') { A.cur.args.status = 'missing'; A.render(); } else A.toast(e.code === 'net' ? t('netErr') : t('err')); }
};

// ---------- offline ----------
SCREENS.offline = () => `<div class="panel"><img src="${IMG('sleeping')}" alt=""></div>
  <div class="scroll nonav slim col g8"><h1 class="t32">${esc(t('offlineKick'))}</h1><p class="muted">${esc(t('offlineP'))}</p></div>
  <div class="acts slimb"><button class="btn" data-a="offHome">${esc(t('practiseOffline'))}</button><button class="btn q" data-a="retry">${esc(t('retry'))}</button></div>`;
ACT.offHome = () => A.go('home', {}, { reset: true });
ACT.retry = () => { A.refreshConfig(); A.back() || A.go('home', {}, { reset: true }); };

// boot after every screen file has loaded
window.IGBoot();
})();
