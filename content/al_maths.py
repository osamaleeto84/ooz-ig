"""AS & A Level Mathematics (9709 / Edexcel IAL) and Further Mathematics (9231 / IAL Further Pure).
Stage 11 = AS (Pure 1, Mechanics, Probability & Statistics 1); stage 12 = A2 (Pure 3, Mechanics 2 / Statistics 2).
All numeric answers are computed; the items are original."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from al_common import *
from fractions import Fraction as Fr

def NS(q, v, unit=None, explain=None, rel=0.005):
    v = v if isinstance(v, int) or v == int(v) else sf(v, 4)
    return N(q, v, tol=max(abs(v) * rel, 0.005), unit=unit, explain=explain)
def poly(cs):
    """cs: coefficients from highest power, e.g. [2, -3, 1] -> 2x² − 3x + 1."""
    n = len(cs) - 1; out = ''
    for i, c in enumerate(cs):
        p = n - i
        if c == 0: continue
        sgn = '−' if c < 0 else '+'; a = abs(c)
        co = '' if (a == 1 and p > 0) else str(a)
        term = co + ('x' if p >= 1 else '') + ({2: '²', 3: '³', 4: '⁴', 5: '⁵'}.get(p, '') if p >= 2 else '')
        out += (('−' if c < 0 else '') + term) if not out else f' {sgn} {term}'
    return out or '0'
SUP = {2: '²', 3: '³', 4: '⁴'}

# ---------- AS Pure 1 ----------
def quad(g):
    f = g.ri(0, 5)
    if f == 0:
        a, b, c = g.pick([1, 2, 3, -1, -2]), g.ri(-9, 9), g.ri(-9, 9); D = b * b - 4 * a * c
        return M(f'How many real roots does {poly([a, b, c])} = 0 have?', ['2', '1', '0'], '2' if D > 0 else '1' if D == 0 else '0', f'Discriminant b² − 4ac = {D}')
    if f == 1:
        a, p, q = g.pick([1, 2, 3]), g.ri(-6, 6), g.ri(-9, 9)
        return [N(f'{poly([a, -2 * a * p, a * p * p + q])} is written as a(x − p)² + q. Find q.', q), N(f'{poly([a, -2 * a * p, a * p * p + q])} = a(x − p)² + q. Find p.', p)]
    if f == 2:
        a, p, q = g.pick([1, 2, -1, -2]), g.ri(-6, 6), g.ri(-9, 9)
        return N(f'The curve y = {poly([a, -2 * a * p, a * p * p + q])} has a {"minimum" if a > 0 else "maximum"} point. Find its y-coordinate.', q)
    if f == 3:
        r1, r2_ = g.ri(-7, 7), g.ri(-7, 7)
        if r1 == r2_: r2_ += 1
        return N(f'Solve {poly([1, -(r1 + r2_), r1 * r2_])} = 0. Give the larger root.', max(r1, r2_))
    if f == 4:
        b = g.ri(2, 9)
        return N(f'The equation x² + {b}x + k = 0 has equal roots. Find k (as a decimal if needed).', num(b * b / 4), tol=0.001, explain='b² − 4ac = 0')
    r1, r2_ = sorted(g.sample(range(-6, 8), 2))
    return M(f'Solve {poly([1, -(r1 + r2_), r1 * r2_])} < 0.', [f'{r1} < x < {r2_}', f'x < {r1} or x > {r2_}', f'x > {r2_}', f'x < {r1}'], f'{r1} < x < {r2_}')

def funcs(g):
    f = g.ri(0, 3)
    if f == 0:
        a, b, c, d = g.ri(2, 5), g.ri(-5, 5), g.ri(2, 4), g.ri(-6, 6); x = g.ri(-3, 4)
        return N(f'f(x) = {a}x + {b} and g(x) = {c}x + {d}. Find fg({x}).', a * (c * x + d) + b, explain='fg(x) = f(g(x))')
    if f == 1:
        a, b, y = g.ri(2, 7), g.ri(-9, 9), g.ri(-20, 30)
        return NS(f'f(x) = {a}x + {b}. Find f⁻¹({y}).', r2((y - b) / a, 3))
    if f == 2:
        a, b = g.ri(2, 6), g.ri(1, 9)
        return M(f'Which is f⁻¹(x) when f(x) = {a}x − {b}?', [f'(x + {b})/{a}', f'(x − {b})/{a}', f'{a}x + {b}', f'x/{a} − {b}'], f'(x + {b})/{a}')
    a, h, k = g.pick([2, 3, -1]), g.pick([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]), g.pick([-4, -3, -2, -1, 1, 2, 3, 4])
    return M(f'The graph of y = f(x) is transformed to y = {"" if a == 1 else a}f(x {"−" if h > 0 else "+"} {abs(h)}) {"+" if k >= 0 else "−"} {abs(k)}. Which describes the translation part?', [f'translation by ({h}, {k})', f'translation by ({-h}, {k})', f'translation by ({h}, {-k})', f'translation by ({k}, {h})'], f'translation by ({h}, {k})')

def coord(g):
    f = g.ri(0, 4); x1, y1, x2, y2 = g.ri(-8, 8), g.ri(-8, 8), g.ri(-8, 8), g.ri(-8, 8)
    if x1 == x2: x2 += 3
    if f == 0: return NS(f'Find the distance between ({x1}, {y1}) and ({x2}, {y2}), to 3 s.f.', sf(math.hypot(x2 - x1, y2 - y1)))
    if f == 1: return NS(f'Find the gradient of the line through ({x1}, {y1}) and ({x2}, {y2}), to 3 s.f.', sf((y2 - y1) / (x2 - x1)) if y2 != y1 else 0)
    if f == 2: return M(f'What is the midpoint of ({x1}, {y1}) and ({x2}, {y2})?', [f'({num((x1 + x2) / 2)}, {num((y1 + y2) / 2)})', f'({num((x2 - x1) / 2)}, {num((y2 - y1) / 2)})', f'({x1 + x2}, {y1 + y2})', f'({num((x1 + y1) / 2)}, {num((x2 + y2) / 2)})'], f'({num((x1 + x2) / 2)}, {num((y1 + y2) / 2)})')
    if f == 3:
        m = g.pick([2, 3, 4, -2, -3, Fr(1, 2), Fr(-1, 3)]); p = -1 / Fr(m)
        return M(f'A line has gradient {fs(m)}. What is the gradient of a perpendicular line?', [fs(p), fs(m), fs(-m), fs(1 / Fr(m))], fs(p))
    a, b, r = g.ri(-6, 6), g.ri(-6, 6), g.ri(2, 9)
    return [M(f'The circle (x {"−" if a >= 0 else "+"} {abs(a)})² + (y {"−" if b >= 0 else "+"} {abs(b)})² = {r * r} has centre…', [f'({a}, {b})', f'({-a}, {-b})', f'({b}, {a})', f'({a}, {-b})'], f'({a}, {b})'), N(f'Find the radius of the circle (x {"−" if a >= 0 else "+"} {abs(a)})² + (y {"−" if b >= 0 else "+"} {abs(b)})² = {r * r}.', r)]

def circ(g):
    f = g.ri(0, 2); r, th = g.ri(3, 15), round(g.ri(3, 25) / 10, 1)
    if f == 0: return NS(f'Find the arc length of a sector with radius {r} cm and angle {th} radians.', r2(r * th, 3), 'cm', 's = rθ')
    if f == 1: return NS(f'Find the area of a sector with radius {r} cm and angle {th} radians.', r2(0.5 * r * r * th, 3), 'cm²', 'A = ½r²θ')
    d = g.pick([30, 45, 60, 90, 120, 135, 150, 180, 270])
    ans = {30: 'π/6', 45: 'π/4', 60: 'π/3', 90: 'π/2', 120: '2π/3', 135: '3π/4', 150: '5π/6', 180: 'π', 270: '3π/2'}
    return M(f'Write {d}° in radians.', [ans[d]] + [v for k, v in ans.items() if k != d][:3], ans[d])

EXACT = {('sin', 30): '1/2', ('sin', 45): '√2/2', ('sin', 60): '√3/2', ('cos', 30): '√3/2', ('cos', 45): '√2/2', ('cos', 60): '1/2', ('tan', 30): '√3/3', ('tan', 45): '1', ('tan', 60): '√3'}
def trig(g):
    f = g.ri(0, 3)
    if f == 0:
        k = g.pick(list(EXACT)); return M(f'What is the exact value of {k[0]} {k[1]}°?', ['1/2', '√2/2', '√3/2', '√3', '1', '√3/3'], EXACT[k])
    if f == 1:
        v = round(g.ri(5, 95) / 100, 2); a = math.degrees(math.asin(v))
        return [NS(f'Solve sin x = {v} for 0° ≤ x ≤ 180°. Give the smaller solution to 1 d.p.', round(a, 1), '°', rel=0.002), NS(f'Solve sin x = {v} for 0° ≤ x ≤ 180°. Give the larger solution to 1 d.p.', round(180 - a, 1), '°', rel=0.002)]
    if f == 2:
        v = round(g.ri(5, 95) / 100, 2); a = math.degrees(math.acos(v))
        return NS(f'Solve cos x = {v} for 0° ≤ x ≤ 360°. Give the larger solution to 1 d.p.', round(360 - a, 1), '°', rel=0.002)
    return M('Which identity is correct?', ['sin²θ + cos²θ = 1', 'sin²θ − cos²θ = 1', 'tan θ = cos θ / sin θ', 'sin θ + cos θ = 1'], 'sin²θ + cos²θ = 1')

def series(g):
    f = g.ri(0, 4)
    if f == 0: a, d, n = g.ri(-5, 15), g.ri(-4, 7), g.ri(8, 30); return N(f'An arithmetic progression has first term {a} and common difference {d}. Find the sum of the first {n} terms.', n * (2 * a + (n - 1) * d) // 2)
    if f == 1: a, d, n = g.ri(-5, 15), g.ri(-4, 7), g.ri(8, 40); return N(f'An AP has first term {a} and common difference {d}. Find the {n}th term.', a + (n - 1) * d)
    if f == 2: a, r = g.ri(2, 30), g.pick([0.5, 0.25, 0.2, 0.8, 0.6, -0.5]); return NS(f'Find the sum to infinity of a geometric progression with first term {a} and ratio {r}.', r2(a / (1 - r), 3))
    if f == 3: a, r, n = g.ri(1, 6), g.pick([2, 3, -2]), g.ri(5, 10); return N(f'A GP has first term {a} and common ratio {r}. Find the sum of the first {n} terms.', a * (r ** n - 1) // (r - 1))
    n, a, b = g.ri(4, 9), g.ri(1, 3), g.pick([1, 2, -1, -2, 3]); k = g.ri(1, min(4, n - 1))
    xk = 'x' + SUP.get(k, '') if k > 1 else 'x'
    return N(f'Find the coefficient of {xk} in the expansion of ({a} + {b}x)^{n}.'.replace('+ -', '− '), math.comb(n, k) * a ** (n - k) * b ** k)

def diff(g):
    f = g.ri(0, 3); cs = [g.ri(-5, 5) or 1 for _ in range(4)]; x = g.ri(-3, 3)
    d = lambda x: 3 * cs[0] * x * x + 2 * cs[1] * x + cs[2]
    if f == 0: return N(f'y = {poly(cs)}. Find dy/dx when x = {x}.', d(x))
    if f == 1:
        a, b = g.ri(1, 5), g.ri(-6, 6); x0 = g.ri(-3, 3)
        return N(f'Find the gradient of y = {a}x² {"+" if b >= 0 else "−"} {abs(b)}x at the point where x = {x0}.', 2 * a * x0 + b)
    if f == 2:
        a, n_ = g.ri(1, 6), g.pick([2, 3, 4, -1, -2]); x0 = g.ri(1, 3)
        return NS(f'y = {a}x^{n_}. Find dy/dx at x = {x0}.'.replace(f'x^{n_}', f'x^({n_})' if n_ < 0 else 'x' + SUP.get(n_, '')), num(a * n_ * x0 ** (n_ - 1), 4))
    p = g.ri(-5, 5); a = g.pick([1, 2, 3]); c = g.ri(-9, 9)
    return N(f'Find the x-coordinate of the stationary point of y = {poly([a, -2 * a * p, c])}.', p)

def integ(g):
    f = g.ri(0, 2)
    if f == 0:
        a, b, lo = g.ri(1, 6), g.ri(-6, 6), g.ri(0, 2); hi = lo + g.ri(1, 3)
        F = lambda x: a * x ** 3 / 3 + b * x * x / 2
        return NS(f'Evaluate ∫ from {lo} to {hi} of ({a}x² {"+" if b >= 0 else "−"} {abs(b)}x) dx, to 3 s.f.', sf(F(hi) - F(lo)))
    if f == 1:
        r1, r2_ = sorted(g.sample(range(-3, 5), 2))
        return NS(f'Find the area enclosed between y = −(x − {r1})(x − {r2_}) and the x-axis (to 3 s.f.).'.replace('− -', '+ ').replace('− 0)', ')'), sf((r2_ - r1) ** 3 / 6))
    a, n_ = g.ri(1, 9), g.ri(1, 4)
    return M(f'Find ∫ {a}x^{n_} dx.'.replace(f'x^{n_}', 'x' + SUP.get(n_, '')), [f'{fs(Fr(a, n_ + 1))}x^{n_ + 1} + c', f'{a * n_}x^{n_ - 1} + c', f'{a}x^{n_ + 1} + c', f'{fs(Fr(a, n_))}x^{n_ + 1} + c'], f'{fs(Fr(a, n_ + 1))}x^{n_ + 1} + c')

# ---------- Mechanics ----------
G_ = 10
def mech1(g):
    f = g.ri(0, 6)
    if f == 0: u, a, t = g.ri(0, 20), g.ri(1, 6), g.ri(2, 10); return N(f'A particle starts with speed {u} m s⁻¹ and accelerates uniformly at {a} m s⁻². Find the distance travelled in {t} s.', u * t + a * t * t / 2, unit='m', explain='s = ut + ½at²')
    if f == 1: u, v, s = g.ri(0, 10), g.ri(12, 30), g.ri(20, 200); return NS(f'A car accelerates uniformly from {u} m s⁻¹ to {v} m s⁻¹ over {s} m. Find the acceleration.', r2((v * v - u * u) / (2 * s), 3), 'm s⁻²', 'v² = u² + 2as')
    if f == 2: m, a, R_ = g.ri(2, 20), g.ri(1, 5), g.ri(5, 50); return N(f'A box of mass {m} kg is pulled along a horizontal surface against a resistance of {R_} N. It accelerates at {a} m s⁻². Find the pulling force.', m * a + R_, unit='N', explain='F − R = ma')
    if f == 3: m, th = g.ri(2, 20), g.pick([20, 30, 40, 45, 60]); return NS(f'A block of mass {m} kg rests on a smooth plane inclined at {th}°. Find the component of its weight down the plane (g = 10).', r2(m * G_ * math.sin(math.radians(th)), 3), 'N')
    if f == 4: m, mu = g.ri(2, 30), g.pick([0.2, 0.25, 0.3, 0.4, 0.5]); return NS(f'A {m} kg block lies on rough horizontal ground, coefficient of friction {mu}. Find the limiting friction (g = 10).', num(m * G_ * mu), 'N', 'F = μR')
    if f == 5: m, v, h = g.ri(1, 10), g.ri(2, 20), g.ri(1, 20); return N(f'A {m} kg ball moves at {v} m s⁻¹ at a height of {h} m. Find its total mechanical energy (KE + GPE, g = 10).', m * v * v / 2 + m * G_ * h, unit='J')
    F, v = g.ri(100, 2000), g.ri(5, 40); return N(f'A car’s engine produces a driving force of {F} N at a speed of {v} m s⁻¹. Find the power (W).', F * v, unit='W', explain='P = Fv')
def mech2(g):
    f = g.ri(0, 5)
    if f == 0: u, th = g.ri(10, 40), g.pick([30, 45, 60]); return NS(f'A projectile is launched at {u} m s⁻¹ at {th}° above the horizontal. Find the time of flight (g = 10).', r2(2 * u * math.sin(math.radians(th)) / G_, 3), 's')
    if f == 1: u, th = g.ri(10, 40), g.pick([30, 45, 60]); return NS(f'A projectile is launched at {u} m s⁻¹ at {th}°. Find its maximum height (g = 10).', r2((u * math.sin(math.radians(th))) ** 2 / (2 * G_), 3), 'm')
    if f == 2: m, r, v = g.ri(1, 5), round(g.ri(5, 30) / 10, 1), g.ri(2, 10); return NS(f'A {m} kg particle moves in a horizontal circle of radius {r} m at {v} m s⁻¹. Find the resultant force towards the centre.', r2(m * v * v / r, 3), 'N', 'F = mv²/r')
    if f == 3: w, r = round(g.ri(10, 60) / 10, 1), round(g.ri(5, 30) / 10, 1); return NS(f'A particle moves in a circle of radius {r} m with angular speed {w} rad s⁻¹. Find its speed.', r2(w * r, 3), 'm s⁻¹', 'v = rω')
    if f == 4: lam, l, x = g.ri(10, 80), round(g.ri(5, 20) / 10, 1), round(g.ri(1, 8) / 10, 1); return NS(f'An elastic string has natural length {l} m and modulus {lam} N. Find the tension when it is extended by {x} m.', r2(lam * x / l, 3), 'N', 'T = λx/l')
    m1, d1, d2 = g.ri(10, 60), g.ri(1, 5), g.ri(1, 5); return NS(f'A light rod is pivoted at its centre. A {m1} N weight hangs {d1} m to the left. What weight must hang {d2} m to the right for equilibrium?', r2(m1 * d1 / d2, 3), 'N', 'moments balance')

# ---------- Statistics ----------
def phi(z): return 0.5 * (1 + math.erf(z / math.sqrt(2)))
def stats1(g):
    f = g.ri(0, 6)
    if f == 0:
        xs = sorted(g.ri(1, 30) for _ in range(g.ri(5, 9))); m = sum(xs) / len(xs)
        return [NS(f'Data: {", ".join(map(str, xs))}. Find the mean, to 3 s.f.', sf(m)), NS(f'Data: {", ".join(map(str, xs))}. Find the standard deviation (divide by n), to 3 s.f.', sf(math.sqrt(sum((x - m) ** 2 for x in xs) / len(xs))))]
    if f == 1: n, k = g.ri(5, 9), None; k = g.ri(2, n - 1); return N(f'How many ways can {k} people be chosen from {n}?', math.comb(n, k))
    if f == 2: n, k = g.ri(5, 9), None; k = g.ri(2, 4); return N(f'How many ways can {k} different prizes be given to {k} of {n} people?', math.perm(n, k))
    if f == 3:
        n, p, k = g.ri(5, 12), g.pick([0.1, 0.2, 0.25, 0.3, 0.4, 0.5]), None; k = g.ri(0, 4)
        return N(f'X ~ B({n}, {p}). Find P(X = {k}), to 3 s.f.', sf(math.comb(n, k) * p ** k * (1 - p) ** (n - k)), tol=0.0006)
    if f == 4:
        mu, sd = g.ri(20, 80), g.ri(2, 12); x = mu + g.ri(-15, 15) / 10 * sd
        return N(f'X ~ N({mu}, {sd}²). Find P(X < {round(x, 1)}), to 3 s.f.', sf(phi((round(x, 1) - mu) / sd)), tol=0.002)
    if f == 5: n, p = g.ri(10, 40), g.pick([0.2, 0.25, 0.3, 0.4, 0.5, 0.6]); return [NS(f'X ~ B({n}, {p}). Find E(X).', num(n * p)), NS(f'X ~ B({n}, {p}). Find Var(X).', r2(n * p * (1 - p), 3))]
    p, q = round(g.ri(1, 6) / 10, 1), round(g.ri(1, 6) / 10, 1)
    return NS(f'A and B are independent with P(A) = {p} and P(B) = {q}. Find P(A ∪ B).', r2(p + q - p * q, 3))
def stats2(g):
    f = g.ri(0, 4)
    if f == 0: lam, k = round(g.ri(5, 60) / 10, 1), g.ri(0, 5); return N(f'X ~ Po({lam}). Find P(X = {k}), to 3 s.f.', sf(math.exp(-lam) * lam ** k / math.factorial(k)), tol=0.0006)
    if f == 1: lam = round(g.ri(5, 40) / 10, 1); return N(f'X ~ Po({lam}). Find P(X ≤ 1), to 3 s.f.', sf(math.exp(-lam) * (1 + lam)), tol=0.0006)
    if f == 2: mu, sd, n = g.ri(20, 80), g.ri(3, 15), g.pick([16, 25, 36, 49, 64, 100]); return NS(f'A sample of size {n} is taken from a population with mean {mu} and standard deviation {sd}. Find the standard error of the sample mean.', r2(sd / math.sqrt(n), 4))
    if f == 3:
        xb, sd, n, z = g.ri(40, 90), g.ri(3, 15), g.pick([25, 36, 49, 64, 100]), 1.96
        h = z * sd / math.sqrt(n); return [NS(f'A sample of {n} has mean {xb}; σ = {sd}. Find the lower limit of a 95% confidence interval for μ (to 3 s.f.).', sf(xb - h), rel=0.001), NS(f'A sample of {n} has mean {xb}; σ = {sd}. Find the upper limit of a 95% confidence interval for μ (to 3 s.f.).', sf(xb + h), rel=0.001)]
    a, b, ex, vx = g.ri(2, 5), g.ri(-5, 5), g.ri(2, 10), g.ri(1, 9)
    return [N(f'E(X) = {ex} and Var(X) = {vx}. Find E({a}X {"+" if b >= 0 else "−"} {abs(b)}).', a * ex + b), N(f'E(X) = {ex} and Var(X) = {vx}. Find Var({a}X {"+" if b >= 0 else "−"} {abs(b)}).', a * a * vx)]

# ---------- A2 Pure 3 ----------
def logs(g):
    f = g.ri(0, 4)
    if f == 0: b, k = g.pick([2, 3, 5, 10]), g.ri(2, 5); return N(f'Find log base {b} of {b ** k}.', k)
    if f == 1: a, c = g.ri(2, 9), g.ri(10, 200); return NS(f'Solve {a}^x = {c}, to 3 s.f.', sf(math.log(c) / math.log(a)))
    if f == 2: k, c = round(g.ri(2, 30) / 10, 1), g.ri(2, 50); return NS(f'Solve e^({k}x) = {c}, to 3 s.f.', sf(math.log(c) / k))
    if f == 3: a, b = g.ri(2, 9), g.ri(2, 9); return M(f'Simplify ln {a} + ln {b}.', [f'ln {a * b}', f'ln {a + b}', f'ln {a} × ln {b}', f'ln {abs(a - b) or 1}'], f'ln {a * b}')
    a, b = g.ri(1, 9), g.ri(-9, 9); return N(f'Solve |x − {a}| = {abs(b) + 1}. Give the larger solution.', a + abs(b) + 1)
def diff3(g):
    f = g.ri(0, 5); k, x = g.ri(2, 5), round(g.ri(1, 20) / 10, 1)
    if f == 0: return NS(f'y = e^({k}x). Find dy/dx at x = {x}, to 3 s.f.', sf(k * math.exp(k * x)))
    if f == 1: return NS(f'y = ln({k}x). Find dy/dx at x = {x}, to 3 s.f.', sf(1 / x))
    if f == 2: return NS(f'y = x²e^x. Find dy/dx at x = {x}, to 3 s.f.', sf((2 * x + x * x) * math.exp(x)), explain='product rule')
    if f == 3: return NS(f'y = sin({k}x). Find dy/dx at x = {x} (radians), to 3 s.f.', sf(k * math.cos(k * x)) if abs(math.cos(k * x)) > 1e-3 else 0, rel=0.01)
    if f == 4: return M('What is d/dx (tan x)?', ['sec²x', 'cot x', '−cosec²x', 'sec x tan x'], 'sec²x')
    a, b = g.ri(1, 5), g.ri(1, 5); return M(f'What is d/dx of ({a}x + {b})⁵?', [f'{5 * a}({a}x + {b})⁴', f'5({a}x + {b})⁴', f'{a}({a}x + {b})⁴', f'{5 * a}({a}x + {b})⁶'], f'{5 * a}({a}x + {b})⁴', 'chain rule')
def integ3(g):
    f = g.ri(0, 4); k = g.ri(1, 4); hi = round(g.ri(5, 20) / 10, 1)
    if f == 0: return NS(f'Evaluate ∫ from 0 to {hi} of e^({k}x) dx, to 3 s.f.', sf((math.exp(k * hi) - 1) / k))
    if f == 1: a, b = g.ri(1, 4), g.ri(2, 9); return NS(f'Evaluate ∫ from 1 to {b} of {a}/x dx, to 3 s.f.', sf(a * math.log(b)))
    if f == 2: return NS(f'Evaluate ∫ from 0 to {hi} of x e^x dx, to 3 s.f.', sf((hi - 1) * math.exp(hi) + 1), explain='integration by parts')
    if f == 3:
        v = (1 - math.cos(k * hi)) / k
        return NS(f'Evaluate ∫ from 0 to {hi} of sin({k}x) dx (radians), to 3 s.f.', sf(v) if abs(v) > 1e-3 else 0, rel=0.01)
    return M('Which method suits ∫ x ln x dx?', ['integration by parts', 'partial fractions', 'substitution u = ln x only', 'the trapezium rule only'], 'integration by parts')
def numer(g):
    f = g.ri(0, 1)
    if f == 0:
        a, b, x0 = g.ri(2, 6), g.ri(1, 9), g.ri(1, 3); fx = x0 ** 3 - a * x0 - b; dfx = 3 * x0 * x0 - a
        if dfx == 0: dfx = 1
        return NS(f'Use one Newton–Raphson step on f(x) = x³ − {a}x − {b} starting from x₀ = {x0}. Find x₁ to 4 s.f.', sf(x0 - fx / dfx, 4), rel=0.001)
    c = g.ri(3, 30)
    return NS(f'The iteration xₙ₊₁ = ½(xₙ + {c}/xₙ) converges to which value? (3 s.f.)', sf(math.sqrt(c)))
def vec(g):
    a = [g.ri(-5, 5) for _ in range(3)]; b = [g.ri(-5, 5) for _ in range(3)]
    if not any(a): a[0] = 1
    if not any(b): b[1] = 2
    f = g.ri(0, 2); s = lambda v: f'({v[0]}, {v[1]}, {v[2]})'
    dot = sum(x * y for x, y in zip(a, b))
    if f == 0: return N(f'Find a·b when a = {s(a)} and b = {s(b)}.', dot)
    if f == 1: return NS(f'Find |a| when a = {s(a)}, to 3 s.f.', sf(math.sqrt(sum(x * x for x in a))))
    ang = math.degrees(math.acos(dot / math.sqrt(sum(x * x for x in a)) / math.sqrt(sum(x * x for x in b))))
    return NS(f'Find the angle between {s(a)} and {s(b)}, to 1 d.p.', round(ang, 1), '°', rel=0.002)
def cplx(g):
    a, b, c, d = g.ri(-6, 6), g.ri(-6, 6), g.ri(-6, 6), g.ri(-6, 6)
    if a == b == 0: a = 3
    z = complex(a, b); w = complex(c, d) or complex(1, 1); f = g.ri(0, 4)
    def S_(z):
        re_, im = num(z.real), num(abs(z.imag)); ii = 'i' if im == 1 else f'{im}i'
        if im == 0: return str(re_)
        if re_ == 0: return ('−' if z.imag < 0 else '') + ii
        return f'{re_} {"+" if z.imag >= 0 else "−"} {ii}'
    if f == 0: p = z * w; return [N(f'z = {S_(z)}, w = {S_(w)}. Find the real part of zw.', num(p.real)), N(f'z = {S_(z)}, w = {S_(w)}. Find the imaginary part of zw.', num(p.imag))]
    if f == 1: return NS(f'Find |{S_(z)}|, to 3 s.f.', sf(abs(z)))
    if f == 2: return NS(f'Find arg({S_(z)}) in radians, −π < θ ≤ π, to 3 s.f.', sf(math.atan2(b, a)) if math.atan2(b, a) else 0, rel=0.002)
    if f == 3: return M(f'What is the complex conjugate of {S_(z)}?', [S_(z.conjugate()), S_(-z), S_(complex(-a, b)), S_(complex(b, a))], S_(z.conjugate()))
    q = z / w; return NS(f'z = {S_(z)}, w = {S_(w)}. Find the real part of z/w, to 3 s.f.', sf(q.real) if abs(q.real) > 1e-9 else 0, rel=0.002)
def de(g):
    k, y0, t = round(g.ri(1, 9) / 10, 1), g.ri(10, 500), g.ri(1, 10)
    return [NS(f'dy/dt = {k}y and y = {y0} when t = 0. Find y when t = {t}, to 3 s.f.', sf(y0 * math.exp(k * t))), NS(f'dy/dt = −{k}y and y = {y0} when t = 0. Find y when t = {t}, to 3 s.f.', sf(y0 * math.exp(-k * t)))]

AS_TERMS = [('discriminant', 'b² − 4ac, which shows how many real roots a quadratic has'), ('stationary point', 'a point where the gradient is zero'), ('one-one function', 'a function where each output comes from exactly one input'), ('composite function', 'one function applied to the output of another'),
 ('radian', 'the angle subtended at the centre by an arc equal in length to the radius'), ('arithmetic progression', 'a sequence with a common difference'), ('geometric progression', 'a sequence with a common ratio'), ('displacement', 'distance in a given direction'),
 ('limiting friction', 'the maximum friction before motion starts, F = μR'), ('impulse', 'the change in momentum'), ('mutually exclusive events', 'events that cannot happen together'), ('independent events', 'events where one does not affect the probability of the other'),
 ('discrete random variable', 'a variable that takes countable values with given probabilities'), ('normal distribution', 'a symmetric, bell-shaped continuous distribution'), ('interquartile range', 'upper quartile minus lower quartile'), ('equilibrium', 'the resultant force on a body is zero')]
A2_TERMS = [('modulus function', '|x|, the non-negative value of x'), ('natural logarithm', 'logarithm to base e'), ('implicit differentiation', 'differentiating an equation not written as y = f(x)'), ('integration by parts', '∫u dv = uv − ∫v du'),
 ('partial fractions', 'splitting a rational function into simpler fractions'), ('Newton–Raphson method', 'xₙ₊₁ = xₙ − f(xₙ)/f′(xₙ)'), ('complex conjugate', 'a − bi for the number a + bi'), ('Argand diagram', 'a plane showing complex numbers as points'),
 ('scalar product', 'a·b = |a||b|cos θ'), ('Poisson distribution', 'models the number of random events in a fixed interval'), ('Type I error', 'rejecting a true null hypothesis'), ('Type II error', 'accepting a false null hypothesis'),
 ('unbiased estimate', 'an estimate whose expected value equals the population parameter'), ('central limit theorem', 'sample means are approximately normal for large samples'), ('angular speed', 'the rate of change of angle, ω'), ('Hooke’s law', 'tension is proportional to extension, T = λx/l')]

def maths_as():
    g = R(611001); T = defs2(g, AS_TERMS); t = lambda *w: [x for x in T if any(k in x.get('_k', x['q']) for k in w)]
    return [('quadratics', 'Quadratics', gen(g, [quad], 70) + t('discriminant')), ('functions', 'Functions', gen(g, [funcs], 60) + t('one-one', 'composite')),
            ('coord', 'Coordinate geometry and circles', gen(g, [coord], 60)), ('circular', 'Circular measure', gen(g, [circ], 40) + t('radian')),
            ('trig', 'Trigonometry', gen(g, [trig], 50)), ('series', 'Series and binomial expansion', gen(g, [series], 60) + t('progression')),
            ('diff', 'Differentiation', gen(g, [diff], 60) + t('stationary')), ('integ', 'Integration', gen(g, [integ], 50)),
            ('mech', 'Mechanics', gen(g, [mech1], 90) + t('displacement', 'friction', 'impulse', 'equilibrium')), ('stats', 'Probability and Statistics 1', gen(g, [stats1], 90) + t('events', 'random variable', 'normal', 'interquartile'))]
def maths_a2():
    g = R(612001); T = defs2(g, A2_TERMS); t = lambda *w: [x for x in T if any(k in x.get('_k', x['q']) for k in w)]
    return [('algebra', 'Algebra, logarithms and exponentials', gen(g, [logs], 70) + t('modulus', 'logarithm', 'partial')), ('diff3', 'Differentiation', gen(g, [diff3], 70) + t('implicit')),
            ('integ3', 'Integration', gen(g, [integ3], 60) + t('parts')), ('numerical', 'Numerical methods', gen(g, [numer], 40) + t('Newton')),
            ('vectors', 'Vectors', gen(g, [vec], 50) + t('scalar')), ('diffeq', 'Differential equations', gen(g, [de], 30)),
            ('complex', 'Complex numbers', gen(g, [cplx], 60) + t('conjugate', 'Argand')), ('mech2', 'Mechanics 2', gen(g, [mech2], 70) + t('angular', 'Hooke')),
            ('stats2', 'Probability and Statistics 2', gen(g, [stats2], 70) + t('Poisson', 'Type', 'unbiased', 'central limit'))]

# ---------- Further Mathematics ----------
def mat(g):
    a, b, c, d = [g.ri(-6, 6) for _ in range(4)]; det = a * d - b * c; f = g.ri(0, 3)
    if det == 0: a += 1; det = a * d - b * c
    Mx = f'[[{a}, {b}], [{c}, {d}]]'
    if f == 0: return N(f'Find the determinant of {Mx}.', det)
    if f == 1: return NS(f'M = {Mx}. Find the top-left entry of M⁻¹, to 3 s.f.', sf(d / det) if d else 0)
    if f == 2: return N(f'M = {Mx}. A shape of area 5 is transformed by M. Find the area of the image.', abs(det) * 5)
    e, f_, g2, h = [g.ri(-4, 4) for _ in range(4)]
    return [N(f'Find the top-left entry of {Mx} × [[{e}, {f_}], [{g2}, {h}]].', a * e + b * g2), N(f'Find the bottom-right entry of {Mx} × [[{e}, {f_}], [{g2}, {h}]].', c * f_ + d * h)]
def roots(g):
    r = [g.ri(-4, 5) for _ in range(3)]; p = -(r[0] + r[1] + r[2]); q = r[0] * r[1] + r[0] * r[2] + r[1] * r[2]; s = -r[0] * r[1] * r[2]
    eq = poly([1, p, q, s]) + ' = 0'
    return [N(f'The roots of {eq} are α, β, γ. Find α + β + γ.', -p), N(f'The roots of {eq} are α, β, γ. Find αβγ.', -s), N(f'The roots of {eq} are α, β, γ. Find α² + β² + γ².', p * p - 2 * q)]
def sums(g):
    n = g.ri(5, 40); f = g.ri(0, 2)
    if f == 0: return N(f'Find Σ r for r = 1 to {n}.', n * (n + 1) // 2)
    if f == 1: return N(f'Find Σ r² for r = 1 to {n}.', n * (n + 1) * (2 * n + 1) // 6)
    return N(f'Find Σ r³ for r = 1 to {n}.', (n * (n + 1) // 2) ** 2)
def polar(g):
    r, th = g.ri(1, 10), g.pick([30, 45, 60, 120, 135, 150, 210, 300])
    return [NS(f'Convert the polar point (r = {r}, θ = {th}°) to Cartesian. Find x, to 3 s.f.', sf(r * math.cos(math.radians(th))), rel=0.002), NS(f'Convert (r = {r}, θ = {th}°) to Cartesian. Find y, to 3 s.f.', sf(r * math.sin(math.radians(th))), rel=0.002)]
def hyp(g):
    x = round(g.ri(1, 25) / 10, 1); f = g.ri(0, 2)
    if f == 0: return NS(f'Find sinh {x}, to 3 s.f.', sf(math.sinh(x)))
    if f == 1: return NS(f'Find cosh {x}, to 3 s.f.', sf(math.cosh(x)))
    y = round(g.ri(11, 50) / 10, 1); return NS(f'Find arcosh {y}, to 3 s.f.', sf(math.acosh(y)))
def eig(g):
    l1, l2 = g.sample(range(-4, 7), 2); a = g.ri(-3, 3); b = g.ri(1, 4)
    # matrix [[l1, b], [0, l2]] has eigenvalues l1, l2
    return [N(f'Find the larger eigenvalue of [[{l1}, {b}], [0, {l2}]].', max(l1, l2)), N(f'Find the trace of [[{l1}, {b}], [0, {l2}]].', l1 + l2)]
def mac(g):
    f = g.ri(0, 3)
    if f == 0: n = g.ri(2, 6); return NS(f'Find the coefficient of x^{n} in the Maclaurin series of e^x, to 4 s.f.', sf(1 / math.factorial(n), 4), rel=0.002)
    if f == 1: return M('Which is the Maclaurin series of sin x?', ['x − x³/3! + x⁵/5! − …', '1 − x²/2! + x⁴/4! − …', 'x + x²/2 + x³/3 + …', '1 + x + x²/2! + …'], 'x − x³/3! + x⁵/5! − …')
    if f == 2: return M('Which is the Maclaurin series of ln(1 + x)?', ['x − x²/2 + x³/3 − …', 'x + x²/2! + x³/3! + …', '1 − x + x² − …', 'x − x³/3 + x⁵/5 − …'], 'x − x²/2 + x³/3 − …')
    a, b = g.ri(-6, 6), g.ri(-6, 6)
    m1, m2 = sorted([a, b]); p, q = -(m1 + m2), m1 * m2
    return M(f'Find the roots of the auxiliary equation for y″ {"+" if p >= 0 else "−"} {abs(p)}y′ {"+" if q >= 0 else "−"} {abs(q)}y = 0.', [f'{m1} and {m2}', f'{-m1} and {-m2}', f'{m1 + 1} and {m2 + 1}', f'{p} and {q}'], f'{m1} and {m2}')
def cross(g):
    a = [g.ri(-4, 4) for _ in range(3)]; b = [g.ri(-4, 4) for _ in range(3)]
    c = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
    s = lambda v: f'({v[0]}, {v[1]}, {v[2]})'
    return M(f'Find {s(a)} × {s(b)}.', [s(c), s([-x for x in c]), s([c[1], c[0], c[2]]), s([x + 1 for x in c])], s(c))
FM_TERMS = [('determinant', 'the scale factor of area (or volume) of a transformation'), ('singular matrix', 'a matrix with determinant zero'), ('eigenvector', 'a non-zero vector whose direction is unchanged by the matrix'), ('proof by induction', 'proving a base case, then that case k implies case k + 1'),
 ('method of differences', 'summing a series by cancelling consecutive terms'), ('polar coordinates', 'a point given by distance r and angle θ'), ('hyperbolic cosine', '½(eˣ + e⁻ˣ)'), ('de Moivre’s theorem', '(cos θ + i sin θ)ⁿ = cos nθ + i sin nθ'),
 ('auxiliary equation', 'the quadratic whose roots give the complementary function'), ('particular integral', 'any solution of the full non-homogeneous differential equation'), ('invariant line', 'a line mapped onto itself by a transformation'), ('Maclaurin series', 'a power series expansion of a function about x = 0')]
def fm_as():
    g = R(621001); T = defs2(g, FM_TERMS); t = lambda *w: [x for x in T if any(k in x.get('_k', x['q']) for k in w)]
    return [('matrices', 'Matrices', gen(g, [mat], 90) + t('determinant', 'singular', 'invariant')), ('roots', 'Roots of polynomial equations', gen(g, [roots], 50)),
            ('series', 'Series and proof by induction', gen(g, [sums], 70) + t('induction', 'differences')), ('complexfm', 'Complex numbers', gen(g, [cplx], 70)),
            ('polar', 'Polar coordinates', gen(g, [polar], 40) + t('polar')), ('vectorsfm', 'Vectors (lines and planes)', gen(g, [vec, cross], 60))]
def fm_a2():
    g = R(622001); T = defs2(g, FM_TERMS); t = lambda *w: [x for x in T if any(k in x.get('_k', x['q']) for k in w)]
    return [('hyperbolic', 'Hyperbolic functions', gen(g, [hyp], 60) + t('hyperbolic')), ('eigen', 'Matrices and eigenvalues', gen(g, [eig, mat], 60) + t('eigenvector')),
            ('maclaurin', 'Maclaurin series and calculus', gen(g, [mac, integ3], 70) + t('Maclaurin')), ('demoivre', 'Complex numbers and de Moivre', gen(g, [cplx], 50) + t('Moivre')),
            ('de2', 'Second-order differential equations', gen(g, [mac, de], 60) + t('auxiliary', 'particular'))]

if __name__ == '__main__':
    build(11, 'maths', 'alm', maths_as())
    build(12, 'maths', 'a2m', maths_a2())
    build(11, 'furthermaths', 'afm', fm_as())
    build(12, 'furthermaths', 'bfm', fm_a2())
