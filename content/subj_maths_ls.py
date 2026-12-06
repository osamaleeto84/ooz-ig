"""Cambridge Lower Secondary Mathematics, stages 7-9. Every answer is computed."""
import sys, os, math
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qlib import *
from gen_maths import G, place_value, rounding
from more_maths import nopts, fmt, negatives, factors, primes_sq, bodmas, fdp, percent_of, ratio, convert, angles, coords, averages, prob, dec_addsub, mult10, frac_equiv

def mixed(g, maker, k):
    out = []
    for i in range(k):
        q, a, near, why = maker(i)
        if i % 2 == 0: o, aa = nopts(g, a, near); out.append(M(q, o, aa, why))
        else: out.append(N(q, a, explain=why))
    return out
def sgn(n): return f'+ {n}' if n >= 0 else f'− {-n}'
def frs(f): return f'{f.numerator}' if f.denominator == 1 else f'{f.numerator}/{f.denominator}'

# ---------- number ----------
def int_ops(g, k):
    def mk(i):
        a, b = g.ri(-20, 20), g.ri(-12, 12)
        if b == 0: b = 3
        f = i % 4
        if f == 0: return f'Work out ({a}) + ({b}).', a + b, [1, -1, 2 * b, -2 * b], None
        if f == 1: return f'Work out ({a}) − ({b}).', a - b, [1, -1, 2 * b, -2 * b], 'Subtracting a negative is the same as adding.'
        if f == 2: return f'Work out ({a}) × ({b}).', a * b, [-2 * a * b, a + b, 1, -1], 'Same signs give a positive; different signs give a negative.'
        c = a * b; return f'Work out ({c}) ÷ ({b}).', a, [-2 * a, 1, -1, b], None
    return mixed(g, mk, k)

def hcf_lcm(g, k):
    out = []
    for i in range(k):
        a, b = g.ri(2, 12) * g.ri(2, 6), g.ri(2, 12) * g.ri(2, 6)
        if a == b: b += g.ri(2, 6)
        if i % 2: out.append(N(f'Find the highest common factor (HCF) of {a} and {b}.', math.gcd(a, b)))
        else: out.append(N(f'Find the lowest common multiple (LCM) of {a} and {b}.', a * b // math.gcd(a, b)))
    return out

def prime_fact(g, k):
    out = []
    for _ in range(k):
        ps = sorted(g.r.choices([2, 2, 3, 3, 5, 7, 11], k=g.ri(3, 5))); n = math.prod(ps)
        if n > 2000: continue
        parts = {}; [parts.__setitem__(p, parts.get(p, 0) + 1) for p in ps]
        r = ' × '.join(f'{p}^{e}' if e > 1 else str(p) for p, e in parts.items()).replace('^2', '²').replace('^3', '³').replace('^4', '⁴')
        w1 = ' × '.join(map(str, ps[:-1] + [ps[-1] * 2])); w2 = r.replace('²', '³', 1) if '²' in r else r + ' × 2'; w3 = ' × '.join(map(str, [ps[0] * ps[1]] + ps[2:]))
        out.append(g.mc(f'Write {n} as a product of its prime factors.', r, [w1, w2, w3]) if hasattr(g, 'mc') else M(f'Write {n} as a product of its prime factors.', list(dict.fromkeys([r, w1, w2, w3])), r))
    return out

def indices(g, k, lvl):
    out = []
    for i in range(k):
        a = g.ri(2, 9); m, n = g.ri(2, 7), g.ri(2, 6); f = i % (4 if lvl >= 8 else 2)
        if f == 0: b, e = g.ri(2, 5), g.ri(2, 4); out.append(N(f'Work out {b}^{e}.'.replace('^', '^'), b ** e))
        elif f == 1: x = g.ri(2, 15); out.append(N(f'What is the square root of {x * x}?', x))
        elif f == 2: out.append(M(f'Simplify x^{m} × x^{n}.', list(dict.fromkeys([f'x^{m + n}', f'x^{m * n}', f'x^{abs(m - n)}', f'2x^{m + n}'])), f'x^{m + n}', 'Add the powers when multiplying.'))
        else:
            m, n = max(m, n) + 1, min(m, n); out.append(M(f'Simplify y^{m} ÷ y^{n}.', list(dict.fromkeys([f'y^{m - n}', f'y^{m + n}', f'y^{m * n}', f'1^{m - n}'])), f'y^{m - n}', 'Subtract the powers when dividing.'))
    return out

def std_form(g, k):
    out = []
    for i in range(k):
        m = g.ri(11, 99) / 10; e = g.ri(3, 8)
        if i % 3 == 2:
            e = -g.ri(2, 5); val = m * 10 ** e; s = f'{val:.{abs(e) + 1}f}'.rstrip('0')
            out.append(g.mc(f'Write {s} in standard form.', f'{m} × 10^{e}', [f'{m} × 10^{-e}', f'{m} × 10^{e + 1}', f'{m * 10:g} × 10^{e - 1}']))
        else:
            n = int(round(m * 10 ** e)); r = f'{m} × 10^{e}'
            if i % 3 == 0: out.append(g.mc(f'Write {n:,} in standard form.', r, [f'{m} × 10^{e + 1}', f'{m} × 10^{e - 1}', f'{m * 10:g} × 10^{e - 1}']))
            else: out.append(N(f'Write {m} × 10^{e} as an ordinary number.', n))
    return out

def sigfig(g, k):
    out = []
    for i in range(k):
        x = round(g.ri(1000, 999999) / g.pick([1, 10, 100, 1000]), 3); s = g.pick([1, 2, 3])
        r = float(f'{x:.{s}g}'); r = int(r) if r == int(r) else r
        o, a = nopts(g, r, [10 ** (int(math.log10(abs(r))) - s + 1) if r else 1, -(10 ** (int(math.log10(abs(r))) - s + 1)) if r else -1, r * 9 if r else 1])
        out.append(M(f'Round {fmt(x)} to {s} significant figure{"s" if s > 1 else ""}.', o, a))
    return out

def frac_ops(g, k):
    out = []
    for i in range(k):
        a, b = Fr(g.ri(1, 7), g.ri(2, 9)), Fr(g.ri(1, 7), g.ri(2, 9)); op = '+−×÷'[i % 4]
        r = {'+': a + b, '−': a - b, '×': a * b, '÷': a / b}[op]
        w = [frs(x) for x in [r + Fr(1, max(2, r.denominator)), r * 2 if r != 0 else Fr(1, 2), Fr(a.numerator + b.numerator, a.denominator + b.denominator) if op in '+−' else Fr(a.numerator * b.denominator, a.denominator)] if x != r]
        out.append(M(f'Work out {frs(a)} {op} {frs(b)}. Give your answer in its simplest form.', list(dict.fromkeys([frs(r)] + w))[:4], frs(r)))
    return out

def pct_change(g, k):
    def mk(i):
        n = g.pick([40, 50, 80, 120, 150, 200, 250, 400, 500]); p = g.pick([5, 10, 12, 15, 20, 25, 30, 40])
        if i % 3 == 0: return f'Increase {n} by {p}%.', n * (100 + p) / 100 if n * p % 100 else n * (100 + p) // 100, [n * p / 100, -n * p / 100, 1, 10], f'Multiply by {(100 + p) / 100}.'
        if i % 3 == 1: return f'Decrease {n} by {p}%.', n * (100 - p) / 100 if n * p % 100 else n * (100 - p) // 100, [n * p / 100, -n * p / 100, 1, 10], f'Multiply by {(100 - p) / 100}.'
        old = n; new = n + n * p // 100 if n * p % 100 == 0 else n + 10; ch = (new - old) * 100 / old
        ch = int(ch) if ch == int(ch) else round(ch, 1)
        return f'A price rises from ${old} to ${new}. What is the percentage increase?', ch, [5, -5, 10, 1], 'change ÷ original × 100'
    return mixed(g, mk, k)

def compound(g, k):
    out = []
    for i in range(k):
        P = g.pick([100, 200, 500, 1000, 2000]); r = g.pick([2, 3, 4, 5, 10]); n = g.ri(2, 3)
        v = round(P * (1 + r / 100) ** n, 2)
        out.append(N(f'${P:,} is invested at {r}% compound interest per year. How much is it worth after {n} years? (to the nearest cent)', v, tol=0.01))
    return out

# ---------- algebra ----------
def simplify(g, k):
    out = []
    for i in range(k):
        a, b, c, d = g.ri(1, 9), g.ri(1, 9), g.ri(1, 9), g.ri(1, 9)
        f = i % 3
        if f == 0: r = f'{a + c}x {sgn(b - d)}' if b != d else f'{a + c}x'; q = f'{a}x + {b} + {c}x − {d}'
        elif f == 1: r = f'{a * c}xy'; q = f'{a}x × {c}y'
        else: r = f'{a + b}a {sgn(c - d)}b'.replace(' + 0b', '').replace(' − 0b', ''); q = f'{a}a + {c}b + {b}a − {d}b'
        r = r.replace(' 1x', ' x').replace(' 1b', ' b')
        w = [r.replace(str(a + c), str(a + c + 1), 1) if f == 0 else r + '²' if f == 1 else r.replace(f'{a + b}a', f'{a + b + 1}a'), f'{a + b + c + d}x' if f != 1 else f'{a + c}xy', f'{a * c}x' if f == 1 else f'{a + b + c - d}' ]
        out.append(M(f'Simplify {q}.', list(dict.fromkeys([r] + w))[:4], r))
    return out

def substitute(g, k):
    out = []
    for i in range(k):
        x, y = g.ri(-5, 9), g.ri(1, 6); a, b = g.ri(2, 7), g.ri(1, 9)
        f = i % 4
        if f == 0: out.append(N(f'If x = {x}, find the value of {a}x + {b}.', a * x + b))
        elif f == 1: out.append(N(f'If x = {x} and y = {y}, find the value of {a}x − y.', a * x - y))
        elif f == 2: out.append(N(f'If n = {abs(x) + 1}, find the value of n² + {b}.', (abs(x) + 1) ** 2 + b))
        else: out.append(N(f'Use the formula P = 2(l + w) to find P when l = {a + 3} and w = {b}.', 2 * (a + 3 + b)))
    return out

def expand(g, k, lvl):
    out = []
    for i in range(k):
        a, b, c = g.ri(2, 9), g.ri(1, 9), g.ri(1, 9)
        if lvl >= 9 and i % 2:
            r = f'x² + {b + c}x + {b * c}'; out.append(M(f'Expand and simplify (x + {b})(x + {c}).', list(dict.fromkeys([r, f'x² + {b * c}x + {b + c}', f'x² + {b * c}', f'2x + {b + c}'])), r))
        else:
            r = f'{a}x + {a * b}'; out.append(M(f'Expand {a}(x + {b}).', list(dict.fromkeys([r, f'{a}x + {b}', f'{a + b}x', f'x + {a * b}'])), r))
            if lvl >= 8:
                h = math.gcd(a, a * b); out.append(M(f'Factorise {a}x + {a * b} fully.', list(dict.fromkeys([f'{a}(x + {b})', f'{a}x(1 + {b})', f'x({a} + {a * b})', f'{a * b}(x + {a})'])), f'{a}(x + {b})'))
    return out

def solve(g, k, lvl):
    out = []
    for i in range(k):
        x = g.ri(-6, 12); a, b = g.ri(2, 9), g.ri(1, 20)
        f = i % (3 if lvl >= 8 else 2)
        if f == 0: out.append(N(f'Solve x + {b} = {x + b}.', x))
        elif f == 1: out.append(N(f'Solve {a}x {sgn(b)} = {a * x + b}.', x, explain=f'Subtract {b}, then divide by {a}.'))
        else:
            c = g.ri(1, a - 1) if a > 1 else 1; d = (a - c) * x + b
            out.append(N(f'Solve {a}x + {b} = {c}x + {d}.', x, explain=f'Collect x terms: {a - c}x = {d - b}.'))
    return out

def nth_term(g, k, lvl):
    out = []
    for i in range(k):
        d, c = g.ri(2, 9), g.ri(-5, 10); seq = [d * n + c for n in range(1, 6)]
        f = i % 3
        if f == 0: out.append(M(f'Find the nth term of the sequence {", ".join(map(str, seq[:4]))}, …', list(dict.fromkeys([f'{d}n {sgn(c)}', f'{c}n {sgn(d)}', f'n {sgn(d)}', f'{d}n {sgn(c + d)}'])), f'{d}n {sgn(c)}'))
        elif f == 1: n = g.ri(10, 50); out.append(N(f'The nth term of a sequence is {d}n {sgn(c)}. Find the {n}th term.', d * n + c))
        else: out.append(N(f'What is the term-to-term rule (the amount added each time) for {", ".join(map(str, seq[:4]))}?', d))
    return out

def gradient(g, k):
    out = []
    for i in range(k):
        m, c = g.ri(-5, 6), g.ri(-8, 8)
        if m == 0: m = 2
        if i % 3 == 0: out.append(N(f'What is the gradient of the line y = {m}x {sgn(c)}?', m))
        elif i % 3 == 1: out.append(N(f'Where does y = {m}x {sgn(c)} cross the y-axis? (give the y-value)', c))
        else:
            x1, y1 = g.ri(-5, 5), g.ri(-5, 5); dx = g.ri(1, 5); x2, y2 = x1 + dx, y1 + m * dx
            out.append(N(f'Find the gradient of the line through ({x1}, {y1}) and ({x2}, {y2}).', m, explain='gradient = change in y ÷ change in x'))
    return out

def inequality(g, k):
    out = []
    for _ in range(k):
        a, x, b = g.ri(2, 6), g.ri(-3, 8), g.ri(1, 10)
        out.append(M(f'Solve {a}x + {b} > {a * x + b}.', list(dict.fromkeys([f'x > {x}', f'x < {x}', f'x > {a * x}', f'x = {x}', f'x > {x + 1}']))[:4], f'x > {x}'))
    return out

# ---------- geometry & measure ----------
def poly_angles(g, k):
    out = []
    for i in range(k):
        n = g.pick([5, 6, 8, 9, 10, 12]); f = i % 3
        if f == 0: out.append(N(f'What is the sum of the interior angles of a polygon with {n} sides (degrees)?', (n - 2) * 180, explain='(n − 2) × 180'))
        elif f == 1: out.append(N(f'Each exterior angle of a regular {n}-sided polygon is how many degrees?', 360 // n if 360 % n == 0 else round(360 / n, 1)))
        else: out.append(N(f'Each interior angle of a regular {n}-sided polygon is how many degrees?', 180 - 360 // n if 360 % n == 0 else round(180 - 360 / n, 1)))
    for a in [g.ri(30, 150) for _ in range(k // 2)]:
        t = g.pick(['corresponding', 'alternate', 'co-interior'])
        out.append(N(f'Two parallel lines are cut by a transversal. One angle is {a}°. What is the {t} angle to it (degrees)?', 180 - a if t == 'co-interior' else a, explain={'corresponding': 'Corresponding angles are equal.', 'alternate': 'Alternate angles are equal.', 'co-interior': 'Co-interior angles add up to 180°.'}[t]))
    return out

def circles(g, k):
    out = []
    for i in range(k):
        r = g.ri(2, 15); f = i % 3
        if f == 0: out.append(N(f'Find the area of a circle with radius {r} cm. Use π = 3.14. (cm², to 2 d.p.)', round(3.14 * r * r, 2), tol=0.05, unit='cm²'))
        elif f == 1: out.append(N(f'Find the circumference of a circle with radius {r} cm. Use π = 3.14. (cm, to 2 d.p.)', round(2 * 3.14 * r, 2), tol=0.05, unit='cm'))
        else: out.append(N(f'Find the circumference of a circle with diameter {2 * r} cm. Use π = 3.14. (cm)', round(3.14 * 2 * r, 2), tol=0.05, unit='cm'))
    return out

def areas(g, k):
    out = []
    for i in range(k):
        a, b, h = g.ri(3, 15), g.ri(3, 15), g.ri(2, 12); f = i % 4
        if f == 0: out.append(N(f'Find the area of a trapezium with parallel sides {a} cm and {b} cm and height {h} cm (cm²).', (a + b) * h / 2 if (a + b) * h % 2 else (a + b) * h // 2, unit='cm²', explain='½(a + b)h'))
        elif f == 1: out.append(N(f'Find the area of a parallelogram with base {a} cm and height {h} cm (cm²).', a * h, unit='cm²'))
        elif f == 2: out.append(N(f'A prism has a cross-section of area {a * b} cm² and length {h} cm. Find its volume (cm³).', a * b * h, unit='cm³'))
        else: out.append(N(f'Find the surface area of a cuboid {a} cm by {b} cm by {h} cm (cm²).', 2 * (a * b + b * h + a * h), unit='cm²'))
    return out

def pythag(g, k):
    trip = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (6, 8, 10), (9, 12, 15), (20, 21, 29), (12, 16, 20)]
    out = []
    for i in range(k):
        a, b, c = g.pick(trip); m = g.ri(1, 3); a, b, c = a * m, b * m, c * m
        if i % 2: out.append(N(f'A right-angled triangle has shorter sides {a} cm and {b} cm. Find the hypotenuse (cm).', c, unit='cm', explain='a² + b² = c²'))
        else: out.append(N(f'A right-angled triangle has hypotenuse {c} cm and one side {a} cm. Find the other side (cm).', b, unit='cm'))
    return out

def sdt(g, k):
    out = []
    for i in range(k):
        s, t = g.ri(3, 90), g.ri(2, 8); d = s * t; f = i % 3
        if f == 0: out.append(N(f'A car travels {d} km in {t} hours. Find its average speed (km/h).', s, unit='km/h'))
        elif f == 1: out.append(N(f'A train travels at {s} km/h for {t} hours. How far does it go (km)?', d, unit='km'))
        else: out.append(N(f'How long does it take to travel {d} km at {s} km/h (hours)?', t, unit='hours'))
    return out

def density(g, k):
    out = []
    for i in range(k):
        dn, v = g.ri(2, 12), g.ri(5, 50)
        out.append(N(f'An object has mass {dn * v} g and volume {v} cm³. Find its density (g/cm³).', dn, unit='g/cm³'))
    return out

def bearings(g, k):
    out = []
    for _ in range(k):
        b = g.ri(10, 350); out.append(N(f'The bearing of B from A is {b:03d}°. What is the bearing of A from B (degrees)?', (b + 180) % 360, explain='Add or subtract 180°.'))
    return out

def transform(g, k):
    out = []
    for i in range(k):
        x, y = g.ri(-6, 6), g.ri(-6, 6); f = i % 4
        if f == 0: r, d = (x, -y), 'reflected in the x-axis'
        elif f == 1: r, d = (-x, y), 'reflected in the y-axis'
        elif f == 2: r, d = (-y, x), 'rotated 90° anticlockwise about the origin'
        else: s = g.ri(2, 3); r, d = (x * s, y * s), f'enlarged by scale factor {s} from the origin'
        rr = f'({r[0]}, {r[1]})'; w = [z for z in dict.fromkeys([f'({r[1]}, {r[0]})', f'({-r[0]}, {-r[1]})', f'({x}, {y})', f'({r[0] + 1}, {r[1]})']) if z != rr][:3]
        out.append(M(f'The point ({x}, {y}) is {d}. Where is it now?', [rr] + w, rr))
    return out

# ---------- statistics ----------
def freq_mean(g, k):
    out = []
    for _ in range(k):
        vals = sorted(g.sample(range(0, 6), 4)); fr = [g.ri(1, 9) for _ in vals]; tot = sum(v * f for v, f in zip(vals, fr)); n = sum(fr)
        tab = ', '.join(f'{v} goals: {f} matches' for v, f in zip(vals, fr))
        m = round(tot / n, 2)
        out.append(N(f'A team recorded goals per match. {tab}. Find the mean number of goals (to 2 d.p.).', m, tol=0.01, explain='Σ(value × frequency) ÷ total frequency'))
    return out

def prob_more(g, k):
    out = []
    for i in range(k):
        p = Fr(g.ri(1, 9), 10); f = i % 3
        if f == 0: out.append(N(f'The probability of rain tomorrow is {float(p)}. What is the probability it will NOT rain?', round(1 - float(p), 2)))
        elif f == 1: n = g.pick([50, 100, 200, 300]); out.append(N(f'The probability a spinner lands on red is {float(p)}. It is spun {n} times. How many reds would you expect?', int(n * p)))
        else:
            a, b = g.ri(1, 6), g.ri(1, 6); out.append(M(f'Two fair coins are flipped. What is the probability of getting two heads?', ['1/4', '1/2', '1/3', '3/4'], '1/4'))
    return out

def scatter(g, k):
    S = [('height and shoe size', 'positive'), ('hours of revision and test score', 'positive'), ('temperature and hot drinks sold', 'negative'), ('age of a car and its value', 'negative'), ('shoe size and maths score', 'no correlation'),
         ('outside temperature and ice creams sold', 'positive'), ('speed of a car and journey time', 'negative'), ('birth month and height', 'no correlation')]
    return [M(f'What type of correlation would you expect between {a}?', ['positive', 'negative', 'no correlation'], b) for a, b in g.sample(S, k)]

def units(stage):
    g = G(77000 + stage); g.sample = lambda xs, n: g.r.sample(list(xs), min(n, len(xs))); g.mc = lambda q, r, w, k=3, why=None: M(q, list(dict.fromkeys([r] + [x for x in w if x != r]))[:4], r, why)
    L = stage
    NUM = int_ops(g, 40) + hcf_lcm(g, 20) + prime_fact(g, 16) + indices(g, 26, L) + sigfig(g, 16) + bodmas(g, 14) + negatives(g, 10) + primes_sq(g, 12) + (std_form(g, 24) if L >= 8 else place_value(g, 1000000, 9999999, 10) + rounding(g, 10000, 999999, 1000, 8))
    FR = frac_ops(g, 40) + fdp(g, 14) + percent_of(g, 16) + pct_change(g, 24) + ratio(g, 20) + (compound(g, 14) if L >= 9 else dec_addsub(g, 12, 2) + mult10(g, 10, dec=True))
    ALG = simplify(g, 30) + substitute(g, 28) + expand(g, 24, L) + solve(g, 36, L) + nth_term(g, 24, L) + (gradient(g, 24) if L >= 8 else []) + (inequality(g, 12) if L >= 9 else [])
    GEO = angles(g, 16, adv=True) + poly_angles(g, 28) + transform(g, 24) + coords(g, 10, quad4=True) + (bearings(g, 12) if L >= 8 else []) + (pythag(g, 24) if L >= 9 else [])
    MEA = circles(g, 30 if L >= 8 else 18) + areas(g, 36) + sdt(g, 24) + convert(g, 16, dec=True) + (density(g, 12) if L >= 8 else [])
    ST = averages(g, 30) + freq_mean(g, 20) + prob(g, 14) + prob_more(g, 24) + scatter(g, 8)
    return [('number', 'Number: integers, powers and rounding', NUM), ('fdp', 'Fractions, decimals, percentages and ratio', FR), ('algebra', 'Algebra', ALG), ('geometry', 'Geometry and transformations', GEO), ('measure', 'Measures: area, volume, circles, speed', MEA), ('stats', 'Statistics and probability', ST)]

if __name__ == '__main__':
    for st in (7, 8, 9): build(st, 'maths', f'm{st}', units(st))
