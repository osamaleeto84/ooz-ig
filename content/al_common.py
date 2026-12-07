"""Shared helpers for the IGCSE extra subjects and AS & A Level banks (stage 11 = AS, stage 12 = A2)."""
import math
from igc_common import *

def qa(g, P, k=3):
    """Fact pairs (question, answer): a multiple-choice question for each, wrong options drawn from the other answers."""
    ans = [a for _, a in P]
    return [g.mc(q, a, [x for x in ans if x != a], k) for q, a in P]

def defs2(g, P):
    """Both directions for every term, plus matching sets."""
    out = []
    terms, means = [w for w, _ in P], [d for _, d in P]
    for w, d in P:
        a = g.mc(f'What is meant by “{w}”?', d, [x for x in means if x != d]); a['_k'] = w + ' ' + a['q']
        b = g.mc(f'Which term means: {d}?', w, [x for x in terms if x != w]); b['_k'] = w + ' ' + b['q']
        out += [a, b]
    for i in range(0, len(P) - 3, 4):
        m = MT('Match each term to its meaning.', P[i:i + 4]); m['_k'] = ' '.join(x[0] for x in P[i:i + 4]); out.append(m)
    return out

def gen(g, fns, k):
    """Call question generators in turn k times; each fn(g) returns a question or a list."""
    out = []
    for i in range(k):
        x = fns[i % len(fns)](g)
        out += x if isinstance(x, list) else [x]
    return out

def r2(x, d=2): return num(round(x, d))
def sf(x, s=3):
    if x == 0: return 0
    return num(round(x, s - 1 - int(math.floor(math.log10(abs(x))))))

import qlib as _ql
def M(q, opts, a, explain=None):
    """Like qlib.M, but drops repeated options (generated distractors can coincide with the answer)."""
    right = opts[a] if isinstance(a, int) else a
    o = [x for x in dict.fromkeys(str(x) for x in opts) if x != str(right)][:3] + [str(right)]
    o = sorted(o, key=lambda x: (__import__("zlib").crc32((q + x).encode()) % 97, x))  # stable, mixed order (the app shuffles too)
    return _ql.M(q, o, str(right), explain)
R.mc = lambda s, q, right, wrong, k=3, why=None: (lambda w: (lambda o: (s.r.shuffle(o), M(q, o, str(right), why))[1])([str(right)] + s.r.sample(w, min(k, len(w)))))([x for x in dict.fromkeys(map(str, wrong)) if x != str(right)])
