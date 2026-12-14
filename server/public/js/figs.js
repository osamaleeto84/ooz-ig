/* Ooz IG — question diagrams. A question may carry `fig`: a small description of a drawing.
   OozFig.render(fig) turns it into an SVG string. Givens are drawn in gold, the thing asked for in mint as “?”. */
(function (root) {
  'use strict';
  const C = { ink: '#F6F1E7', dim: '#8FA6A0', acc: '#E3C07A', ask: '#7FD3C4', fill: 'rgba(227,192,122,.10)', fill2: 'rgba(127,211,196,.12)', bg: 'none' };
  const R = Math.PI / 180;
  const f1 = (v) => Math.round(v * 10) / 10;
  const escx = (s) => String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

  function Pen(w, h) { this.w = w; this.h = h; this.o = []; }
  Pen.prototype = {
    line(x1, y1, x2, y2, c, sw, dash) { this.o.push(`<line x1="${f1(x1)}" y1="${f1(y1)}" x2="${f1(x2)}" y2="${f1(y2)}" stroke="${c || C.ink}" stroke-width="${sw || 2}" stroke-linecap="round"${dash ? ` stroke-dasharray="${dash}"` : ''}/>`); },
    poly(pts, c, fill, sw, dash) { this.o.push(`<polygon points="${pts.map(p => f1(p[0]) + ',' + f1(p[1])).join(' ')}" fill="${fill || 'none'}" stroke="${c || C.ink}" stroke-width="${sw || 2}" stroke-linejoin="round"${dash ? ` stroke-dasharray="${dash}"` : ''}/>`); },
    path(d, c, fill, sw, dash) { this.o.push(`<path d="${d}" fill="${fill || 'none'}" stroke="${c || C.ink}" stroke-width="${sw || 2}" stroke-linejoin="round" stroke-linecap="round"${dash ? ` stroke-dasharray="${dash}"` : ''}/>`); },
    circle(x, y, r, c, fill, sw, dash) { this.o.push(`<circle cx="${f1(x)}" cy="${f1(y)}" r="${f1(r)}" fill="${fill || 'none'}" stroke="${c || C.ink}" stroke-width="${sw == null ? 2 : sw}"${dash ? ` stroke-dasharray="${dash}"` : ''}/>`); },
    dot(x, y, c, r) { this.o.push(`<circle cx="${f1(x)}" cy="${f1(y)}" r="${r || 3.5}" fill="${c || C.ink}"/>`); },
    text(x, y, s, c, size, anchor, weight, italic) {
      if (s == null || s === '') return;
      this.o.push(`<text x="${f1(x)}" y="${f1(y)}" fill="${c || C.ink}" font-size="${size || 14}" font-weight="${weight || 700}" text-anchor="${anchor || 'middle'}" dominant-baseline="central"${italic ? ' font-style="italic"' : ''}>${escx(s)}</text>`);
    },
    // angle mark at vertex v between rays to p and q; label placed in the middle
    angle(v, p, q, lbl, c, r) {
      r = r || 22;
      let a1 = Math.atan2(p[1] - v[1], p[0] - v[0]), a2 = Math.atan2(q[1] - v[1], q[0] - v[0]);
      let d = a2 - a1; while (d <= -Math.PI) d += 2 * Math.PI; while (d > Math.PI) d -= 2 * Math.PI;
      const s = [v[0] + r * Math.cos(a1), v[1] + r * Math.sin(a1)], e = [v[0] + r * Math.cos(a1 + d), v[1] + r * Math.sin(a1 + d)];
      this.path(`M${f1(s[0])},${f1(s[1])} A${r},${r} 0 0,${d > 0 ? 1 : 0} ${f1(e[0])},${f1(e[1])}`, c || C.acc, 'none', 1.8);
      const m = a1 + d / 2, lr = r + 8 + (String(lbl || '').length > 4 ? 10 + (String(lbl).length - 4) * 3 : 4) + (Math.abs(d) < 0.7 ? 14 : 0) + (Math.abs(d) < 0.45 ? 12 : 0);
      this.text(v[0] + lr * Math.cos(m), v[1] + lr * Math.sin(m), lbl, c || C.acc, 13);
    },
    reflex(v, p, q, lbl, c, r) { // the larger angle going the other way round
      r = r || 20;
      let a1 = Math.atan2(p[1] - v[1], p[0] - v[0]), a2 = Math.atan2(q[1] - v[1], q[0] - v[0]);
      let d = a2 - a1; while (d < 0) d += 2 * Math.PI;
      const s = [v[0] + r * Math.cos(a1), v[1] + r * Math.sin(a1)], e = [v[0] + r * Math.cos(a2), v[1] + r * Math.sin(a2)];
      this.path(`M${f1(s[0])},${f1(s[1])} A${r},${r} 0 ${d > Math.PI ? 1 : 0},1 ${f1(e[0])},${f1(e[1])}`, c || C.acc, 'none', 1.8);
      const m = a1 + d / 2; this.text(v[0] + (r + 14) * Math.cos(m), v[1] + (r + 14) * Math.sin(m), lbl, c || C.acc, 13);
    },
    right(v, p, q, c) {
      const u = unit(v, p), w = unit(v, q), s = 11;
      this.path(`M${f1(v[0] + u[0] * s)},${f1(v[1] + u[1] * s)} L${f1(v[0] + (u[0] + w[0]) * s)},${f1(v[1] + (u[1] + w[1]) * s)} L${f1(v[0] + w[0] * s)},${f1(v[1] + w[1] * s)}`, c || C.ink, 'none', 1.6);
    },
    tick(p, q, n) { // equal-length marks on segment pq
      const m = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2], u = unit(p, q), nn = [-u[1], u[0]];
      for (let i = 0; i < (n || 1); i++) { const o = (i - ((n || 1) - 1) / 2) * 5; const c = [m[0] + u[0] * o, m[1] + u[1] * o]; this.line(c[0] - nn[0] * 6, c[1] - nn[1] * 6, c[0] + nn[0] * 6, c[1] + nn[1] * 6, C.ink, 1.6); }
    },
    arrowhead(x, y, ang, c, s) { s = s || 9; const a = ang * R; this.poly([[x, y], [x - s * Math.cos(a - .45), y - s * Math.sin(a - .45)], [x - s * Math.cos(a + .45), y - s * Math.sin(a + .45)]], c || C.ink, c || C.ink, 1); },
    arrow(x1, y1, x2, y2, c, sw) { this.line(x1, y1, x2, y2, c, sw || 2); this.arrowhead(x2, y2, Math.atan2(y2 - y1, x2 - x1) / R, c); },
    side(p, q, lbl, out, c) { // label a side, pushed away from point `out`
      if (!lbl) return;
      const m = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2]; let nrm = [-(q[1] - p[1]), q[0] - p[0]]; const L = Math.hypot(nrm[0], nrm[1]) || 1; nrm = [nrm[0] / L, nrm[1] / L];
      if (out && ((m[0] - out[0]) * nrm[0] + (m[1] - out[1]) * nrm[1]) < 0) nrm = [-nrm[0], -nrm[1]];
      const off = 12 + Math.min(26, String(lbl).length * 2.4) * Math.abs(nrm[0]);
      this.text(m[0] + nrm[0] * off, m[1] + nrm[1] * off, lbl, c || C.ink, 13);
    },
    svg(note) {
      if (note) this.text(this.w - 6, this.h - 8, note, C.dim, 10, 'end', 600, true);
      return `<svg class="figsvg" viewBox="0 0 ${this.w} ${this.h}" xmlns="http://www.w3.org/2000/svg" role="img" direction="ltr" font-family="Manrope, Alexandria, sans-serif" style="direction:ltr;unicode-bidi:isolate;width:100%;max-width:${Math.max(240, this.w)}px;height:auto;display:block;margin:0 auto">${this.o.join('')}</svg>`;
    }
  };
  function unit(a, b) { const dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy) || 1; return [dx / L, dy / L]; }
  const num = (s) => { const m = String(s == null ? '' : s).match(/-?\d+(\.\d+)?/); return m ? parseFloat(m[0]) : null; };
  const col = (l) => (String(l || '').includes('?') || /^[a-z]$/.test(String(l || '')) ? C.ask : C.acc);
  // fit a set of points into the box with padding (keeps proportions)
  function fit(pts, w, h, pad) {
    const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]);
    const mx = Math.min(...xs), Mx = Math.max(...xs), my = Math.min(...ys), My = Math.max(...ys);
    const s = Math.min((w - 2 * pad) / ((Mx - mx) || 1), (h - 2 * pad) / ((My - my) || 1));
    const ox = (w - (Mx - mx) * s) / 2, oy = (h - (My - my) * s) / 2;
    return pts.map(p => [ox + (p[0] - mx) * s, oy + (p[1] - my) * s]);
  }
  const NTS = 'Not to scale';

  const K = {};
  // triangle: ang = shape angles at A,B,C; v = vertex names; a = angle labels; s = side labels [BC, CA, AB]; r = right-angle vertex index; eq = equal sides
  K.tri = (f) => {
    const g = f.ang || [60, 60, 60], A = [0, 0], B = [1, 0];
    const tA = g[0] * R, tB = g[1] * R, c = Math.sin(g[2] * R) || .5, b = Math.sin(tB) / c;
    const Cp = [b * Math.cos(tA), -b * Math.sin(tA)];
    const P = new Pen(320, 210), [a1, b1, c1] = fit([A, B, Cp], 320, 210, 42), cen = [(a1[0] + b1[0] + c1[0]) / 3, (a1[1] + b1[1] + c1[1]) / 3];
    P.poly([a1, b1, c1], C.ink, C.fill);
    const V = [a1, b1, c1], other = (i) => [V[(i + 1) % 3], V[(i + 2) % 3]];
    (f.v || []).forEach((n, i) => { if (!n) return; const u = unit(cen, V[i]); P.text(V[i][0] + u[0] * 16, V[i][1] + u[1] * 16, n, C.ink, 15, 'middle', 800); });
    if (f.r != null) { const [p, q] = other(f.r); P.right(V[f.r], p, q); }
    (f.a || []).forEach((l, i) => { if (l && i !== f.r) { const [p, q] = other(i); P.angle(V[i], p, q, l, col(l), 24); } });
    const S = f.s || []; if (S[0]) P.side(b1, c1, S[0], cen, col(S[0])); if (S[1]) P.side(c1, a1, S[1], cen, col(S[1])); if (S[2]) P.side(a1, b1, S[2], cen, col(S[2]));
    (f.eq || []).forEach(k => { const pr = [[b1, c1], [c1, a1], [a1, b1]][k]; P.tick(pr[0], pr[1], 1); });
    return P.svg(NTS);
  };
  // angles on a straight line: deg = first angle (shape), a = [label1, label2]
  K.line = (f) => {
    const P = new Pen(320, 150), v = [160, 115], d = (f.deg || 60) * R, e = [v[0] + 130 * Math.cos(Math.PI - d), v[1] - 130 * Math.sin(Math.PI - d)];
    P.line(20, v[1], 300, v[1]); P.line(v[0], v[1], e[0], e[1]); P.dot(v[0], v[1]);
    P.angle(v, [20, v[1]], e, f.a[0], col(f.a[0]), 26); P.angle(v, e, [300, v[1]], f.a[1], col(f.a[1]), 26);
    return P.svg(NTS);
  };
  // angles around a point: deg = shape angles, a = labels
  K.point = (f) => {
    const P = new Pen(300, 220), v = [150, 110]; let t = -90, rays = [];
    const dg = f.deg; dg.forEach(x => { rays.push(t); t += x; });
    rays.forEach(r => P.line(v[0], v[1], v[0] + 90 * Math.cos(r * R), v[1] + 90 * Math.sin(r * R)));
    P.dot(v[0], v[1]);
    rays.forEach((r, i) => { const r2 = rays[(i + 1) % rays.length]; const p = [v[0] + 90 * Math.cos(r * R), v[1] + 90 * Math.sin(r * R)], q = [v[0] + 90 * Math.cos(r2 * R), v[1] + 90 * Math.sin(r2 * R)];
      const rr = 18 + i * 9; if (dg[i] > 180) P.reflex(v, p, q, f.a[i], col(f.a[i]), rr); else P.angle(v, p, q, f.a[i], col(f.a[i]), rr); });
    return P.svg(NTS);
  };
  // parallel lines and a transversal. t = acute angle the transversal makes; marks: [[line 0|1, corner 'tl'|'tr'|'bl'|'br', label]]
  K.par = (f) => {
    const P = new Pen(330, 220), y = [70, 160], t = (f.t || 60) * R, k = 1 / Math.tan(t);
    const X = (yy) => 165 + (115 - yy) * k;
    P.line(25, y[0], 305, y[0]); P.line(25, y[1], 305, y[1]);
    [0, 1].forEach(i => { P.arrowhead(240, y[i], 0, C.ink, 9); });
    P.line(X(15), 15, X(205), 205);
    const I = [[X(y[0]), y[0]], [X(y[1]), y[1]]];
    (f.lab || []).forEach((l, i) => { if (!l) return; const yy = y[i]; P.text(18, yy - 12, l[0], C.ink, 14, 'start', 800); P.text(312, yy - 12, l[1], C.ink, 14, 'end', 800); });
    (f.pts || []).forEach((n, i) => { if (n) P.text(I[i][0] - 14, I[i][1] - 14, n, C.ink, 14, 'middle', 800); });
    (f.marks || []).forEach(m => {
      const v = I[m[0]], up = [X(v[1] - 60), v[1] - 60], dn = [X(v[1] + 60), v[1] + 60], L = [v[0] - 60, v[1]], Rr = [v[0] + 60, v[1]];
      const pr = { tl: [L, up], tr: [up, Rr], bl: [dn, L], br: [Rr, dn] }[m[1]];
      P.angle(v, pr[0], pr[1], m[2], col(m[2]), 20);
    });
    return P.svg(NTS);
  };
  // regular polygon: n sides, mark 'int' | 'ext'
  K.poly = (f) => {
    const n = Math.max(3, Math.min(24, f.n || 6)), P = new Pen(300, 230), cx = 150, cy = 118, r = 86, pts = [];
    for (let i = 0; i < n; i++) { const a = (-90 + 180 / n + i * 360 / n) * R; pts.push([cx + r * Math.cos(a), cy + r * Math.sin(a)]); }
    P.poly(pts, C.ink, C.fill);
    const A = pts[n - 1 >= 1 ? Math.floor(n / 2) : 0], i0 = Math.floor(n / 2), prev = pts[(i0 - 1 + n) % n], next = pts[(i0 + 1) % n];
    if (f.mark === 'int') P.angle(A, prev, next, f.lbl || '?', col(f.lbl || '?'), 20);
    if (f.mark === 'ext') { const u = unit(prev, A), e = [A[0] + u[0] * 60, A[1] + u[1] * 60]; P.line(A[0], A[1], e[0], e[1], C.ink, 2, '5 4'); P.angle(A, e, next, f.lbl || '?', col(f.lbl || '?'), 22); }
    if (f.lblN) P.text(cx, cy, f.lblN, C.dim, 12);
    return P.svg();
  };
  // circle theorems
  K.circ = (f) => {
    const P = new Pen(300, 250), O = [150, 128], r = 92, at = (d) => [O[0] + r * Math.cos(d * R), O[1] + r * Math.sin(d * R)];
    P.circle(O[0], O[1], r, C.ink, 'none', 2);
    const nm = (p, s, dx, dy) => { const u = unit(O, p); P.text(p[0] + u[0] * 14 + (dx || 0), p[1] + u[1] * 14 + (dy || 0), s, C.ink, 14, 'middle', 800); };
    const g = f.g, ask = '?';
    if (f.t === 'segment') { const A = at(160), B = at(20), Cc = at(-60), D = at(-125);
      P.poly([A, B], C.ink); P.line(A[0], A[1], Cc[0], Cc[1]); P.line(B[0], B[1], Cc[0], Cc[1]); P.line(A[0], A[1], D[0], D[1]); P.line(B[0], B[1], D[0], D[1]);
      nm(A, 'A'); nm(B, 'B'); nm(Cc, 'C'); nm(D, 'D'); P.angle(D, A, B, g, C.acc, 22); P.angle(Cc, A, B, ask, C.ask, 22); }
    if (f.t === 'cyclic') { const A = at(200), B = at(-80), Cc = at(-10), D = at(110);
      P.poly([A, B, Cc, D], C.ink, C.fill); nm(A, 'A'); nm(B, 'B'); nm(Cc, 'C'); nm(D, 'D'); P.angle(A, B, D, g, C.acc, 22); P.angle(Cc, D, B, ask, C.ask, 22); }
    if (f.t === 'centre') { const A = at(200), B = at(-20); P.dot(O[0], O[1]); P.text(O[0], O[1] + 16, 'O', C.ink, 14, 'middle', 800);
      P.poly([A, B, O], C.ink, C.fill); nm(A, 'A'); nm(B, 'B'); P.angle(A, B, O, g, C.acc, 26); P.angle(O, A, B, ask, C.ask, 20); }
    if (f.t === 'tangents') { // T outside on the right
      const P2 = new Pen(330, 250), O2 = [120, 125], r2 = 80, T = [300, 125], d = Math.hypot(T[0] - O2[0], 0), al = Math.acos(r2 / d);
      const A = [O2[0] + r2 * Math.cos(-al), O2[1] + r2 * Math.sin(-al)], B = [O2[0] + r2 * Math.cos(al), O2[1] + r2 * Math.sin(al)];
      P2.circle(O2[0], O2[1], r2); P2.dot(O2[0], O2[1]); P2.text(O2[0] - 12, O2[1], 'O', C.ink, 14, 'middle', 800);
      P2.line(T[0], T[1], A[0], A[1]); P2.line(T[0], T[1], B[0], B[1]); P2.line(A[0], A[1], B[0], B[1], C.ink, 1.6, '5 4');
      P2.text(A[0], A[1] - 14, 'A', C.ink, 14, 'middle', 800); P2.text(B[0], B[1] + 14, 'B', C.ink, 14, 'middle', 800); P2.text(T[0] + 12, T[1], 'T', C.ink, 14, 'start', 800);
      P2.angle(T, A, B, g, C.acc, 30); P2.angle(A, T, B, ask, C.ask, 22); return P2.svg(NTS); }
    if (f.t === 'altseg') { const A = at(90), B = at(-20), Cc = at(-140);
      P.line(A[0] - 120, A[1], A[0] + 120, A[1]); P.line(A[0], A[1], B[0], B[1]); P.line(A[0], A[1], Cc[0], Cc[1]); P.line(B[0], B[1], Cc[0], Cc[1]);
      nm(A, 'A', 0, 4); nm(B, 'B'); nm(Cc, 'C'); P.angle(A, [A[0] + 100, A[1]], B, g, C.acc, 30); P.angle(Cc, A, B, ask, C.ask, 22); }
    return P.svg(NTS);
  };
  K.rect = (f) => {
    const w = num(f.w) || 4, h = num(f.h) || 3, P = new Pen(320, 200), s = Math.min(220 / w, 130 / h), W = Math.max(70, w * s), H = Math.max(45, h * s), x = (320 - W) / 2, y = (200 - H) / 2;
    const pts = [[x, y], [x + W, y], [x + W, y + H], [x, y + H]]; P.poly(pts, C.ink, C.fill);
    [0, 1, 2, 3].forEach(i => P.right(pts[i], pts[(i + 1) % 4], pts[(i + 3) % 4]));
    P.text(x + W / 2, y + H + 16, f.lw, col(f.lw), 13); P.text(x + W + 10, y + H / 2, f.lh, col(f.lh), 13, 'start');
    if (f.semi) { P.path(`M${f1(x + W)},${f1(y)} A${f1(H / 2)},${f1(H / 2)} 0 0,1 ${f1(x + W)},${f1(y + H)}`, C.ink, C.fill, 2); }
    return P.svg(f.semi || f.nts ? NTS : '');
  };
  K.trap = (f) => {
    const P = new Pen(320, 200), a = num(f.a) || 5, b = num(f.b) || 9, h = num(f.h) || 4, s = Math.min(230 / Math.max(a, b), 120 / h), A = a * s, B = b * s, H = Math.max(50, h * s), x0 = (320 - B) / 2, y0 = (200 - H) / 2;
    const top = [[x0 + (B - A) / 2, y0], [x0 + (B - A) / 2 + A, y0]], bot = [[x0 + B, y0 + H], [x0, y0 + H]];
    P.poly([top[0], top[1], bot[0], bot[1]], C.ink, C.fill); P.line(top[0][0], y0, top[0][0], y0 + H, C.dim, 1.6, '5 4'); P.right([top[0][0], y0 + H], [top[0][0], y0], [x0 + B, y0 + H], C.dim);
    P.text(160, y0 - 13, f.a, col(f.a), 13); P.text(160, y0 + H + 15, f.b, col(f.b), 13); P.text(top[0][0] + 6, y0 + H / 2, f.h, col(f.h), 13, 'start');
    return P.svg(NTS);
  };
  K.para = (f) => {
    const P = new Pen(320, 190), sl = 50, W = 190, H = 100, x0 = 45, y0 = 45, pts = [[x0 + sl, y0], [x0 + sl + W, y0], [x0 + W, y0 + H], [x0, y0 + H]];
    P.poly(pts, C.ink, C.fill); P.line(x0 + sl, y0, x0 + sl, y0 + H, C.dim, 1.6, '5 4'); P.right([x0 + sl, y0 + H], [x0 + sl, y0], [x0 + W, y0 + H], C.dim);
    P.text(x0 + W / 2, y0 + H + 15, f.b, col(f.b), 13); P.text(x0 + sl + 6, y0 + H / 2, f.h, col(f.h), 13, 'start');
    return P.svg(NTS);
  };
  K.trib = (f) => { // triangle with base and perpendicular height
    const P = new Pen(320, 200), A = [60, 160], B = [260, 160], T = [120, 40];
    P.poly([A, B, T], C.ink, C.fill); P.line(T[0], T[1], T[0], 160, C.dim, 1.6, '5 4'); P.right([T[0], 160], T, B, C.dim);
    P.text(160, 177, f.b, col(f.b), 13); P.text(T[0] + 6, 105, f.h, col(f.h), 13, 'start');
    return P.svg(NTS);
  };
  K.circle = (f) => {
    const P = new Pen(260, 210), O = [130, 105]; P.circle(O[0], O[1], 80, C.ink, C.fill); P.dot(O[0], O[1]);
    if (f.d) { P.line(50, 105, 210, 105); P.text(130, 92, f.d, col(f.d), 13); } else { P.line(O[0], O[1], O[0] + 80, O[1]); P.text(O[0] + 40, O[1] - 12, f.r, col(f.r), 13); }
    return P.svg();
  };
  K.sector = (f) => {
    const P = new Pen(300, 230), O = [150, 175], r = 130, d = Math.max(15, Math.min(330, f.deg || 60)), a0 = -90 - d / 2, a1 = -90 + d / 2;
    const A = [O[0] + r * Math.cos(a0 * R), O[1] + r * Math.sin(a0 * R)], B = [O[0] + r * Math.cos(a1 * R), O[1] + r * Math.sin(a1 * R)];
    const sc = d > 180 ? Math.min(1, 95 / r) : 1, rr = r * sc, A2 = [O[0] + rr * Math.cos(a0 * R), O[1] + rr * Math.sin(a0 * R) - (d > 180 ? 60 : 0)], B2 = [O[0] + rr * Math.cos(a1 * R), O[1] + rr * Math.sin(a1 * R) - (d > 180 ? 60 : 0)], O2 = [O[0], O[1] - (d > 180 ? 60 : 0)];
    P.path(`M${f1(O2[0])},${f1(O2[1])} L${f1(A2[0])},${f1(A2[1])} A${f1(rr)},${f1(rr)} 0 ${d > 180 ? 1 : 0},1 ${f1(B2[0])},${f1(B2[1])} Z`, C.ink, C.fill, 2);
    P.dot(O2[0], O2[1]); if (f.o) P.text(O2[0], O2[1] + 15, f.o, C.ink, 14, 'middle', 800);
    if (f.a) { P.text(A2[0] - 10, A2[1] - 6, f.a, C.ink, 14, 'end', 800); P.text(B2[0] + 10, B2[1] - 6, f.b || 'B', C.ink, 14, 'start', 800); }
    P.side(O2, A2, f.r, B2, col(f.r)); P.angle(O2, A2, B2, '', col(f.th), 22); P.text(O2[0], O2[1] - 58 * (d > 180 ? .6 : 1) - (d < 40 ? 24 : 0), f.th, col(f.th), 13);
    return P.svg(NTS);
  };
  K.cuboid = (f) => {
    const P = new Pen(320, 220), l = num(f.l) || 6, w = num(f.w) || 4, h = num(f.h) || 3, s = Math.min(170 / l, 110 / h, 150 / w), L = Math.max(60, l * s), H = Math.max(40, h * s), D = Math.max(30, w * s * .55), x0 = 50, y0 = 200 - 30 - H;
    const f0 = [[x0, y0], [x0 + L, y0], [x0 + L, y0 + H], [x0, y0 + H]], dx = D * .8, dy = -D * .6, b = f0.map(p => [p[0] + dx, p[1] + dy]);
    P.poly([f0[0], f0[1], b[1], b[0]], C.ink, f.open ? 'none' : C.fill2, 2, f.open ? '5 4' : null); P.poly(f0, C.ink, C.fill); P.poly([f0[1], b[1], b[2], f0[2]], C.ink, C.fill2);
    P.line(b[0][0], b[0][1], b[3][0], b[3][1], C.dim, 1.4, '5 4'); P.line(b[3][0], b[3][1], b[2][0], b[2][1], C.dim, 1.4, '5 4'); P.line(f0[3][0], f0[3][1], b[3][0], b[3][1], C.dim, 1.4, '5 4');
    P.text(x0 + L / 2, y0 + H + 15, f.l, col(f.l), 13); P.text(x0 + L + dx / 2 + 12, y0 + H + dy / 2 + 4, f.w, col(f.w), 13, 'start'); P.text(x0 - 8, y0 + H / 2, f.h, col(f.h), 13, 'end');
    return P.svg(NTS);
  };
  K.cyl = (f) => {
    const P = new Pen(280, 230), cx = 140, rx = 62, ry = 18, top = 40, bot = 190;
    P.path(`M${cx - rx},${top} L${cx - rx},${bot} A${rx},${ry} 0 0,0 ${cx + rx},${bot} L${cx + rx},${top}`, C.ink, C.fill, 2);
    P.o.push(`<ellipse cx="${cx}" cy="${top}" rx="${rx}" ry="${ry}" fill="${C.fill2}" stroke="${C.ink}" stroke-width="2"/>`);
    P.path(`M${cx - rx},${bot} A${rx},${ry} 0 0,1 ${cx + rx},${bot}`, C.dim, 'none', 1.4, '5 4');
    P.dot(cx, top, C.ink, 2.5); P.line(cx, top, cx + rx, top, col(f.r), 1.8); P.text(cx + rx / 2, top - ry - 10, f.r, col(f.r), 13);
    P.text(cx + rx + 10, (top + bot) / 2, f.h, col(f.h), 13, 'start');
    return P.svg(NTS);
  };
  K.cone = (f) => {
    const P = new Pen(280, 230), cx = 140, rx = 70, ry = 18, apex = [cx, 30], bot = 185;
    P.path(`M${cx - rx},${bot} L${apex[0]},${apex[1]} L${cx + rx},${bot} A${rx},${ry} 0 0,1 ${cx - rx},${bot}`, C.ink, C.fill, 2);
    P.path(`M${cx - rx},${bot} A${rx},${ry} 0 0,1 ${cx + rx},${bot}`, C.dim, 'none', 1.4, '5 4');
    P.line(cx, apex[1], cx, bot, C.dim, 1.6, '5 4'); P.right([cx, bot], [cx, apex[1]], [cx + rx, bot], C.dim);
    P.line(cx, bot, cx + rx, bot, col(f.r), 1.8); P.text(cx + rx / 2, bot + 14, f.r, col(f.r), 13); P.text(cx - 14, (apex[1] + bot) / 2 + 14, f.h, col(f.h), 13, 'end');
    if (f.l) P.text(cx + rx / 2 + 12, (apex[1] + bot) / 2 - 6, f.l, col(f.l), 13, 'start');
    return P.svg(NTS);
  };
  K.prism = (f) => { // triangular prism with cross-section area and length
    const P = new Pen(320, 210), a = [50, 170], b = [130, 170], c = [90, 90], d = [150, -45];
    const A2 = [a[0] + d[0], a[1] + d[1]], B2 = [b[0] + d[0], b[1] + d[1]], C2 = [c[0] + d[0], c[1] + d[1]];
    P.poly([c, C2, B2, b], C.ink, C.fill2); P.poly([a, b, c], C.ink, C.fill); P.line(c[0], c[1], C2[0], C2[1]); P.line(a[0], a[1], A2[0], A2[1], C.dim, 1.4, '5 4'); P.line(A2[0], A2[1], C2[0], C2[1], C.dim, 1.4, '5 4'); P.line(A2[0], A2[1], B2[0], B2[1], C.dim, 1.4, '5 4');
    P.text(90, 145, f.A, col(f.A), 12); P.side(b, B2, f.l, c, col(f.l));
    return P.svg(NTS);
  };
  K.bear = (f) => {
    const P = new Pen(300, 240), A = [150, 140], d = f.deg || 60, L = 95, B = [A[0] + L * Math.sin(d * R), A[1] - L * Math.cos(d * R)];
    P.arrow(A[0], A[1] + 10, A[0], 22, C.ink, 1.8); P.text(A[0], 12, 'N', C.ink, 13, 'middle', 800);
    P.line(A[0], A[1], B[0], B[1]); P.dot(A[0], A[1]); P.dot(B[0], B[1]);
    const mm = (d <= 180 ? d / 2 + 180 : (d + 360) / 2) * R; P.text(A[0] + 24 * Math.sin(mm), A[1] - 24 * Math.cos(mm), f.a || 'A', C.ink, 15, 'middle', 800); P.text(B[0] + (B[0] > A[0] ? 14 : -14), B[1], f.b || 'B', C.ink, 15, 'middle', 800);
    if (d > 180) P.reflex(A, [A[0], 30], B, f.lbl, col(f.lbl), 24); else P.angle(A, [A[0], 30], B, f.lbl, col(f.lbl), 24);
    return P.svg(NTS);
  };
  // coordinate grid with points; m = mirror line 'x=0'|'y=0'|'y=x'|'y=-x'; o = mark origin as centre
  K.grid = (f) => {
    const pts = f.pts || [], xs = pts.map(p => p[0]).concat([0]), ys = pts.map(p => p[1]).concat([0]);
    const lo = Math.min(-2, ...xs, ...ys) - 1, hi = Math.max(2, ...xs, ...ys) + 1, n = Math.max(hi, -lo), a = -Math.min(n, 10), b = Math.min(n, 10);
    const P = new Pen(280, 280), s = 240 / (b - a), X = (x) => 20 + (x - a) * s, Y = (y) => 260 - (y - a) * s;
    for (let i = a; i <= b; i++) { P.line(X(i), Y(a), X(i), Y(b), 'rgba(246,241,231,.12)', 1); P.line(X(a), Y(i), X(b), Y(i), 'rgba(246,241,231,.12)', 1); }
    P.arrow(X(a), Y(0), X(b) + 6, Y(0), C.dim, 1.6); P.arrow(X(0), Y(a), X(0), Y(b) - 6, C.dim, 1.6);
    P.text(X(b) + 4, Y(0) - 12, 'x', C.dim, 12, 'end', 700, true); P.text(X(0) + 10, Y(b) - 2, 'y', C.dim, 12, 'start', 700, true);
    const step = (b - a) > 12 ? 2 : 1;
    for (let i = a + 1; i < b; i++) if (i && i % step === 0) { P.text(X(i), Y(0) + 11, i, C.dim, 9, 'middle', 600); P.text(X(0) - 8, Y(i), i, C.dim, 9, 'end', 600); }
    if (f.m === 'x=0') P.line(X(0), Y(a), X(0), Y(b), C.ask, 2.4, '7 5');
    if (f.m === 'y=0') P.line(X(a), Y(0), X(b), Y(0), C.ask, 2.4, '7 5');
    if (f.m === 'y=x') P.line(X(a), Y(a), X(b), Y(b), C.ask, 2.4, '7 5');
    if (f.m === 'y=-x') P.line(X(a), Y(b), X(b), Y(a), C.ask, 2.4, '7 5');
    if (f.mLbl) P.text(X(b) - 4, Y(b) + 12, f.mLbl, C.ask, 12, 'end');
    if (f.seg) P.line(X(pts[0][0]), Y(pts[0][1]), X(pts[1][0]), Y(pts[1][1]), C.acc, 2);
    pts.forEach(p => { P.dot(X(p[0]), Y(p[1]), C.acc, 4.5); if (p[2] && String(p[2]).length > 2) P.text(X(p[0]), Y(p[1]) - 13, p[2], C.acc, 12, 'middle', 800); else if (p[2]) { const rt = X(p[0]) > 190; P.text(X(p[0]) + (rt ? -9 : 9), Y(p[1]) - 11, p[2], C.acc, 13, rt ? 'end' : 'start', 800); } });
    return P.svg();
  };
  // robot on a square grid: w×h squares, start [x,y], facing dir
  K.robot = (f) => {
    const w = f.w || 8, h = f.h || 8, P = new Pen(280, 270), s = Math.min(240 / (w + 1), 230 / (h + 1)), X = (x) => 30 + x * s, Y = (y) => 240 - y * s;
    for (let i = 0; i <= w; i++) P.line(X(i), Y(0), X(i), Y(h), 'rgba(246,241,231,.18)', 1);
    for (let j = 0; j <= h; j++) P.line(X(0), Y(j), X(w), Y(j), 'rgba(246,241,231,.18)', 1);
    for (let i = 0; i <= w; i++) P.text(X(i), Y(0) + 12, i, C.dim, 9, 'middle', 600);
    for (let j = 0; j <= h; j++) P.text(X(0) - 9, Y(j), j, C.dim, 9, 'end', 600);
    const [sx, sy] = f.start; P.circle(X(sx), Y(sy), s * .32, C.acc, 'rgba(227,192,122,.25)', 2);
    if (f.dir) { const a = { N: -90, E: 0, S: 90, W: 180 }[f.dir]; P.arrow(X(sx), Y(sy), X(sx) + Math.cos(a * R) * s * .75, Y(sy) + Math.sin(a * R) * s * .75, C.acc, 2.4); }
    P.text(X(sx) + s * .42, Y(sy) - s * .42, 'start', C.acc, 10, 'start', 700);
    if (f.cap) P.text(140, 262, f.cap, C.dim, 11);
    return P.svg();
  };
  K.nline = (f) => {
    const a = f.from || 0, b = f.to || 10, P = new Pen(320, 90), X = (x) => 20 + (x - a) * (280 / (b - a));
    P.line(X(a) - 6, 45, X(b) + 6, 45); for (let i = a; i <= b; i++) { P.line(X(i), 39, X(i), 51, C.ink, 1.6); P.text(X(i), 64, i, C.dim, 11, 'middle', 600); }
    P.circle(X(f.start), 45, 7, C.acc, 'rgba(227,192,122,.3)', 2); P.text(X(f.start), 24, 'start', C.acc, 11);
    return P.svg();
  };
  // logic gates
  function gate(P, kind, x, y, inA, inB, out) { // x,y = left middle; width 70
    const k = kind.replace(/^N(?=AND|OR)/, ''), neg = /^N(AND|OR)$/.test(kind) || kind === 'NOT';
    if (k === 'AND') P.path(`M${x},${y - 26} L${x + 35},${y - 26} A26,26 0 0,1 ${x + 35},${y + 26} L${x},${y + 26} Z`, C.ink, C.fill, 2);
    if (k === 'OR' || k === 'XOR') { P.path(`M${x},${y - 26} Q${x + 45},${y - 26} ${x + 66},${y} Q${x + 45},${y + 26} ${x},${y + 26} Q${x + 15},${y} ${x},${y - 26} Z`, C.ink, C.fill, 2); if (k === 'XOR') P.path(`M${x - 8},${y - 26} Q${x + 7},${y} ${x - 8},${y + 26}`, C.ink, 'none', 2); }
    if (k === 'NOT') P.path(`M${x},${y - 22} L${x + 50},${y} L${x},${y + 22} Z`, C.ink, C.fill, 2);
    const ox = k === 'NOT' ? x + 50 : (k === 'AND' ? x + 61 : x + 66);
    if (neg) P.circle(ox + 5, y, 5, C.ink, 'none', 2);
    P.text(x + 26, y, k === 'NOT' ? '' : kind, C.dim, 10, 'middle', 800);
    return { inA: [x - (k === 'XOR' ? 8 : 0), k === 'NOT' ? y : y - 13], inB: [x - (k === 'XOR' ? 8 : 0), y + 13], out: [ox + (neg ? 10 : 0), y] };
  }
  K.gate = (f) => {
    const P = new Pen(300, 140), g = gate(P, f.g, 120, 70);
    const ins = f.g === 'NOT' ? [['A', g.inA]] : [['A', g.inA], ['B', g.inB]];
    ins.forEach(([n, p]) => { P.line(40, p[1], p[0], p[1]); P.text(30, p[1], n, C.acc, 15, 'end', 800); });
    P.line(g.out[0], 70, 250, 70); P.text(262, 70, 'X', C.ask, 15, 'start', 800);
    return P.svg();
  };
  // X = (A op1 B) op2 C  (op2 may be applied with C negated: nc)
  K.logic = (f) => {
    const P = new Pen(340, 190), g1 = gate(P, f.op1, 100, 60), g2 = gate(P, f.op2, 220, 105);
    P.line(30, g1.inA[1], g1.inA[0], g1.inA[1]); P.text(22, g1.inA[1], 'A', C.acc, 15, 'end', 800);
    P.line(30, g1.inB[1], g1.inB[0], g1.inB[1]); P.text(22, g1.inB[1], 'B', C.acc, 15, 'end', 800);
    P.path(`M${g1.out[0]},${g1.out[1]} L${195},${g1.out[1]} L${195},${g2.inA[1]} L${g2.inA[0]},${g2.inA[1]}`, C.ink, 'none', 2);
    if (f.nc) { const n = gate(P, 'NOT', 110, 150); P.line(30, 150, n.inA[0], 150); P.text(22, 150, 'C', C.acc, 15, 'end', 800); P.path(`M${n.out[0]},150 L195,150 L195,${g2.inB[1]} L${g2.inB[0]},${g2.inB[1]}`, C.ink, 'none', 2); }
    else { P.path(`M30,150 L195,150 L195,${g2.inB[1]} L${g2.inB[0]},${g2.inB[1]}`, C.ink, 'none', 2); P.text(22, 150, 'C', C.acc, 15, 'end', 800); }
    P.line(g2.out[0], g2.out[1], 318, g2.out[1]); P.text(326, g2.out[1], 'X', C.ask, 15, 'start', 800);
    return P.svg();
  };
  // grid map: cols letters, rows numbers (1 at the bottom), places [[name, 'C2']]
  K.map = (f) => {
    const cols = f.cols || 'ABCDE', rows = f.rows || 5, P = new Pen(300, 270), s = Math.min(250 / cols.length, 230 / rows), x0 = 32, y0 = 12;
    for (let i = 0; i <= cols.length; i++) P.line(x0 + i * s, y0, x0 + i * s, y0 + rows * s, 'rgba(246,241,231,.3)', 1.2);
    for (let j = 0; j <= rows; j++) P.line(x0, y0 + j * s, x0 + cols.length * s, y0 + j * s, 'rgba(246,241,231,.3)', 1.2);
    [...cols].forEach((c, i) => P.text(x0 + (i + .5) * s, y0 + rows * s + 13, c, C.acc, 13, 'middle', 800));
    for (let j = 1; j <= rows; j++) P.text(x0 - 12, y0 + (rows - j + .5) * s, j, C.acc, 13, 'middle', 800);
    (f.places || []).forEach(([n, sq]) => { const i = cols.indexOf(sq[0]), j = parseInt(sq.slice(1)); if (i < 0) return; const cx = x0 + (i + .5) * s, cy = y0 + (rows - j + .5) * s;
      P.o.push(`<rect x="${f1(cx - s / 2 + 3)}" y="${f1(cy - s / 2 + 3)}" width="${f1(s - 6)}" height="${f1(s - 6)}" rx="6" fill="rgba(127,211,196,.16)"/>`); P.text(cx, cy, n, C.ink, Math.min(12, s / 4.2), 'middle', 700); });
    return P.svg();
  };
  // one grid square of an OS-style map: e = easting, n = northing, fx/fy = fraction across/up
  K.gridref = (f) => {
    const P = new Pen(280, 250), x0 = 60, y0 = 25, s = 180;
    P.poly([[x0, y0], [x0 + s, y0], [x0 + s, y0 + s], [x0, y0 + s]], C.ink, C.fill, 2);
    for (let i = 1; i < 10; i++) { P.line(x0 + i * s / 10, y0 + s, x0 + i * s / 10, y0 + s - 6, C.dim, 1); P.line(x0, y0 + i * s / 10, x0 + 6, y0 + i * s / 10, C.dim, 1); }
    P.text(x0, y0 + s + 14, f.e, C.acc, 13, 'middle', 800); P.text(x0 + s, y0 + s + 14, String(+f.e + 1).padStart(2, '0'), C.acc, 13, 'middle', 800);
    P.text(x0 - 10, y0 + s, f.n, C.acc, 13, 'end', 800); P.text(x0 - 10, y0, String(+f.n + 1).padStart(2, '0'), C.acc, 13, 'end', 800);
    const px = x0 + f.fx * s, py = y0 + s - f.fy * s; P.text(px, py, '✚', C.ask, 16, 'middle', 800); P.text(px + 12, py - 12, f.lbl || 'church', C.ask, 11, 'start', 700);
    P.text(x0 + s / 2, y0 + s + 32, 'eastings →', C.dim, 10, 'middle', 600); P.o.push(`<text x="${x0 - 32}" y="${y0 + s / 2}" fill="${C.dim}" font-size="10" font-weight="600" text-anchor="middle" transform="rotate(-90 ${x0 - 32} ${y0 + s / 2})">northings →</text>`);
    return P.svg();
  };
  // circuits
  function battery(P, x, y, lbl) { P.line(x - 5, y - 16, x - 5, y + 16, C.ink, 2.4); P.line(x + 5, y - 9, x + 5, y + 9, C.ink, 4); if (lbl) P.text(x, y - 26, lbl, C.acc, 13); }
  function resistor(P, x, y, lbl, vert) { if (vert) { P.o.push(`<rect x="${x - 9}" y="${y - 22}" width="18" height="44" fill="${C.fill}" stroke="${C.ink}" stroke-width="2"/>`); if (lbl) P.text(x + 16, y, lbl, col(lbl), 13, 'start'); } else { P.o.push(`<rect x="${x - 24}" y="${y - 9}" width="48" height="18" fill="${C.fill}" stroke="${C.ink}" stroke-width="2"/>`); if (lbl) P.text(x, y + 22, lbl, col(lbl), 13); } }
  function bulb(P, x, y, lbl) { P.circle(x, y, 12, C.ink, C.fill, 2); P.line(x - 8, y - 8, x + 8, y + 8, C.ink, 1.6); P.line(x - 8, y + 8, x + 8, y - 8, C.ink, 1.6); if (lbl) P.text(x, y + 26, lbl, col(lbl), 13); }
  K.circuit = (f) => {
    const P = new Pen(320, 210), L = 40, Rr = 280, T = 50, B = 165, parts = f.parts || [];
    if (f.t === 'parallel') {
      P.line(L, T, 220, T); P.line(L, B, 220, B); P.line(L, T, L, 98); P.line(L, 118, L, B); battery(P, L, 108, ''); if (f.cell) P.text(L + 26, 108, f.cell, C.acc, 13, 'start');
      [130, 220].forEach((x, i) => { P.line(x, T, x, B); const p = parts[i]; if (!p) return; if (f.bulbs) { P.o.push(''); bulb(P, x, 107, ''); } else resistor(P, x, 107, '', true); P.text(x + (f.bulbs ? 18 : 16), 107, p, col(p), 13, 'start'); });
    } else {
      P.line(L, T, Rr, T); P.line(Rr, T, Rr, B); P.line(L, B, Rr, B); P.line(L, T, L, B);
      P.o.push(`<rect x="${L - 12}" y="${(T + B) / 2 - 14}" width="24" height="28" fill="#0B2725" stroke="none"/>`); battery(P, L, (T + B) / 2, ''); if (f.cell) P.text(L + 16, (T + B) / 2, f.cell, C.acc, 13, 'start');
      if (f.r) { P.text(L + 30, (T + B) / 2 + 22, f.r, C.acc, 12, 'start'); }
      const xs = parts.length === 1 ? [160] : [115, 215];
      parts.forEach((p, i) => { const mw = f.bulbs ? 24 : 52; P.o.push(`<rect x="${xs[i] - mw / 2}" y="${T - 10}" width="${mw}" height="20" fill="#0B2725" stroke="none"/>`); if (f.bulbs) bulb(P, xs[i], T, p); else resistor(P, xs[i], T, p); });
      if (f.ammeter) { P.circle(160, B, 12, C.ink, '#0B2725', 2); P.text(160, B, 'A', C.ink, 12, 'middle', 800); }
    }
    return P.svg();
  };
  K.refr = (f) => {
    const P = new Pen(300, 230), y = 110; P.o.push(`<rect x="20" y="${y}" width="260" height="100" fill="rgba(127,211,196,.10)" stroke="${C.ink}" stroke-width="2"/>`);
    const v = [150, y]; P.line(150, 18, 150, 205, C.dim, 1.4, '6 5'); P.text(158, 24, 'normal', C.dim, 10, 'start', 600);
    const i = (num(f.i) || 40) * R, a = [v[0] - 95 * Math.sin(i), v[1] - 95 * Math.cos(i)];
    P.arrow(a[0], a[1], v[0] - 3, v[1] - 3, C.acc, 2.2); P.angle(v, [150, 20], a, f.i, C.acc, 30);
    const rr = Math.asin(Math.sin(i) / (num(f.n) || 1.5)), b = [v[0] + 90 * Math.sin(rr), v[1] + 90 * Math.cos(rr)];
    P.line(v[0], v[1], b[0], b[1], C.ask, 2.2); P.angle(v, [150, 200], b, f.r || '?', C.ask, 30);
    P.text(30, y - 12, f.top || 'air', C.dim, 11, 'start', 600); P.text(30, y + 14, f.bot || 'block', C.dim, 11, 'start', 600);
    return P.svg(NTS);
  };
  K.mcyl = (f) => {
    const P = new Pen(300, 230), draw = (x, lvl, stone, lbl) => {
      const top = 30, bot = 200, w = 56, H = bot - top, max = f.max || 100, yl = bot - (lvl / max) * H;
      P.o.push(`<rect x="${x}" y="${yl}" width="${w}" height="${bot - yl}" fill="rgba(127,211,196,.22)"/>`);
      P.path(`M${x},${top} L${x},${bot} L${x + w},${bot} L${x + w},${top}`, C.ink, 'none', 2);
      for (let v = 0; v <= max; v += max / 10) { const yy = bot - v / max * H; P.line(x, yy, x + (v % (max / 2) === 0 ? 14 : 8), yy, C.dim, 1); if (v % (max / 2) === 0 && v) P.text(x - 4, yy, v, C.dim, 9, 'end', 600); }
      if (stone) P.o.push(`<ellipse cx="${x + w / 2}" cy="${bot - 12}" rx="14" ry="10" fill="#8FA6A0" stroke="${C.ink}" stroke-width="1.5"/>`);
      P.text(x + w + 6, yl, lbl, C.acc, 12, 'start');
    };
    draw(50, f.v1, false, `${f.v1} cm³`); draw(185, f.v2, true, `${f.v2} cm³`);
    P.text(78, 214, 'before', C.dim, 11); P.text(213, 214, 'after', C.dim, 11);
    return P.svg();
  };
  K.forces = (f) => {
    const P = new Pen(320, 130); P.o.push(`<rect x="125" y="40" width="70" height="50" rx="6" fill="${C.fill}" stroke="${C.ink}" stroke-width="2"/>`);
    (f.f || []).forEach(([l, d]) => { if (d === 'right') { P.arrow(195, 65, 300, 65, C.acc, 3); P.text(250, 50, l, C.acc, 13); } else { P.arrow(125, 65, 20, 65, C.acc, 3); P.text(70, 50, l, C.acc, 13); } });
    return P.svg();
  };
  K.chrom = (f) => {
    const P = new Pen(240, 260), x0 = 70, w = 100, base = 230, top = 20, s = (base - 50 - top) / (f.front || 60), yf = base - f.front * s, ys = base - f.spot * s;
    P.o.push(`<rect x="${x0}" y="${top}" width="${w}" height="${base - top + 10}" fill="rgba(246,241,231,.06)" stroke="${C.ink}" stroke-width="2"/>`);
    P.line(x0, base, x0 + w, base, C.dim, 1.6, '4 4'); P.text(x0 + w + 6, base, 'start line', C.dim, 10, 'start', 600);
    P.line(x0, yf, x0 + w, yf, C.ask, 1.8, '6 4'); P.text(x0 + w + 6, yf, 'solvent front', C.ask, 10, 'start', 700);
    P.circle(x0 + w / 2, ys, 7, C.acc, 'rgba(227,192,122,.5)', 2);
    P.arrow(x0 - 14, base, x0 - 14, yf + 2, C.dim, 1.4); P.text(x0 - 20, (base + yf) / 2, `${f.front} mm`, C.ask, 12, 'end');
    P.arrow(x0 + 22, base, x0 + 22, ys + 2, C.acc, 1.4); P.text(x0 + w - 6, ys - 14, `${f.spot} mm`, C.acc, 12, 'end');
    return P.svg();
  };
  // music notes: seq = ['crotchet','dotted minim',...]
  K.notes = (f) => {
    const seq = (f.seq || []).slice(0, 14), P = new Pen(Math.max(220, 40 + seq.length * 34), 110), y0 = 30;
    for (let i = 0; i < 5; i++) P.line(10, y0 + i * 12, P.w - 10, y0 + i * 12, 'rgba(246,241,231,.45)', 1.2);
    seq.forEach((n, i) => {
      const x = 34 + i * 34, y = y0 + 30, hollow = /minim|semibreve/.test(n), stem = !/semibreve/.test(n), flags = /semiquaver/.test(n) ? 2 : (/quaver/.test(n) ? 1 : 0);
      P.o.push(`<ellipse cx="${x}" cy="${y}" rx="7.5" ry="5.5" transform="rotate(-20 ${x} ${y})" fill="${hollow ? 'none' : C.ink}" stroke="${C.ink}" stroke-width="2"/>`);
      if (stem) P.line(x + 7, y - 2, x + 7, y - 36, C.ink, 1.8);
      for (let k = 0; k < flags; k++) P.path(`M${x + 7},${y - 36 + k * 8} q10,6 8,18`, C.ink, 'none', 2);
      if (/dotted/.test(n)) P.dot(x + 14, y - 4, C.ink, 2.4);
    });
    return P.svg();
  };
  K.wheel = (f) => {
    const P = new Pen(260, 260), O = [130, 130], cols = [['red', '#E5484D'], ['orange', '#F28A1E'], ['yellow', '#F5D547'], ['green', '#46A758'], ['blue', '#3E7BFA'], ['purple', '#8E4EC6']];
    cols.forEach(([n, c], i) => { const a0 = (-90 - 30 + i * 60) * R, a1 = a0 + 60 * R, r = 110;
      P.path(`M${O[0]},${O[1]} L${f1(O[0] + r * Math.cos(a0))},${f1(O[1] + r * Math.sin(a0))} A${r},${r} 0 0,1 ${f1(O[0] + r * Math.cos(a1))},${f1(O[1] + r * Math.sin(a1))} Z`, '#030C0B', c, 2);
      const m = (a0 + a1) / 2; P.text(O[0] + 72 * Math.cos(m), O[1] + 72 * Math.sin(m), n, '#061615', 12, 'middle', 800); });
    return P.svg();
  };
  K.shapes = (f) => { // n copies of a polygon with k sides
    const n = Math.min(f.n || 3, 12), k = f.sides || 3, per = Math.min(n, 6), rows = Math.ceil(n / per), P = new Pen(40 + per * 48, 20 + rows * 50);
    for (let i = 0; i < n; i++) { const cx = 44 + (i % per) * 48, cy = 34 + Math.floor(i / per) * 50, pts = [];
      if (k === 'rect') { P.poly([[cx - 18, cy - 12], [cx + 18, cy - 12], [cx + 18, cy + 12], [cx - 18, cy + 12]], C.acc, C.fill); continue; }
      for (let j = 0; j < k; j++) { const a = (-90 + 180 / k * (k % 2 ? 0 : 1) + j * 360 / k) * R; pts.push([cx + 19 * Math.cos(a), cy + 19 * Math.sin(a)]); }
      P.poly(pts, C.acc, C.fill); }
    return P.svg();
  };
  K.sim = (f) => { // two similar triangles with a pair of corresponding lengths
    const P = new Pen(320, 180), k = Math.max(1.1, Math.min(2.2, (num(f.l2) || 2) / (num(f.l1) || 1)));
    const t = (x, y, s) => [[x, y], [x + 70 * s, y], [x + 25 * s, y - 55 * s]];
    const a = t(25, 150, 1), b = t(135, 150, k * .85);
    P.poly(a, C.ink, C.fill); P.poly(b, C.ink, C.fill); P.side(a[0], a[1], f.l1, a[2], C.acc); P.side(b[0], b[1], f.l2, b[2], C.acc);
    if (f.m1) P.text((a[0][0] + a[1][0] + a[2][0]) / 3, (a[0][1] + a[1][1] + a[2][1]) / 3 + 4, f.m1, C.acc, 11);
    if (f.m2) P.text((b[0][0] + b[1][0] + b[2][0]) / 3, (b[0][1] + b[1][1] + b[2][1]) / 3 + 4, f.m2, col(f.m2), 12);
    return P.svg(NTS);
  };

  K.bar = (f) => { // bar chart: d = [[label, value]], ylab
    const d = f.d || [], P = new Pen(320, 220), mx = Math.max(...d.map(x => x[1]), 1), top = Math.ceil(mx / (mx > 20 ? 5 : 2)) * (mx > 20 ? 5 : 2), step = top > 20 ? 5 : (top > 10 ? 2 : 1);
    const x0 = 46, y0 = 180, H = 150, W = 250, bw = Math.min(48, W / d.length * .6), Y = (v) => y0 - v / top * H;
    for (let v = 0; v <= top; v += step) { P.line(x0, Y(v), x0 + W, Y(v), 'rgba(246,241,231,.12)', 1); P.text(x0 - 8, Y(v), v, C.dim, 10, 'end', 600); }
    P.line(x0, y0, x0 + W, y0, C.ink, 1.8); P.line(x0, y0, x0, Y(top) - 6, C.ink, 1.8);
    d.forEach(([l, v], i) => { const cx = x0 + (i + .5) * W / d.length; P.o.push(`<rect x="${f1(cx - bw / 2)}" y="${f1(Y(v))}" width="${f1(bw)}" height="${f1(y0 - Y(v))}" fill="rgba(227,192,122,.55)" stroke="${C.acc}" stroke-width="1.5"/>`); P.text(cx, y0 + 13, l, C.ink, 11, 'middle', 700); });
    if (f.ylab) P.o.push(`<text x="14" y="${y0 - H / 2}" fill="${C.dim}" font-size="10" font-weight="600" text-anchor="middle" transform="rotate(-90 14 ${y0 - H / 2})">${escx(f.ylab)}</text>`);
    return P.svg();
  };
  K.tally = (f) => {
    const d = f.d || [], P = new Pen(300, 34 + d.length * 34);
    P.text(20, 18, f.h1 || 'Item', C.dim, 11, 'start', 800); P.text(130, 18, 'Tally', C.dim, 11, 'start', 800);
    d.forEach(([l, v], i) => { const y = 44 + i * 34; P.line(10, y - 17, 290, y - 17, 'rgba(246,241,231,.15)', 1); P.text(20, y, l, C.ink, 13, 'start', 700);
      let x = 130; for (let g = 0; g < Math.floor(v / 5); g++) { for (let k = 0; k < 4; k++) P.line(x + k * 7, y - 10, x + k * 7, y + 10, C.acc, 2); P.line(x - 4, y + 8, x + 25, y - 8, C.acc, 2); x += 40; }
      for (let k = 0; k < v % 5; k++) P.line(x + k * 7, y - 10, x + k * 7, y + 10, C.acc, 2); });
    return P.svg();
  };
  K.vt = (f) => { // speed–time graph from stages [[t, v]] points
    const pts = f.pts, P = new Pen(320, 210), T = Math.max(...pts.map(p => p[0])), V = Math.max(...pts.map(p => p[1])), x0 = 48, y0 = 175, W = 250, H = 140, X = (t) => x0 + t / T * W, Y = (v) => y0 - v / V * H;
    P.line(x0, y0, x0 + W + 8, y0, C.ink, 1.8); P.line(x0, y0, x0, y0 - H - 12, C.ink, 1.8);
    P.text(x0 + W, y0 + 26, f.tl || 'time (s)', C.dim, 10, 'end', 600); P.o.push(`<text x="16" y="${y0 - H / 2}" fill="${C.dim}" font-size="10" font-weight="600" text-anchor="middle" transform="rotate(-90 16 ${y0 - H / 2})">${escx(f.vl || 'speed (m/s)')}</text>`);
    P.path('M' + pts.map(p => `${f1(X(p[0]))},${f1(Y(p[1]))}`).join(' L'), C.acc, 'none', 2.6);
    const ts = [...new Set(pts.map(p => p[0]))], vs = [...new Set(pts.map(p => p[1]).filter(v => v))];
    ts.forEach(t => { P.text(X(t), y0 + 12, t, C.ink, 10, 'middle', 700); if (t) P.line(X(t), y0, X(t), Y(pts.find(p => p[0] === t)[1]), 'rgba(246,241,231,.25)', 1, '3 3'); });
    vs.forEach(v => { P.text(x0 - 6, Y(v), v, C.ink, 10, 'end', 700); P.line(x0, Y(v), X(pts.find(p => p[1] === v)[0]), Y(v), 'rgba(246,241,231,.25)', 1, '3 3'); });
    return P.svg();
  };
  K.quad = (f) => { // quadrilateral with four angle labels
    const P = new Pen(330, 220), Q = [[40, 180], [300, 192], [262, 34], [80, 46]];
    P.poly(Q, C.ink, C.fill); Q.forEach((v, i) => P.angle(v, Q[(i + 3) % 4], Q[(i + 1) % 4], f.a[i], col(f.a[i]), 22));
    return P.svg(NTS);
  };
  K.net = (f) => { // weighted graph: nodes [[name,x,y]], edges [[a,b,w]]
    const P = new Pen(300, 200), pos = {}; (f.nodes || []).forEach(([n, x, y]) => { pos[n] = [x, y]; });
    (f.edges || []).forEach(([a, b, w]) => { const p = pos[a], q = pos[b]; P.line(p[0], p[1], q[0], q[1], C.ink, 2); const m = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2]; P.circle(m[0], m[1], 11, 'none', '#0B2725', 0); P.text(m[0], m[1], w, C.acc, 13, 'middle', 800); });
    Object.entries(pos).forEach(([n, p]) => { P.circle(p[0], p[1], 15, C.ink, '#174744', 2); P.text(p[0], p[1], n, C.ink, 14, 'middle', 800); });
    return P.svg();
  };
  K.sim2 = (f) => { // similar triangles ABC and PQR with side labels
    const P = new Pen(330, 190), k = Math.max(1.15, Math.min(2, f.sc || 1.6));
    const t = (x, y, s) => [[x, y], [x + 80 * s, y], [x + 25 * s, y - 60 * s]];
    const a = t(20, 165, 1), b = t(140, 165, k * .9);
    [[a, f.v1 || ['A', 'B', 'C'], f.s1 || []], [b, f.v2 || ['P', 'Q', 'R'], f.s2 || []]].forEach(([T, V, S]) => {
      P.poly(T, C.ink, C.fill); const cen = [(T[0][0] + T[1][0] + T[2][0]) / 3, (T[0][1] + T[1][1] + T[2][1]) / 3];
      T.forEach((p, i) => { const u = unit(cen, p); P.text(p[0] + u[0] * 14, p[1] + u[1] * 14, V[i], C.ink, 13, 'middle', 800); });
      if (S[0]) P.side(T[0], T[1], S[0], cen, col(S[0])); if (S[1]) P.side(T[1], T[2], S[1], cen, col(S[1]));
    });
    return P.svg(NTS);
  };

  K.picto = (f) => { // rows [[label, count]], key text
    const rows = f.rows || [], P = new Pen(300, 40 + rows.length * 40);
    const sym = (x, y) => { P.circle(x, y, 11, C.acc, 'rgba(227,192,122,.25)', 2); P.dot(x - 4, y - 3, C.acc, 1.8); P.dot(x + 4, y - 3, C.acc, 1.8); P.path(`M${x - 5},${y + 3} Q${x},${y + 8} ${x + 5},${y + 3}`, C.acc, 'none', 1.6); };
    rows.forEach(([l, n], i) => { const y = 24 + i * 40; P.text(14, y, l, C.ink, 13, 'start', 700); for (let k = 0; k < n; k++) sym(110 + k * 28, y); P.line(10, y + 20, 290, y + 20, 'rgba(246,241,231,.12)', 1); });
    const ky = 24 + rows.length * 40; sym(24, ky); P.text(42, ky, '= ' + f.key, C.dim, 12, 'start', 700);
    return P.svg();
  };
  K.climate = (f) => { // monthly temperature line over rainfall bars
    const T = f.temp, Rn = f.rain, P = new Pen(330, 230), x0 = 44, x1 = 290, y0 = 190, H = 160, bw = (x1 - x0) / 12, rmax = Math.max(400, Math.ceil(Math.max(...Rn) / 100) * 100), tmin = 0, tmax = 40;
    for (let v = 0; v <= rmax; v += rmax / 4) { const y = y0 - v / rmax * H; P.line(x0, y, x1, y, 'rgba(246,241,231,.1)', 1); P.text(x1 + 6, y, v, C.ask, 9, 'start', 600); }
    for (let v = tmin; v <= tmax; v += 10) P.text(x0 - 6, y0 - (v - tmin) / (tmax - tmin) * H, v, C.acc, 9, 'end', 600);
    Rn.forEach((r, i) => P.o.push(`<rect x="${f1(x0 + i * bw + 2)}" y="${f1(y0 - r / rmax * H)}" width="${f1(bw - 4)}" height="${f1(r / rmax * H)}" fill="rgba(127,211,196,.45)"/>`));
    P.path('M' + T.map((t, i) => `${f1(x0 + (i + .5) * bw)},${f1(y0 - (t - tmin) / (tmax - tmin) * H)}`).join(' L'), C.acc, 'none', 2.4);
    'JFMAMJJASOND'.split('').forEach((m, i) => P.text(x0 + (i + .5) * bw, y0 + 12, m, C.dim, 10, 'middle', 700));
    P.line(x0, y0, x1, y0, C.ink, 1.6); P.text(x0 - 4, 14, '°C', C.acc, 10, 'end', 800); P.text(x1 + 6, 14, 'mm', C.ask, 10, 'start', 800);
    return P.svg();
  };

  function render(fig) {
    try { const fn = K[fig && fig.k]; return fn ? fn(fig) : ''; } catch (e) { return ''; }
  }
  const api = { render, kinds: Object.keys(K) };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.OozFig = api;
})(typeof window !== 'undefined' ? window : this);
