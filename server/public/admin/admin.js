/* Ooz IG admin: account requests, students, reports and settings. The admin key stays on this device only. */
(function () {
'use strict';
const CUR = window.IG_CURRICULUM, N = window.N || { openUrl: u => window.open(u, '_blank'), copy: x => navigator.clipboard.writeText(x) };
const app = document.getElementById('app');
const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
const LSg = (k, d) => { try { const v = localStorage.getItem('igadm.' + k); return v == null ? d : JSON.parse(v); } catch (e) { return d; } };
const LSs = (k, v) => { try { if (v == null) localStorage.removeItem('igadm.' + k); else localStorage.setItem('igadm.' + k, JSON.stringify(v)); } catch (e) { } };
let API = LSg('api', null) || window.IG_API;
let KEY = LSg('key', null) || sessionStorage.getItem('igadm.key') || null;
let tab = 'dash', data = {}, settings = null, stats = null;
let view = null;   // what is open beside or over the list: { kind: 'req' | 'user' | a settings section, id }
let draft = null;  // settings being edited
let theme = LSg('theme', 'light');
const VERSION = '1.2.0';
const W = window.OozWatch ? OozWatch.make({ key: 'igadm', icon: '../img/icon-admin.png',
  items: [{ path: 'pending', title: 'طلب حساب جديد في Ooz IG', text: 'لديك {n} طلب بانتظار الموافقة' }, { path: 'reports', title: 'بلاغ جديد في Ooz IG', text: 'عدد البلاغات المفتوحة: {n}' }],
  request: () => KEY ? { url: API, body: JSON.stringify({ op: 'aStats', adminKey: KEY }) } : null }) : null;
const fmt = d => d ? new Date(d).toLocaleDateString('ar-EG-u-nu-latn', { year: 'numeric', month: 'long', day: 'numeric' }) : '—';
const priceTxt = st => { const p = settings && ((settings.prices || {})[st] || settings.price); return p ? (p.ar || p.en || '') : ''; };
const boardTxt = b => ({ cam: 'كامبريدج', edx: 'إدكسل' })[b] || b;
const stageTxt = (b, s) => boardTxt(b) + '، ' + CUR.stageName(b, s, 'ar');
// Arabic counting: يوم واحد، يومان، 5 أيام، 12 يوماً، 100 يوم
const W2 = { d: ['يوم واحد', 'يومان', 'أيام', 'يوماً', 'يوم'], r: ['طلب ينتظر', 'طلبان ينتظران', 'طلبات تنتظر', 'طلباً ينتظر', 'طلب ينتظر'], b: ['بلاغ واحد عن سؤال', 'بلاغان عن أسئلة', 'بلاغات عن أسئلة', 'بلاغاً عن أسئلة', 'بلاغ عن أسئلة'], q: ['سؤال واحد', 'سؤالان', 'أسئلة', 'سؤالاً', 'سؤال'], e: ['اختبار واحد', 'اختباران', 'اختبارات', 'اختباراً', 'اختبار'] };
const noun = (w, n) => { const k = n % 100, x = W2[w]; return n === 1 ? x[0] : n === 2 ? x[1] : k >= 3 && k <= 10 ? x[2] : k >= 11 ? x[3] : x[4]; };
const cnt = (w, n) => n === 1 || n === 2 ? noun(w, n) : n + ' ' + noun(w, n);
const daysLeft = u => Math.ceil((new Date(u.expires_at) - Date.now()) / 864e5);
const ERR = { bad_admin_key: 'مفتاح الإدارة غير صحيح', admin_not_configured: 'لم يُضبط ADMIN_KEY على الخادم', net: 'لا يوجد اتصال بالإنترنت', not_found: 'غير موجود (ربما تمت معالجته)', bad_request: 'بيانات غير صحيحة' };
let tt = 0; const toast = m => { const e = document.getElementById('toast'); e.textContent = m; e.classList.add('on'); clearTimeout(tt); tt = setTimeout(() => e.classList.remove('on'), 2600); };
async function api(op, body = {}) {
  let r; try { r = await fetch(API, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ op, adminKey: KEY, ...body }) }); }
  catch (e) { throw Object.assign(new Error('net'), { code: 'net' }); }
  const j = await r.json().catch(() => ({}));
  if (!j.ok) { const e = Object.assign(new Error(j.error), { code: j.error, detail: j.detail || '' }); if (e.code === 'bad_admin_key') { if (W) W.off(); KEY = null; LSs('key', null); sessionStorage.removeItem('igadm.key'); render(); } throw e; }
  return j;
}
function hint(d) {
  if (/connection string|DATABASE_URL|environment variable/i.test(d)) return 'رابط قاعدة البيانات DATABASE_URL غير موجود في Vercel، أو أُضيف بعد آخر نشر (أعد النشر Redeploy).';
  if (/password authentication|authentication failed|role .* does not exist/i.test(d)) return 'رابط قاعدة البيانات DATABASE_URL فيه اسم مستخدم أو كلمة مرور خاطئة. انسخه من جديد من Neon.';
  if (/ENOTFOUND|getaddrinfo|fetch failed|endpoint .* (not found|disabled)|could not find/i.test(d)) return 'لم يصل الخادم إلى Neon. تأكد أن الرابط منسوخ كاملاً وأن المشروع في Neon غير موقوف.';
  return '';
}
const fail = e => {
  if (ERR[e.code]) return toast(ERR[e.code]);
  if (e.detail) { const h = hint(e.detail); modal(`<h3>حدث خطأ في الخادم</h3>${h ? `<p>${esc(h)}</p>` : ''}<div><span class="lbl">التفاصيل</span><div class="code" style="font-size:13px;line-height:20px;font-weight:400;text-align:left">${esc(e.detail)}</div></div><div class="btns"><button class="btn n" data-close>إغلاق</button></div>`); return; }
  toast('حدث خطأ: ' + (e.code || ''));
};
// 00249… and +249… are the same number: wa.me wants the digits after the country code sign only
function normPhone(p) { p = String(p || '').replace(/[^\d+]/g, ''); if (p.startsWith('00')) p = '+' + p.slice(2); return p.replace(/(?!^)\+/g, ''); }
const CURS = [['usd', 'دولار', '$'], ['egp', 'جنيه مصري', 'ج.م'], ['sdg', 'جنيه سوداني', 'ج.س']];
function feeTxt(stage) { const f = ((settings || {}).fees || {})[stage] || {}; return CURS.filter(([c]) => f[c] > 0).map(([c, , sym]) => c === 'usd' ? '$' + Number(f[c]).toLocaleString('en-US') : Number(f[c]).toLocaleString('en-US') + ' ' + sym).join(' · '); }
function guessCur(phone) { const d = normPhone(phone).replace(/\D/g, ''); return d.startsWith('249') ? 'sdg' : d.startsWith('20') ? 'egp' : 'usd'; }
function wa(phone, text) { const p = normPhone(phone).replace(/\D/g, ''); if (!p) { toast('لا يوجد رقم واتساب'); return; } N.openUrl('https://wa.me/' + p + '?text=' + encodeURIComponent(text)); }
function credMsg(c) {
  return `مرحباً ${c.name}،\nتم تفعيل حسابك في Ooz IG\n\nاسم المستخدم: ${c.username}\nكلمة المرور: ${c.password}\n\nستُطلب منك كلمة مرور جديدة بعد أول دخول.\n\nHello ${c.name}, your Ooz IG account is active.\nUsername: ${c.username}\nPassword: ${c.password}\nYou will be asked to choose a new password after signing in.`;
}
function modal(html, onMount) {
  const bg = document.createElement('div'); bg.className = 'modal-bg'; bg.innerHTML = `<div class="modal" role="dialog" aria-modal="true">${html}</div>`;
  bg.addEventListener('click', e => { if (e.target === bg || e.target.closest('[data-close]')) bg.remove(); });
  document.body.appendChild(bg); if (onMount) onMount(bg); return bg;
}
// one question, one main button; resolves true when the owner agrees
const ask = (title, text, yes, danger) => new Promise(ok => { const bg = modal(`<h3>${esc(title)}</h3><p>${esc(text)}</p><div class="btns"><button class="btn ${danger ? 'n bad' : ''}" id="yes">${esc(yes)}</button><button class="btn q" data-close>إلغاء</button></div>`);
  bg.querySelector('#yes').onclick = () => { bg.remove(); ok(true); }; });
function showCred(c, contact) {
  modal(`<h3>بيانات دخول ${esc(c.name)}</h3><p>أرسلها الآن، فكلمة المرور لا تظهر مرة أخرى.</p>
    <div><span class="lbl">اسم المستخدم</span><div class="code cred">${esc(c.username)}</div></div><div><span class="lbl">كلمة المرور</span><div class="code cred">${esc(c.password)}</div></div>
    <div class="btns"><button class="btn" id="cw">${svg('chat')}إرسال على واتساب</button><button class="btn n" id="cc">نسخ الرسالة</button><button class="btn q" data-close>إغلاق</button></div>`, bg => {
    bg.querySelector('#cw').onclick = () => wa(contact, credMsg(c));
    bg.querySelector('#cc').onclick = () => Promise.resolve(N.copy(credMsg(c))).then(() => toast('تم النسخ'));
  });
}
const stageOptions = (b, s) => `<div><label class="lbl" for="f-board">المنهج</label><select class="inp" id="f-board" data-f="board">${Object.keys(CUR.BOARDS).map(id => `<option value="${id}" ${id === b ? 'selected' : ''}>${esc(boardTxt(id))}</option>`).join('')}</select></div>
  <div><label class="lbl" for="f-stage">المرحلة</label><select class="inp" id="f-stage" data-f="stage">${CUR.STAGES.map(n => `<option value="${n}" ${n === Number(s) ? 'selected' : ''}>${esc(CUR.stageName('cam', n, 'ar'))}</option>`).join('')}</select></div>`;
const yearsField = () => `<div><label class="lbl" for="f-years">مدة الاشتراك بالسنوات</label><input class="inp" id="f-years" data-f="years" type="number" step="0.5" min="0.5" value="${settings ? settings.years : 1}"></div>`;
const fval = (root, k) => root.querySelector(`[data-f=${k}]`).value;

// ---------- icons: the same set as the student app ----------
const IC = { home: 'M4 11l8-7 8 7v8a1 1 0 0 1-1 1h-4v-6H9v6H5a1 1 0 0 1-1-1z', inbox: 'M4 13l2.500-8h11L20 13v6H4zM4 13h5l1 2.500h4l1-2.500h5', user: 'M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4.500 20c1-4 4-5.500 7.500-5.500s6.500 1.500 7.500 5.500', flag: 'M6 21V4h11l-2 4 2 4H6', gear: 'M12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM12 3v3M12 18v3M3 12h3M18 12h3M5.600 5.600l2.100 2.100M16.300 16.300l2.100 2.100M5.600 18.400l2.100-2.100M16.300 7.700l2.100-2.100',
  back: 'M9 5l7 7-7 7', fwd: 'M15 5l-7 7 7 7', plus: 'M12 5v14M5 12h14', search: 'M11 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14zM16 16l4.500 4.500', chat: 'M4 20l1.500-4A8 8 0 1 1 8.500 19z', pen: 'M4 20l1-4L16.500 4.500l3 3L8 19zM14 7l3 3', key: 'M14.500 13a4.500 4.500 0 1 0-4-2.500L4 17v3h3v-2h2v-2h2l1.500-3.500M16 8h.01', phone: 'M7 3h10v18H7zM11 18h2',
  stop: 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM6 6l12 12', play: 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM8 12.500l3 3 5-6', bin: 'M5 7h14M9 7V4h6v3M7 7l1 13h8l1-13', tag: 'M4 4h8l8 8-8 8-8-8zM8 8h.01', card: 'M3 6h18v12H3zM3 10h18M6.500 14.500h4', clock: 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 7v5l3.500 2', book: 'M12 6c-2-1.500-5-2-8-1.500v13c3-.5 6 0 8 1.500 2-1.500 5-2 8-1.500v-13C17 4 14 4.500 12 6zM12 6v13',
  down: 'M12 4v11M7.500 11l4.500 4.500 4.500-4.500M5 20h14', bell: 'M6 16V11a6 6 0 0 1 12 0v5l1.500 2h-15zM10 20.500h4', sun: 'M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM12 3v2M12 19v2M3 12h2M19 12h2M5.600 5.600L7 7M17 17l1.400 1.400M18.400 5.600L17 7M7 17l-1.400 1.400', out: 'M14 4H5v16h9M10 12h10M17 9l3 3-3 3', refresh: 'M4 12a8 8 0 0 1 14-5.300L20 8M20 4v4h-4M20 12a8 8 0 0 1-14 5.300L4 16M4 20v-4h4' };
const svg = (k, c) => `<svg${c ? ` class="${c}"` : ''} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${IC[k]}"/></svg>`;
const CHEV = svg('fwd', 'chev');
const line = (attr, icon, label, sub, end, cls) => `<button ${attr}${cls ? ` class="${cls}"` : ''}>${svg(icon)}<span class="tx"><b>${esc(label)}</b>${sub ? `<small>${esc(sub)}</small>` : ''}</span>${end ? `<span class="end">${esc(end)}</span>` : ''}${cls === 'bad' ? '' : CHEV}</button>`;
const loading = '<div class="spinner"></div>';
const headBack = title => `<div class="head"><button class="ib" data-back aria-label="رجوع">${svg('back')}</button><h2 class="t20 grow">${esc(title)}</h2></div>`;

// ---------- screens ----------
function loginView() {
  return `<div class="main"><div class="login col g24"><img src="../img/icon-admin.png" alt=""><div><h1 class="t24">إدارة Ooz IG</h1><p class="muted">أدخل مفتاح الإدارة ADMIN_KEY الذي وضعته في إعدادات Vercel.</p></div>
    <div><label class="lbl" for="k">مفتاح الإدارة</label><input class="inp" dir="ltr" id="k" type="password" autocomplete="off"></div>
    <div><label class="lbl" for="srv">رابط الخادم</label><input class="inp" dir="ltr" id="srv" value="${esc(API)}" placeholder="https://ooz-ig-server.vercel.app/api"></div>
    <label class="check"><input type="checkbox" id="rem"> تذكّر المفتاح على هذا الجهاز</label>
    <button class="btn" id="go">دخول</button></div></div>`;
}
const hello = () => new Date().getHours() < 12 ? 'صباح الخير يا أسامة' : 'مساء الخير يا أسامة';
function dash() {
  const top = `<div class="head" style="margin-bottom:24px"><h1 class="t24 grow">${hello()}</h1><button class="ib" id="ref" aria-label="تحديث">${svg('refresh')}</button></div>`;
  if (!stats) return top + loading;
  const s = stats, by = {};
  s.byStage.forEach(r => { const n = Number(r.stage), k = n <= 6 ? 'الابتدائية' : n <= 9 ? 'الإعدادية' : n === 10 ? 'IGCSE' : n === 13 ? 'O Level' : 'AS و A Level'; by[k] = (by[k] || 0) + Number(r.a != null ? r.a : r.n); });
  const keys = ['الابتدائية', 'الإعدادية', 'IGCSE', 'O Level', 'AS و A Level'].filter(k => by[k]), max = Math.max(1, ...keys.map(k => by[k]));
  return `${top}<div class="col g24"><div class="hero"><img class="art" src="../img/head-rtl.webp" alt=""><div class="col g24">
      ${s.pending ? `<div><div class="big">${s.pending}</div><div style="color:var(--ts)">${esc(noun('r', s.pending))} موافقتك</div></div><button class="btn" data-tab="requests">راجع الطلبات</button>`
      : `<div style="min-height:112px"><div class="t24">لا طلبات جديدة</div><div style="color:var(--ts)">سيصلك تنبيه عند وصول طلب</div></div>`}</div></div>
   <div class="grid2 stat"><button class="card" data-tab="users"><b class="t32">${s.active}</b><span class="sm muted">الطلاب المشتركون</span></button><button class="card" data-soon><b class="t32">${s.expiring}</b><span class="sm muted">ينتهون خلال 30 يوماً</span></button></div>
   <div class="wide2 col g24"><div class="col g8"><h2 class="t17">المشتركون حسب المرحلة</h2>${keys.length ? keys.map(k => `<div class="stagebar"><span>${esc(k)}</span><div class="bar"><b style="width:${100 * by[k] / max}%"></b></div><b>${by[k]}</b></div>`).join('') : '<p class="muted">لا يوجد مشتركون بعد.</p>'}</div>
   <div class="rows"><button data-tab="reports">${svg('flag')}<span class="tx"><b>${s.reports ? esc(cnt('b', s.reports)) : 'لا بلاغات مفتوحة'}</b></span>${CHEV}</button><div>${svg('user')}<span class="tx"><b>نشطون هذا الأسبوع</b></span><b>${s.seenWeek}</b></div><div>${svg('stop')}<span class="tx"><b>منتهٍ أو موقوف</b></span><b>${Math.max(0, s.users - s.active)}</b></div></div></div></div>`;
}
const feeMain = r => { const f = ((settings || {}).fees || {})[r.stage] || {}, c = guessCur(r.contact), k = f[c] > 0 ? c : (CURS.find(([x]) => f[x] > 0) || [])[0]; if (!k) return priceTxt(r.stage); const v = Number(f[k]).toLocaleString('en-US'); return k === 'usd' ? '$' + v : v + ' ' + CURS.find(x => x[0] === k)[2]; };
function ago(d) { const a = new Date(d), n = new Date(); const k = Math.round((new Date(n.getFullYear(), n.getMonth(), n.getDate()) - new Date(a.getFullYear(), a.getMonth(), a.getDate())) / 864e5); return k <= 0 ? 'اليوم' : k === 1 ? 'أمس' : k < 30 ? 'منذ ' + (k === 2 ? 'يومين' : cnt('d', k)) : fmt(d); }
function requests() {
  const st = data.reqStatus || 'pending', list = data.req;
  return `<div class="head"><h1 class="t24 grow">الطلبات</h1></div><div class="col g16"><div class="tabs">${[['pending', 'جديدة'], ['approved', 'مقبولة'], ['rejected', 'مرفوضة']].map(([k, l]) => `<button data-rs="${k}" class="${st === k ? 'on' : ''}">${l}</button>`).join('')}</div>
   ${!list ? loading : !list.length ? `<div class="empty">${st === 'pending' ? 'لا طلبات جديدة.' : 'لا يوجد شيء هنا.'}</div>` : list.map(r => `<div class="card req col g16" data-id="${r.id}"><div class="row" style="align-items:flex-start"><div class="grow"><h3 class="t17">${esc(r.name)}</h3><div class="sm muted">${esc(stageTxt(r.board, r.stage))}</div>${r.username ? `<div class="sm muted"><bdi>${esc(r.username)}</bdi></div>` : ''}${r.note ? `<div class="sm muted">السبب: ${esc(r.note)}</div>` : ''}</div>
      <div><div class="t17"><bdi>${esc(feeMain(r))}</bdi></div><div class="sm muted" style="text-align:end">${esc(ago(r.created_at))}</div></div></div>
      <div class="acts">${st === 'pending' ? '<button class="btn n s" data-act="approve">قبول</button><button class="btn q s" data-act="waAsk">واتساب</button><button class="btn r s" data-act="reject">رفض</button>' : '<button class="btn n s" data-act="waAsk">واتساب</button>'}</div></div>`).join('')}</div>`;
}
function reqDetail(r) {
  return `${headBack('قبول الطلب')}<div class="col g24" data-id="${r.id}"><div><h3 class="t24">${esc(r.name)}</h3><p class="muted"><bdi dir="ltr">${esc(normPhone(r.contact))}</bdi>${r.country ? '، ' + esc(r.country) : ''}${r.email ? `<br><bdi>${esc(r.email)}</bdi>` : ''}</p></div>
   <div>${feeMain(r) ? `<div class="big"><bdi>${esc(feeMain(r))}</bdi></div>` : '<p class="t15">لم تُحدِّد سعراً لهذه المرحلة. أضفه من الإعدادات.</p>'}${feeTxt(r.stage) ? `<p class="sm muted">كل العملات: <bdi>${esc(feeTxt(r.stage).replace(/ · /g, '، '))}</bdi></p>` : ''}</div>
   ${stageOptions(r.board, r.stage)}${yearsField()}<p class="muted">تأكد من وصول التحويل قبل إنشاء الحساب.</p>
   <div class="col g8"><button class="btn" id="ok" data-act="create">أنشئ الحساب</button><button class="btn n" data-act="waAsk">مراسلة على واتساب</button><button class="btn r" data-act="reject">رفض الطلب</button></div></div>`;
}
const flt = u => { const d = daysLeft(u), off = u.disabled || d <= 0; return { all: true, soon: !off && d <= 30, off }[data.uf || 'all']; };
function users() {
  const list = data.users && data.users.filter(flt);
  return `<div class="head"><h1 class="t24 grow">الطلاب</h1><button class="ib" id="unew" aria-label="حساب جديد">${svg('plus')}</button></div><div class="col g16">
   <div class="search">${svg('search')}<input class="inp" id="uq" aria-label="بحث" placeholder="الاسم أو الرقم أو اسم المستخدم" value="${esc(data.uq || '')}"></div>
   <div class="tabs">${[['all', 'الكل'], ['soon', 'ينتهي قريباً'], ['off', 'متوقف']].map(([k, l]) => `<button data-uf="${k}" class="${(data.uf || 'all') === k ? 'on' : ''}">${l}</button>`).join('')}</div>
   ${!list ? loading : !list.length ? '<div class="empty">لا توجد حسابات هنا.</div>' : `<div class="rows">${list.map(u => { const d = daysLeft(u);
     return `<button data-user="${u.id}"><span class="tx"><b>${esc(u.name)}</b><small>${esc(stageTxt(u.board, u.stage))}</small></span><span class="${u.disabled || d <= 0 ? 'bad' : d <= 30 ? 'warn' : 'days'} sm">${u.disabled ? 'موقوف' : d <= 0 ? 'منتهٍ' : esc(cnt('d', d))}</span>${CHEV}</button>`; }).join('')}</div>`}</div>`;
}
function userDetail(u) {
  const d = daysLeft(u);
  return `${headBack('')}<div class="col g24" data-id="${u.id}"><div><h3 class="t24">${esc(u.name)}</h3><p class="muted"><bdi>${esc(u.username)}</bdi>، ${esc(stageTxt(u.board, u.stage))}${u.contact ? `<br><bdi dir="ltr">${esc(u.contact)}</bdi>` : ''}${u.country ? '، ' + esc(u.country) : ''}</p></div>
   <div class="hero col g24"><div><div class="t32">${u.disabled ? 'موقوف' : d <= 0 ? 'انتهى' : esc(cnt('d', d))}</div><span class="sm">${d <= 0 ? 'انتهى في' : 'حتى'} ${fmt(u.expires_at)}<br>آخر دخول: ${u.last_seen ? esc(ago(u.last_seen)) : 'لم يدخل بعد'}${u.device ? `، <bdi>${esc(u.device)}</bdi>` : ''}</span></div><button class="btn" data-act="renew">جدّد سنة كاملة</button></div>
   <div class="rows">${line('data-act="waUser"', 'chat', 'مراسلة على واتساب')}${line('data-act="edit"', 'pen', 'تعديل المرحلة أو المدة')}${line('data-act="resetPass"', 'key', 'كلمة مرور جديدة')}${line('data-act="resetDev"', 'phone', 'السماح بجهاز جديد')}</div>
   <div class="rows">${u.disabled ? line('data-act="toggle"', 'play', 'إعادة تفعيل الحساب') : line('data-act="toggle"', 'stop', 'إيقاف الحساب', '', '', 'bad')}${line('data-act="del"', 'bin', 'حذف الحساب نهائياً', '', '', 'bad')}</div></div>`;
}
function reports() {
  const list = data.reports;
  return `<div class="head"><h1 class="t24 grow">البلاغات</h1></div>${!list ? loading : !list.length ? '<div class="empty">لا توجد بلاغات مفتوحة.</div>' : `<div class="col g16">${list.map(r => `<div class="card col g16" data-id="${r.id}"><div><p class="t15" dir="auto">${esc(r.text)}</p><p class="sm muted"><bdi>${esc((CUR.SUBJECTS[r.subject] || {}).ar || r.subject)}</bdi>، ${esc(CUR.stageName('cam', r.stage, 'ar'))}<br>السؤال <bdi>${esc(r.qid || '؟')}</bdi>، ${esc(ago(r.created_at))}، ${r.username ? `<bdi>${esc(r.username)}</bdi>` : 'زائر'}</p></div>
    <button class="btn n s" data-act="resolve" style="align-self:flex-start">تمت المعالجة</button></div>`).join('')}</div>`}`;
}
// ---------- settings: a short menu, each part on its own page ----------
const SECT = { fees: 'الأسعار', pay: 'طرق الدفع', sub: 'الاشتراك والتجربة', wa: 'رقم واتساب', text: 'السعر النصي العام', banks: 'بنوك الأسئلة', ver: 'الإصدارات والتحميل', bell: 'الإشعارات' };
function settingsView() {
  const s = settings, f = (s || {}).fees || {}, set = CUR.STAGES.filter(n => CURS.some(([c]) => (f[n] || {})[c] > 0)).length;
  const L = (k, i, sub, end) => line(`data-sec="${k}"`, i, SECT[k], sub, end);
  return `<div class="head"><h1 class="t24 grow">الإعدادات</h1></div>${!s ? loading : `<div class="col g24"><div class="rows">${L('fees', 'tag', set ? `محددة في ${set} من ${CUR.STAGES.length} مرحلة` : 'لم تُحدَّد بعد')}${L('pay', 'card', 'نص يظهر للطالب لكل عملة')}${L('sub', 'clock', `المدة ${s.years}، والوحدات المجانية ${s.freeUnits}`)}${L('wa', 'chat', '', s.whatsapp ? '\u2066+' + s.whatsapp + '\u2069' : 'غير مضاف')}</div>
    <div class="rows">${L('banks', 'book', stats ? cnt('q', Object.values(stats.banks || {}).reduce((a, b) => a + b.questions, 0)).replace(/^\d+/, x => Number(x).toLocaleString('en-US')) : '')}${L('ver', 'down', '', s.latest)}${L('text', 'pen', 'يظهر فقط للمراحل بلا سعر محدد')}</div>
    <div class="rows">${L('bell', 'bell')}${line('id="theme"', 'sun', 'المظهر', '', theme === 'dark' ? 'ليلي' : 'فاتح')}${line('id="out"', 'out', 'تسجيل الخروج')}</div><p class="sm muted" style="text-align:center">تصميم م. أسامة أبو الحسن<br>الإصدار ${VERSION}</p></div>`}`;
}
const get = path => path.split('.').reduce((o, k) => (o || {})[k], draft);
function put(path, v) { const k = path.split('.'), last = k.pop(); let o = draft; for (const x of k) o = o[x] = o[x] || {}; o[last] = v; }
const F = (path, label, o = {}) => `<div>${label ? `<label class="lbl" for="s-${path.replace(/\W/g, '-')}">${label}</label>` : ''}${o.area ? `<textarea class="inp" dir="${o.ltr ? 'ltr' : 'auto'}" id="s-${path.replace(/\W/g, '-')}" data-p="${path}">${esc(get(path) || '')}</textarea>` : `<input class="inp" ${o.ltr ? 'dir="ltr"' : ''} ${o.attr || ''} id="s-${path.replace(/\W/g, '-')}" data-p="${path}" value="${esc(get(path) == null ? '' : get(path))}">`}</div>`;
function curTabs() { const c = data.cur || 'usd'; return `<div class="tabs">${CURS.map(([k, n]) => `<button data-cur="${k}" class="${c === k ? 'on' : ''}">${n}</button>`).join('')}</div>`; }
const save = l => `<div class="savebar"><button class="btn" id="ssave">${l || 'احفظ'}</button></div>`;
function section(k) {
  const c = data.cur || 'usd', H = headBack(SECT[k]);
  if (k === 'fees') return `${H}<div class="col g16">${curTabs()}<div class="rows">${CUR.STAGES.map(n => `<div><label class="tx" for="s-fees-${n}-${c}"><b>${esc(CUR.stageName('cam', n, 'ar'))}</b></label><input class="inp fee" dir="ltr" inputmode="decimal" id="s-fees-${n}-${c}" data-p="fees.${n}.${c}" value="${esc(get(`fees.${n}.${c}`) || '')}"></div>`).join('')}</div>${save('احفظ الأسعار')}</div>`;
  if (k === 'pay') return `${H}<div class="col g16">${curTabs()}<p class="muted">اكتب رقم الحساب أو المحفظة وخطوات الدفع. يظهر للطالب فور إرسال طلبه.</p>${F(`payBy.${c}.ar`, 'بالعربية', { area: 1 })}${F(`payBy.${c}.en`, 'بالإنجليزية', { area: 1, ltr: 1 })}${save()}</div>`;
  if (k === 'sub') return `${H}<div class="col g24">${F('years', 'مدة الاشتراك بالسنوات', { attr: 'type="number" step="0.5" min="0.5" max="5"' })}${F('freeUnits', 'عدد الوحدات المجانية في كل مادة', { attr: 'type="number" min="0" max="5"' })}${save()}</div>`;
  if (k === 'wa') return `${H}<div class="col g24">${F('whatsapp', 'الرقم مع رمز الدولة', { ltr: 1, attr: 'inputmode="tel" placeholder="201553483027"' })}${save()}</div>`;
  if (k === 'text') return `${H}<div class="col g24"><p class="muted">يُستخدم هذا النص فقط إذا لم تحدد سعراً بالعملات للمرحلة.</p>${F('price.ar', 'السعر العام بالعربية')}${F('price.en', 'السعر العام بالإنجليزية', { ltr: 1 })}${F('payInfo.ar', 'طريقة الدفع بالعربية', { area: 1 })}${F('payInfo.en', 'طريقة الدفع بالإنجليزية', { area: 1, ltr: 1 })}
     <h3 class="t17">سعر نصي لكل مرحلة</h3>${CUR.STAGES.map(n => `<div class="col g8"><span class="lbl" style="margin:0">${esc(CUR.stageName('cam', n, 'ar'))}</span><div class="grid2" style="gap:8px">${F(`prices.${n}.ar`, '', { attr: `aria-label="بالعربية" placeholder="بالعربية"` })}${F(`prices.${n}.en`, '', { ltr: 1, attr: `aria-label="English" placeholder="English"` })}</div></div>`).join('')}${save()}</div>`;
  if (k === 'ver') return `${H}<div class="col g24">${F('latest', 'آخر إصدار', { ltr: 1 })}${F('minVersion', 'أقل إصدار مسموح', { ltr: 1 })}${F('downloads.android', 'رابط تحميل أندرويد', { ltr: 1 })}${F('downloads.windows', 'رابط تحميل ويندوز', { ltr: 1 })}${save()}</div>`;
  if (k === 'banks') { const b = Object.entries((stats || {}).banks || {}), g = {}; b.forEach(([id, v]) => { const m = id.match(/^(edx\/)?s(\d+)\/(.+)$/); if (!m) return; const key = (m[1] ? 'edx' : 'cam') + '|' + m[2]; (g[key] = g[key] || []).push([m[3], v]); });
    const ord = Object.keys(g).sort((x, y) => { const [a, i] = x.split('|'), [c2, j] = y.split('|'); return a === c2 ? CUR.STAGES.indexOf(+i) - CUR.STAGES.indexOf(+j) : a < c2 ? -1 : 1; });
    return `${H}<div class="col g24">${ord.map(key => { const [bd, n] = key.split('|'); return `<div class="col g8"><h3 class="t17">${esc(stageTxt(bd, Number(n)))}</h3><div class="rows">${g[key].map(([s, v]) => `<div><span class="tx"><b>${esc((CUR.SUBJECTS[s] || {}).ar || s)}</b><small>${esc(cnt('q', v.questions))}، ${esc(cnt('e', v.exams))}</small></span><span class="end"><bdi>${esc(v.version)}</bdi></span></div>`).join('')}</div></div>`; }).join('') || '<div class="empty">لا توجد بنوك.</div>'}</div>`; }
  if (k === 'bell') return `${H}<div class="col g24">${!W ? '' : W.native() ? '<p>الإشعارات مفعّلة على هذا الهاتف. يفحص التطبيق الخادم كل 15 دقيقة تقريباً حتى وهو مغلق، ويفحص كل دقيقة وهو مفتوح، وينبّهك عند وصول طلب أو بلاغ جديد.</p>'
     : W.browserOn() ? '<p>الإشعارات مفعّلة في هذا المتصفح ما دامت الصفحة مفتوحة. للتنبيه والصفحة مغلقة استخدم تطبيق أندرويد.</p>'
     : W.browserOk() ? '<p>تظهر التنبيهات داخل الصفحة. فعّلها لتظهر أيضاً كإشعارات في جهازك ما دامت الصفحة مفتوحة.</p><button class="btn" id="nperm">تفعيل إشعارات المتصفح</button>' : '<p>هذا المتصفح لا يدعم الإشعارات.</p>'}</div>`;
  return '';
}
function applyTheme() {
  document.documentElement.dataset.theme = theme;
  const css = getComputedStyle(document.documentElement), g = css.getPropertyValue('--g').trim(), h = window.OozNative, m = document.querySelector('meta[name=theme-color]'); if (m) m.content = g;
  try { if (h && typeof h.bars === 'function') h.bars(g, css.getPropertyValue(KEY ? '--s' : '--g').trim(), theme !== 'dark', theme !== 'dark'); } catch (e) { }
}
function detail() {
  if (!view) return '';
  if (view.kind === 'req') { const r = (data.req || []).find(x => x.id === view.id); return r ? reqDetail(r) : (view = null, ''); }
  if (view.kind === 'user') { const u = (data.users || []).find(x => x.id === view.id); return u ? userDetail(u) : data.users ? (view = null, '') : ''; }
  return settings ? section(view.kind) : '';
}
function render() {
  applyTheme();
  if (!KEY) { app.innerHTML = loginView(); const go = () => { const k = app.querySelector('#k').value.trim(); if (!k) return; let u = app.querySelector('#srv').value.trim().replace(/\/+$/, ''); if (u && !/\/api$/.test(u) && /^https?:\/\//.test(u)) u += '/api'; if (u) { API = u; LSs('api', u === window.IG_API ? null : u); } KEY = k; if (app.querySelector('#rem').checked) LSs('key', k); else sessionStorage.setItem('igadm.key', k); load(); }; app.querySelector('#go').onclick = go; app.querySelector('#k').onkeydown = e => { if (e.key === 'Enter') go(); }; return; }
  const T = [['dash', 'home', 'الرئيسية'], ['requests', 'inbox', 'الطلبات', stats ? stats.pending : 0], ['users', 'user', 'الطلاب'], ['reports', 'flag', 'البلاغات', stats ? stats.reports : 0], ['settings', 'gear', 'الإعدادات']];
  const old = app.querySelector('.main'), y = old && old.dataset.k === tab + (view ? view.kind + (view.id || '') : '') ? old.scrollTop : 0;
  const list = ({ dash, requests, users, reports, settings: settingsView })[tab](), d = detail();
  const btns = T.map(([k, i, l, n]) => `<button data-tab="${k}" class="${tab === k ? 'on' : ''}">${svg(i)}<span>${l}</span>${n ? `<b class="badge">${n}</b>` : ''}</button>`).join('');
  app.innerHTML = `<nav class="side"><img class="wm" src="../img/wordmark.webp" alt="Ooz IG">${btns}</nav><div class="main" data-k="${tab + (view ? view.kind + (view.id || '') : '')}"><div id="body" class="${d ? 'split has' : ''}"><div class="list">${list}</div><div class="detail">${d}</div></div></div><nav class="nav">${btns}</nav>`;
  app.querySelector('.main').scrollTop = y;
  wire();
}
function open(v) { view = v; if (v && !['req', 'user'].includes(v.kind)) draft = JSON.parse(JSON.stringify(settings)); render(); const m = app.querySelector('.main'); if (m && innerWidth < 900) m.scrollTop = 0; }
function signOut() { if (W) W.off(); KEY = null; view = null; LSs('key', null); sessionStorage.removeItem('igadm.key'); render(); }
function rowOf(el, list) { const id = Number(el.closest('[data-id]').dataset.id); return (list || []).find(x => x.id === id); }
function wire() {
  const all = (q, f) => app.querySelectorAll(q).forEach(x => x.onclick = () => f(x)), one = (q, f) => { const x = app.querySelector(q); if (x) x.onclick = f; };
  all('[data-tab]', b => { tab = b.dataset.tab; view = null; render(); load(); });
  all('[data-rs]', x => { data.reqStatus = x.dataset.rs; data.req = null; view = null; render(); load(); });
  all('[data-uf]', x => { data.uf = x.dataset.uf; render(); });
  all('[data-soon]', () => { data.uf = 'soon'; tab = 'users'; view = null; render(); load(); });
  all('[data-act]', x => ACT[x.dataset.act](x));
  all('[data-user]', x => open({ kind: 'user', id: Number(x.dataset.user) }));
  all('[data-sec]', x => open({ kind: x.dataset.sec }));
  all('[data-back]', () => open(null));
  all('[data-cur]', x => { data.cur = x.dataset.cur; render(); });
  app.querySelectorAll('[data-p]').forEach(x => x.oninput = () => put(x.dataset.p, x.value));
  one('#ref', () => { load(); toast('جارٍ التحديث'); });
  one('#out', async () => { if (await ask('تسجيل الخروج؟', 'ستحتاج مفتاح الإدارة للدخول مرة أخرى.', 'خروج')) signOut(); });
  one('#theme', () => { theme = theme === 'dark' ? 'light' : 'dark'; LSs('theme', theme); render(); });
  one('#unew', newUser); one('#ssave', saveSettings);
  one('#nperm', async () => { toast(await W.askBrowser() ? 'تم تفعيل الإشعارات' : 'لم يُسمح بالإشعارات من المتصفح'); render(); });
  const uq = app.querySelector('#uq'); if (uq) { let t = 0; uq.oninput = () => { clearTimeout(t); t = setTimeout(() => { data.uq = uq.value; loadUsers(true); }, 350); }; }
}
const ACT = {
  approve(el) { open({ kind: 'req', id: rowOf(el, data.req).id }); },
  async create(el) {
    const r = rowOf(el, data.req), box = el.closest('[data-id]'); el.disabled = true;
    try { const c = await api('aApprove', { id: r.id, board: fval(box, 'board'), stage: Number(fval(box, 'stage')), years: Number(fval(box, 'years')) }); view = null; showCred(c, r.contact); load(); } catch (e) { el.disabled = false; fail(e); }
  },
  reject(el) {
    const r = rowOf(el, data.req);
    modal(`<h3>رفض طلب ${esc(r.name)}</h3><div><label class="lbl" for="nt">السبب (يظهر للطالب)</label><input class="inp" id="nt" placeholder="مثال: لم يصل الدفع"></div><div class="btns"><button class="btn n bad" id="no">رفض الطلب</button><button class="btn q" data-close>إلغاء</button></div>`, bg => {
      bg.querySelector('#no').onclick = async () => { try { await api('aReject', { id: r.id, note: bg.querySelector('#nt').value }); bg.remove(); view = null; load(); } catch (e) { fail(e); } };
    });
  },
  waAsk(el) { const r = rowOf(el, data.req); const f = ((settings || {}).fees || {})[r.stage] || {}, c = guessCur(r.contact), cs = CURS.find(x => x[0] === c), amt = f[c] > 0 ? (c === 'usd' ? '$' + f[c] : f[c] + ' ' + cs[2]) : ''; wa(r.contact, `مرحباً ${r.name}، بخصوص طلب حسابك في Ooz IG (${stageTxt(r.board, r.stage)}).` + (amt ? `\nقيمة الاشتراك: ${amt}.` + ((((settings || {}).payBy || {})[c] || {}).ar ? `\nطريقة الدفع:\n${settings.payBy[c].ar}` : '') : '')); },
  async renew(el) { const u = rowOf(el, data.users); if (!await ask('تجديد اشتراك ' + u.name + '؟', 'تُضاف سنة كاملة إلى اشتراكه.', 'جدّد سنة')) return; try { await api('aUserUpdate', { id: u.id, extendDays: 365 }); toast('تم التجديد'); loadUsers(); } catch (e) { fail(e); } },
  edit(el) {
    const u = rowOf(el, data.users);
    modal(`<h3>تعديل حساب ${esc(u.name)}</h3>${stageOptions(u.board, u.stage)}<div><label class="lbl" for="f-days">أيام تُضاف إلى الاشتراك</label><input class="inp" id="f-days" data-f="days" type="number" value="0"></div>
      <div class="btns"><button class="btn" id="ed">احفظ</button><button class="btn q" data-close>إلغاء</button></div>`, bg => {
      bg.querySelector('#ed').onclick = async () => { try { await api('aUserUpdate', { id: u.id, board: fval(bg, 'board'), stage: Number(fval(bg, 'stage')), extendDays: Number(fval(bg, 'days')) || 0 }); bg.remove(); toast('تم الحفظ'); loadUsers(); } catch (e) { fail(e); } };
    });
  },
  async del(el) { const u = rowOf(el, data.users); if (!await ask('حذف حساب ' + u.name + '؟', 'يُحذف الحساب وتقدّمه نهائياً، ولا يمكن استرجاعه.', 'احذف نهائياً', true)) return; try { await api('aDeleteUser', { id: u.id }); view = null; toast('تم الحذف'); loadUsers(); } catch (e) { fail(e); } },
  async resetPass(el) { const u = rowOf(el, data.users); if (!await ask('كلمة مرور جديدة؟', u.name + ' سيخرج من جهازه، وتظهر لك كلمة مرور جديدة لترسلها.', 'أنشئ كلمة مرور')) return; try { const r = await api('aUserUpdate', { id: u.id, resetPassword: true }); showCred({ name: u.name, username: r.username, password: r.password }, u.contact); } catch (e) { fail(e); } },
  async resetDev(el) { const u = rowOf(el, data.users); if (!await ask('السماح بجهاز جديد؟', 'يُفك ربط الحساب بجهازه الحالي، ويرتبط بأول جهاز يدخل منه.', 'اسمح')) return; try { await api('aUserUpdate', { id: u.id, resetDevice: true }); toast('يمكنه الدخول الآن من جهاز جديد'); loadUsers(); } catch (e) { fail(e); } },
  async toggle(el) { const u = rowOf(el, data.users); if (!u.disabled && !await ask('إيقاف حساب ' + u.name + '؟', 'لن يستطيع الدخول حتى تعيد تفعيله.', 'أوقف الحساب', true)) return; try { await api('aUserUpdate', { id: u.id, disabled: !u.disabled }); toast(u.disabled ? 'تم التفعيل' : 'تم الإيقاف'); loadUsers(); } catch (e) { fail(e); } },
  waUser(el) { const u = rowOf(el, data.users); wa(u.contact, `مرحباً ${u.name}، بخصوص حسابك في Ooz IG (${u.username}).`); },
  async resolve(el) { const r = rowOf(el, data.reports); try { await api('aResolve', { id: r.id }); data.reports = data.reports.filter(x => x.id !== r.id); if (stats) stats.reports--; render(); toast('تمت المعالجة'); } catch (e) { fail(e); } }
};
function newUser() {
  modal(`<h3>حساب جديد</h3><div><label class="lbl" for="f-name">الاسم</label><input class="inp" id="f-name" data-f="name"></div><div><label class="lbl" for="f-contact">رقم واتساب مع رمز الدولة</label><input class="inp" dir="ltr" inputmode="tel" id="f-contact" data-f="contact"></div><div><label class="lbl" for="f-country">الدولة</label><input class="inp" id="f-country" data-f="country"></div>
    ${stageOptions('cam', 1)}${yearsField()}<div class="btns"><button class="btn" id="mk">أنشئ الحساب</button><button class="btn q" data-close>إلغاء</button></div>`, bg => {
    bg.querySelector('#mk').onclick = async () => {
      const f = k => fval(bg, k);
      try { const c = await api('aCreateUser', { name: f('name'), contact: f('contact'), country: f('country'), board: f('board'), stage: Number(f('stage')), years: Number(f('years')) }); bg.remove(); showCred(c, f('contact')); loadUsers(); } catch (e) { fail(e); }
    };
  });
}
async function saveSettings() {
  const s = draft, two = o => ({ ar: (o || {}).ar || '', en: (o || {}).en || '' });
  try {
    const r = await api('aSaveSettings', { settings: { whatsapp: s.whatsapp || '', price: two(s.price), prices: Object.fromEntries(CUR.STAGES.map(n => [n, two((s.prices || {})[n])])), payInfo: two(s.payInfo), fees: Object.fromEntries(CUR.STAGES.map(n => [n, Object.fromEntries(CURS.map(([c]) => [c, String(((s.fees || {})[n] || {})[c] || '')]))])), payBy: Object.fromEntries(CURS.map(([c]) => [c, two((s.payBy || {})[c])])), freeUnits: Number(s.freeUnits), years: Number(s.years), latest: s.latest || '', minVersion: s.minVersion || '', downloads: { android: (s.downloads || {}).android || '', windows: (s.downloads || {}).windows || '' } } });
    settings = r.settings; draft = JSON.parse(JSON.stringify(settings)); toast('تم الحفظ'); render();
  } catch (e) { fail(e); }
}
async function loadUsers(focus) { try { data.users = (await api('aUsers', { q: data.uq || '' })).list; render(); const q = focus && app.querySelector('#uq'); if (q) { q.focus(); q.setSelectionRange(q.value.length, q.value.length); } } catch (e) { fail(e); } }
async function load() {
  render();
  try {
    stats = await api('aStats');
    if (W) { W.arm(); const g = W.saw(stats); if (g.length) toast(g.map(x => x.title).join('، ')); }
    if (!settings) settings = (await api('aSettings')).settings;
    if (tab === 'requests') data.req = (await api('aRequests', { status: data.reqStatus || 'pending' })).list;
    if (tab === 'users') { await loadUsers(); return; }
    if (tab === 'reports') data.reports = (await api('aReports')).list;
    if (!typing()) render();
  } catch (e) { if (KEY) fail(e); }
}
// never redraw under the owner's fingers while a form is open
const typing = () => { const a = document.activeElement; return !!(view && a && app.contains(a) && /INPUT|TEXTAREA|SELECT/.test(a.tagName)); };
window.D = { back: () => { const m = document.querySelector('.modal-bg'); if (m) { m.remove(); return true; } if (view) { open(null); return true; } if (tab !== 'dash') { tab = 'dash'; render(); return true; } return false; } };
if (W) W.poll(async () => KEY ? (stats = await api('aStats')) : null, g => { toast(g.map(x => x.title).join('، ')); if (!document.querySelector('.modal-bg') && !view) load(); });
if (KEY) load(); else render();
})();
