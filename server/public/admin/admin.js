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
const W = window.OozWatch ? OozWatch.make({ key: 'igadm', icon: '../img/icon-192.png',
  items: [{ path: 'pending', title: 'طلب حساب جديد — Ooz IG', text: 'لديك {n} طلب بانتظار الموافقة' }, { path: 'reports', title: 'بلاغ جديد — Ooz IG', text: 'عدد البلاغات المفتوحة: {n}' }],
  request: () => KEY ? { url: API, body: JSON.stringify({ op: 'aStats', adminKey: KEY }) } : null }) : null;
const fmt = d => d ? new Date(d).toLocaleDateString('ar-EG', { year: 'numeric', month: 'short', day: 'numeric' }) : '—';
const priceTxt = st => { const p = settings && ((settings.prices || {})[st] || settings.price); return p ? (p.ar || p.en || '') : ''; };
const stageTxt = (b, s) => (CUR.BOARDS[b] ? CUR.BOARDS[b].short : b) + ' · ' + (CUR.stageName ? CUR.stageName(b, s, 'en') : 'Stage ' + s);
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
  if (e.detail) { const h = hint(e.detail); modal(`<h3>حدث خطأ في الخادم</h3>${h ? `<p style="line-height:1.7">${esc(h)}</p>` : ''}<label>التفاصيل</label><div class="cred" style="font:500 13px Manrope,monospace;text-align:left;word-break:break-word">${esc(e.detail)}</div><div class="acts"><button class="btn g" data-close>إغلاق</button></div>`); return; }
  toast('حدث خطأ: ' + (e.code || ''));
};
// 00249… and +249… are the same number: wa.me wants the digits after the country code sign only
function normPhone(p) { p = String(p || '').replace(/[^\d+]/g, ''); if (p.startsWith('00')) p = '+' + p.slice(2); return p.replace(/(?!^)\+/g, ''); }
const CURS = [['usd', 'دولار', '$'], ['egp', 'جنيه مصري', 'ج.م'], ['sdg', 'جنيه سوداني', 'ج.س']];
function feeTxt(stage) { const f = ((settings || {}).fees || {})[stage] || {}; return CURS.filter(([c]) => f[c] > 0).map(([c, , sym]) => c === 'usd' ? '$' + Number(f[c]).toLocaleString('en-US') : Number(f[c]).toLocaleString('en-US') + ' ' + sym).join(' · '); }
function guessCur(phone) { const d = normPhone(phone).replace(/\D/g, ''); return d.startsWith('249') ? 'sdg' : d.startsWith('20') ? 'egp' : 'usd'; }
function wa(phone, text) { const p = normPhone(phone).replace(/\D/g, ''); if (!p) { toast('لا يوجد رقم واتساب'); return; } N.openUrl('https://wa.me/' + p + '?text=' + encodeURIComponent(text)); }
function credMsg(c) {
  return `مرحباً ${c.name}،\nتم تفعيل حسابك في Ooz IG 🎉\n\nاسم المستخدم: ${c.username}\nكلمة المرور: ${c.password}\n\nستُطلب منك كلمة مرور جديدة بعد أول دخول.\n\nHello ${c.name}, your Ooz IG account is active.\nUsername: ${c.username}\nPassword: ${c.password}\nYou will be asked to choose a new password after signing in.`;
}
function modal(html, onMount) {
  const bg = document.createElement('div'); bg.className = 'modal-bg'; bg.innerHTML = `<div class="modal">${html}</div>`;
  bg.addEventListener('click', e => { if (e.target === bg || e.target.closest('[data-close]')) bg.remove(); });
  document.body.appendChild(bg); if (onMount) onMount(bg); return bg;
}
function showCred(c, contact) {
  modal(`<h3>بيانات الدخول</h3><p class="meta">${esc(c.name)} — أرسلها للطالب الآن، فكلمة المرور لا تظهر مرة أخرى.</p>
    <label>اسم المستخدم</label><div class="cred">${esc(c.username)}</div><label>كلمة المرور</label><div class="cred">${esc(c.password)}</div>
    <div class="acts"><button class="btn w" id="cw">إرسال على واتساب</button><button class="btn g" id="cc">نسخ الرسالة</button><button class="btn g" data-close>إغلاق</button></div>`, bg => {
    bg.querySelector('#cw').onclick = () => wa(contact, credMsg(c));
    bg.querySelector('#cc').onclick = () => Promise.resolve(N.copy(credMsg(c))).then(() => toast('تم النسخ'));
  });
}
const stageOptions = (b, s) => `<select class="inp" data-f="board">${Object.entries(CUR.BOARDS).map(([id, x]) => `<option value="${id}" ${id === b ? 'selected' : ''}>${esc(x.short)}</option>`).join('')}</select>`
  + `<select class="inp" data-f="stage" style="margin-top:8px">${CUR.STAGES.map(n => `<option value="${n}" ${n === Number(s) ? 'selected' : ''}>${n >= 10 ? esc(CUR.stageName('cam', n, 'en')) : n}</option>`).join('')}</select>`;

// ---------- screens ----------
function loginView() {
  return `<div class="login"><img src="../img/icon-512.png" alt=""><h1 style="margin:16px 0 4px">Ooz IG — الإدارة</h1><p class="meta">أدخل مفتاح الإدارة (ADMIN_KEY) الذي وضعته في إعدادات Vercel.</p>
    <input class="inp ltr" id="k" type="password" placeholder="ADMIN_KEY" autocomplete="off">
    <label style="text-align:start">رابط الخادم</label><input class="inp ltr" id="srv" value="${esc(API)}" placeholder="https://ooz-ig-server.vercel.app/api"><label style="display:flex;gap:8px;align-items:center;justify-content:center"><input type="checkbox" id="rem"> تذكّر المفتاح على هذا الجهاز</label>
    <button class="btn" id="go" style="width:100%;margin-top:8px">دخول</button></div>`;
}
function dash() {
  if (!stats) return '<div class="empty">جارٍ التحميل…</div>';
  const s = stats, c = (n, l) => `<div class="card stat"><b>${n}</b><span>${l}</span></div>`;
  const banks = Object.entries(s.banks || {});
  const ended = Math.max(0, s.users - s.active);
  return `<div class="card subs"><div class="subs-n">${s.active}</div><div class="subs-t"><b>الطلاب المشتركون</b><span>اشتراكهم فعّال الآن</span>
    <div class="subs-m"><span>كل الحسابات <b>${s.users}</b></span><span>منتهي أو موقوف <b>${ended}</b></span><span>تنتهي خلال 30 يوماً <b>${s.expiring}</b></span></div></div></div>
   <div class="grid">${c(s.pending, 'طلبات جديدة')}${c(s.seenWeek, 'نشطون هذا الأسبوع')}${c(s.reports, 'بلاغات مفتوحة')}</div>
   <div class="card"><h3 style="margin:0 0 8px">الطلاب حسب المرحلة</h3>${s.byStage.length ? `<table><tr><th>المنهج</th><th>المرحلة</th><th>المشتركون</th><th>كل الحسابات</th></tr>${s.byStage.map(r => `<tr><td>${esc(CUR.BOARDS[r.board] ? CUR.BOARDS[r.board].short : r.board)}</td><td>${r.stage >= 10 ? esc(CUR.stageName(r.board, r.stage, 'en')) : r.stage}</td><td><b style="color:var(--gold)">${r.a != null ? r.a : '—'}</b></td><td>${r.n}</td></tr>`).join('')}</table>` : '<div class="meta">لا يوجد طلاب بعد.</div>'}</div>
   <div class="card"><h3 style="margin:0 0 8px">بنوك الأسئلة المنشورة (${banks.length})</h3>${banks.length ? `<table><tr><th>البنك</th><th>الأسئلة</th><th>الاختبارات</th><th>الإصدار</th></tr>${banks.map(([k, v]) => `<tr><td class="ltr">${esc(k)}</td><td>${v.questions}</td><td>${v.exams}</td><td class="ltr">${esc(v.version)}</td></tr>`).join('')}</table>` : '<div class="meta">لا توجد بنوك.</div>'}</div>`;
}
function requests() {
  const st = data.reqStatus || 'pending', list = data.req;
  const seg = `<div class="tabs">${[['pending', 'جديدة'], ['approved', 'مقبولة'], ['rejected', 'مرفوضة']].map(([k, l]) => `<button data-rs="${k}" class="${st === k ? 'on' : ''}">${l}</button>`).join('')}</div>`;
  if (!list) return seg + '<div class="empty">جارٍ التحميل…</div>';
  if (!list.length) return seg + '<div class="empty">لا توجد طلبات.</div>';
  return seg + list.map(r => `<div class="card item" data-id="${r.id}"><div class="main"><h3>${esc(r.name)}</h3>
    <div class="meta"><span class="ltr">${esc(normPhone(r.contact))}</span>${r.email ? ' · <span class="ltr">' + esc(r.email) + '</span>' : ''}${r.country ? ' · ' + esc(r.country) : ''}<br>${esc(stageTxt(r.board, r.stage))}${feeTxt(r.stage) ? ' · السعر: <bdi>' + esc(feeTxt(r.stage)) + '</bdi> · عملته المتوقعة: ' + esc((CURS.find(x => x[0] === guessCur(r.contact)) || [])[1] || '') : priceTxt(r.stage) ? ' · السعر: ' + esc(priceTxt(r.stage)) : ''} · ${fmt(r.created_at)}${r.username ? ' · <span class="ltr">' + esc(r.username) + '</span>' : ''}${r.note ? '<br>السبب: ' + esc(r.note) : ''}</div></div>
    ${st === 'pending' ? `<div class="acts"><button class="btn s" data-act="approve">قبول وإنشاء حساب</button><button class="btn s g" data-act="waAsk">واتساب</button><button class="btn s r" data-act="reject">رفض</button></div>` : `<div class="acts"><button class="btn s g" data-act="waAsk">واتساب</button></div>`}</div>`).join('');
}
function users() {
  const list = data.users;
  const bar = `<div class="row" style="margin-bottom:12px"><input class="inp" id="uq" placeholder="ابحث بالاسم أو اسم المستخدم أو الرقم" value="${esc(data.uq || '')}"><button class="btn" id="unew" style="flex:0 0 auto">حساب جديد مباشرة</button></div>`;
  const head = stats ? `<div class="meta" style="margin:0 4px 10px;font-size:14px">الطلاب المشتركون: <b style="color:var(--gold)">${stats.active}</b> من أصل ${stats.users} حساب</div>` : '';
  if (!list) return bar + head + '<div class="empty">جارٍ التحميل…</div>';
  if (!list.length) return bar + head + '<div class="empty">لا توجد حسابات.</div>';
  return bar + head + list.map(u => { const exp = new Date(u.expires_at) < new Date();
    return `<div class="card item" data-id="${u.id}"><div class="main"><h3>${esc(u.name)} <span class="tag ltr">${esc(u.username)}</span> ${u.disabled ? '<span class="tag red">موقوف</span>' : exp ? '<span class="tag red">منتهي</span>' : '<span class="tag ok">فعّال</span>'}</h3>
    <div class="meta"><span class="ltr">${esc(u.contact || '')}</span>${u.country ? ' · ' + esc(u.country) : ''} · ${esc(stageTxt(u.board, u.stage))}<br>ينتهي: ${fmt(u.expires_at)} · آخر ظهور: ${fmt(u.last_seen)}${u.device ? ' · ' + esc(u.device) : ''}</div></div>
    <div class="acts"><button class="btn s" data-act="renew">تجديد سنة</button><button class="btn s g" data-act="edit">تعديل</button><button class="btn s g" data-act="resetPass">كلمة مرور جديدة</button><button class="btn s g" data-act="resetDev">فك الجهاز</button>
    <button class="btn s ${u.disabled ? '' : 'r'}" data-act="toggle">${u.disabled ? 'تفعيل' : 'إيقاف'}</button><button class="btn s g" data-act="waUser">واتساب</button></div></div>`; }).join('');
}
function reports() {
  const list = data.reports;
  if (!list) return '<div class="empty">جارٍ التحميل…</div>';
  if (!list.length) return '<div class="empty">لا توجد بلاغات مفتوحة.</div>';
  return list.map(r => `<div class="card item" data-id="${r.id}"><div class="main"><h3 class="ltr" style="text-align:start">${esc(r.qid || '—')} <span class="tag">${esc('s' + r.stage + '/' + r.subject)}</span></h3>
    <div style="margin:6px 0;line-height:1.6;direction:auto">${esc(r.text)}</div><div class="meta">${fmt(r.created_at)}${r.username ? ' · <span class="ltr">' + esc(r.username) + '</span>' : ' · زائر'}</div></div>
    <div class="acts"><button class="btn s" data-act="resolve">تمت المعالجة</button></div></div>`).join('');
}
function settingsView() {
  const s = settings; if (!s) return '<div class="empty">جارٍ التحميل…</div>';
  return `<div class="card"><h3 style="margin:0">الاشتراك والدفع</h3>
    <label>رقم واتساب (مع رمز الدولة)</label><input class="inp ltr" id="s-wa" value="${esc(s.whatsapp)}" placeholder="201553483027">
    <details class="prices" open><summary>الأسعار بالعملات لكل مرحلة <span class="meta">(أرقام فقط — تظهر للطالب فور إرسال طلبه)</span></summary>
    <div class="row prow" style="font-weight:700"><div>المرحلة</div><div>دولار $</div><div>جنيه مصري</div><div>جنيه سوداني</div></div>
    ${CUR.STAGES.map(n => { const f = (s.fees || {})[n] || {}; return `<div class="row prow"><div style="align-self:center">${esc(CUR.stageName('cam', n, 'en'))}</div>${CURS.map(([c]) => `<div><input class="inp ltr" inputmode="decimal" id="s-f${n}-${c}" value="${esc(f[c] || '')}"></div>`).join('')}</div>`; }).join('')}
    </details>
    <details class="prices" open><summary>طريقة الدفع لكل عملة <span class="meta">(رقم الحساب أو المحفظة وخطوات الدفع)</span></summary>
    ${CURS.map(([c, name]) => { const p = (s.payBy || {})[c] || {}; return `<div class="row prow"><div><label>${name} — بالعربية</label><textarea class="inp" id="s-b${c}-ar" rows="3">${esc(p.ar || '')}</textarea></div><div><label>${name} — English</label><textarea class="inp ltr" id="s-b${c}-en" rows="3">${esc(p.en || '')}</textarea></div></div>`; }).join('')}
    </details>
    <p class="meta" style="margin:12px 0 0">السعر النصي وطريقة الدفع العامة أدناه يُستخدمان فقط إذا لم تُحدَّد أسعار بالعملات للمرحلة.</p>
    <div class="row"><div><label>السعر العام بالعربية</label><input class="inp" id="s-par" value="${esc(s.price.ar)}" placeholder="مثال: 60 دولاراً في السنة"></div><div><label>General price (English)</label><input class="inp ltr" id="s-pen" value="${esc(s.price.en)}" placeholder="e.g. $60 per year"></div></div>
    <details class="prices"${Object.keys(s.prices || {}).length ? ' open' : ''}><summary>سعر لكل مرحلة <span class="meta">(اتركه فارغاً ليُستخدم السعر العام)</span></summary>
    ${CUR.STAGES.map(n => { const p = (s.prices || {})[n] || {}; return `<div class="row prow"><div><label>${esc(CUR.stageName('cam', n, 'en'))}</label><input class="inp" id="s-p${n}-ar" value="${esc(p.ar || '')}" placeholder="${esc(s.price.ar || 'بالعربية')}"></div><div><label class="ltr" style="visibility:hidden">.</label><input class="inp ltr" id="s-p${n}-en" value="${esc(p.en || '')}" placeholder="${esc(s.price.en || 'English')}"></div></div>`; }).join('')}
    </details>
    <div class="row"><div><label>طريقة الدفع بالعربية</label><textarea class="inp" id="s-iar">${esc(s.payInfo.ar)}</textarea></div><div><label>How to pay (English)</label><textarea class="inp ltr" id="s-ien">${esc(s.payInfo.en)}</textarea></div></div>
    <div class="row"><div><label>عدد الوحدات المجانية في كل مادة</label><input class="inp" id="s-free" type="number" min="0" max="5" value="${esc(s.freeUnits)}"></div><div><label>مدة الاشتراك (بالسنوات)</label><input class="inp" id="s-years" type="number" step="0.5" min="0.5" max="5" value="${esc(s.years)}"></div></div></div>
   <div class="card"><h3 style="margin:0">الإصدارات والتحميل</h3>
    <div class="row"><div><label>آخر إصدار</label><input class="inp ltr" id="s-latest" value="${esc(s.latest)}"></div><div><label>أقل إصدار مسموح</label><input class="inp ltr" id="s-min" value="${esc(s.minVersion)}"></div></div>
    <div class="row"><div><label>رابط تحميل أندرويد</label><input class="inp ltr" id="s-dla" value="${esc(s.downloads.android)}"></div><div><label>رابط تحميل ويندوز</label><input class="inp ltr" id="s-dlw" value="${esc(s.downloads.windows)}"></div></div></div>
   <button class="btn" id="ssave">حفظ الإعدادات</button>
   <div class="card"><h3 style="margin:0">الإشعارات</h3>${!W ? '' : W.native() ? '<p style="line-height:1.8;margin:8px 0 0">مفعّلة على هذا الجهاز: يفحص التطبيق الخادم كل 15 دقيقة تقريباً حتى وهو مغلق، ويُنبّهك عند وصول طلب حساب جديد أو بلاغ جديد. وأثناء فتح التطبيق يفحص كل دقيقة.</p>'
     : W.browserOn() ? '<p style="line-height:1.8;margin:8px 0 0">مفعّلة في هذا المتصفح أثناء فتح الصفحة (يفحص كل دقيقة). للتنبيه والتطبيق مغلق استخدم تطبيق أندرويد.</p>'
     : W.browserOk() ? '<p style="line-height:1.8;margin:8px 0">تظهر التنبيهات داخل الصفحة. لتظهر أيضاً كإشعارات في الجهاز أثناء فتح الصفحة:</p><button class="btn g" id="nperm">تفعيل إشعارات المتصفح</button>' : '<p>هذا المتصفح لا يدعم الإشعارات.</p>'}</div>`;
}
function render() {
  if (!KEY) { app.innerHTML = loginView(); const go = () => { const k = app.querySelector('#k').value.trim(); if (!k) return; let u = app.querySelector('#srv').value.trim().replace(/\/+$/, ''); if (u && !/\/api$/.test(u) && /^https?:\/\//.test(u)) u += '/api'; if (u) { API = u; LSs('api', u === window.IG_API ? null : u); } KEY = k; if (app.querySelector('#rem').checked) LSs('key', k); else sessionStorage.setItem('igadm.key', k); load(); }; app.querySelector('#go').onclick = go; app.querySelector('#k').onkeydown = e => { if (e.key === 'Enter') go(); }; return; }
  const pend = stats ? stats.pending : 0, rep = stats ? stats.reports : 0;
  const T = [['dash', 'الرئيسية'], ['requests', 'الطلبات', pend], ['users', 'الطلاب' + (stats ? ` (${stats.active})` : '')], ['reports', 'البلاغات', rep], ['settings', 'الإعدادات']];
  app.innerHTML = `<header><img src="../img/icon-192.png" alt=""><h1>Ooz IG — الإدارة<small>تصميم م. أسامة أبو الحسن</small></h1><button class="btn g s" id="ref">تحديث</button><button class="btn g s" id="out">خروج</button></header>
   <div class="tabs">${T.map(([k, l, n]) => `<button data-tab="${k}" class="${tab === k ? 'on' : ''}">${l}${n ? `<span class="n">${n}</span>` : ''}</button>`).join('')}</div>
   <div id="body">${({ dash, requests, users, reports, settings: settingsView })[tab]()}</div>`;
  app.querySelectorAll('[data-tab]').forEach(b => b.onclick = () => { tab = b.dataset.tab; render(); load(); });
  app.querySelector('#ref').onclick = () => load();
  app.querySelector('#out').onclick = () => { if (W) W.off(); KEY = null; LSs('key', null); sessionStorage.removeItem('igadm.key'); render(); };
  wire();
  const np = app.querySelector('#nperm'); if (np) np.onclick = async () => { toast(await W.askBrowser() ? 'تم تفعيل الإشعارات' : 'لم يُسمح بالإشعارات من المتصفح'); render(); };
}
function rowOf(el, list) { const id = Number(el.closest('[data-id]').dataset.id); return (list || []).find(x => x.id === id); }
function wire() {
  const b = app.querySelector('#body');
  b.querySelectorAll('[data-rs]').forEach(x => x.onclick = () => { data.reqStatus = x.dataset.rs; data.req = null; render(); load(); });
  b.querySelectorAll('[data-act]').forEach(x => x.onclick = () => ACT[x.dataset.act](x));
  const uq = b.querySelector('#uq'); if (uq) { let t = 0; uq.oninput = () => { clearTimeout(t); t = setTimeout(() => { data.uq = uq.value; loadUsers(); }, 350); }; }
  const un = b.querySelector('#unew'); if (un) un.onclick = newUser;
  const ss = b.querySelector('#ssave'); if (ss) ss.onclick = saveSettings;
}
const ACT = {
  approve(el) {
    const r = rowOf(el, data.req);
    modal(`<h3>قبول طلب ${esc(r.name)}</h3><p class="meta">تأكد من وصول الدفع أولاً. يمكنك تعديل المرحلة قبل إنشاء الحساب.</p>${stageOptions(r.board, r.stage)}
      <label>مدة الاشتراك (بالسنوات)</label><input class="inp" data-f="years" type="number" step="0.5" min="0.5" value="${settings ? settings.years : 1}">
      <div class="acts"><button class="btn" id="ok">إنشاء الحساب</button><button class="btn g" data-close>إلغاء</button></div>`, bg => {
      bg.querySelector('#ok').onclick = async () => {
        try { const c = await api('aApprove', { id: r.id, board: bg.querySelector('[data-f=board]').value, stage: Number(bg.querySelector('[data-f=stage]').value), years: Number(bg.querySelector('[data-f=years]').value) });
          bg.remove(); showCred(c, r.contact); load(); } catch (e) { fail(e); }
      };
    });
  },
  reject(el) {
    const r = rowOf(el, data.req);
    modal(`<h3>رفض طلب ${esc(r.name)}</h3><label>السبب (يظهر للطالب)</label><input class="inp" id="nt" placeholder="مثال: لم يصل الدفع"><div class="acts"><button class="btn r" id="ok">رفض</button><button class="btn g" data-close>إلغاء</button></div>`, bg => {
      bg.querySelector('#ok').onclick = async () => { try { await api('aReject', { id: r.id, note: bg.querySelector('#nt').value }); bg.remove(); load(); } catch (e) { fail(e); } };
    });
  },
  waAsk(el) { const r = rowOf(el, data.req); const f = ((settings || {}).fees || {})[r.stage] || {}, c = guessCur(r.contact), cs = CURS.find(x => x[0] === c), amt = f[c] > 0 ? (c === 'usd' ? '$' + f[c] : f[c] + ' ' + cs[2]) : ''; wa(r.contact, `مرحباً ${r.name}، بخصوص طلب حسابك في Ooz IG (${stageTxt(r.board, r.stage)}).` + (amt ? `\nقيمة الاشتراك: ${amt}.` + ((((settings || {}).payBy || {})[c] || {}).ar ? `\nطريقة الدفع:\n${settings.payBy[c].ar}` : '') : '')); },
  async renew(el) { const u = rowOf(el, data.users); if (!confirm('تجديد اشتراك ' + u.name + ' سنة كاملة؟')) return; try { await api('aUserUpdate', { id: u.id, extendDays: 365 }); toast('تم التجديد'); loadUsers(); } catch (e) { fail(e); } },
  edit(el) {
    const u = rowOf(el, data.users);
    modal(`<h3>تعديل ${esc(u.name)}</h3>${stageOptions(u.board, u.stage)}<label>إضافة أيام للاشتراك</label><input class="inp" data-f="days" type="number" value="0">
      <div class="acts"><button class="btn" id="ok">حفظ</button><button class="btn r" id="del">حذف الحساب</button><button class="btn g" data-close>إلغاء</button></div>`, bg => {
      bg.querySelector('#ok').onclick = async () => { try { await api('aUserUpdate', { id: u.id, board: bg.querySelector('[data-f=board]').value, stage: Number(bg.querySelector('[data-f=stage]').value), extendDays: Number(bg.querySelector('[data-f=days]').value) || 0 }); bg.remove(); toast('تم الحفظ'); loadUsers(); } catch (e) { fail(e); } };
      bg.querySelector('#del').onclick = async () => { if (!confirm('حذف حساب ' + u.name + ' نهائياً مع تقدّمه؟')) return; try { await api('aDeleteUser', { id: u.id }); bg.remove(); toast('تم الحذف'); loadUsers(); } catch (e) { fail(e); } };
    });
  },
  async resetPass(el) { const u = rowOf(el, data.users); if (!confirm('إنشاء كلمة مرور جديدة لـ ' + u.name + '؟ سيخرج من جهازه.')) return; try { const r = await api('aUserUpdate', { id: u.id, resetPassword: true }); showCred({ name: u.name, username: r.username, password: r.password }, u.contact); } catch (e) { fail(e); } },
  async resetDev(el) { const u = rowOf(el, data.users); try { await api('aUserUpdate', { id: u.id, resetDevice: true }); toast('تم فك ربط حسابه بجهازه، ويمكنه الدخول من جهاز جديد'); loadUsers(); } catch (e) { fail(e); } },
  async toggle(el) { const u = rowOf(el, data.users); try { await api('aUserUpdate', { id: u.id, disabled: !u.disabled }); loadUsers(); } catch (e) { fail(e); } },
  waUser(el) { const u = rowOf(el, data.users); wa(u.contact, `مرحباً ${u.name}، بخصوص حسابك في Ooz IG (${u.username}).`); },
  async resolve(el) { const r = rowOf(el, data.reports); try { await api('aResolve', { id: r.id }); data.reports = data.reports.filter(x => x.id !== r.id); if (stats) stats.reports--; render(); } catch (e) { fail(e); } }
};
function newUser() {
  modal(`<h3>حساب جديد مباشرة</h3><label>الاسم</label><input class="inp" data-f="name"><label>رقم واتساب</label><input class="inp ltr" data-f="contact"><label>الدولة</label><input class="inp" data-f="country">
    <label>المنهج والمرحلة</label>${stageOptions('cam', 1)}<label>مدة الاشتراك (بالسنوات)</label><input class="inp" data-f="years" type="number" step="0.5" value="${settings ? settings.years : 1}">
    <div class="acts"><button class="btn" id="ok">إنشاء</button><button class="btn g" data-close>إلغاء</button></div>`, bg => {
    bg.querySelector('#ok').onclick = async () => {
      const f = k => bg.querySelector(`[data-f=${k}]`).value;
      try { const c = await api('aCreateUser', { name: f('name'), contact: f('contact'), country: f('country'), board: f('board'), stage: Number(f('stage')), years: Number(f('years')) }); bg.remove(); showCred(c, f('contact')); loadUsers(); } catch (e) { fail(e); }
    };
  });
}
async function saveSettings() {
  const v = id => app.querySelector('#' + id).value;
  try {
    const r = await api('aSaveSettings', { settings: { whatsapp: v('s-wa'), price: { ar: v('s-par'), en: v('s-pen') }, prices: Object.fromEntries(CUR.STAGES.map(n => [n, { ar: v('s-p' + n + '-ar'), en: v('s-p' + n + '-en') }])), payInfo: { ar: v('s-iar'), en: v('s-ien') }, fees: Object.fromEntries(CUR.STAGES.map(n => [n, Object.fromEntries(CURS.map(([c]) => [c, v('s-f' + n + '-' + c)]))])), payBy: Object.fromEntries(CURS.map(([c]) => [c, { ar: v('s-b' + c + '-ar'), en: v('s-b' + c + '-en') }])), freeUnits: Number(v('s-free')), years: Number(v('s-years')), latest: v('s-latest'), minVersion: v('s-min'), downloads: { android: v('s-dla'), windows: v('s-dlw') } } });
    settings = r.settings; toast('تم حفظ الإعدادات'); render();
  } catch (e) { fail(e); }
}
async function loadUsers() { try { data.users = (await api('aUsers', { q: data.uq || '' })).list; render(); const q = app.querySelector('#uq'); if (q) { q.focus(); q.setSelectionRange(q.value.length, q.value.length); } } catch (e) { fail(e); } }
async function load() {
  render();
  try {
    stats = await api('aStats');
    if (W) { W.arm(); const g = W.saw(stats); if (g.length) toast(g.map(x => x.title).join(' · ')); }
    if (!settings) settings = (await api('aSettings')).settings;
    if (tab === 'requests') data.req = (await api('aRequests', { status: data.reqStatus || 'pending' })).list;
    if (tab === 'users') { await loadUsers(); return; }
    if (tab === 'reports') data.reports = (await api('aReports')).list;
    render();
  } catch (e) { if (KEY) fail(e); }
}
window.D = { back: () => { const m = document.querySelector('.modal-bg'); if (m) { m.remove(); return true; } if (tab !== 'dash') { tab = 'dash'; render(); return true; } return false; } };
if (W) W.poll(async () => KEY ? (stats = await api('aStats')) : null, g => { toast(g.map(x => x.title).join(' · ')); if (!document.querySelector('.modal-bg')) load(); });
if (KEY) load(); else render();
})();
