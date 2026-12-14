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
  const dots = run.list.map((x, i) => { const r = run.results[i]; return `<i class="${i === run.i ? 'cur' : r == null ? '' : r >= 0.999 ? 'ok' : 'no'}"></i>`; }).join('');
  const marks = q.marks || 1;
  const head = `<div class="qtop"><button class="ib" data-a="quit" aria-label="Close">${svg('close', 2.4)}</button><div class="dots">${n <= 16 ? dots : `<i class="cur" style="flex:${run.i + 1}"></i><i style="flex:${n - run.i - 1}"></i>`}</div>
    ${run.deadline ? `<span class="timer" id="timer">${svg('clock', 2.4)}<span></span></span>` : ''}</div>`;
  const typeLbl = q.type === 'tf' ? t('tf') : '';
  const tx = q.text && run.texts[q.text], prevTx = run.i > 0 && run.list[run.i - 1].q.text === q.text;
  if (tx && s.txOpen == null) s.txOpen = !prevTx;
  const txHtml = tx ? `<div class="rtext ${s.txOpen ? 'open' : ''}"><button class="rt-h" data-a="txToggle"><b>${esc(tx.title)}</b><span>${esc(t(s.txOpen ? 'hideText' : 'showText'))}</span></button>${s.txOpen ? `<div class="rt-b q-text" dir="ltr">${(tx.intro ? `<p class="rt-i">${nl(tx.intro)}</p>` : '') + tx.body.split(/\n\n+/).map(p => /^[A-H] /.test(p) && tx.lettered ? `<p><b class="rt-k">${p[0]}</b>${nl(p.slice(2))}</p>` : `<p>${nl(p)}</p>`).join('')}</div>` : ''}</div>` : '';
  const card = `<div class="qwrap">${txHtml}<div class="qcard" key="${esc(q.id)}"><div class="qh"><span>${esc(t('question', { a: run.i + 1, b: n }))}</span><span style="color:var(--dim)">${esc(marks > 1 ? t('marks', { n: marks }) : t('mark', { n: 1 }))}</span></div>
    ${q.type === 'fill' ? `<div class="qq q-text fillq ${q.wide ? 'notes' : ''}" dir="auto">${fillHtml(q, s)}</div>` : `<p class="qq q-text" dir="auto">${nl(q.q)}</p>`}${q.fig && window.OozFig ? `<div class="qfig">${window.OozFig.render(q.fig)}</div>` : ''}${typeLbl ? `<div class="muted" style="margin-top:8px;font-size:12px;font-weight:700">${esc(typeLbl)}</div>` : ''}</div></div>`;
  return `${head}<div class="scroll nonav" id="qscroll" style="padding-bottom:180px">${card}<div class="ans ${q.type === 'mcq' ? 'mcq' : ''} ${q.type === 'mcq' && q.opts.every(o => String(o).length < 16) ? 'grid2' : ''}">${answerHtml(q, s)}</div>
    ${!s.checked && ['mcq', 'tf', 'num', 'short'].includes(q.type) ? `<div class="idle-bird"><img src="${IMG('thinking')}" alt=""></div>` : ''}
    <div style="text-align:center;padding-top:14px"><button class="muted" style="font-size:12.5px;font-weight:700;text-decoration:underline;text-underline-offset:3px" data-a="report">${svg('flag').replace('<svg', '<svg style="width:13px;height:13px;vertical-align:-2px"')} ${esc(t('report'))}</button></div></div>
    ${s.checked ? feedback(run, q, s) : `<div class="qfoot"><button class="btn" data-a="check" ${ready(q, s) ? '' : 'disabled'}>${esc(t('check'))}</button></div>`}`;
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
function answerHtml(q, s) {
  const c = s.checked;
  switch (q.type) {
    case 'mcq': return s.order.map((oi, k) => {
      let cls = s.pick === oi ? 'sel' : '';
      if (c) cls = oi === q.a ? 'ok' : s.pick === oi ? 'no' : 'dim';
      return `<button class="op ${cls}" data-a="pick" data-v="${oi}" ${c ? 'disabled' : ''}><span class="k">${KEYS[k]}</span><span dir="auto">${esc(q.opts[oi])}</span></button>`;
    }).join('');
    case 'tf': return [true, false].map(v => {
      let cls = s.pick === v ? 'sel' : '';
      if (c) cls = v === q.a ? 'ok' : s.pick === v ? 'no' : 'dim';
      return `<button class="op ${cls}" data-a="pickTf" data-v="${v}" ${c ? 'disabled' : ''}><span class="k">${v ? '✓' : '✗'}</span><span>${esc(v ? 'True' : 'False')}</span></button>`;
    }).join('');
    case 'num': case 'short':
      return `<div><input id="tin" class="inp ltr ${c ? (s.score >= 0.999 ? 'ok' : 'no') : ''}" ${q.type === 'num' ? 'inputmode="decimal"' : ''} autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="${esc(t('typeAnswer'))}" value="${esc(s.val || '')}" ${c ? 'readonly' : ''}>
        ${q.unit_label ? `<div class="hint ltr" style="text-align:start">(${esc(q.unit_label)})</div>` : ''}${q.type === 'num' && !c ? `<div class="hint">${esc(t('numHint'))}</div>` : ''}</div>`;
    case 'fill': return '';
    case 'essay':
      return `<div><textarea id="tin" class="inp ltr" placeholder="${esc(t('yourAnswer'))}" ${c ? 'readonly' : ''}>${esc(s.val || '')}</textarea><div class="hint">${esc(t('essayHint'))}</div></div>`;
    case 'match': {
      const used = new Set(Object.values(s.pairs));
      const tagOf = li => { const k = Object.keys(s.pairs).indexOf(String(li)); return k; };
      const colors = ['#E3C07A', '#7FD3C4', '#FFB36B', '#A9B7FF', '#FF9FB0', '#9FE0B0', '#F3D697', '#C9A7FF'];
      const left = q.pairs.map((p, li) => { const has = li in s.pairs; const k = Object.keys(s.pairs).map(Number).sort((a, b) => a - b).indexOf(li);
        const ok = c ? s.pairs[li] === li : null;
        return `<button class="tile ${s.sel === li ? 'sel' : ''} ${c ? (ok ? 'ok' : 'no') : ''}" data-a="mL" data-v="${li}" ${c ? 'disabled' : ''}>${has ? `<span class="tag" style="background:${colors[li % 8]}">${li + 1}</span>` : ''}${esc(p[0])}</button>`; }).join('');
      const right = s.right.map(ri => { const li = Object.keys(s.pairs).find(k => s.pairs[k] === ri);
        return `<button class="tile ${li != null ? 'done' : ''}" data-a="mR" data-v="${ri}" ${c ? 'disabled' : ''}>${li != null ? `<span class="tag" style="background:${colors[li % 8]}">${Number(li) + 1}</span>` : ''}${esc(q.pairs[ri][1])}</button>`; }).join('');
      return `<div class="hint" style="margin:0 0 4px">${esc(t('matchHint'))}</div><div class="mt"><div class="col">${left}</div><div class="col">${right}</div></div>
        ${c && s.score < 0.999 ? `<div class="card" style="padding:12px 14px;margin-top:6px;direction:ltr;font-size:13.5px;line-height:1.7"><b style="color:var(--mint)">${esc(t('correctIs'))}</b><br>${q.pairs.map(p => esc(p[0]) + ' → ' + esc(p[1])).join('<br>')}</div>` : ''}`;
    }
    case 'order': {
      const slots = q.items.map((_, k) => { const ii = s.seq[k]; const ok = c ? ii === k : null;
        return ii != null ? `<button class="tile ${c ? (ok ? 'ok' : 'no') : ''}" data-a="oOut" data-v="${k}" ${c ? 'disabled' : ''}><span class="tag" style="background:var(--gold)">${k + 1}</span>${esc(q.items[ii])}</button>` : `<div class="slot">${k + 1}</div>`; }).join('');
      const pool = s.pool.filter(ii => !s.seq.includes(ii)).map(ii => `<button data-a="oIn" data-v="${ii}">${esc(q.items[ii])}</button>`).join('');
      return `<div class="hint" style="margin:0 0 4px">${esc(t('orderHint'))}</div><div class="ord">${slots}</div>${c ? '' : `<div class="pool" style="margin-top:6px">${pool}</div>`}
        ${c && s.score < 0.999 ? `<div class="card" style="padding:12px 14px;margin-top:6px;direction:ltr;font-size:13.5px;line-height:1.7"><b style="color:var(--mint)">${esc(t('correctIs'))}</b><br>${q.items.map((x, i) => (i + 1) + '. ' + esc(x)).join('<br>')}</div>` : ''}`;
    }
    case 'classify': {
      const boxes = q.groups.map((g, gi) => `<button class="box" data-a="cBox" data-v="${gi}" ${c ? 'disabled' : ''}><h4>${esc(g.name)}</h4>${s.items.map((x, xi) => s.put[xi] === gi ? `<span class="it ${c ? (x.gi === gi ? 'ok' : 'no') : ''}">${esc(x.it)}</span>` : '').join('')}</button>`).join('');
      const pool = s.items.map((x, xi) => s.put[xi] == null ? `<button class="${s.sel === xi ? 'sel' : ''}" data-a="cItem" data-v="${xi}">${esc(x.it)}</button>` : '').join('');
      return `<div class="hint" style="margin:0 0 4px">${esc(t('classifyHint'))}</div>${c ? '' : `<div class="pool">${pool}</div>`}<div class="grp" style="grid-template-columns:repeat(${q.groups.length > 2 ? 1 : 2},minmax(0,1fr));margin-top:8px">${boxes}</div>
        ${c && s.score < 0.999 ? `<div class="card" style="padding:12px 14px;margin-top:6px;direction:ltr;font-size:13.5px;line-height:1.7">${q.groups.map(g => `<b style="color:var(--mint)">${esc(g.name)}:</b> ${g.items.map(esc).join(', ')}`).join('<br>')}</div>` : ''}`;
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
    return `<div class="sheet"><img class="pose" src="${IMG('reading')}" alt=""><h4 class="mid">${esc(t('model'))}</h4><div class="ex q-text">${nl(q.model)}</div>${q.explain ? `<div class="ex q-text" style="margin-top:8px">${nl(q.explain)}</div>` : ''}
      <div style="margin-top:12px;font-weight:700;font-size:13.5px">${esc(t('selfMark'))}</div><div class="marks">${Array.from({ length: m + 1 }, (_, k) => `<button data-a="selfMark" data-v="${k}">${k}/${m}</button>`).join('')}</div></div>`;
  }
  const g = s.score, ok = g >= 0.999, part = !ok && g > 0;
  const pose = ok ? 'celebrate' : 'support';
  const title = ok ? [t('right'), t('right2'), t('right3')][run.i % 3] : part ? t('partial') + ' · ' + Math.round(g * 100) + '%' : t('wrong');
  let body = '';
  if (!ok) {
    if (q.type === 'mcq') body += `<b>${esc(t('correctIs'))}</b> <bdi dir="ltr">${esc(q.opts[q.a])}</bdi><br>`;
    if (q.type === 'tf') body += `<b>${esc(t('correctIs'))}</b> <bdi dir="ltr">${q.a ? 'True' : 'False'}</bdi><br>${q.fix ? `<b>${esc(t('correction'))}</b> <bdi dir="ltr">${esc(q.fix)}</bdi><br>` : ''}`;
    if (q.type === 'num') body += `<b>${esc(t('correctIs'))}</b> <bdi dir="ltr">${esc(fmtNum(q.a))}${q.unit_label ? ' ' + esc(q.unit_label) : ''}</bdi><br>`;
    if (q.type === 'short') body += `<b>${esc(t('correctIs'))}</b> <bdi dir="ltr">${esc(q.a[0])}</bdi><br>`;
    if (q.type === 'fill') body += q.pool ? `<b>${esc(t('acceptable'))}</b><br>${q.pool.map(p => '• ' + esc(p.a[0])).join('<br>')}<br>` : `<b>${esc(t('correctIs'))}</b> <bdi dir="ltr">${q.a.map(x => esc(x[0])).join(' · ')}</bdi><br>`;
  }
  if (q.type === 'essay') body += `<b>${esc(t('model'))}:</b> ${nl(q.model)}<br>`;
  if (q.explain) body += esc(q.explain);
  if (s.requeued) body += `<div style="margin-top:6px;color:var(--gold);font-size:12.5px;direction:${S.lang === 'ar' ? 'rtl' : 'ltr'};text-align:start">${esc(t('comesBack'))}</div>`;
  const last = run.i >= run.list.length - 1;
  return `<div class="sheet"><img class="pose" src="${IMG(pose)}" alt=""><h4 class="${ok ? 'ok' : part ? 'mid' : 'no'}">${esc(title)}</h4>${body ? `<div class="ex">${body}</div>` : ''}
    <div class="acts"><button class="btn" data-a="next">${esc(t(last ? 'finish' : 'next'))}</button></div></div>`;
}
ACT.next = () => { const run = A.cur.args.run; if (run.i >= run.list.length - 1) { finish(run); return; } run.i++; A.render(); };
ACT.quit = () => askQuit();
function askQuit() {
  const run = A.cur.args.run;
  A.modal(`<img class="pose" src="${IMG('thinking')}" alt=""><h3>${esc(t('quitQ'))}</h3><p>${esc(t('quitP'))}</p><div class="row"><button class="btn ghost" data-m="leave">${esc(t('leave'))}</button><button class="btn" data-m="stay">${esc(t('stay'))}</button></div>`,
    { leave: () => { run.done = true; A.back(); } });
}
A.askQuit = askQuit;
ACT.report = () => {
  const run = A.cur.args.run, q = run.list[run.i].q;
  const m = A.modal(`<h3>${esc(t('reportT'))}</h3><p>${esc(t('reportP'))}</p><textarea class="inp" id="rtxt" style="min-height:110px"></textarea><div class="row" style="margin-top:12px"><button class="btn ghost" data-m="x">${esc(t('later'))}</button><button class="btn" id="rsend">${esc(t('send'))}</button></div>`);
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
  const name = S.user ? S.user.name.split(/\s+/)[0] : t('student');
  const ring = tier === 'ex' ? `#F3D697 0deg,#D7A954 ${r.pct * 360}deg` : tier === 'gd' ? `#7FD3C4 0deg,#2FA697 ${r.pct * 360}deg` : `#FFB36B 0deg,#F28A1E ${Math.max(6, r.pct * 360)}deg`;
  const col = tier === 'ex' ? '' : tier === 'gd' ? 'color:#BFF3EA' : 'color:#FFD4A8';
  const conf = tier === 'ex' ? ['#E3C07A', '#7FD3C4', '#F28A1E', '#F3D697', '#7FD3C4', '#E3C07A', '#FFB36B'].map((c, i) => `<span class="cf" style="left:${8 + i * 14}%;background:${c};animation-delay:${(i * 0.45) % 2.2}s"></span>`).join('') : '';
  const mm = Math.floor(r.secs / 60) + ':' + String(r.secs % 60).padStart(2, '0');
  return `${conf}<div class="scroll nonav">
   <div class="res-ring"><div style="background:conic-gradient(from -90deg,${ring},rgba(255,255,255,.08) 0)"><div class="in"><div><div class="big ${tier === 'ex' ? 'sh' : ''}" style="${col}">${r.got}/${r.of}</div><div class="muted" style="margin-top:6px;font-size:13px;font-weight:700"><span class="ltr">${Math.round(r.pct * 100)}%</span> · ${esc(t(tier === 'ex' ? 'excellent' : tier === 'gd' ? 'good' : 'keep'))}</div></div></div></div></div>
   <img class="res-bird" src="${IMG(tier === 'ex' ? 'celebrate' : tier === 'gd' ? 'thumbs' : 'support')}" alt="">
   <div class="res-t"><h1>${esc(t(tier === 'ex' ? 'outstanding' : tier === 'gd' ? 'goodT' : 'keepT', { n: name }))}</h1><p>${esc(t(tier === 'ex' ? 'excellentP' : tier === 'gd' ? 'goodP' : 'keepP'))}</p>
    <div class="stats3"><div><b style="color:var(--mint)">+${r.xp}</b><span>${esc(t('xp'))}</span></div><div><b style="color:var(--gold)" class="ltr">${mm}</b><span>${esc(t('time'))}</span></div><div><b style="color:var(--peach)">${A.streak()}</b><span>${esc(t('dayStreak'))}</span></div></div></div>
   <div class="pad" style="display:flex;gap:10px;margin-top:20px">${r.wrong ? `<button class="btn ghost" data-a="resReview">${esc(t('review'))}</button>` : ''}<button class="btn" data-a="${tier === 'kp' ? 'resAgain' : 'resDone'}">${esc(t(tier === 'kp' ? 'tryAgain' : 'done'))}</button></div>
  </div>`;
};
ACT.resDone = () => A.back() || A.go('home', {}, { reset: true });
ACT.resAgain = () => { const a = A.cur.args.again; start(a); };
ACT.resReview = () => start({ sub: A.cur.args.res.sub, mode: 'mistakes' });
window.IGQuiz = { start, grade, parseNum, norm, same, prep, ready };
})();
