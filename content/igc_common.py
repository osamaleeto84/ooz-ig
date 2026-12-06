"""Shared helpers for IGCSE banks. Questions marked with ext() appear only for Extended-tier students."""
import random, math
from fractions import Fraction as Fr
from qlib import *

class R:
    def __init__(s, seed): s.r = random.Random(seed)
    def pick(s, xs): return s.r.choice(xs)
    def sample(s, xs, n): xs = list(xs); return s.r.sample(xs, min(n, len(xs)))
    def ri(s, a, b): return s.r.randint(a, b)
    def mc(s, q, right, wrong, k=3, why=None):
        w = [x for x in dict.fromkeys(map(str, wrong)) if x != str(right)]
        o = [str(right)] + s.r.sample(w, min(k, len(w))); s.r.shuffle(o)
        return M(q, o, str(right), why)

def ext(x):
    if isinstance(x, list): return [ext(y) for y in x]
    x = dict(x); x['tier'] = 'ext'; return x
def tfs(g, P):
    return [TF(a, True) for a, b in P] + [TF(b, False, a) for a, b in P]
def defs(g, P, k=None, ask='What is meant by'):
    out = []
    for i, (w, d) in enumerate(g.sample(P, k or len(P))):
        out.append(g.mc(f'{ask} “{w}”?', d, [x[1] for x in P]) if i % 2 else g.mc(f'Which term means “{d}”?', w, [x[0] for x in P]))
    out += [MT('Match each term to its meaning.', g.sample(P, 4)) for _ in range(max(1, (k or len(P)) // 6))]
    return out
def num(x, dp=None):
    if dp is not None: x = round(x, dp)
    return int(x) if isinstance(x, float) and x == int(x) else x
def fs(f):
    f = Fr(f); return str(f.numerator) if f.denominator == 1 else f'{f.numerator}/{f.denominator}'
