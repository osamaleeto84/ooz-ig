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
  const days = [];
  if (range === 'week') { for (let i = 6; i >= 0; i--) { const d = new Date(); d.setDate(d.getDate() - i); const k = d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); days.push([d.toLocaleDateString(S.lang === 'ar' ? 'ar' : 'en', { weekday: 'narrow' }), P.days[k] || 0]); } }
  else { for (let w = 3; w >= 0; w--) { let n = 0; for (let i = 0; i < 7; i++) { const d = new Date(); d.setDate(d.getDate() - w * 7 - i); const k = d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); n += P.days[k] || 0; } days.push(['W' + (4 - w), n]); } }
  const total = days.reduce((x, y) => x + y[1], 0), max = Math.max(1, ...days.map(d => d[1]));
  const subs = (A.S.board ? window.IG_CURRICULUM.subjectsFor(S.board, S.stage) : []).map(s => { const r = P.sub[A.bkey(S.stage, s)]; return r && r.a ? [s, Math.round(100 * r.c / r.a), r.a] : null; }).filter(Boolean);
  const weak = subs.slice().sort((x, y) => x[1] - y[1])[0];
  return `${A.top(t('yourProgress'), false, `<div class="seg">${['week', 'month'].map(r => `<button class="${range === r ? 'on' : ''}" data-a="range" data-v="${r}">${esc(t(r))}</button>`).join('')}</div>`)}
  <div class="scroll">
   <div class="lvl"><div class="n">${lvl}</div><div style="flex:1"><div class="disp" style="font-size:17px">${esc(t('level', { n: lvl, t: title }))}</div>
     <div class="pbar"><b style="width:${Math.round(100 * (xp - lo) / (hi - lo))}%"></b></div><div class="muted" style="margin-top:6px;font-size:11.5px;font-weight:600">${esc(t('toNext', { a: xp, b: hi, n: lvl + 1 }))}</div></div></div>
   <div class="card" style="margin:14px 20px 0;padding:18px"><div style="display:flex;justify-content:space-between;font-size:13px;font-weight:700"><span>${esc(t('answered'))}</span><span style="color:var(--gold)">${esc(t(range === 'week' ? 'thisWeek' : 'thisMonth', { n: total }))}</span></div>
     <div class="week">${days.map(([l, n], i) => `<div><i style="height:${Math.max(3, 92 * n / max)}%;animation-delay:${i * 0.06}s"></i><span>${esc(l)}</span></div>`).join('')}</div></div>
   <div class="card" style="margin:14px 20px 0;padding:16px 18px"><div style="font-size:13px;font-weight:700">${esc(t('accBy'))}</div>
     ${subs.length ? subs.map(([s, p]) => `<div class="acc"><span>${esc(A.subName(s))}</span><span class="tr"><b style="width:${p}%;background:${A.SUBC[s] || 'var(--gold)'}"></b></span><em class="ltr">${p}%</em></div>`).join('') : `<div class="muted" style="font-size:13px;margin-top:8px">${esc(t('noData'))}</div>`}</div>
   ${weak && subs.length > 1 ? `<button class="banner warn" data-a="openSub" data-v="${weak[0]}">${svg('target')}<span>${esc(t('focusNext', { s: A.subName(weak[0]), p: weak[1] }))}</span><b>${esc(t('practise'))}</b></button>` : ''}
  </div>${A.nav('progress')}`;
};
ACT.range = v => { A.cur.args.range = v; A.render(); };

// ---------- account ----------
SCREENS.account = () => {
  const u = S.user, B = window.IG_CURRICULUM.BOARDS;
  const settingsMenu = `<div class="menu">
     <button data-a="lang">${svg('globe')}<span>${esc(t('language'))}</span><span class="end">${S.lang === 'ar' ? 'العربية' : 'English'}</span></button>
     <button data-a="sound">${svg('sound')}<span>${esc(t('sounds'))}</span><span class="switch ${window.Snd && window.Snd.on ? 'on' : ''}"></span></button>
     <button data-a="changeStage">${svg('swap')}<span>${esc(t('changeStage'))}</span><span class="end">${esc(B[S.board] ? B[S.board].short + ' · ' + A.stageLabel(S.stage) : '')}</span></button>
     <button data-a="contact">${svg('wa')}<span>${esc(t('contactUs'))}</span></button></div>`;
  if (!u) {
    return `${A.top(t('account'), false)}<div class="scroll">
      <div style="text-align:center;padding:6px 24px 0"><img src="${IMG('waving')}" alt="" style="width:190px;filter:drop-shadow(0 20px 24px rgba(0,0,0,.5))" class="fl">
       <h2 class="disp" style="margin:4px 0 0;font-size:22px">${esc(t('trial'))}</h2><p class="muted" style="margin:6px 0 0;font-size:13.5px;line-height:1.6">${esc(t('lockedP'))}</p></div>
      <div class="pad" style="display:flex;flex-direction:column;gap:10px;margin-top:18px">
       <button class="btn" data-a="toReq">${esc(t('requestAcc'))}</button>
       ${S.reqCode ? `<button class="btn ghost" data-a="toStatus">${esc(t('pendingReq'))}</button>` : ''}
       <button class="btn ghost" data-a="toLogin">${esc(t('haveAccount'))}</button></div>
      <div class="card" style="margin:18px 20px 0;padding:4px 16px">${settingsMenu}</div>
      <div class="foot">${esc(t('design'))} · ${esc(t('version', { v: A.VERSION }))}</div></div>${A.nav('account')}`;
  }
  return `${A.top(t('myAccount'), false)}<div class="scroll">
    ${u.mustChange ? `<button class="banner gold" data-a="pass">${svg('key')}<span>${esc(t('mustChange'))}</span></button>` : ''}
    ${u.expired ? `<button class="banner warn" data-a="renew">${svg('clock')}<span>${esc(t('expired'))}</span><b>${esc(t('renew'))}</b></button>` : ''}
    <div class="card" style="margin:14px 20px 0;padding:6px 16px">
     <div class="kv"><span>${esc(t('fullName'))}</span><b>${esc(u.name)}</b></div>
     <div class="kv"><span>${esc(t('username'))}</span><b class="ltr">${esc(u.username)}</b></div>
     <div class="kv"><span>${esc(t('board'))}</span><b>${esc(B[u.board] ? B[u.board].short : u.board)} · ${esc(A.stageLabel(u.stage, u.board))}</b></div>
     <div class="kv"><span>${esc(t('expires'))}</span><b class="ltr">${esc(new Date(u.expiresAt).toLocaleDateString(S.lang === 'ar' ? 'ar-EG' : 'en-GB'))}</b></div>
     <div class="kv"><span>${esc(t('daysLeft'))}</span><b>${u.daysLeft}</b></div></div>
    <div class="card" style="margin:14px 20px 0;padding:4px 16px">${settingsMenu}<div class="menu">
     <button data-a="pass">${svg('key')}<span>${esc(t('changePass'))}</span></button>
     <button data-a="logout">${svg('out')}<span>${esc(t('logout'))}</span></button></div></div>
    <div class="foot">${esc(t('design'))} · ${esc(t('version', { v: A.VERSION }))}</div></div>${A.nav('account')}`;
};
ACT.sound = () => { if (window.Snd) window.Snd.on = !window.Snd.on; A.render(); };
ACT.changeStage = () => A.go('choose', { step: 1 });
ACT.contact = () => A.waLink(t('waHello') + (S.user ? ' (' + S.user.username + ')' : ''));
ACT.toReq = () => A.go('request');
ACT.toStatus = () => A.go('status');
ACT.logout = () => A.modal(`<h3>${esc(t('logoutQ'))}</h3><p>${esc(t('logoutP'))}</p><div class="row"><button class="btn ghost" data-m="x">${esc(t('stay'))}</button><button class="btn" data-m="out">${esc(t('logout'))}</button></div>`, {
  out: async () => { try { await A.api('logout', {}, { quiet: true }); } catch (e) { } S.token = null; S.user = null; LS.del('token'); LS.del('user'); for (const k in A.banks) delete A.banks[k]; A.loadProgress(); A.go('home', {}, { reset: true }); }
});
ACT.pass = () => {
  const m = A.modal(`<h3>${esc(t('changePass'))}</h3><label class="lbl" for="p0">${esc(t('currentPass'))}</label><input class="inp ltr" id="p0" type="password" autocomplete="current-password">
    <label class="lbl" for="p1">${esc(t('newPass'))}</label><input class="inp ltr" id="p1" type="password" autocomplete="new-password"><div class="row" style="margin-top:16px"><button class="btn ghost" data-m="x">${esc(t('later'))}</button><button class="btn" id="psave">${esc(t('save'))}</button></div>`);
  m.querySelector('#psave').addEventListener('click', async () => {
    const old = m.querySelector('#p0').value, np = m.querySelector('#p1').value;
    if (np.length < 6) { A.toast(t('shortPass')); return; }
    try { await A.api('changePassword', { old, password: np }); S.user.mustChange = false; LS.set('user', S.user); A.closeModal(); A.toast(t('passChanged')); A.render(); }
    catch (e) { A.toast(e.code === 'bad_password' ? t('badPass') : e.code === 'net' ? t('netErr') : t('err')); }
  });
};

// ---------- sign in ----------
SCREENS.login = () => `${A.top(t('signIn'))}<div class="scroll nonav"><div class="pad">
  <div style="text-align:center"><img src="${IMG('waving')}" alt="" style="width:170px" class="fl"></div>
  <label class="lbl" for="lu">${esc(t('username'))}</label><input class="inp ltr" id="lu" autocomplete="username" autocapitalize="off" spellcheck="false">
  <label class="lbl" for="lp">${esc(t('password'))}</label><input class="inp ltr" id="lp" type="password" autocomplete="current-password">
  <div style="margin-top:18px"><button class="btn" data-a="doLogin">${esc(t('go'))}</button></div>
  <div style="text-align:center;margin-top:14px"><button class="muted" style="font-size:13px;font-weight:700;text-decoration:underline" data-a="forgot">${esc(t('forgot'))}</button></div>
  <div style="margin-top:18px"><button class="btn ghost" data-a="toReq">${esc(t('requestAcc'))}</button></div></div></div>`;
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
  const B = window.IG_CURRICULUM.BOARDS, board = a.board || S.board || 'cam', stage = a.stage || S.stage || 1;
  a.board = board; a.stage = stage;
  return `${A.top(t('reqTitle'))}<div class="scroll nonav"><div class="pad">
   ${A.feesFor(stage).length ? `<div class="banner gold" style="margin:6px 0 0;width:100%">${svg('star')}<span>${esc(t('price'))} (${esc(window.IG_CURRICULUM.stageName(board, stage, S.lang))}): <b>${A.feesFor(stage).map(f => '<bdi>' + esc(f.txt) + '</bdi>').join(' · ')}</b></span></div>` : A.priceFor(stage) ? `<div class="banner gold" style="margin:6px 0 0;width:100%">${svg('star')}<span>${esc(t('price'))} (${esc(window.IG_CURRICULUM.stageName(board, stage, S.lang))}): ${esc(A.priceFor(stage))}</span></div>` : ''}
   <label class="lbl" for="rn">${esc(t('fullName'))}</label><input class="inp" id="rn" placeholder="${esc(t('fullNameP'))}" value="${esc(a.name || '')}" autocomplete="name">
   <label class="lbl" for="rc">${esc(t('whatsapp'))}</label><input class="inp ltr" id="rc" inputmode="tel" placeholder="${esc(t('whatsappP'))}" value="${esc(a.contact || '')}" autocomplete="tel">
   <label class="lbl" for="re">${esc(t('email'))}</label><input class="inp ltr" id="re" inputmode="email" value="${esc(a.email || '')}" autocomplete="email">
   <label class="lbl" for="rco">${esc(t('country'))}</label><input class="inp" id="rco" value="${esc(a.country || '')}" autocomplete="country-name">
   <label class="lbl">${esc(t('board'))}</label><div class="seg">${Object.entries(B).map(([id, b]) => `<button class="${board === id ? 'on' : ''}" data-a="rBoard" data-v="${id}">${esc(b.short)}</button>`).join('')}</div>
   <label class="lbl">${esc(t('stage'))}</label><div class="seg">${(window.IG_CURRICULUM.BOARDS[board] || window.IG_CURRICULUM.BOARDS.cam).phases.flatMap(p => p.stages).map(n => `<button class="${Number(stage) === n ? 'on' : ''}" data-a="rStage" data-v="${n}" style="min-width:44px">${n <= 9 ? n : esc(window.IG_CURRICULUM.stageName(board, n, S.lang))}</button>`).join('')}</div>
   <div style="margin-top:22px"><button class="btn" data-a="sendReq">${esc(t('sendReq'))}</button></div></div></div>`;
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
  const code = S.reqCode, st = a.status;
  const msg = st === 'approved' ? t('statusApproved', { u: a.username }) : st === 'rejected' ? t('statusRejected') + (a.note ? ' — ' + a.note : '') : st === 'missing' ? t('notFound') : t('statusPending');
  return `${A.top(t('pendingReq'))}<div class="scroll nonav"><div class="pad">
   <div style="text-align:center"><img src="${IMG(st === 'approved' ? 'celebrate' : st === 'rejected' ? 'support' : 'reading')}" alt="" style="width:170px" class="fl"></div>
   <h2 class="disp" style="text-align:center;margin:4px 0 0;font-size:22px">${esc(a.fresh ? t('reqSent') : t('pendingReq'))}</h2>
   ${a.fresh ? `<p class="muted" style="text-align:center;font-size:13.5px;line-height:1.6">${esc(t('reqSentP'))}</p>` : ''}
   <label class="lbl">${esc(t('yourCode'))}</label><div class="code-box">${esc(code || '')}</div>
   <div class="row" style="margin-top:8px"><button class="btn ghost" data-a="copyCode">${svg('copy')} ${esc(t('copy'))}</button></div>
   ${st !== 'approved' && A.feesFor(LS.get('reqStage', S.stage)).length ? autoReply() : A.priceFor(LS.get('reqStage', S.stage)) ? `<div class="card" style="padding:12px 16px;margin-top:14px"><div class="kv"><span>${esc(t('price'))}</span><b>${esc(A.priceFor(LS.get('reqStage', S.stage)))}</b></div>${S.cfg.payInfo && S.cfg.payInfo[S.lang] ? `<div style="padding:10px 0 4px;font-size:13.5px;line-height:1.6;white-space:pre-line"><span class="muted">${esc(t('payHow'))}:</span><br>${esc(S.cfg.payInfo[S.lang])}</div>` : ''}</div>` : ''}
   ${st ? `<div class="banner ${st === 'approved' ? 'gold' : st === 'rejected' || st === 'missing' ? 'warn' : 'gold'}" style="margin:14px 0 0;width:100%"><span>${esc(msg)}</span></div>` : ''}
   <div style="display:flex;flex-direction:column;gap:10px;margin-top:18px">
    ${st === 'approved' ? `<button class="btn" data-a="toLogin">${esc(t('signIn'))}</button>` : `<button class="btn wa" data-a="waReq">${svg('wa')} ${esc(A.feesFor(LS.get('reqStage', S.stage)).length ? t('payDone') : t('sendWa'))}</button>`}
    <button class="btn ghost" data-a="checkReq">${svg('refresh')} ${esc(t('checkStatus'))}</button>
    ${st === 'rejected' || st === 'missing' ? `<button class="btn ghost" data-a="toReq">${esc(t('requestAcc'))}</button>` : ''}</div></div></div>`;
};
// the automatic reply to a new request: the price of the stage in each currency and how to pay in it
function autoReply() {
  const stage = LS.get('reqStage', S.stage), board = LS.get('reqBoard', S.board || 'cam'), fees = A.feesFor(stage);
  let cur = LS.get('reqCur', 'usd'); if (!fees.some(f => f.c === cur)) cur = fees[0].c;
  const f = fees.find(x => x.c === cur), how = ((S.cfg.payBy || {})[cur] || {})[S.lang] || ((S.cfg.payBy || {})[cur] || {}).ar || ((S.cfg.payBy || {})[cur] || {}).en || '';
  const first = String(LS.get('reqName', '')).trim().split(/\s+/)[0] || '';
  return `<div class="card" style="padding:16px;margin-top:14px">
   <div style="display:flex;gap:10px;align-items:flex-start"><img src="${IMG('waving')}" alt="" style="width:54px;flex:none"><div><b style="font-size:16px">${esc(t('autoHi', { n: '\u2068' + first + '\u2069' }))}</b>
   <div class="muted" style="font-size:13.5px;line-height:1.6;margin-top:2px">${esc(t('autoP', { s: '\u2068' + window.IG_CURRICULUM.stageName(board, stage, S.lang) + '\u2069' }))}</div></div></div>
   <div class="seg" style="margin-top:12px">${fees.map(x => `<button class="${x.c === cur ? 'on' : ''}" data-a="pickCur" data-v="${x.c}">${esc(x.name)}</button>`).join('')}</div>
   <div class="kv" style="margin-top:12px"><span>${esc(t('amount'))}</span><b style="font-size:22px;color:var(--gold1)"><bdi>${esc(f.txt)}</bdi></b></div>
   <label class="lbl" style="margin-top:10px">${esc(t('payHow'))}</label>
   <div style="font-size:13.5px;line-height:1.7;white-space:pre-line">${esc(how || t('noPayHow'))}</div></div>`;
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
SCREENS.offline = () => `<div class="scroll nonav" style="display:flex;flex-direction:column">
  <div style="position:relative;height:420px;flex:none"><div class="halo" style="top:60px;width:340px;height:340px;margin-left:-170px"></div>
   <span class="zzz" style="left:62%;top:120px">z</span><span class="zzz" style="left:68%;top:92px;font-size:20px;animation-delay:1s">z</span><span class="zzz" style="left:73%;top:68px;font-size:15px;animation-delay:2s">z</span>
   <img src="${IMG('sleeping')}" alt="" class="fl" style="position:absolute;left:50%;margin-left:-125px;top:calc(70px + var(--sa-t));width:250px;filter:drop-shadow(0 30px 30px rgba(0,0,0,.6));animation-duration:8s"></div>
  <div style="text-align:center;padding:0 26px"><span class="chip fire">${svg('wifi')} ${esc(t('offlineKick'))}</span>
   <h1 class="disp" style="margin:14px 0 0;font-size:27px;line-height:1.25">${nl(t('offlineT'))}</h1><p class="muted" style="font-size:14px;line-height:1.6">${esc(t('offlineP'))}</p></div>
  <div style="flex:1"></div>
  <div class="pad" style="display:flex;flex-direction:column;gap:10px;padding-bottom:calc(26px + var(--sa-b))"><button class="btn" data-a="offHome">${esc(t('practiseOffline'))}</button><button class="btn ghost" data-a="retry">${esc(t('retry'))}</button></div></div>`;
ACT.offHome = () => A.go('home', {}, { reset: true });
ACT.retry = () => { A.refreshConfig(); A.back() || A.go('home', {}, { reset: true }); };

// boot after every screen file has loaded
window.IGBoot();
})();
