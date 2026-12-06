"""IGCSE Mathematics (0580 / 4MA1) and Additional Mathematics (0606 / Further Pure). Computed answers."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from igc_common import *
import subj_maths_ls as LS
from more_maths import averages, prob, fdp, percent_of, ratio, angles, coords
from gen_maths import G

def sg(n): return f'+ {n}' if n >= 0 else f'− {-n}'

def quad_solve(g, k):
    out = []
    for i in range(k):
        a, b = g.ri(-9, 9), g.ri(-9, 9)
        if a == b: b += 1
        B, C = -(a + b), a * b
        r = f'x = {min(a, b)} or x = {max(a, b)}'
        out.append(g.mc(f'Solve x² {sg(B)}x {sg(C)} = 0.'.replace(' + 0x', '').replace(' − 0x', ''), r, [f'x = {-min(a, b)} or x = {-max(a, b)}', f'x = {a + b} or x = {a * b}', f'x = {min(a, b)} or x = {-max(a, b)}', f'x = {a}']))
    return out

def factorise_quad(g, k):
    out = []
    for _ in range(k):
        a, b = g.ri(-8, 8), g.ri(-8, 8)
        if 0 in (a, b) or a == -b: continue
        r = f'(x {sg(a)})(x {sg(b)})'
        out.append(g.mc(f'Factorise x² {sg(a + b)}x {sg(a * b)}.', r, [f'(x {sg(-a)})(x {sg(-b)})', f'(x {sg(a * b)})(x {sg(1)})', f'(x {sg(a)})(x {sg(-b)})']))
    return out

def simul(g, k):
    out = []
    for i in range(k):
        x, y = g.ri(-6, 9), g.ri(-6, 9); a, b, c, d = g.ri(1, 5), g.ri(1, 5), g.ri(1, 5), g.ri(-5, 5)
        if a * d - b * c == 0: d += 1
        e1, e2 = a * x + b * y, c * x + d * y
        out.append(g.mc(f'Solve the simultaneous equations: {a}x + {b}y = {e1} and {c}x {sg(d)}y = {e2}.', f'x = {x}, y = {y}', [f'x = {y}, y = {x}', f'x = {-x}, y = {y}', f'x = {x}, y = {-y}', f'x = {x + 1}, y = {y - 1}']))
    return out

def trig(g, k):
    trips = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25)]
    out = []
    for i in range(k):
        a, b, c = g.pick(trips); m = g.ri(1, 3); a, b, c = a * m, b * m, c * m
        f = i % 3
        if f == 0: out.append(g.mc(f'In a right-angled triangle, the side opposite angle θ is {a} cm and the hypotenuse is {c} cm. What is sin θ?', fs(Fr(a, c)), [fs(Fr(b, c)), fs(Fr(a, b)), fs(Fr(c, a))]))
        elif f == 1: out.append(g.mc(f'Opposite = {a} cm, adjacent = {b} cm. What is tan θ?', fs(Fr(a, b)), [fs(Fr(b, a)), fs(Fr(a, c)), fs(Fr(b, c))]))
        else:
            ang = g.pick([20, 30, 35, 40, 50, 60]); h = g.ri(5, 20)
            out.append(N(f'A right-angled triangle has hypotenuse {h} cm and angle {ang}°. Find the side opposite the angle, to 1 d.p. (cm)', round(h * math.sin(math.radians(ang)), 1), tol=0.1, unit='cm'))
    return out

def sine_cos_rule(g, k):
    out = []
    for i in range(k):
        b, c, A = g.ri(4, 15), g.ri(4, 15), g.pick([30, 45, 60, 75, 100, 120])
        a = math.sqrt(b * b + c * c - 2 * b * c * math.cos(math.radians(A)))
        if i % 2: out.append(N(f'In triangle ABC, b = {b} cm, c = {c} cm and angle A = {A}°. Find a to 1 d.p. (cosine rule)', round(a, 1), tol=0.1, unit='cm'))
        else: out.append(N(f'Find the area of a triangle with sides {b} cm and {c} cm and included angle {A}°, to 1 d.p. (½ab sin C)', round(0.5 * b * c * math.sin(math.radians(A)), 1), tol=0.1, unit='cm²'))
    return out

def functions(g, k):
    out = []
    for i in range(k):
        a, b, x = g.ri(2, 6), g.ri(-9, 9), g.ri(-4, 6); c, d = g.ri(2, 5), g.ri(-5, 5)
        f = i % 4
        if f == 0: out.append(N(f'f(x) = {a}x {sg(b)}. Find f({x}).', a * x + b))
        elif f == 1: out.append(N(f'f(x) = {a}x {sg(b)} and g(x) = {c}x {sg(d)}. Find fg({x}).', a * (c * x + d) + b, explain='fg(x) means f(g(x)): apply g first.'))
        elif f == 2: out.append(g.mc(f'f(x) = {a}x {sg(b)}. Find f⁻¹(x).', f'(x {sg(-b)})/{a}', [f'(x {sg(b)})/{a}', f'{a}x {sg(-b)}', f'x/{a} {sg(b)}']))
        else: out.append(N(f'f(x) = x² {sg(b)}. Find f({x}).', x * x + b))
    return out

def diff(g, k):
    out = []
    for i in range(k):
        a, n, b, m = g.ri(1, 6), g.ri(2, 4), g.ri(1, 9), g.ri(1, 2); x = g.ri(-3, 4)
        if i % 2: out.append(g.mc(f'Differentiate y = {a}x^{n} + {b}x.', f'{a * n}x^{n - 1} + {b}'.replace('x^1 ', 'x '), [f'{a}x^{n - 1} + {b}', f'{a * n}x^{n + 1} + {b}', f'{a * n}x^{n - 1}']))
        else: out.append(N(f'y = {a}x^{n} + {b}x. Find the gradient of the curve when x = {x}.', a * n * x ** (n - 1) + b, explain='Differentiate, then substitute x.'))
    return out

def bounds(g, k):
    out = []
    for i in range(k):
        v = g.ri(10, 200); acc = g.pick([1, 10, 0.1]) if v > 20 else g.pick([1, 0.1])
        lo = v - acc / 2
        out.append(N(f'A length is {v} cm, correct to the nearest {acc} cm. What is its lower bound (cm)?', num(lo, 2)))
        if i % 2: a, b = g.ri(5, 40), g.ri(5, 40); out.append(ext(N(f'a = {a} and b = {b}, both correct to the nearest whole number. Find the upper bound of a + b.', a + b + 1)))
    return out

def reverse_pct(g, k):
    out = []
    for _ in range(k):
        o = g.pick([40, 60, 80, 120, 150, 200, 250, 360, 480]); p = g.pick([10, 15, 20, 25, 30, 40])
        out.append(N(f'After a {p}% increase, a price is ${o * (100 + p) // 100 if o * (100 + p) % 100 == 0 else o * (100 + p) / 100}. What was the original price ($)?', o, explain=f'Divide by {(100 + p) / 100}.'))
    return out

def sets(g, k):
    out = []
    for _ in range(k):
        a, b, both, neither = g.ri(5, 25), g.ri(5, 25), g.ri(1, 5), g.ri(0, 8); tot = a + b - both + neither
        out.append(N(f'In a class of {tot}, {a} study French, {b} study Spanish and {neither} study neither. How many study both?', both, explain='n(A ∪ B) = n(A) + n(B) − n(A ∩ B)'))
    return out

def vectors(g, k):
    out = []
    for i in range(k):
        a, b, c, d = g.ri(-6, 6), g.ri(-6, 6), g.ri(-6, 6), g.ri(-6, 6)
        if i % 2: out.append(g.mc(f'a = ({a}, {b}) and b = ({c}, {d}) as column vectors. Find a + b.', f'({a + c}, {b + d})', [f'({a - c}, {b - d})', f'({a * c}, {b * d})', f'({a + d}, {b + c})']))
        else:
            t = g.pick([(3, 4), (5, 12), (6, 8), (8, 15)]); out.append(N(f'Find the magnitude of the vector ({t[0]}, {t[1]}).', math.hypot(*t), explain='√(x² + y²)'))
    return out

def surds_idx(g, k):
    out = []
    for i in range(k):
        n, s = g.pick([2, 3, 5, 6, 7]), g.ri(2, 6)
        if i % 3 == 0: out.append(g.mc(f'Simplify √{n * s * s}.', f'{s}√{n}', [f'{n}√{s}', f'{s * s}√{n}', f'√{n * s}']))
        elif i % 3 == 1: b = g.pick([4, 8, 9, 16, 25, 27, 64]); r = {4: (2, 2), 8: (2, 3), 9: (3, 2), 16: (2, 4), 25: (5, 2), 27: (3, 3), 64: (4, 3)}[b]; out.append(N(f'Evaluate {b}^(1/{r[1]}).', r[0]))
        else: b, p = g.pick([2, 3, 5, 10]), g.ri(1, 3); out.append(g.mc(f'Evaluate {b}^(−{p}).', f'1/{b ** p}', [f'−{b ** p}', f'{b ** p}', f'−1/{b ** p}']))
    return out

def hist(g, k):
    out = []
    for _ in range(k):
        w = g.pick([5, 10, 20]); f = g.ri(4, 60)
        out.append(N(f'A class interval has width {w} and frequency {f}. What is the frequency density?', num(f / w, 2), tol=0.01, explain='frequency density = frequency ÷ class width'))
    return out

# ---------- Additional maths ----------
def discriminant(g, k):
    out = []
    for _ in range(k):
        a, b, c = g.ri(1, 5), g.ri(-10, 10), g.ri(-10, 10); D = b * b - 4 * a * c
        r = 'two distinct real roots' if D > 0 else 'one repeated root' if D == 0 else 'no real roots'
        out.append(M(f'How many real roots does {a}x² {sg(b)}x {sg(c)} = 0 have? (Discriminant = {b}² − 4×{a}×{c})', ['two distinct real roots', 'one repeated root', 'no real roots'], r))
    return out

def remainder(g, k):
    out = []
    for _ in range(k):
        a, b, c, d = g.ri(1, 3), g.ri(-5, 5), g.ri(-9, 9), g.ri(-9, 9); x = g.ri(-3, 3)
        out.append(N(f'Find the remainder when p(x) = {a}x³ {sg(b)}x² {sg(c)}x {sg(d)} is divided by (x {sg(-x)}).', a * x ** 3 + b * x ** 2 + c * x + d, explain=f'Remainder = p({x}).'))
    return out

def logs(g, k):
    out = []
    for i in range(k):
        b = g.pick([2, 3, 5, 10]); n = g.ri(1, 5)
        if i % 3 == 0: out.append(N(f'Evaluate log_{b}({b ** n}).', n))
        elif i % 3 == 1: out.append(N(f'Solve {b}^x = {b ** n}.', n))
        else:
            x = round(math.log(g.ri(5, 90)) / math.log(b), 3); v = round(b ** x, 3)
            out.append(N(f'Solve {b}^x = {v}, giving x to 3 s.f.', float(f'{x:.3g}'), tol=0.01))
    return out

def radians(g, k):
    out = []
    for i in range(k):
        r, th = g.ri(2, 15), g.pick([0.5, 0.8, 1, 1.2, 1.5, 2, 2.5])
        if i % 2: out.append(N(f'A sector has radius {r} cm and angle {th} radians. Find the arc length (cm).', num(r * th, 2), unit='cm'))
        else: out.append(N(f'A sector has radius {r} cm and angle {th} radians. Find its area (cm²).', num(0.5 * r * r * th, 2), unit='cm²'))
    return out

def perm_comb(g, k):
    out = []
    for i in range(k):
        n, r = g.ri(4, 10), g.ri(2, 4)
        if i % 2: out.append(N(f'In how many ways can {r} students be chosen from {n} (order does not matter)? ⁿCᵣ', math.comb(n, r)))
        else: out.append(N(f'In how many ways can {r} different prizes be given to {n} students (order matters)? ⁿPᵣ', math.perm(n, r)))
    return out

def series(g, k):
    out = []
    for i in range(k):
        a, d, n = g.ri(1, 20), g.ri(-5, 9), g.ri(5, 20)
        if i % 3 == 0: out.append(N(f'An arithmetic progression has first term {a} and common difference {d}. Find the {n}th term.', a + (n - 1) * d))
        elif i % 3 == 1: out.append(N(f'Find the sum of the first {n} terms of the AP with a = {a} and d = {d}.', n * (2 * a + (n - 1) * d) // 2 if n * (2 * a + (n - 1) * d) % 2 == 0 else n * (2 * a + (n - 1) * d) / 2))
        else: r = g.pick([2, 3, 0.5]); n = g.ri(3, 6); out.append(N(f'A geometric progression has first term {a} and common ratio {r}. Find the {n}th term.', num(a * r ** (n - 1), 4)))
    return out

def binom(g, k):
    out = []
    for _ in range(k):
        n, r, b = g.ri(3, 7), None, g.ri(2, 4); r = g.ri(1, n - 1)
        out.append(N(f'Find the coefficient of x^{r} in the expansion of (1 + {b}x)^{n}.', math.comb(n, r) * b ** r))
    return out

def integ(g, k):
    out = []
    for i in range(k):
        a, n = g.ri(1, 4) * g.ri(1, 3), g.ri(1, 3); p, q = 0, g.ri(1, 3)
        if i % 2: out.append(N(f'Evaluate the integral of {a * (n + 1)}x^{n} from x = 0 to x = {q}.', a * q ** (n + 1)))
        else: out.append(g.mc(f'Find ∫ {a * (n + 1)}x^{n} dx.', f'{a}x^{n + 1} + c', [f'{a * (n + 1) * n}x^{n - 1} + c', f'{a * (n + 1)}x^{n + 1} + c', f'{a}x^{n} + c']))
    return out

def kinematics(g, k):
    out = []
    for _ in range(k):
        a, b, t = g.ri(1, 4), g.ri(1, 9), g.ri(1, 5)
        out.append(N(f'A particle has displacement s = {a}t² + {b}t metres. Find its velocity when t = {t} s (m/s).', 2 * a * t + b, unit='m/s', explain='v = ds/dt'))
    return out

def straight(g, k):
    out = []
    for i in range(k):
        x1, y1, x2, y2 = g.ri(-6, 6), g.ri(-6, 6), g.ri(-6, 6), g.ri(-6, 6)
        if x1 == x2: x2 += 2
        if i % 2: out.append(g.mc(f'Find the midpoint of ({x1}, {y1}) and ({x2}, {y2}).', f'({num((x1 + x2) / 2)}, {num((y1 + y2) / 2)})', [f'({x2 - x1}, {y2 - y1})', f'({x1 + x2}, {y1 + y2})', f'({num((x1 - x2) / 2)}, {num((y1 - y2) / 2)})']))
        else: out.append(N(f'Find the length of the line from ({x1}, {y1}) to ({x2}, {y2}), to 2 d.p.', round(math.hypot(x2 - x1, y2 - y1), 2), tol=0.01))
    return out

def maths_units():
    g = R(100010); h = G(100011); h.sample = lambda xs, n: h.r.sample(list(xs), min(n, len(xs))); h.mc = g.mc
    NUM = LS.int_ops(h, 20) + LS.hcf_lcm(h, 16) + LS.prime_fact(h, 10) + LS.sigfig(h, 14) + LS.std_form(h, 20) + bounds(g, 16) + LS.frac_ops(h, 16) + fdp(h, 10) + percent_of(h, 12) + LS.pct_change(h, 16) + ext(reverse_pct(g, 14)) + ext(LS.compound(h, 12)) + ratio(h, 12) + ext(surds_idx(g, 18)) + sets(g, 12)
    ALG = LS.simplify(h, 16) + LS.substitute(h, 14) + LS.expand(h, 18, 9) + LS.solve(h, 24, 9) + LS.inequality(h, 10) + LS.nth_term(h, 18, 9) + simul(g, 18) + ext(quad_solve(g, 20)) + ext(factorise_quad(g, 16)) + ext(functions(g, 20)) + LS.indices(h, 16, 9)
    COO = LS.gradient(h, 20) + straight(g, 14)
    GEO = angles(h, 14, adv=True) + LS.poly_angles(h, 20) + LS.bearings(h, 12) + LS.pythag(h, 16) + trig(g, 24) + ext(sine_cos_rule(g, 16))
    MEN = LS.circles(h, 18) + LS.areas(h, 20) + LS.sdt(h, 12) + LS.density(h, 8)
    TRV = LS.transform(h, 20) + vectors(g, 18)
    STP = averages(h, 20) + LS.freq_mean(h, 14) + prob(h, 10) + LS.prob_more(h, 14) + LS.scatter(h, 8) + ext(hist(g, 12))
    CAL = ext(diff(g, 24))
    return [('number', 'Number', NUM), ('algebra', 'Algebra and graphs', ALG), ('coord', 'Coordinate geometry', COO), ('geometry', 'Geometry and trigonometry', GEO), ('mensuration', 'Mensuration', MEN), ('vectors', 'Transformations and vectors', TRV), ('stats', 'Probability and statistics', STP), ('calculus', 'Functions and calculus (Extended)', CAL)]

def addmaths_units():
    g = R(100020)
    return [('functions', 'Functions and quadratics', functions(g, 24) + quad_solve(g, 20) + discriminant(g, 24) + factorise_quad(g, 14)),
            ('polynomials', 'Factor and remainder theorems', remainder(g, 30)), ('logs', 'Logarithms and exponentials', logs(g, 36)),
            ('lines', 'Straight-line graphs and circular measure', straight(g, 24) + radians(g, 30)), ('counting', 'Permutations, combinations and series', perm_comb(g, 26) + series(g, 30) + binom(g, 20)),
            ('trig', 'Trigonometry', trig(g, 20) + sine_cos_rule(g, 20)), ('calculus', 'Differentiation and integration', diff(g, 30) + integ(g, 30) + kinematics(g, 20)), ('vectors', 'Vectors', vectors(g, 24))]

if __name__ == '__main__':
    build(10, 'maths', 'im', maths_units())
    build(10, 'addmaths', 'ia', addmaths_units())
