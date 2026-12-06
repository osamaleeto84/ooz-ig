"""Shared generators for Ooz IG English banks (original wording)."""
import random
from qlib import M, TF, F, S, MT, O, C, E

class R:
    def __init__(s, seed): s.r = random.Random(seed)
    def opts(s, right, wrong, k=3):
        w = [x for x in dict.fromkeys(wrong) if x != right]
        o = [right] + s.r.sample(w, min(k, len(w))); s.r.shuffle(o); return o
    def sample(s, xs, n): return s.r.sample(xs, min(n, len(xs)))

PLURAL = {'cat': 'cats', 'box': 'boxes', 'bus': 'buses', 'baby': 'babies', 'leaf': 'leaves', 'child': 'children', 'mouse': 'mice', 'tooth': 'teeth', 'foot': 'feet',
 'dish': 'dishes', 'fox': 'foxes', 'city': 'cities', 'knife': 'knives', 'man': 'men', 'sheep': 'sheep', 'potato': 'potatoes', 'wolf': 'wolves', 'lady': 'ladies', 'toy': 'toys', 'church': 'churches'}
def _bad_plural(w):
    return [w + 's', w + 'es', w + 'ies', (w[:-1] + 'ies') if w.endswith('y') else w + 'z']
def plurals(g, words, n=None):
    out = []
    for w in (g.sample(words, n) if n else words):
        out.append(M(f'What is the plural of “{w}”?', g.opts(PLURAL[w], _bad_plural(w) + [w]), PLURAL[w]))
    return out

PAST = {'jump': 'jumped', 'play': 'played', 'go': 'went', 'see': 'saw', 'run': 'ran', 'eat': 'ate', 'swim': 'swam', 'hop': 'hopped', 'cry': 'cried', 'write': 'wrote',
 'take': 'took', 'buy': 'bought', 'think': 'thought', 'catch': 'caught', 'fly': 'flew', 'drink': 'drank', 'make': 'made', 'stop': 'stopped', 'carry': 'carried', 'teach': 'taught', 'bring': 'brought', 'sing': 'sang'}
def past(g, verbs, n=None):
    out = []
    for v in (g.sample(verbs, n) if n else verbs):
        r = PAST[v]; wrong = [v + 'ed', v + 'd', v + 's', v + 'ing', v + v[-1] + 'ed']
        out.append(M(f'Choose the past tense of “{v}”.', g.opts(r, wrong), r))
    return out

OPP = [('hot', 'cold'), ('big', 'small'), ('happy', 'sad'), ('up', 'down'), ('fast', 'slow'), ('open', 'closed'), ('full', 'empty'), ('light', 'dark'), ('early', 'late'), ('strong', 'weak'),
 ('ancient', 'modern'), ('generous', 'mean'), ('include', 'exclude'), ('rough', 'smooth'), ('increase', 'decrease'), ('arrive', 'depart'), ('brave', 'cowardly'), ('visible', 'invisible')]
SYN = [('big', 'large'), ('happy', 'glad'), ('little', 'tiny'), ('quick', 'fast'), ('begin', 'start'), ('shout', 'yell'), ('look', 'gaze'), ('angry', 'furious'), ('scared', 'frightened'),
 ('clever', 'intelligent'), ('enormous', 'gigantic'), ('whisper', 'murmur'), ('brave', 'courageous'), ('tired', 'exhausted'), ('rare', 'uncommon'), ('wealthy', 'rich')]
def opposites(g, idx):
    out = []
    pool = [b for _, b in OPP]
    for i in idx:
        a, b = OPP[i]
        out.append(M(f'What is the opposite of “{a}”?', g.opts(b, pool + [a]), b))
    return out
def synonyms(g, idx):
    out = []
    pool = [b for _, b in SYN]
    for i in idx:
        a, b = SYN[i]
        out.append(M(f'Which word means almost the same as “{a}”?', g.opts(b, pool), b))
    return out

def passage(title, text, qs):
    """Each question carries the short passage so it can be shown alone."""
    head = f'Read “{title}”.\n\n{text}\n\n'
    out = []
    for x in qs:
        x = dict(x); x['q'] = head + x['q']; out.append(x)
    return out
