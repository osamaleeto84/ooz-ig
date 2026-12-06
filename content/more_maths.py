"""Extra maths generators: every answer is computed. extra(stage, unit) -> list of questions."""
from fractions import Fraction as Fr
from math import gcd
from qlib import *
from gen_maths import *

def fmt(x):
    if isinstance(x, float):
        s = f'{x:,.3f}'.rstrip('0').rstrip('.')
        return s
    return f'{x:,}'

def nopts(g, ans, near):
    s = {ans}; t = 0
    while len(s) < 4 and t < 300:
        v = ans + g.pick(near); t += 1
        if isinstance(ans, float): v = round(v, 3)
        if (ans >= 0 and v < 0) or v == ans: continue
        s.add(v)
    o = list(s); g.r.shuffle(o); return [fmt(x) for x in o], fmt(ans)

def mixed(g, maker, k):
    out = []
    for i in range(k):
        q, a, near, why = maker(i)
        if i % 2 == 0:
            o, aa = nopts(g, a, near); out.append(M(q, o, aa, why))
        else: out.append(N(q, a, explain=why))
    return out

# ---- number ----
def count_on(g, lo, hi, k):
    def mk(i):
        n = g.ri(lo, hi); d = g.pick([1, 2, 10]) if hi > 30 else 1
        if i % 4 < 2: return f'What number is {d} more than {n}?', n + d, [1, -1, 2, 10], None
        return f'What number is {d} less than {n}?', n - d, [1, -1, 2, 10], None
    return mixed(g, mk, k)

def odd_even(g, lo, hi, k):
    out = []
    for _ in range(k):
        xs = g.r.sample(range(lo, hi), 4); ev = [x for x in xs if x % 2 == 0]; od = [x for x in xs if x % 2]
        if ev and od:
            want = g.pick(['even', 'odd']); right = (ev if want == 'even' else od)[0]
            if len(ev if want == 'even' else od) == 1:
                out.append(M(f'Which number is {want}?', [str(x) for x in xs], str(right), 'Even numbers end in 0, 2, 4, 6 or 8.'))
    return out

def bonds(g, total, k):
    out = []
    for i in range(k):
        a = g.ri(0, total)
        if i % 2: out.append(F(f'{a} + ____ = {total}', [str(total - a)]))
        else:
            o, aa = nopts(g, total - a, [1, -1, 2, -2]); out.append(M(f'Which number goes with {a} to make {total}?', o, aa))
    return out

def double_half(g, lo, hi, k):
    def mk(i):
        n = g.ri(lo, hi)
        if i % 4 < 2: return f'What is double {n}?', 2 * n, [1, -1, 2, 10, -10], f'Double means × 2: {n} + {n} = {2 * n}.'
        n = n * 2; return f'What is half of {n}?', n // 2, [1, -1, 2, 10], None
    return mixed(g, mk, k)

def partition(g, lo, hi, k):
    out = []
    for _ in range(k):
        n = g.ri(lo, hi); s = str(n); parts = [int(d) * 10 ** (len(s) - 1 - i) for i, d in enumerate(s) if d != '0']
        if len(parts) < 2: continue
        gap = g.ri(0, len(parts) - 1); shown = ' + '.join('____' if j == gap else f'{p:,}' for j, p in enumerate(parts))
        out.append(F(f'{n:,} = {shown}', [f'{parts[gap]:,}', str(parts[gap])]))
    return out

def mult10(g, k, dec=False):
    out = []
    for i in range(k):
        f = g.pick([10, 100, 1000])
        if dec:
            n = round(g.ri(1, 9999) / g.pick([10, 100]), 2)
            if i % 2: a = round(n * f, 3); out.append(N(f'Work out {fmt(n)} × {f:,}.', a, explain=f'Multiplying by {f:,} moves the digits {len(str(f)) - 1} places to the left.'))
            else: a = round(n / f, 5); out.append(N(f'Work out {fmt(n)} ÷ {f:,}.', a, explain=f'Dividing by {f:,} moves the digits {len(str(f)) - 1} places to the right.'))
        else:
            n = g.ri(2, 99); a = n * f; o, aa = nopts(g, a, [a * 9, -a + n, a // 10 * 9 if a > 100 else 1, n])
            out.append(M(f'{n} × {f:,} = ?', o, aa))
    return out

def negatives(g, k):
    def mk(i):
        a = g.ri(-15, 10); b = g.ri(2, 15)
        if i % 3 == 0: return f'The temperature is {a} °C. It rises by {b} degrees. What is the new temperature in °C?', a + b, [1, -1, 2, -2, -2 * b], None
        if i % 3 == 1: return f'The temperature is {a} °C. It falls by {b} degrees. What is the new temperature in °C?', a - b, [1, -1, 2, -2, 2 * b], None
        c = g.ri(-12, -1); d = g.ri(1, 12); return f'What is the difference between {c} °C and {d} °C (in degrees)?', d - c, [1, -1, 2 * c, -2], f'From {c} to 0 is {-c}, then 0 to {d} is {d}: {-c} + {d} = {d - c}.'
    return mixed(g, mk, k)

def factors(g, k):
    out = []
    for i in range(k):
        n = g.pick([12, 16, 18, 20, 24, 28, 30, 32, 36, 40, 42, 45, 48, 54, 56, 60, 63, 72])
        fs = [d for d in range(1, n + 1) if n % d == 0]; nf = [d for d in range(2, 13) if n % d]
        if i % 3 == 0 and nf:
            r = g.pick(fs[1:-1] or fs); wrong = g.r.sample(nf, min(3, len(nf)))
            out.append(M(f'Which number is a factor of {n}?', [str(x) for x in g.r.sample([r] + wrong, len(wrong) + 1)], str(r)))
        elif i % 3 == 1:
            m = g.ri(3, 12); r = m * g.ri(3, 12); w = list({r + 1, r - 1, r + m // 2 if m > 2 else r + 2} - {r})
            out.append(M(f'Which number is a multiple of {m}?', [str(x) for x in g.r.sample([r] + w[:3], len(w[:3]) + 1)], str(r)))
        else:
            a, b = g.r.sample([4, 6, 8, 9, 10, 12, 15], 2); l = a * b // gcd(a, b)
            out.append(N(f'What is the lowest common multiple of {a} and {b}?', l))
    return out

def primes_sq(g, k):
    P = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
    C = [x for x in range(4, 100) if x not in P]
    out = []
    for i in range(k):
        if i % 2:
            r = g.pick(P[3:]); out.append(M('Which number is prime?', [str(x) for x in g.r.sample([r] + g.r.sample([c for c in C if c % 2], 3), 4)], str(r), 'A prime number has exactly two factors: 1 and itself.'))
        else:
            n = g.ri(2, 12); sq = g.pick([True, False])
            if sq: out.append(N(f'What is {n}² ({n} squared)?', n * n))
            else: out.append(N(f'What is the square root of {n * n}?', n))
    return out

def bodmas(g, k):
    out = []
    for i in range(k):
        a, b, c = g.ri(2, 12), g.ri(2, 9), g.ri(2, 9)
        form = i % 4
        if form == 0: q, v, w = f'{a} + {b} × {c}', a + b * c, (a + b) * c
        elif form == 1: q, v, w = f'({a} + {b}) × {c}', (a + b) * c, a + b * c
        elif form == 2: q, v, w = f'{a * c + b * c} − {b} × {c}', a * c, (a * c) * c
        else: q, v, w = f'{b * c} ÷ {c} + {a}', b + a, b * c // (c + a) if c + a else 0
        o = list(dict.fromkeys([v, w, v + 1, v + c, v - 1]))[:4]; g.r.shuffle(o)
        out.append(M(f'{q} = ?', [str(x) for x in o], str(v), 'Brackets first, then × and ÷, then + and −.'))
    return out

def long_mul(g, k, a_rng, b_rng):
    def mk(i):
        a, b = g.ri(*a_rng), g.ri(*b_rng)
        return f'Work out {a:,} × {b}.', a * b, [10, -10, a, -a, 100], None
    return mixed(g, mk, k)

def long_div(g, k, d_rng, q_rng, rem=False):
    out = []
    for i in range(k):
        d, q = g.ri(*d_rng), g.ri(*q_rng); r = g.ri(1, d - 1) if rem and i % 2 else 0
        n = d * q + r
        if r: out.append(M(f'{n:,} ÷ {d} = ?', g.r.sample([f'{q} r {r}', f'{q + 1} r {r}', f'{q} r {r + 1 if r + 1 < d else r - 1}', f'{q - 1} r {r}'], 4), f'{q} r {r}'))
        else: out.append(N(f'Work out {n:,} ÷ {d}.', q))
    return out

def dec_addsub(g, k, dp=1):
    def mk(i):
        a = g.ri(10, 999) / 10 ** dp; b = g.ri(10, 999) / 10 ** dp
        if i % 4 < 2: return f'Work out {fmt(a)} + {fmt(b)}.', round(a + b, dp), [0.1, -0.1, 1, -1, 0.01], None
        a, b = max(a, b), min(a, b); return f'Work out {fmt(a)} − {fmt(b)}.', round(a - b, dp), [0.1, -0.1, 1, -1, 0.01], None
    return mixed(g, mk, k)

def dec_order(g, k):
    out = []
    for _ in range(k):
        xs = sorted({round(g.ri(1, 999) / 100, 2) for _ in range(5)})
        if len(xs) >= 4: out.append(O('Order these decimals from smallest to largest.', [fmt(x) for x in xs]))
    return out

# ---- fractions / percentages ----
def frac_equiv(g, k):
    out = []
    for i in range(k):
        d = g.pick([2, 3, 4, 5, 6, 8, 10]); n = g.ri(1, d - 1); m = g.ri(2, 5)
        if i % 3 == 0: out.append(F(f'{n}/{d} = ____/{d * m}', [str(n * m)], explain=f'Multiply top and bottom by {m}.'))
        elif i % 3 == 1:
            f = Fr(n * m, d * m); o = list(dict.fromkeys([f'{f.numerator}/{f.denominator}', f'{n * m}/{d}', f'{n}/{d * m}', f'{f.numerator + 1}/{f.denominator}']))
            g.r.shuffle(o); out.append(M(f'Simplify {n * m}/{d * m}.', o, f'{f.numerator}/{f.denominator}'))
        else:
            a, b = Fr(g.ri(1, 7), 8), Fr(g.ri(1, 5), 6)
            if a == b: continue
            out.append(M(f'Which fraction is larger: {a.numerator}/{a.denominator} or {b.numerator}/{b.denominator}?', [f'{a.numerator}/{a.denominator}', f'{b.numerator}/{b.denominator}'], f'{max(a, b).numerator}/{max(a, b).denominator}'))
    return out

def frac_add(g, k):
    out = []
    for i in range(k):
        d = g.pick([4, 5, 6, 8, 10, 12]); a, b = g.ri(1, d - 1), g.ri(1, d - 1)
        if i % 2 == 0 and a + b < d * 2:
            s = Fr(a + b, d); r = f'{s.numerator}/{s.denominator}'
            o = list(dict.fromkeys([r, f'{a + b}/{2 * d}', f'{a + b + 1}/{d}', f'{a * b}/{d}']))
            g.r.shuffle(o); out.append(M(f'{a}/{d} + {b}/{d} = ? (simplest form)', o, r))
        else:
            a, b = max(a, b), min(a, b)
            if a == b: continue
            s = Fr(a - b, d); r = f'{s.numerator}/{s.denominator}'
            o = list(dict.fromkeys([r, f'{a - b}/0' if False else f'{a + b}/{d}', f'{a - b}/{2 * d}', f'{a - b + 1}/{d}']))
            g.r.shuffle(o); out.append(M(f'{a}/{d} − {b}/{d} = ? (simplest form)', o, r))
    return out

def fdp(g, k):
    T = [('1/2', '0.5', '50%'), ('1/4', '0.25', '25%'), ('3/4', '0.75', '75%'), ('1/5', '0.2', '20%'), ('2/5', '0.4', '40%'), ('3/5', '0.6', '60%'), ('4/5', '0.8', '80%'), ('1/10', '0.1', '10%'), ('3/10', '0.3', '30%'), ('7/10', '0.7', '70%'), ('9/10', '0.9', '90%'), ('1/100', '0.01', '1%'), ('1/8', '0.125', '12.5%')]
    out = []
    for i in range(k):
        f, d, p = g.pick(T); others = [t for t in T if t[0] != f]
        if i % 3 == 0: out.append(M(f'Write {f} as a decimal.', g.r.sample([d] + [t[1] for t in g.r.sample(others, 3)], 4), d))
        elif i % 3 == 1: out.append(M(f'Write {d} as a percentage.', g.r.sample([p] + [t[2] for t in g.r.sample(others, 3)], 4), p))
        else: out.append(M(f'Which fraction is equal to {p}?', g.r.sample([f] + [t[0] for t in g.r.sample(others, 3)], 4), f))
    return out

def percent_of(g, k):
    def mk(i):
        p = g.pick([10, 20, 25, 30, 40, 50, 75, 5, 15, 60]); n = g.pick([20, 40, 60, 80, 120, 160, 200, 240, 300, 360, 400, 500])
        a = p * n // 100 if p * n % 100 == 0 else p * n / 100
        if i % 3 == 2:
            return f'A coat costs ${n}. It is reduced by {p}%. What is the sale price in dollars?', n - a, [5, -5, 10, -10, a], f'{p}% of {n} is {fmt(a)}, so {n} − {fmt(a)} = {fmt(n - a)}.'
        return f'What is {p}% of {n}?', a, [5, -5, 10, -10, 1], f'10% of {n} is {fmt(n / 10)}.'
    return mixed(g, mk, k)

def ratio(g, k):
    out = []
    for i in range(k):
        a, b = g.ri(1, 5), g.ri(1, 5)
        if a == b: continue
        m = g.ri(2, 10); tot = (a + b) * m
        if i % 2: out.append(N(f'Share {tot} sweets in the ratio {a} : {b}. How many are in the larger share?', max(a, b) * m))
        else: out.append(N(f'For every {a} red beads there are {b} blue beads. There are {a * m} red beads. How many blue beads are there?', b * m))
    return out

# ---- measure ----
CONV = [('m', 'cm', 100), ('km', 'm', 1000), ('kg', 'g', 1000), ('l', 'ml', 1000), ('cm', 'mm', 10)]
def convert(g, k, dec=False):
    out = []
    for i in range(k):
        big, small, f = g.pick(CONV)
        if dec:
            v = g.ri(11, 99) / 10
            if i % 2: out.append(N(f'Convert {fmt(v)} {big} to {small}.', round(v * f, 3), unit=small))
            else: w = g.ri(1, 9) * f // 10 + g.ri(1, 9) * f // 100 if f >= 100 else g.ri(11, 99); out.append(N(f'Convert {w:,} {small} to {big}.', round(w / f, 4), unit=big))
        else:
            v = g.ri(2, 9)
            if i % 2: out.append(N(f'How many {small} are in {v} {big}?', v * f, unit=small))
            else:
                o, aa = nopts(g, v * f, [f, -f, v * f * 9, v * 10 - v * f if v * 10 != v * f else 1])
                out.append(M(f'{v} {big} = ? {small}', o, aa))
    return out

def durations(g, k):
    out = []
    for i in range(k):
        h1, m1 = g.ri(7, 15), g.pick([0, 5, 10, 15, 20, 30, 40, 45, 50])
        d = g.pick([25, 35, 45, 50, 70, 85, 95, 105, 125])
        e = h1 * 60 + m1 + d; h2, m2 = divmod(e, 60)
        if i % 2: out.append(N(f'A film starts at {h1:02d}:{m1:02d} and ends at {h2:02d}:{m2:02d}. How many minutes long is it?', d, unit='minutes'))
        else:
            r = f'{h2:02d}:{m2:02d}'; w = [f'{h2:02d}:{(m2 + 10) % 60:02d}', f'{h2 + 1:02d}:{m2:02d}', f'{h2 - 1:02d}:{m2:02d}']
            out.append(M(f'A bus leaves at {h1:02d}:{m1:02d}. The journey takes {d} minutes. When does it arrive?', g.r.sample([r] + w, 4), r))
    return out

def area_more(g, k, tri=False, vol=False):
    out = []
    for i in range(k):
        a, b, c = g.ri(2, 15), g.ri(2, 15), g.ri(2, 10)
        f = i % 3
        if tri and f == 0: out.append(N(f'A triangle has base {2 * a} cm and perpendicular height {b} cm. What is its area in cm²?', a * b, unit='cm²', explain='Area = ½ × base × height.'))
        elif vol and f == 1: out.append(N(f'A cuboid measures {a} cm by {b} cm by {c} cm. What is its volume in cm³?', a * b * c, unit='cm³'))
        else:
            p = 2 * (a + b); out.append(N(f'A rectangle has perimeter {p} cm and length {a} cm. What is its width in cm?', b, unit='cm'))
    return out

# ---- geometry ----
SHAPES2 = [('triangle', 3, 3), ('square', 4, 4), ('rectangle', 4, 4), ('pentagon', 5, 5), ('hexagon', 6, 6), ('octagon', 8, 8), ('heptagon', 7, 7)]
SHAPES3 = [('cube', 6, 12, 8), ('cuboid', 6, 12, 8), ('square-based pyramid', 5, 8, 5), ('triangular prism', 5, 9, 6), ('tetrahedron', 4, 6, 4), ('pentagonal prism', 7, 15, 10)]
def shapes(g, k, three=False):
    out = []
    for i in range(k):
        if three:
            n, f, e, v = g.pick(SHAPES3); kind, val = g.pick([('faces', f), ('edges', e), ('vertices', v)])
            o, aa = nopts(g, val, [1, -1, 2, -2, 3]); out.append(M(f'How many {kind} does a {n} have?', o, aa))
        else:
            n, s, c = g.pick(SHAPES2); o, aa = nopts(g, s, [1, -1, 2, -2])
            if i % 2: out.append(M(f'How many sides does a {n} have?', o, aa))
            else:
                r = n; ws = g.r.sample([x[0] for x in SHAPES2 if x[1] != s], 3)
                out.append(M(f'Which shape has {s} straight sides?', g.r.sample([r] + ws, 4), r))
    return out

def angles(g, k, adv=False):
    out = []
    for i in range(k):
        f = i % (4 if adv else 2)
        if f == 0: a = g.ri(20, 160); out.append(N(f'Two angles on a straight line. One is {a}°. What is the other (in degrees)?', 180 - a, unit='°'))
        elif f == 1:
            a = g.pick([30, 45, 60, 90, 120, 135, 150, 170, 200, 270]); kind = 'acute' if a < 90 else 'right' if a == 90 else 'obtuse' if a < 180 else 'reflex'
            out.append(M(f'An angle of {a}° is…', ['acute', 'right', 'obtuse', 'reflex'], kind))
        elif f == 2: a, b = g.ri(20, 80), g.ri(20, 80); out.append(N(f'Two angles in a triangle are {a}° and {b}°. What is the third angle (in degrees)?', 180 - a - b, unit='°'))
        else: a, b = g.ri(50, 150), g.ri(50, 130); out.append(N(f'Angles around a point are {a}°, {b}° and x. Find x in degrees.', 360 - a - b, unit='°'))
    return out

def coords(g, k, quad4=False):
    out = []
    for i in range(k):
        lo = -8 if quad4 else 0; x, y = g.ri(lo, 8), g.ri(lo, 8); dx, dy = g.ri(-3, 3), g.ri(-3, 3)
        if i % 2 == 0 and (dx or dy):
            nx, ny = x + dx, y + dy
            mv = ' and '.join(t for t in [f'{abs(dx)} {"right" if dx > 0 else "left"}' if dx else '', f'{abs(dy)} {"up" if dy > 0 else "down"}' if dy else ''] if t)
            r = f'({nx}, {ny})'; w = list(dict.fromkeys([f'({ny}, {nx})', f'({x - dx}, {y - dy})', f'({nx}, {y})', f'({x}, {ny})']) - {r})[:3] if False else [z for z in dict.fromkeys([f'({ny}, {nx})', f'({x - dx}, {y - dy})', f'({nx}, {y})', f'({x}, {ny})']) if z != r][:3]
            out.append(M(f'The point ({x}, {y}) is translated {mv}. Where is it now?', g.r.sample([r] + w, len(w) + 1), r))
        elif quad4 and x and y:
            q = 1 if x > 0 and y > 0 else 2 if x < 0 and y > 0 else 3 if x < 0 else 4
            out.append(M(f'In which quadrant is the point ({x}, {y})?', ['first', 'second', 'third', 'fourth'], ['first', 'second', 'third', 'fourth'][q - 1]))
        else:
            out.append(M(f'Which point is {x} along and {y} up?', g.r.sample(list(dict.fromkeys([f'({x}, {y})', f'({y}, {x})', f'({x + 1}, {y})', f'({x}, {y + 1})'])), len(set([f'({x}, {y})', f'({y}, {x})', f'({x + 1}, {y})', f'({x}, {y + 1})']))), f'({x}, {y})'))
    return out

# ---- statistics ----
def averages(g, k):
    out = []
    for i in range(k):
        n = g.ri(4, 6); xs = [g.ri(1, 20) for _ in range(n)]
        f = i % 4
        if f == 0:
            m = g.ri(3, 15); xs = [m + d for d in [-2, -1, 0, 1, 2][:n]] if n <= 5 else xs
            while sum(xs) % len(xs): xs[-1] += 1
            out.append(N(f'Find the mean of {", ".join(map(str, xs))}.', sum(xs) // len(xs), explain='Add them up and divide by how many there are.'))
        elif f == 1:
            if len(xs) % 2 == 0: xs = xs[:-1]
            out.append(N(f'Find the median of {", ".join(map(str, xs))}.', sorted(xs)[len(xs) // 2], explain='Put them in order and find the middle one.'))
        elif f == 2: out.append(N(f'Find the range of {", ".join(map(str, xs))}.', max(xs) - min(xs), explain='Range = largest − smallest.'))
        else:
            m = g.ri(1, 9); xs = g.r.sample([x for x in range(1, 12) if x != m], 4) + [m, m]; g.r.shuffle(xs)
            out.append(N(f'Find the mode of {", ".join(map(str, xs))}.', m))
    return out

def prob(g, k):
    out = []
    for i in range(k):
        r, b, gr = g.ri(1, 8), g.ri(1, 8), g.ri(0, 5); t = r + b + gr
        c = g.pick([('red', r), ('blue', b)])
        f = Fr(c[1], t); ans = f'{c[1]}/{t}'
        o = list(dict.fromkeys([ans, f'{t - c[1]}/{t}', f'{c[1]}/{t - c[1]}' if t != c[1] * 2 else f'1/{t}', f'1/{c[1]}' if c[1] != 1 else f'2/{t}']))
        out.append(M(f'A bag has {r} red, {b} blue and {gr} green counters. One is picked at random. What is the probability it is {c[0]}?', o, ans))
        if i % 2: out.append(M('Which word describes the chance of rolling a 7 on a normal 1–6 dice?', ['impossible', 'unlikely', 'even chance', 'certain'], 'impossible'))
    return out

def tally(g, k):
    out = []
    for _ in range(k):
        n = g.ri(3, 19); fives, ones = divmod(n, 5)
        txt = ' '.join(['卌'] * fives + ['|' * ones] if ones else ['卌'] * fives)
        out.append(N(f'A tally shows: {txt}  (卌 = 5). What number does it show?', n))
    return out

# ---- stage plans: unit id -> generators ----
def plan(stage, uid, g):
    S = {
     1: {'num': lambda: count_on(g, 1, 19, 14) + odd_even(g, 1, 20, 10) + compare(g, 1, 20, 10) + order(g, 0, 20, 6, 4) + sequences(g, [1, 2], 0, 10, 10) + double_half(g, 1, 10, 8),
         'addsub': lambda: add(g, 1, 10, 20) + sub(g, 1, 20, 20) + bonds(g, 10, 12) + bonds(g, 20, 8) + word_add(g, 1, 9, 14) + missing(g, 1, 9, 8),
         'shape': lambda: shapes(g, 22) + shapes(g, 14, True) + coords(g, 4),
         'measure': lambda: time_q(g, 1, 14) + money(g, 1, 9, 10) + [M(f'Which is longer: {a} cm or {b} cm?', [f'{a} cm', f'{b} cm'], f'{max(a, b)} cm') for a, b in [(g.ri(1, 20), g.ri(21, 40)) for _ in range(8)]],
         'data': lambda: data_q(g, 12) + tally(g, 12) + odd_even(g, 1, 20, 6)},
     2: {'num': lambda: count_on(g, 10, 99, 16) + place_value(g, 10, 99, 14) + partition(g, 21, 99, 12) + compare(g, 10, 99, 10) + order(g, 0, 100, 6) + odd_even(g, 1, 100, 8) + sequences(g, [2, 5, 10], 0, 50, 12),
         'addsub': lambda: add(g, 10, 50, 22) + sub(g, 10, 99, 22) + bonds(g, 100, 12) + word_add(g, 10, 50, 14) + missing(g, 10, 50, 10),
         'muldiv': lambda: times(g, [2, 5, 10], 26) + divide(g, [2, 5, 10], 20) + word_mul(g, 12) + double_half(g, 5, 50, 12),
         'frac': lambda: fraction_of(g, [2, 4], 24, 10) + [M(f'What is half of {2 * n}?', *nopts(g, n, [1, -1, n, 2])) for n in [g.ri(2, 25) for _ in range(8)]],
         'measure': lambda: time_q(g, 2, 16) + money(g, 5, 60, 16) + convert(g, 6),
         'shape': lambda: shapes(g, 16) + shapes(g, 12, True) + data_q(g, 8) + tally(g, 8) + coords(g, 6)},
     3: {'num': lambda: place_value(g, 100, 999, 20) + partition(g, 101, 999, 12) + count_on(g, 100, 999, 12) + compare(g, 100, 999, 10) + order(g, 100, 1000, 8) + rounding(g, 11, 999, 10, 12) + sequences(g, [3, 4, 50, 100], 0, 500, 10),
         'addsub': lambda: add(g, 100, 500, 24) + sub(g, 100, 999, 24) + word_add(g, 50, 400, 16) + missing(g, 100, 500, 10),
         'muldiv': lambda: times(g, [3, 4, 8], 24) + divide(g, [3, 4, 8], 20) + mult10(g, 8) + word_mul(g, 14) + long_div(g, 6, (2, 9), (3, 12), rem=True),
         'frac': lambda: fraction_of(g, [2, 3, 4, 5, 10], 24) + frac_equiv(g, 18) + frac_add(g, 10),
         'measure': lambda: time_q(g, 3, 14) + durations(g, 12) + money(g, 10, 99, 12) + convert(g, 14) + perim_area(g, 2, 12, 10, area=False),
         'shape': lambda: shapes(g, 14) + shapes(g, 14, True) + angles(g, 12) + data_q(g, 8) + coords(g, 6)},
     4: {'num': lambda: place_value(g, 1000, 9999, 18) + partition(g, 1001, 9999, 10) + rounding(g, 1001, 9999, 100, 10) + rounding(g, 1001, 9999, 1000, 8) + negatives(g, 16) + order(g, 1000, 10000, 8) + sequences(g, [25, 50, 100, 1000], 0, 3000, 10),
         'addsub': lambda: add(g, 1000, 5000, 22) + sub(g, 1000, 9999, 22) + dec_addsub(g, 12, 1) + word_add(g, 100, 999, 14) + missing(g, 1000, 5000, 10),
         'muldiv': lambda: times(g, [6, 7, 9, 11, 12], 24) + divide(g, [6, 7, 9, 11, 12], 18) + long_mul(g, 12, (12, 99), (2, 9)) + long_div(g, 10, (2, 9), (12, 99), rem=True) + mult10(g, 8) + factors(g, 10),
         'frac': lambda: fraction_of(g, [3, 4, 5, 6, 8, 10], 18) + frac_equiv(g, 18) + frac_add(g, 14) + fdp(g, 12) + dec_order(g, 8),
         'measure': lambda: time_q(g, 3, 10) + durations(g, 14) + convert(g, 16) + perim_area(g, 3, 15, 16) + money(g, 10, 99, 8),
         'shape': lambda: shapes(g, 12) + shapes(g, 12, True) + angles(g, 14) + coords(g, 12) + averages(g, 6) + data_q(g, 6)},
     5: {'place': lambda: place_value(g, 10000, 999999, 20) + rounding(g, 10001, 999999, 1000, 10) + rounding(g, 10001, 999999, 10000, 10) + order(g, 10000, 1000000, 8) + compare(g, 10000, 999999, 10) + write_number(g, 10001, 999999, 8) + dec_order(g, 8),
         'seq': lambda: negatives(g, 22) + sequences(g, [7, 9, 15, 25, 250], 0, 900, 20) + count_on(g, 1000, 99999, 10),
         'muldiv': lambda: long_mul(g, 18, (100, 999), (2, 9)) + long_mul(g, 10, (12, 99), (11, 25)) + long_div(g, 18, (3, 9), (25, 199), rem=True) + factors(g, 16) + primes_sq(g, 12) + mult10(g, 10, dec=True),
         'frac': lambda: fraction_of(g, [3, 4, 5, 6, 8, 10, 12], 14) + frac_equiv(g, 16) + frac_add(g, 16) + fdp(g, 16) + percent_of(g, 12) + dec_addsub(g, 12, 2),
         'measure': lambda: durations(g, 14) + convert(g, 18, dec=True) + perim_area(g, 4, 20, 14) + area_more(g, 10) + time_q(g, 3, 6),
         'shape': lambda: angles(g, 20, adv=True) + shapes(g, 10) + shapes(g, 14, True) + coords(g, 14),
         'stats': lambda: averages(g, 24) + prob(g, 14) + data_q(g, 8)},
     6: {'num': lambda: place_value(g, 1000000, 9999999, 16) + write_number(g, 1000001, 9999999, 8) + rounding(g, 100001, 9999999, 100000, 10) + negatives(g, 22) + dec_order(g, 10) + mult10(g, 16, dec=True) + compare(g, 100000, 9999999, 8),
         'calc': lambda: long_mul(g, 20, (1000, 9999), (11, 99)) + long_div(g, 18, (11, 25), (101, 999), rem=True) + bodmas(g, 24) + factors(g, 18) + primes_sq(g, 18) + dec_addsub(g, 14, 2),
         'frac': lambda: frac_equiv(g, 16) + frac_add(g, 18) + fdp(g, 18) + percent_of(g, 22) + ratio(g, 18) + fraction_of(g, [3, 5, 6, 8, 12], 10),
         'measure': lambda: convert(g, 22, dec=True) + durations(g, 14) + area_more(g, 24, tri=True, vol=True) + perim_area(g, 5, 25, 10),
         'geo': lambda: angles(g, 30, adv=True) + coords(g, 22, quad4=True) + shapes(g, 10, True),
         'stats': lambda: averages(g, 32) + prob(g, 20) + data_q(g, 8)},
    }
    f = S.get(stage, {}).get(uid)
    return f() if f else []

def extra(stage, uid):
    g = G(stage * 1000 + sum(map(ord, uid)))
    return plan(stage, uid, g)
