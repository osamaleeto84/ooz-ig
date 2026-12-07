"""Helpers to write Ooz IG question banks compactly. Each bank module calls build(stage, subject, prefix, units, exams)."""
import json, os, sys, re
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'server', 'data')

def M(q, opts, a, explain=None):
    """Multiple choice. a = index of the right option, or the right option's text."""
    if isinstance(a, str): a = opts.index(a)
    d = {'type': 'mcq', 'q': q, 'opts': list(opts), 'a': a}
    if explain: d['explain'] = explain
    return d
def TF(q, a, fix=None, explain=None):
    d = {'type': 'tf', 'q': q, 'a': bool(a)}
    if fix: d['fix'] = fix
    if explain: d['explain'] = explain
    return d
def F(q, *answers, explain=None):
    """Fill the blanks: one ____ per blank; each answer is a string or a list of accepted strings."""
    a = [x if isinstance(x, list) else [x] for x in answers]
    assert q.count('____') == len(a), q
    d = {'type': 'fill', 'q': q, 'a': a}
    if explain: d['explain'] = explain
    return d
def S(q, *accept, explain=None):
    d = {'type': 'short', 'q': q, 'a': list(accept)}
    if explain: d['explain'] = explain
    return d
def N(q, a, tol=None, unit=None, explain=None):
    d = {'type': 'num', 'q': q, 'a': a}
    if tol is not None: d['tol'] = tol
    if unit: d['unit_label'] = unit
    if explain: d['explain'] = explain
    return d
def E(q, model, marks=2):
    return {'type': 'essay', 'q': q, 'model': model, 'marks': marks}
def MT(q, pairs):
    return {'type': 'match', 'q': q, 'pairs': [list(p) for p in pairs]}
def O(q, items):
    return {'type': 'order', 'q': q, 'items': list(items)}
def C(q, groups):
    return {'type': 'classify', 'q': q, 'groups': [{'name': k, 'items': list(v)} for k, v in groups.items()]}

def check(x):
    t = x['type']
    assert x['q'].strip(), x
    if t == 'mcq':
        assert 2 <= len(x['opts']) <= 5 and len(set(x['opts'])) == len(x['opts']), x
        assert 0 <= x['a'] < len(x['opts']), x
    if t == 'match': assert len(x['pairs']) >= 3 and len({p[1] for p in x['pairs']}) == len(x['pairs']), x
    if t == 'order': assert len(x['items']) >= 3 and len(set(x['items'])) == len(x['items']), x
    if t == 'classify': assert len(x['groups']) >= 2, x

def _nq(x):
    x = dict(x); x.pop('id', None)
    if x.get('type') == 'mcq': x['a'] = x['opts'][x['a']]; x.pop('opts')  # distractor choice alone is not a change
    if x.get('type') == 'classify': x['groups'] = sorted([(g['name'], sorted(g['items'])) for g in x['groups']])
    if x.get('type') == 'match': x['pairs'] = sorted(map(tuple, x['pairs']))
    return json.dumps(x, sort_keys=True, ensure_ascii=False)
def _norm(d):
    return (d['units'], sorted(_nq(q) for q in d['questions']), [(e['id'], e['title'], e.get('tier'), sorted(_nq(q) for q in e['questions'])) for e in d.get('exams', [])])

def build(stage, subject, prefix, units, exams=(), version='2026.12.6'):
    """units: list of (unit_id, unit_name, [questions]); exams: list of (exam_id, title, minutes, [questions])."""
    qs, us, seen = [], [], set()
    n = 0
    try:
        import more
    except ImportError:
        more = None
    for uid, name, items in units:
        us.append({'id': uid, 'name': name})
        if more: items = list(items) + more.extra(subject, stage, uid)
        for x in items:
            x = {k: v for k, v in x.items() if not k.startswith('_')}
            check(x)
            key = (x['type'], x['q'], json.dumps(x.get('opts')))
            if key in seen: continue
            seen.add(key)
            n += 1
            qs.append({'id': f'{prefix}{n:04d}', 'unit': uid, **x})
    try:
        import papers as _pp
        exams = list(exams) + _pp.papers(subject, stage, qs)
    except ImportError:
        pass
    ex = []
    for e in exams:
        eid, title, minutes, items = e[:4]; more_ = e[4] if len(e) > 4 else {}
        eq = []
        for i, x in enumerate(items, 1):
            check(x); eq.append({'id': f'{prefix}-{eid}-{i:02d}', **x})
        ex.append({'id': eid, 'title': title, 'minutes': minutes, **more_, 'questions': eq})
    d = {'stage': stage, 'subject': subject, 'version': version, 'units': us, 'questions': qs, 'exams': ex}
    os.makedirs(os.path.join(OUT, f's{stage}'), exist_ok=True)
    path = os.path.join(OUT, f's{stage}', f'{subject}.json')
    if os.path.exists(path):
        try:
            old = json.load(open(path, encoding='utf8'))
            if _norm(old) == _norm(d):
                print(f's{stage}/{subject}: unchanged ({len(old["questions"])} questions)')
                return old
        except Exception:
            pass
    with open(path, 'w', encoding='utf8') as f:
        json.dump(d, f, ensure_ascii=False, separators=(',', ':'))
    print(f's{stage}/{subject}: {len(qs)} questions, {len(us)} units, {len(ex)} exams')
    return d

def index():
    idx = {}
    for st in sorted(os.listdir(OUT)):
        p = os.path.join(OUT, st)
        if not os.path.isdir(p): continue
        for f in sorted(os.listdir(p)):
            d = json.load(open(os.path.join(p, f), encoding='utf8'))
            idx[f'{st}/{f[:-5]}'] = {'questions': len(d['questions']), 'exams': len(d['exams']), 'version': d['version'],
                                     'units': [{'id': u['id'], 'name': u['name'], 'n': sum(1 for q in d['questions'] if q['unit'] == u['id'])} for u in d['units']]}
            if any(q.get('tier') for q in d['questions']):
                e = idx[f'{st}/{f[:-5]}']; e['qc'] = sum(1 for q in d['questions'] if q.get('tier') != 'ext')
                for u in e['units']: u['nc'] = sum(1 for q in d['questions'] if q['unit'] == u['id'] and q.get('tier') != 'ext')
    json.dump(idx, open(os.path.join(OUT, 'index.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    print('index:', len(idx), 'banks,', sum(v['questions'] for v in idx.values()), 'questions')
