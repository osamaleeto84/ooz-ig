"""Cambridge Primary Humanities (Social Studies): People, Past, Places, stages 1-6. Original items."""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qlib import *

class R:
    def __init__(s, seed): s.r = random.Random(seed)
    def pick(s, xs): return s.r.choice(xs)
    def sample(s, xs, n): return s.r.sample(xs, min(n, len(xs)))
    def ri(s, a, b): return s.r.randint(a, b)
    def mc(s, q, right, wrong, k=3, why=None):
        w = [x for x in dict.fromkeys(wrong) if x != right]
        o = [right] + s.r.sample(w, min(k, len(w))); s.r.shuffle(o)
        return M(q, o, right, why)
def tf(g, t, f): return TF(t, True) if g.r.random() < .5 else TF(f, False, t)

CONT = ['Africa', 'Asia', 'Europe', 'North America', 'South America', 'Australia (Oceania)', 'Antarctica']
OCEANS = ['Pacific', 'Atlantic', 'Indian', 'Southern', 'Arctic']
CAP = [('Egypt', 'Cairo', 'Africa'), ('Kenya', 'Nairobi', 'Africa'), ('Nigeria', 'Abuja', 'Africa'), ('Sudan', 'Khartoum', 'Africa'), ('Morocco', 'Rabat', 'Africa'), ('South Africa', 'Pretoria', 'Africa'), ('Ghana', 'Accra', 'Africa'),
 ('Saudi Arabia', 'Riyadh', 'Asia'), ('UAE', 'Abu Dhabi', 'Asia'), ('Japan', 'Tokyo', 'Asia'), ('China', 'Beijing', 'Asia'), ('India', 'New Delhi', 'Asia'), ('Jordan', 'Amman', 'Asia'), ('Qatar', 'Doha', 'Asia'), ('Oman', 'Muscat', 'Asia'), ('Indonesia', 'Jakarta', 'Asia'),
 ('United Kingdom', 'London', 'Europe'), ('France', 'Paris', 'Europe'), ('Germany', 'Berlin', 'Europe'), ('Spain', 'Madrid', 'Europe'), ('Italy', 'Rome', 'Europe'), ('Greece', 'Athens', 'Europe'),
 ('USA', 'Washington, D.C.', 'North America'), ('Canada', 'Ottawa', 'North America'), ('Mexico', 'Mexico City', 'North America'), ('Brazil', 'Brasília', 'South America'), ('Argentina', 'Buenos Aires', 'South America'), ('Peru', 'Lima', 'South America'),
 ('Australia', 'Canberra', 'Australia (Oceania)'), ('New Zealand', 'Wellington', 'Australia (Oceania)')]
LAND = [('mountain', 'a very high area of land with steep sides'), ('valley', 'low land between hills or mountains'), ('river', 'fresh water flowing towards the sea'), ('island', 'land with water all around it'), ('desert', 'a very dry place with little rain'),
 ('peninsula', 'land almost surrounded by water'), ('volcano', 'a mountain that can erupt lava'), ('lake', 'a large area of water surrounded by land'), ('coast', 'where the land meets the sea'), ('plateau', 'a high, flat area of land'),
 ('delta', 'where a river splits and spreads out before reaching the sea'), ('rainforest', 'a thick forest with lots of rain all year'), ('glacier', 'a slow-moving river of ice'), ('oasis', 'a place in a desert with water and plants')]
FACTS = [('the longest river in the world', 'the Nile', ['the Thames', 'the Danube', 'the Seine']), ('the largest ocean', 'the Pacific Ocean', ['the Atlantic Ocean', 'the Indian Ocean', 'the Arctic Ocean']),
 ('the largest hot desert', 'the Sahara', ['the Gobi', 'the Kalahari', 'the Atacama']), ('the highest mountain in the world', 'Mount Everest', ['Mount Kilimanjaro', 'Mont Blanc', 'Mount Fuji']),
 ('the largest continent', 'Asia', ['Europe', 'Africa', 'Antarctica']), ('the coldest continent', 'Antarctica', ['Europe', 'Asia', 'Africa']), ('the largest rainforest', 'the Amazon', ['the Congo', 'the Black Forest', 'Sherwood Forest']),
 ('the highest mountain in Africa', 'Mount Kilimanjaro', ['Mount Everest', 'Mont Blanc', 'Mount Fuji'])]
SYMB = [('a blue line', 'a river'), ('a green area', 'a park or woodland'), ('a cross on a building', 'a place of worship (church)'), ('a capital P', 'parking'), ('a red line', 'a main road'), ('a black dotted line', 'a footpath'), ('a small aeroplane', 'an airport'), ('H in a square', 'a hospital')]
DIRS = ['north', 'north-east', 'east', 'south-east', 'south', 'south-west', 'west', 'north-west']
EVENTS = [('the Great Pyramid of Giza is built', -2560), ('the first Olympic Games in Greece', -776), ('the Roman Empire is at its largest', 117), ('paper is invented in China', 105), ('the printing press is invented by Gutenberg', 1440),
 ('Columbus sails to the Americas', 1492), ('the first steam railway opens', 1825), ('the telephone is invented', 1876), ('the first powered aeroplane flight', 1903), ('the first person walks on the Moon', 1969), ('the World Wide Web is invented', 1989), ('the first iPhone is released', 2007)]
CIV = [('Ancient Egyptians', 'built pyramids and wrote with hieroglyphs'), ('Ancient Greeks', 'held the first Olympic Games and developed democracy'), ('Ancient Romans', 'built straight roads and aqueducts'), ('Ancient Chinese', 'invented paper and built the Great Wall'),
 ('Maya', 'built stepped pyramids and studied the stars in Central America'), ('Kingdom of Kush', 'built pyramids at Meroë in what is now Sudan'), ('Indus Valley people', 'built planned cities with drains, such as Mohenjo-daro'), ('Vikings', 'sailed longships from Scandinavia')]
SRC = [('a diary written at the time', 'primary'), ('an old photograph', 'primary'), ('a Roman coin', 'primary'), ('a letter from a soldier', 'primary'), ('a newspaper from the day of the event', 'primary'), ('an artefact found by archaeologists', 'primary'),
 ('a modern textbook about the Romans', 'secondary'), ('a documentary made today about pyramids', 'secondary'), ('an encyclopedia article', 'secondary'), ('a website summarising history', 'secondary')]
NEEDS = [('water', 'need'), ('food', 'need'), ('shelter', 'need'), ('clothes', 'need'), ('medicine', 'need'), ('a games console', 'want'), ('sweets', 'want'), ('a new phone', 'want'), ('a holiday', 'want'), ('toys', 'want')]
GS = [('a loaf of bread', 'good'), ('a bicycle', 'good'), ('a book', 'good'), ('shoes', 'good'), ('a haircut', 'service'), ('a bus ride', 'service'), ('a doctor’s check-up', 'service'), ('teaching', 'service'), ('fixing a car', 'service'), ('a pencil', 'good')]
HELP = [('firefighter', 'puts out fires'), ('doctor', 'helps sick people get better'), ('police officer', 'keeps people safe'), ('teacher', 'helps children learn'), ('farmer', 'grows food'), ('vet', 'looks after sick animals'),
 ('librarian', 'helps people find books'), ('postal worker', 'delivers letters'), ('builder', 'builds houses'), ('pilot', 'flies aeroplanes'), ('dentist', 'looks after teeth'), ('mechanic', 'repairs cars')]
RR = [('Children have the right to education.', 'Children have no right to go to school.'), ('Everyone has the right to be treated fairly.', 'Only some people deserve fair treatment.'), ('Rules help keep people safe.', 'Rules are always useless.'),
 ('Voting is a way for people to choose leaders.', 'Leaders are always chosen by the tallest person.'), ('A community is a group of people who live or work together.', 'A community is a single person.'), ('We have a responsibility to look after our environment.', 'Nobody needs to look after the environment.'),
 ('Respecting other cultures helps us live together.', 'Only one culture is important.'), ('Taxes help pay for schools and hospitals.', 'Taxes are used only to buy sweets.'), ('People may move to a new country to find work.', 'People never move between countries.'),
 ('Trade means buying and selling goods.', 'Trade means building houses.'), ('A map key explains the symbols on a map.', 'A map key opens doors.'), ('Fair trade helps farmers get a fair price.', 'Fair trade means farmers are paid nothing.')]
CLIM = [('the Arctic', 'very cold'), ('the Sahara', 'hot and dry'), ('the Amazon rainforest', 'hot and wet'), ('the UK', 'mild and wet'), ('the Mediterranean', 'hot dry summers and mild wet winters')]

def g_cont(g, k):
    out = []
    for i in range(k):
        c, cap, cn = g.pick(CAP); f = i % 3
        if f == 0: out.append(g.mc(f'On which continent is {c}?', cn, CONT))
        elif f == 1: out.append(g.mc(f'What is the capital city of {c}?', cap, [x[1] for x in CAP]))
        else: out.append(g.mc(f'{cap} is the capital of which country?', c, [x[0] for x in CAP]))
    out += [N('How many continents are there?', 7), N('How many oceans are there?', 5), g.mc('Which of these is an ocean?', g.pick(OCEANS) + ' Ocean', CONT), g.mc('Which of these is a continent?', g.pick(CONT), [o + ' Ocean' for o in OCEANS])]
    return out

def g_land(g, k):
    out = []
    for i, (w, d) in enumerate(g.sample(LAND, k)):
        if i % 2: out.append(g.mc(f'What is {"an" if w[0] in "aeiou" else "a"} {w}?', d, [x[1] for x in LAND]))
        else: out.append(g.mc(f'Which word means “{d}”?', w, [x[0] for x in LAND]))
    out += [g.mc(f'What is {q}?', r, w) for q, r, w in g.sample(FACTS, k // 2)]
    return out

def g_compass(g, k):
    out = []
    for i in range(k):
        d = g.ri(0, 7); t = g.pick([2, 4, 6])
        if i % 2: out.append(M(f'You face {DIRS[d]} and turn right through {t * 45}°. Which way do you face now?', g.sample([DIRS[(d + t) % 8]] + [x for x in DIRS if x != DIRS[(d + t) % 8]], 4) if False else (lambda r: g.sample([r] + g.sample([x for x in DIRS if x != r], 3), 4))(DIRS[(d + t) % 8]), DIRS[(d + t) % 8]))
        else: out.append(g.mc(f'What is the opposite direction to {DIRS[d]}?', DIRS[(d + 4) % 8], DIRS))
    return out

def g_grid(g, k):
    out = []
    places = ['school', 'park', 'library', 'shop', 'mosque', 'hospital', 'station', 'museum']
    for i in range(k):
        ps = g.sample(places, 3); cs = [(g.pick('ABCDE'), g.ri(1, 5)) for _ in ps]
        if len(set(cs)) < 3: continue
        desc = '; '.join(f'the {p} is in square {c}{r}' for p, (c, r) in zip(ps, cs)); j = g.ri(0, 2)
        out.append(g.mc(f'On a grid map, {desc}. Which place is in square {cs[j][0]}{cs[j][1]}?', ps[j], places))
    return out

def g_scale(g, k):
    out = []
    for i in range(k):
        s = g.pick([1, 2, 5, 10]); c = g.ri(2, 12)
        out.append(N(f'On a map, 1 cm stands for {s} km. Two towns are {c} cm apart on the map. How far apart are they in real life (km)?', s * c, unit='km'))
    out += [g.mc(f'On a map, what does {a} usually show?', b, [x[1] for x in SYMB]) for a, b in g.sample(SYMB, k // 2)]
    return out

def g_climate(g, k):
    return [g.mc(f'What is the climate like in {p}?', c, [x[1] for x in CLIM]) for p, c in g.sample(CLIM, k)] + [M('The equator is…', ['an imaginary line around the middle of the Earth', 'a mountain range', 'the North Pole', 'a river in Africa'], 'an imaginary line around the middle of the Earth'),
     M('Places near the equator are usually…', ['hot', 'icy all year', 'snowy', 'very cold'], 'hot')]

def yr(y): return f'{-y} BCE' if y < 0 else f'{y} CE'
def g_timeline(g, k, bce=True):
    E_ = [e for e in EVENTS if bce or e[1] > 0]; out = []
    for i in range(k):
        es = g.sample(E_, 4)
        if i % 3 == 0: out.append(O('Put these events in chronological order (earliest first).', [e[0] for e in sorted(es, key=lambda x: x[1])]))
        elif i % 3 == 1:
            a, b = g.sample(E_, 2); out.append(g.mc(f'Which happened first: {a[0]} or {b[0]}?', (a if a[1] < b[1] else b)[0], [a[0], b[0]]))
        else:
            a, b = sorted(g.sample([e for e in E_ if e[1] > 0], 2), key=lambda x: x[1]); out.append(N(f'{a[0].capitalize()} in {a[1]} and {b[0]} in {b[1]}. How many years apart?', b[1] - a[1]))
    return out

def ordn(c): return f'{c}' + ('th' if 10 <= c % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(c % 10, 'th'))
def g_century(g, k):
    out = []
    for i in range(k):
        y = g.ri(101, 2025); c = (y - 1) // 100 + 1
        suf = 'th' if 10 <= c % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(c % 10, 'th')
        out.append(g.mc(f'In which century is the year {y}?', f'{ordn(c)} century', [f'{ordn(x)} century' for x in (c - 1, c + 1, c + 2) if x > 0]))
        a = g.ri(1990, 2015); n = g.ri(5, 30); out.append(N(f'A school opened in {a}. How many years old was it in {a + n}?', n))
    return out[:k]

def g_civ(g, k):
    out = []
    for i, (c, d) in enumerate(g.sample(CIV, k)):
        if i % 2: out.append(g.mc(f'Which people {d}?', c, [x[0] for x in CIV]))
        else: out.append(g.mc(f'What are the {c} famous for?', d, [x[1] for x in CIV]))
    return out

def g_sources(g, k):
    return [M(f'Is {s} a primary or a secondary source?', ['primary', 'secondary'], t, 'Primary sources come from the time; secondary sources are made later about it.') for s, t in g.sample(SRC, k)] + [C('Sort the sources.', {'Primary': [s for s, t in g.sample(SRC[:6], 3)], 'Secondary': [s for s, t in g.sample(SRC[6:], 3)]})]

def g_then_now(g, k):
    P = [('candles or oil lamps', 'electric lights'), ('letters by post', 'emails and messages'), ('horses and carts', 'cars and buses'), ('washing clothes by hand', 'washing machines'), ('wells', 'taps'), ('slates and chalk', 'tablets and notebooks'), ('ice boxes', 'fridges')]
    out = []
    for i, (then, now) in enumerate(g.sample(P, k)):
        if i % 2: out.append(g.mc(f'Long ago people used {then}. What do many people use today instead?', now, [x[1] for x in P]))
        else: out.append(g.mc(f'Today we use {now}. What did people use long ago?', then, [x[0] for x in P]))
    return out

def g_people(g, k):
    out = []
    for i in range(k):
        f = i % 4
        if f == 0: it, t = g.pick(NEEDS); out.append(M(f'Is {it} a need or a want?', ['need', 'want'], t))
        elif f == 1: it, t = g.pick(GS); out.append(M(f'Is {it} a good or a service?', ['good', 'service'], t))
        elif f == 2: j, d = g.pick(HELP); out.append(g.mc(f'Who {d}?', f'a {j}' if j[0] not in 'aeiou' else f'an {j}', [f'a {x[0]}' if x[0][0] not in 'aeiou' else f'an {x[0]}' for x in HELP]))
        else:
            p, q = g.ri(2, 9), g.ri(2, 6); out.append(N(f'A shop sells pens for ${p} each. Hana buys {q} pens. How much does she spend in dollars?', p * q))
    out += [C('Sort into needs and wants.', {'Needs': [x for x, t in g.sample(NEEDS[:5], 3)], 'Wants': [x for x, t in g.sample(NEEDS[5:], 3)]}) for _ in range(3)]
    return out

def g_family(g, k):
    R_ = [('your mother’s mother', 'grandmother'), ('your father’s brother', 'uncle'), ('your mother’s sister', 'aunt'), ('your aunt’s child', 'cousin'), ('your brother’s son', 'nephew'), ('your sister’s daughter', 'niece'), ('your father’s father', 'grandfather')]
    return [g.mc(f'Who is {a}?', f'your {b}', [f'your {x[1]}' for x in R_]) for a, b in g.sample(R_, k)]

def units(stage):
    g = R(5500 + stage); n = lambda a: a + stage * 3
    PEO = g_people(g, n(40)) + [tf(g, a, b) for a, b in RR[:6 + stage]] + [TF(a, True) for a, b in RR[:6 + stage]] + [TF(b, False, a) for a, b in RR[:6 + stage]] + (g_family(g, 7) if stage <= 4 else [])
    PAST = g_then_now(g, 7) + (g_timeline(g, n(20), bce=stage >= 4) if stage >= 2 else []) + (g_century(g, n(10)) if stage >= 4 else []) + (g_civ(g, 8) if stage >= 3 else []) + (g_sources(g, 10) if stage >= 3 else [])
    PL = g_cont(g, n(40) if stage >= 2 else 20) + g_land(g, 6 + stage * 2) + g_compass(g, n(12)) + g_grid(g, n(14)) + (g_scale(g, n(10)) if stage >= 4 else []) + (g_climate(g, 5) if stage >= 3 else [])
    if stage <= 2: PAST += g_then_now(g, 7) + g_people(g, 30) + [O('Put these in order from oldest to newest.', ['baby', 'child', 'teenager', 'adult', 'grandparent']), O('Put the day in order.', ['morning', 'afternoon', 'evening', 'night'])] + g_family(g, 7)
    if stage <= 3:
        PEO += g_people(g, 50)
        PL += g_grid(g, 40) + g_compass(g, 20)
    return [('people', 'People: communities, rights and economics', PEO), ('past', 'Past: history and change', PAST), ('places', 'Places: maps and the world', PL)]

if __name__ == '__main__':
    for st in range(1, 10): build(st, 'humanities', f'h{st}', units(st))
