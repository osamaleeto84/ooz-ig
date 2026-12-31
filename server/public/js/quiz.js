/* Practice runs: every question type, checking, feedback with the mascot, mistakes coming back, timed tests and the result screen. */
(function () {
'use strict';
const A = window.IGApp;
const { S, t, esc, nl, svg, IMG, SCREENS, AFTER, ACT } = A;
const Snd = window.Snd || { tap() {}, ok() {}, no() {}, done() {} };

// ---------- answers ----------
const norm = s => String(s == null ? '' : s).normalize('NFKC').toLowerCase().replace(/[−–—]/g, '-').replace(/[‘’]/g, "'")
  .replace(/\s+/g, ' ').replace(/^[\s"']+|[\s"'.!?;:]+$/g, '').trim();
const numish = s => norm(s).replace(/(\d),(?=\d{3}\b)/g, '$1').replace(/\s+/g, '');
const same = (a, b) => norm(a) === norm(b) || numish(a) === numish(b);
// mark-scheme style: an answer is right when it holds every word of one accepted key (any order, extra words allowed)
const words = s => ' ' + norm(s).replace(/[^a-z0-9%$£€.\- ]+/g, ' ').replace(/\s+/g, ' ') + ' ';
const hasKey = (val, key) => { const w = words(val); return key.every(k => w.includes(' ' + norm(k) + ' ') || (k.endsWith('*') && w.includes(' ' + norm(k.slice(0, -1))))); };
const okShort = (acc, keys, val) => (acc || []).some(x => same(x, val)) || (keys || []).some(k => hasKey(val, k));
function fmtNum(a) {
  const v = Number(a); if (!isFinite(v) || v === 0) return String(a);
  const m = Math.abs(v);
  if (m >= 1e7 || m < 1e-3) { const [c, e] = v.toExponential(2).split('e'); return `${Number(c)} × 10${String(Number(e)).replace(/./g, d => '⁰¹²³⁴⁵⁶⁷⁸⁹⁻'['0123456789-'.indexOf(d)])}`; }
  if (Number.isInteger(v) && m >= 10000) return v.toLocaleString('en-US');
  return String(Number(v.toPrecision(6)));
}
function parseNum(s) {
  let x = String(s || '').trim().replace(/[−–]/g, '-').replace(/,/g, '').replace(/\s+/g, '');
  x = x.replace(/[٠-٩]/g, d => '٠١٢٣٤٥٦٧٨٩'.indexOf(d)).replace(/٫/g, '.');
  x = x.replace(/[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]/g, d => '⁻⁰¹²³⁴⁵⁶⁷⁸⁹'.indexOf(d) ? String('⁻⁰¹²³⁴⁵⁶⁷⁸⁹'.indexOf(d) - 1) : '-');
  x = x.replace(/[×xX*]10\^?\(?(-?\d+)\)?$/, 'e$1').replace(/e\+/i, 'e');  // 3.2×10^-7, 3.2x10-7, 3.2e+7
  const f = x.match(/^(-?\d+)\/(\d+)$/); if (f) return Number(f[1]) / Number(f[2]);
  if (!/^-?\d*\.?\d+(e-?\d+)?$/i.test(x)) return NaN;
  return Number(x);
}
const KEYS = 'ABCDEFGH';

// ---------- start ----------
function start(o) {
  const st = S.stage, k = A.bkey(st, o.sub);
  const run = { texts: {}, sub: o.sub, mode: o.mode, unit: o.unit, exam: o.exam, list: [], i: 0, results: [], requeued: new Set(), started: Date.now(), xp0: A.P.xp, done: false };
  A.getBank(st, o.sub).then(b => {
    if (!b) { A.toast(t('comingSoonSubj')); return; }
    const bank = b.bank; run.texts = bank.texts || {};
    let qs;
    if (o.mode === 'unit') { qs = bank.questions.filter(x => x.unit === o.unit); run.title = (bank.units.find(u => u.id === o.unit) || {}).name || ''; A.P.last = { stage: st, subject: o.sub, unit: o.unit }; A.saveProgress(); }
    else if (o.mode === 'mix') {
      const seen = x => !!A.P.q[x.id];
      qs = [...A.shuffle(bank.questions.filter(x => !seen(x))), ...A.shuffle(bank.questions.filter(seen))].slice(0, 10);
      run.title = t('allUnits');
    } else if (o.mode === 'mistakes') { const w = new Set(A.P.wrong[k] || []); qs = A.shuffle(bank.questions.filter(x => w.has(x.id))).slice(0, 15); run.title = t('mistakes'); }
    else { const e = (bank.exams || []).find(x => x.id === o.exam); if (!e) return; qs = e.questions.slice(); run.title = e.title; run.minutes = e.minutes; run.deadline = e.minutes ? Date.now() + e.minutes * 60000 : 0; }
    if (o.mode === 'unit' && qs.some(x => x.text)) {
      // exam-style exercises: one reading text with all its questions, in order; the first text not yet finished
      const groups = []; qs.forEach(x => { const g = groups.find(y => y.k === x.text); if (g) g.qs.push(x); else groups.push({ k: x.text, qs: [x] }); });
      const open = groups.filter(g => g.qs.some(x => !A.P.q[x.id] || A.P.q[x.id][1] === 0));
      qs = (open[0] || groups[Math.floor(Math.random() * groups.length)]).qs.slice();
    } else if (o.mode === 'unit') qs = [...A.shuffle(qs.filter(x => !A.P.q[x.id] || A.P.q[x.id][1] === 0)), ...A.shuffle(qs.filter(x => A.P.q[x.id] && A.P.q[x.id][1] > 0))].slice(0, 12);
    if (!qs.length) { A.toast(t('noMistakes')); return; }
    run.list = qs.map(q => ({ q, state: prep(q) }));
    A.go('quiz', { run }, { replace: !!(A.cur && A.cur.name === 'result') });
  }).catch(e => { if (e.code === 'net') A.go('offline'); else A.toast(t('err')); });
}
function prep(q) {
  const s = { checked: false };
  if (q.type === 'mcq') s.order = q.fixed ? q.opts.map((_, i) => i) : A.shuffle(q.opts.map((_, i) => i));
  if (q.type === 'match') { s.right = A.shuffle(q.pairs.map((p, i) => i)); s.pairs = {}; s.sel = null; }
  if (q.type === 'order') { s.pool = A.shuffle(q.items.map((_, i) => i)); s.seq = []; }
  if (q.type === 'classify') { s.items = A.shuffle(q.groups.flatMap((g, gi) => g.items.map(it => ({ it, gi })))); s.put = {}; s.sel = null; }
  if (q.type === 'fill') s.vals = q.a.map(() => '');
  return s;
}

// ---------- quiz screen ----------
SCREENS.quiz = a => {
  const run = a.run, item = run.list[run.i], q = item.q, s = item.state, n = run.list.length;
  const marks = q.marks || 1;
  const head = `<div class="qtop"><button class="ib" data-a="quit" aria-label="${esc(t('leave'))}">${svg('close')}</button><div class="bar"><b style="width:${Math.round(100 * (run.i + (s.checked && s.score != null ? 1 : 0)) / n)}%"></b></div>
    ${run.deadline ? `<span class="timer" id="timer">${svg('clock')}<span></span></span>` : ''}<b class="sm">${esc(t('xOfY', { a: run.i + 1, b: n }))}</b></div>`;
  const tx = q.text && run.texts[q.text], prevTx = run.i > 0 && run.list[run.i - 1].q.text === q.text;
  if (tx && s.txOpen == null) s.txOpen = !prevTx;
  const txHtml = tx ? `<div class="rtext ${s.txOpen ? 'open' : ''}"><button class="rt-h" data-a="txToggle" aria-expanded="${!!s.txOpen}"><b>${esc(tx.title)}</b><span>${esc(t(s.txOpen ? 'hideText' : 'showText'))}</span></button>${s.txOpen ? `<div class="rt-b q-text" dir="ltr">${(tx.intro ? `<p class="rt-i">${nl(tx.intro)}</p>` : '') + tx.body.split(/\n\n+/).map(p => /^[A-H] /.test(p) && tx.lettered ? `<p><b class="rt-k">${p[0]}</b>${nl(p.slice(2))}</p>` : `<p>${nl(p)}</p>`).join('')}</div>` : ''}</div>` : '';
  const size = q.q.length > 260 ? 'long' : q.q.length > 110 || q.type === 'fill' ? 'mid' : '';
  const card = `${txHtml}<div class="col g8" dir="ltr"><span class="sm muted">${q.type === 'tf' && !/^true or false/i.test(q.q) ? 'True or false? ' : ''}${marks} mark${marks > 1 ? 's' : ''}</span>
    ${q.type === 'fill' ? `<div class="qq ${size} q-text fillq ${q.wide ? 'notes' : ''}" dir="auto">${fillHtml(q, s)}</div>` : `<h1 class="qq ${size} q-text" dir="auto">${nl(q.q)}</h1>`}</div>${q.fig && window.OozFig ? `<div class="qfig">${window.OozFig.render(q.fig)}</div>` : ''}`;
  return `${head}<div class="scroll nonav quizw col g24" id="qscroll" style="padding-top:32px">${card}<div class="ans ${q.type === 'mcq' ? 'mcq' : ''}">${answerHtml(q, s)}</div></div>
    ${s.checked ? feedback(run, q, s) : `<div class="acts quizw qfoot"><button class="btn" data-a="check" ${ready(q, s) ? '' : 'disabled'}>${esc(t('check'))}</button><button class="btn q" data-a="report">${esc(t('report'))}</button></div>`}`;
};
AFTER.quiz = a => {
  const run = a.run;
  if (run.deadline) {
    const tick = () => {
      const left = Math.max(0, run.deadline - Date.now()), el = document.querySelector('#timer span');
      if (el) el.textContent = String(Math.floor(left / 60000)).padStart(2, '0') + ':' + String(Math.floor(left / 1000) % 60).padStart(2, '0');
      if (!left && !run.done) finish(run);
    };
    tick(); A.timers.push(setInterval(tick, 1000));
  }
  const item = run.list[run.i];
  document.querySelectorAll('.fillq input').forEach((inp, i) => inp.addEventListener('input', () => { item.state.vals[i] = inp.value; refreshCheck(); }));
  const ti = document.getElementById('tin');
  if (ti) ti.addEventListener('input', () => { item.state.val = ti.value; refreshCheck(); });
  if (item.state.checked) { const sc = document.getElementById('qscroll'); if (sc && item.state.scrollTop) sc.scrollTop = item.state.scrollTop; }
};
function refreshCheck() { const run = A.cur.args.run, it = run.list[run.i], b = document.querySelector('.qfoot .btn'); if (b) b.disabled = !ready(it.q, it.state); }
function rerender() { const sc = document.getElementById('qscroll'); const run = A.cur.args.run; if (sc) run.list[run.i].state.scrollTop = sc.scrollTop; A.render(); const sc2 = document.getElementById('qscroll'); if (sc2) sc2.scrollTop = run.list[run.i].state.scrollTop || 0; }

function fillHtml(q, s) {
  const parts = q.q.split('____');
  return parts.map((p, i) => nl(p) + (i < parts.length - 1 ? `<input aria-label="Blank ${i + 1}" autocomplete="off" autocapitalize="off" spellcheck="false" value="${esc(s.vals[i])}" class="${s.checked ? (s.res[i] ? 'ok' : 'no') : ''}" ${s.checked ? 'readonly' : ''}>` : '')).join('');
}
const mark = cls => cls === 'ok' ? svg('check') : cls === 'no' ? svg('close') : '';
const solution = html => `<div class="card sol"><b class="t15"><bdi>${esc(t('correctIs'))}</bdi></b><br>${html}</div>`;
function answerHtml(q, s) {
  const c = s.checked;
  switch (q.type) {
    case 'mcq': return s.order.map((oi, k) => {
      let cls = s.pick === oi ? 'sel' : '';
      if (c) cls = oi === q.a ? 'ok' : s.pick === oi ? 'no' : 'dim';
      return `<button class="op ${cls} ${String(q.opts[oi]).length > 60 ? 'long' : ''}" data-a="pick" data-v="${oi}" aria-pressed="${s.pick === oi}" ${c ? 'disabled' : ''}><span class="k">${KEYS[k]}</span><span dir="auto">${esc(q.opts[oi])}</span>${mark(cls)}</button>`;
    }).join('');
    case 'tf': return [true, false].map(v => {
      let cls = s.pick === v ? 'sel' : '';
      if (c) cls = v === q.a ? 'ok' : s.pick === v ? 'no' : 'dim';
      return `<button class="op ${cls}" data-a="pickTf" data-v="${v}" ${c ? 'disabled' : ''}><span class="k">${v ? 'T' : 'F'}</span><span>${v ? 'True' : 'False'}</span>${mark(cls)}</button>`;
    }).join('');
    case 'num': case 'short':
      return `<div><input id="tin" class="inp ltr ${c ? (s.score >= 0.999 ? 'ok' : 'no') : ''}" ${q.type === 'num' ? 'inputmode="decimal"' : ''} autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="${esc(t('typeAnswer'))}" value="${esc(s.val || '')}" ${c ? 'readonly' : ''}>
        ${q.unit_label ? `<div class="hint ltr" style="margin-top:8px">(${esc(q.unit_label)})</div>` : ''}${q.type === 'num' && !c ? `<div class="hint" style="margin-top:8px" dir="auto">${esc(t('numHint'))}</div>` : ''}</div>`;
    case 'fill': return '';
    case 'essay':
      return `<div><textarea id="tin" class="inp ltr" placeholder="${esc(t('yourAnswer'))}" ${c ? 'readonly' : ''}>${esc(s.val || '')}</textarea><div class="hint" style="margin-top:8px" dir="auto">${esc(t('essayHint'))}</div></div>`;
    case 'match': {
      const used = new Set(Object.values(s.pairs));
      const tagOf = li => { const k = Object.keys(s.pairs).indexOf(String(li)); return k; };
      const left = q.pairs.map((p, li) => { const has = li in s.pairs; const k = Object.keys(s.pairs).map(Number).sort((a, b) => a - b).indexOf(li);
        const ok = c ? s.pairs[li] === li : null;
        return `<button class="tile ${s.sel === li ? 'sel' : ''} ${c ? (ok ? 'ok' : 'no') : ''}" data-a="mL" data-v="${li}" ${c ? 'disabled' : ''}>${has ? `<span class="tag">${li + 1}</span>` : ''}${esc(p[0])}</button>`; }).join('');
      const right = s.right.map(ri => { const li = Object.keys(s.pairs).find(k => s.pairs[k] === ri);
        return `<button class="tile ${li != null ? 'done' : ''}" data-a="mR" data-v="${ri}" ${c ? 'disabled' : ''}>${li != null ? `<span class="tag">${Number(li) + 1}</span>` : ''}${esc(q.pairs[ri][1])}</button>`; }).join('');
      return `<div class="hint" dir="auto">${esc(t('matchHint'))}</div><div class="mt"><div class="c">${left}</div><div class="c">${right}</div></div>
        ${c && s.score < 0.999 ? solution(`${q.pairs.map(p => esc(p[0]) + ' → ' + esc(p[1])).join('<br>')}`) : ''}`;
    }
    case 'order': {
      const slots = q.items.map((_, k) => { const ii = s.seq[k]; const ok = c ? ii === k : null;
        return ii != null ? `<button class="tile ${c ? (ok ? 'ok' : 'no') : ''}" data-a="oOut" data-v="${k}" ${c ? 'disabled' : ''}><span class="tag">${k + 1}</span>${esc(q.items[ii])}</button>` : `<div class="slot">${k + 1}</div>`; }).join('');
      const pool = s.pool.filter(ii => !s.seq.includes(ii)).map(ii => `<button data-a="oIn" data-v="${ii}">${esc(q.items[ii])}</button>`).join('');
      return `<div class="hint" dir="auto">${esc(t('orderHint'))}</div><div class="ans">${slots}</div>${c ? '' : `<div class="pool">${pool}</div>`}
        ${c && s.score < 0.999 ? solution(`${q.items.map((x, i) => (i + 1) + '. ' + esc(x)).join('<br>')}`) : ''}`;
    }
    case 'classify': {
      const boxes = q.groups.map((g, gi) => `<button class="box" data-a="cBox" data-v="${gi}" ${c ? 'disabled' : ''}><h4>${esc(g.name)}</h4><span class="its">${s.items.map((x, xi) => s.put[xi] === gi ? `<span class="it ${c ? (x.gi === gi ? 'ok' : 'no') : ''}">${esc(x.it)}</span>` : '').join('')}</span></button>`).join('');
      const pool = s.items.map((x, xi) => s.put[xi] == null ? `<button class="${s.sel === xi ? 'sel' : ''}" data-a="cItem" data-v="${xi}">${esc(x.it)}</button>` : '').join('');
      return `<div class="hint" dir="auto">${esc(t('classifyHint'))}</div>${c ? '' : `<div class="pool">${pool}</div>`}<div class="grp" style="grid-template-columns:repeat(${q.groups.length > 2 ? 1 : 2},minmax(0,1fr))">${boxes}</div>
        ${c && s.score < 0.999 ? solution(`${q.groups.map(g => `<b>${esc(g.name)}:</b> ${g.items.map(esc).join(', ')}`).join('<br>')}`) : ''}`;
    }
  }
  return '';
}
function ready(q, s) {
  switch (q.type) {
    case 'mcq': case 'tf': return s.pick != null;
    case 'num': return !isNaN(parseNum(s.val));
    case 'short': return !!(s.val && s.val.trim());
    case 'essay': return true;
    case 'fill': return s.vals.every(v => v.trim());
    case 'match': return Object.keys(s.pairs).length === q.pairs.length;
    case 'order': return s.seq.length === q.items.length;
    case 'classify': return Object.keys(s.put).length === s.items.length;
  }
  return false;
}
function grade(q, s) {
  switch (q.type) {
    case 'mcq': return s.pick === q.a ? 1 : 0;
    case 'tf': return s.pick === q.a ? 1 : 0;
    case 'num': { const v = parseNum(s.val), a = Number(q.a), tol = q.tol != null ? q.tol : Math.max(1e-9, Math.abs(a) * 1e-9); return Math.abs(v - a) <= tol ? 1 : 0; }
    case 'short': return okShort(q.a, q.keys, s.val) ? 1 : 0;
    case 'fill':
      if (q.pool) { // notes / 'give three…': each blank may hold any point from the pool, but each point counts once
        const used = new Set();
        s.res = s.vals.map(v => { const k = q.pool.findIndex((p, pi) => !used.has(pi) && okShort(p.a, p.keys, v)); if (k < 0) return false; used.add(k); return true; });
      } else s.res = q.a.map((acc, i) => okShort(acc, q.keys && q.keys[i], s.vals[i]));
      return s.res.filter(Boolean).length / s.res.length;
    case 'match': return q.pairs.filter((p, li) => s.pairs[li] === li).length / q.pairs.length;
    case 'order': return s.seq.filter((ii, k) => ii === k).length / q.items.length;
    case 'classify': return s.items.filter((x, xi) => s.put[xi] === x.gi).length / s.items.length;
    case 'essay': return null; // marked by the learner
  }
  return 0;
}
// pick / place handlers
const cur = () => { const run = A.cur.args.run; return run.list[run.i]; };
ACT.txToggle = () => { const it = cur(); it.state.txOpen = !it.state.txOpen; rerender(); };
ACT.pick = v => { const it = cur(); it.state.pick = Number(v); rerender(); };
ACT.pickTf = v => { const it = cur(); it.state.pick = v === 'true'; rerender(); };
ACT.mL = v => { const s = cur().state; v = Number(v); if (v in s.pairs) { delete s.pairs[v]; s.sel = null; } else s.sel = s.sel === v ? null : v; rerender(); };
ACT.mR = v => { const s = cur().state; v = Number(v); const owner = Object.keys(s.pairs).find(k => s.pairs[k] === v); if (owner != null) { delete s.pairs[owner]; rerender(); return; } if (s.sel == null) { A.toast(t('matchHint')); return; } s.pairs[s.sel] = v; s.sel = null; rerender(); };
ACT.oIn = v => { const s = cur().state; s.seq.push(Number(v)); rerender(); };
ACT.oOut = v => { const s = cur().state; s.seq.splice(Number(v), 1); rerender(); };
ACT.cItem = v => { const s = cur().state; v = Number(v); s.sel = s.sel === v ? null : v; rerender(); };
ACT.cBox = v => { const s = cur().state; if (s.sel == null) { const placed = Object.keys(s.put).filter(k => s.put[k] === Number(v)); if (placed.length) { delete s.put[placed[placed.length - 1]]; rerender(); } return; } s.put[s.sel] = Number(v); s.sel = null; rerender(); };

ACT.check = () => {
  const run = A.cur.args.run, it = run.list[run.i], q = it.q, s = it.state;
  if (q.type === 'num' || q.type === 'short' || q.type === 'essay') { const el = document.getElementById('tin'); if (el) s.val = el.value; }
  if (q.type === 'fill') document.querySelectorAll('.fillq input').forEach((inp, i) => { s.vals[i] = inp.value; });
  if (!ready(q, s)) return;
  s.checked = true;
  const g = grade(q, s);
  if (g == null) { s.score = null; rerender(); return; } // essay: wait for self-marking
  settle(run, it, g);
};
ACT.selfMark = v => { const run = A.cur.args.run, it = run.list[run.i], m = it.q.marks || 2; settle(run, it, Number(v) / m); };
function settle(run, it, g) {
  const s = it.state; s.score = g; run.results[run.i] = g;
  A.record(S.stage, run.sub, it.q, g);
  if (g >= 0.999) Snd.ok(); else Snd.no();
  if (g < 0.999 && run.mode !== 'exam' && !run.requeued.has(it.q.id)) { run.requeued.add(it.q.id); run.list.push({ q: it.q, state: prep(it.q), again: true }); s.requeued = true; }
  rerender();
}
function feedback(run, q, s) {
  if (q.type === 'essay' && s.score == null) {
    const m = q.marks || 2;
    return `<div class="sheet"><div class="col g8"><h2 class="t20">${esc(t('model'))}</h2><div class="ex q-text">${nl(q.model)}</div>${q.explain ? `<div class="ex">${nl(q.explain)}</div>` : ''}</div>
      <div class="col g8"><b class="t15">${esc(t('selfMark'))}</b><div class="marks">${Array.from({ length: m + 1 }, (_, k) => `<button data-a="selfMark" data-v="${k}">${k}/${m}</button>`).join('')}</div></div></div>`;
  }
  const g = s.score, ok = g >= 0.999, part = !ok && g > 0;
  const title = ok ? [t('right'), t('right2'), t('right3')][run.i % 3] : part ? t('partial') + ' \u2066' + Math.round(g * 100) + '%\u2069' : t('wrong');
  const big = (l, v) => `<h2 class="${String(v).length > 60 ? 't17' : 't20'}">${esc(l)} <bdi dir="ltr">${esc(v)}</bdi></h2>`;
  let ans = '', more = '';
  if (!ok) {
    if (q.type === 'mcq') ans = big(t('correctIs'), q.opts[q.a]);
    if (q.type === 'tf') { ans = big(t('correctIs'), q.a ? 'True' : 'False'); if (q.fix) more = `<div class="ex q-text">${esc(q.fix)}</div>`; }
    if (q.type === 'num') ans = big(t('correctIs'), fmtNum(q.a) + (q.unit_label ? ' ' + q.unit_label : ''));
    if (q.type === 'short') ans = big(t('correctIs'), q.a[0]);
    if (q.type === 'fill') { if (q.pool) { ans = `<h2 class="t17">${esc(t('acceptable'))}</h2>`; more = `<div class="ex q-text">${q.pool.map(p => esc(p.a[0])).join('<br>')}</div>`; } else ans = big(t('correctIs'), q.a.map(x => x[0]).join(', ')); }
  }
  if (q.type === 'essay') more = `<b class="t15">${esc(t('model'))}</b><div class="ex q-text">${nl(q.model)}</div>`;
  // the full solution of these types is already shown above, so a repeated 'Correct …' line is left out
  if (q.explain && !(!ok && ['match', 'order', 'classify'].includes(q.type) && /^Correct/.test(q.explain))) more += `<div class="ex">${esc(q.explain)}</div>`;
  if (s.requeued) more += `<p class="sm muted">${esc(t('comesBack'))}</p>`;
  const last = run.i >= run.list.length - 1;
  return `<div class="sheet"><div class="col g8"><div class="st ${ok ? 'ok' : part ? 'mid' : 'no'}">${svg(ok ? 'check' : part ? 'target' : 'close')}<span>${esc(title)}</span></div>${ans}${more}</div>
    <button class="btn" data-a="next">${esc(t(last ? 'finish' : 'next'))}</button></div>`;
}
ACT.next = () => { const run = A.cur.args.run; if (run.i >= run.list.length - 1) { finish(run); return; } run.i++; A.render(); };
ACT.quit = () => askQuit();
function askQuit() {
  const run = A.cur.args.run;
  A.modal(`<h3>${esc(t('quitQ'))}</h3><p>${esc(t('quitP'))}</p><div class="btns"><button class="btn" data-m="stay">${esc(t('stay'))}</button><button class="btn q" data-m="leave">${esc(t('leave'))}</button></div>`,
    { leave: () => { run.done = true; A.back(); } });
}
A.askQuit = askQuit;
ACT.report = () => {
  const run = A.cur.args.run, q = run.list[run.i].q;
  const m = A.modal(`<h3>${esc(t('reportT'))}</h3><p>${esc(t('reportP'))}</p><textarea class="inp" id="rtxt" aria-label="${esc(t('report'))}"></textarea><div class="btns"><button class="btn" id="rsend">${esc(t('send'))}</button><button class="btn q" data-m="x">${esc(t('later'))}</button></div>`);
  m.querySelector('#rsend').addEventListener('click', () => {
    const text = m.querySelector('#rtxt').value.trim(); if (text.length < 3) return;
    A.api('report', { stage: S.stage, subject: run.sub, qid: q.id, text }).then(() => { A.closeModal(); A.toast(t('thanksReport')); }).catch(() => A.toast(t('netErr')));
  });
};

// ---------- result ----------
function finish(run) {
  if (run.done) return;
  run.done = true;
  const firstTry = run.list.filter(x => !x.again).length;
  const scores = run.results.slice(0, firstTry).map(x => x == null ? 0 : x);
  const got = scores.reduce((a, b) => a + b, 0);
  const res = { got: Math.round(got), of: firstTry, pct: firstTry ? got / firstTry : 0, secs: Math.round((Date.now() - run.started) / 1000), xp: A.P.xp - run.xp0, sub: run.sub, wrong: (A.P.wrong[A.bkey(S.stage, run.sub)] || []).length };
  Snd.done();
  A.go('result', { res, again: { sub: run.sub, mode: run.mode, unit: run.unit, exam: run.exam } }, { replace: true });
}
SCREENS.result = a => {
  const r = a.res, tier = r.pct >= 0.8 ? 'ex' : r.pct >= 0.5 ? 'gd' : 'kp';
  const nm = A.firstName(), key = tier === 'ex' ? 'outstanding' : tier === 'gd' ? 'goodT' : 'keepT';
  const said = nm ? t(key, { n: nm }) : t(key, { n: '' }).replace(/(,| يا) !/, '!');
  const mm = Math.floor(r.secs / 60) + ':' + String(r.secs % 60).padStart(2, '0');
  const row = (i, l, v) => `<div><span class="muted">${svg(i)}</span><span class="tx">${esc(l)}</span><b class="ltr">${esc(v)}</b></div>`;
  return `<div class="panel res"><img src="${IMG(tier === 'ex' ? 'celebrate' : tier === 'gd' ? 'thumbs' : 'support')}" alt=""></div>
   <div class="scroll nonav slim col g24"><div><h1 class="big">${esc(t('xOfY', { a: r.got, b: r.of }))}</h1><p class="t17 muted" style="font-weight:400">${esc(said)} ${esc(t(tier === 'ex' ? 'excellentP' : tier === 'gd' ? 'goodP' : 'keepP'))}</p></div>
    <div class="rows">${row('clock', t('time'), mm)}${row('star', t('xp'), '+' + r.xp)}${row('chart', t('dayStreak'), A.streak())}</div></div>
   <div class="acts slimb">${tier === 'kp' ? `<button class="btn" data-a="resAgain">${esc(t('tryAgain'))}</button>` : r.wrong ? `<button class="btn" data-a="resReview">${esc(t('review'))}</button>` : `<button class="btn" data-a="resDone">${esc(t('done'))}</button>`}
    ${tier === 'kp' && r.wrong ? `<button class="btn q" data-a="resReview">${esc(t('review'))}</button>` : tier !== 'kp' && r.wrong ? `<button class="btn q" data-a="resDone">${esc(t('done'))}</button>` : ''}</div>`;
};
ACT.resDone = () => A.back() || A.go('home', {}, { reset: true });
ACT.resAgain = () => { const a = A.cur.args.again; start(a); };
ACT.resReview = () => start({ sub: A.cur.args.res.sub, mode: 'mistakes' });
window.IGQuiz = { start, grade, parseNum, norm, same, prep, ready };
})();
