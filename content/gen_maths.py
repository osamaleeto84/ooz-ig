"""Maths question generators shared by the Stage 1-6 banks. Numbers are random but every answer is computed, never typed."""
import random
from qlib import *

class G:
    def __init__(self, seed): self.r = random.Random(seed)
    def ri(self, a, b): return self.r.randint(a, b)
    def pick(self, xs): return self.r.choice(xs)
    def opts(self, ans, fmt=lambda x: f'{x:,}', near=None, n=4):
        """Four options around a numeric answer, all different, never negative unless the answer is."""
        near = near or [1, -1, 2, -2, 10, -10]
        s = {ans}
        tries = 0
        while len(s) < n and tries < 200:
            v = ans + self.pick(near); tries += 1
            if (ans >= 0 and v < 0) or v == ans: continue
            s.add(v)
        k = 1
        while len(s) < n: s.add(ans + 100 * k); k += 1
        o = sorted(s); self.r.shuffle(o)
        return [fmt(x) for x in o], fmt(ans)

def words(n):
    ones = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
    tens = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
    if n < 20: return ones[n]
    if n < 100: return tens[n // 10] + ('' if n % 10 == 0 else '-' + ones[n % 10])
    if n < 1000: return ones[n // 100] + ' hundred' + ('' if n % 100 == 0 else ' and ' + words(n % 100))
    if n < 1000000: return words(n // 1000) + ' thousand' + ('' if n % 1000 == 0 else (' and ' if n % 1000 < 100 else ' ') + words(n % 1000))
    return words(n // 1000000) + ' million' + ('' if n % 1000000 == 0 else ' ' + words(n % 1000000))

def place_value(g, lo, hi, k=6):
    out = []
    names = ['ones', 'tens', 'hundreds', 'thousands', 'ten thousands', 'hundred thousands', 'millions']
    for _ in range(k):
        n = g.ri(lo, hi); s = str(n); i = g.ri(0, len(s) - 1); d = s[i]
        if d == '0': continue
        pos = len(s) - 1 - i; val = int(d) * 10 ** pos
        o = sorted({int(d) * 10 ** p for p in range(max(0, pos - 2), min(len(s), pos + 2))} | {val})
        while len(o) < 4: o.append(o[-1] * 10)
        o = o[:4] if val in o[:4] else o[:3] + [val]
        g.r.shuffle(o)
        out.append(M(f'What is the value of the digit {d} in {n:,}?', [f'{x:,}' for x in o], f'{val:,}', f'The {d} is in the {names[pos]} place, so it is worth {val:,}.'))
    return out

def write_number(g, lo, hi, k=3):
    out = []
    for _ in range(k):
        n = g.ri(lo, hi)
        out.append(N(f'Write this number in digits: {words(n)}.', n))
    return out

def compare(g, lo, hi, k=4):
    out = []
    for _ in range(k):
        a, b = g.ri(lo, hi), g.ri(lo, hi)
        if a == b: continue
        out.append(M(f'Which sign makes this true?  {a:,} ☐ {b:,}', ['<', '>', '='], '<' if a < b else '>'))
    return out

def order(g, lo, hi, k=2, n=5):
    out = []
    for _ in range(k):
        xs = sorted(g.r.sample(range(lo, hi), n))
        out.append(O('Put these numbers in order, smallest first.', [f'{x:,}' for x in xs]))
    return out

def add(g, lo, hi, k=6, mcq=True):
    out = []
    for i in range(k):
        a, b = g.ri(lo, hi), g.ri(lo, hi)
        if mcq and i % 2 == 0:
            o, ans = g.opts(a + b, near=[1, -1, 10, -10, 2])
            out.append(M(f'{a:,} + {b:,} = ?', o, ans))
        else: out.append(N(f'Work out {a:,} + {b:,}.', a + b))
    return out

def sub(g, lo, hi, k=6, mcq=True):
    out = []
    for i in range(k):
        a, b = sorted((g.ri(lo, hi), g.ri(lo, hi)), reverse=True)
        if a == b: a += 1
        if mcq and i % 2 == 0:
            o, ans = g.opts(a - b, near=[1, -1, 10, -10, 2])
            out.append(M(f'{a:,} − {b:,} = ?', o, ans))
        else: out.append(N(f'Work out {a:,} − {b:,}.', a - b))
    return out

def missing(g, lo, hi, k=3):
    out = []
    for _ in range(k):
        a, b = g.ri(lo, hi), g.ri(lo, hi)
        out.append(F(f'{a:,} + ____ = {a + b:,}', [f'{b:,}', str(b)]))
    return out

def times(g, tables, k=8, big=None):
    out = []
    for i in range(k):
        t = g.pick(tables); m = g.ri(2, 12 if max(tables) > 5 else 10)
        if big: m = g.ri(*big)
        if i % 3 == 0:
            o, ans = g.opts(t * m, near=[t, -t, 1, -1, 10])
            out.append(M(f'{m} × {t} = ?', o, ans))
        elif i % 3 == 1: out.append(N(f'Work out {m} × {t}.', m * t))
        else: out.append(F(f'{t} × ____ = {t * m}', [str(m)]))
    return out

def divide(g, tables, k=6, big=None):
    out = []
    for i in range(k):
        t = g.pick(tables); m = g.ri(2, 12) if not big else g.ri(*big)
        if i % 2 == 0:
            o, ans = g.opts(m, near=[1, -1, 2, -2, t])
            out.append(M(f'{t * m:,} ÷ {t} = ?', o, ans))
        else: out.append(N(f'Work out {t * m:,} ÷ {t}.', m))
    return out

def word_add(g, lo, hi, k=4):
    things = [('stickers', 'has', 'gets'), ('marbles', 'has', 'finds'), ('books', 'reads', 'reads'), ('apples', 'picks', 'picks'), ('shells', 'collects', 'collects')]
    names = ['Amira', 'Sam', 'Omar', 'Lily', 'Yusuf', 'Mia', 'Ali', 'Zara', 'Leo', 'Noor']
    out = []
    for i in range(k):
        th, v1, v2 = g.pick(things); nm = g.pick(names); a, b = g.ri(lo, hi), g.ri(lo, hi)
        if i % 2 == 0: out.append(N(f'{nm} {v1} {a} {th} and then {v2} {b} more. How many {th} now?', a + b))
        else:
            a, b = max(a, b) + 1, min(a, b)
            out.append(N(f'{nm} has {a} {th} and gives away {b}. How many {th} are left?', a - b))
    return out

def word_mul(g, k=4, big=False):
    out = []
    names = ['Amira', 'Sam', 'Omar', 'Lily', 'Yusuf', 'Mia']
    for i in range(k):
        a = g.ri(3, 12 if not big else 40); b = g.ri(2, 10 if not big else 25); nm = g.pick(names)
        if i % 2 == 0: out.append(N(f'There are {a} boxes with {b} pencils in each box. How many pencils are there altogether?', a * b))
        else: out.append(N(f'{nm} shares {a * b} sweets equally between {a} friends. How many sweets does each friend get?', b))
    return out

def fraction_of(g, dens, k=5, maxmul=10):
    out = []
    for i in range(k):
        d = g.pick(dens); n = g.ri(1, d - 1) if d > 2 else 1; whole = d * g.ri(2, maxmul)
        ans = whole // d * n
        fr = f'{n}/{d}'
        if i % 2 == 0:
            o, a = g.opts(ans, near=[1, -1, d, -d, whole // d])
            out.append(M(f'What is {fr} of {whole}?', o, a, f'1/{d} of {whole} is {whole // d}, so {fr} is {n} × {whole // d} = {ans}.'))
        else: out.append(N(f'Find {fr} of {whole}.', ans))
    return out

def sequences(g, steps, lo, hi, k=5):
    out = []
    for i in range(k):
        st = g.pick(steps); a = g.ri(lo, hi); down = i % 3 == 2 and a > st * 6
        seq = [a - st * j if down else a + st * j for j in range(5)]
        if i % 2 == 0:
            o, ans = g.opts(seq[4], near=[st, -st, 1, -1])
            out.append(M(f'What comes next?  {", ".join(f"{x:,}" for x in seq[:4])}, …', o, ans, f'The rule is {"subtract" if down else "add"} {st}.'))
        else:
            gap = g.ri(1, 3); shown = [f'{x:,}' if j != gap else '____' for j, x in enumerate(seq)]
            out.append(F('Fill in the missing number:  ' + ', '.join(shown), [f'{seq[gap]:,}', str(seq[gap])]))
    return out

def rounding(g, lo, hi, to, k=4):
    out = []
    for _ in range(k):
        n = g.ri(lo, hi); r = int((n + to / 2) // to * to)
        o = sorted({r, r - to, r + to, int(n // to * to) if int(n // to * to) != r else r + 2 * to})
        while len(o) < 4: o.append(o[-1] + to)
        g.r.shuffle(o)
        out.append(M(f'Round {n:,} to the nearest {to:,}.', [f'{x:,}' for x in o], f'{r:,}'))
    return out

def time_q(g, level, k=5):
    out = []
    for i in range(k):
        h = g.ri(1, 12)
        if level == 1:
            o = list(dict.fromkeys([f"{h} o'clock", f'half past {h}', f"{h % 12 + 1} o'clock", "6 o'clock" if h != 6 else "3 o'clock"]))
            out.append(M(f'The short hand points to {h} and the long hand points to 12. What time is it?', o, f"{h} o'clock"))
        elif level == 2:
            m = g.pick([15, 30, 45]); txt = {15: f'quarter past {h}', 30: f'half past {h}', 45: f'quarter to {h % 12 + 1}'}[m]
            out.append(M(f'Which time is the same as {h}:{m:02d}?', sorted({txt, f'quarter past {h}', f'half past {h}', f'quarter to {h}'}), txt))
        else:
            hh = g.ri(13, 23); m = g.pick([5, 10, 20, 25, 35, 40, 50, 55])
            out.append(M(f'What is {hh}:{m:02d} in 12-hour time?', [f'{hh - 12}:{m:02d} pm', f'{hh - 12}:{m:02d} am', f'{hh - 10}:{m:02d} pm', f'{hh}:{m:02d} am'], f'{hh - 12}:{m:02d} pm'))
    return out

def money(g, lo, hi, k=4):
    out = []
    for i in range(k):
        a, b = g.ri(lo, hi), g.ri(lo, hi)
        if i % 2 == 0: out.append(N(f'A book costs ${a} and a pen costs ${b}. How much do they cost together (in dollars)?', a + b))
        else:
            p = g.ri(lo, hi); paid = (p // 10 + 1) * 10 if p % 10 else p + 10
            out.append(N(f'A toy costs ${p}. You pay with ${paid}. How much change do you get (in dollars)?', paid - p))
    return out

def perim_area(g, lo, hi, k=4, area=True):
    out = []
    for i in range(k):
        l, w = g.ri(lo, hi), g.ri(lo, hi)
        if area and i % 2: out.append(N(f'A rectangle is {l} cm long and {w} cm wide. What is its area in cm²?', l * w, unit='cm²'))
        else: out.append(N(f'A rectangle is {l} cm long and {w} cm wide. What is its perimeter in cm?', 2 * (l + w), unit='cm'))
    return out

def data_q(g, k=3):
    out = []
    for _ in range(k):
        cats = g.r.sample(['red', 'blue', 'green', 'yellow', 'purple'], 4); vals = [g.ri(2, 15) for _ in cats]
        while len(set(vals)) < 4: vals = [g.ri(2, 15) for _ in cats]
        tab = ', '.join(f'{c}: {v}' for c, v in zip(cats, vals))
        mx = cats[vals.index(max(vals))]
        out.append(M(f'A class voted for their favourite colour. {tab}. Which colour got the most votes?', cats, mx))
        out.append(N(f'A class voted for their favourite colour. {tab}. How many children voted altogether?', sum(vals)))
    return out
