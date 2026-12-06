"""Extra science questions from fact tables. extra(stage, unit)."""
import random
from qlib import *

class R:
    def __init__(s, seed): s.r = random.Random(seed)
    def pick(s, xs): return s.r.choice(xs)
    def sample(s, xs, n): return s.r.sample(xs, min(n, len(xs)))
    def mc(s, q, right, wrong, k=3, why=None):
        w = [x for x in dict.fromkeys(wrong) if x != right]
        o = [right] + s.r.sample(w, min(k, len(w))); s.r.shuffle(o)
        return M(q, o, right, why)

# name, group, diet, habitat, covering, young, legs
ANIMALS = [('lion', 'mammal', 'carnivore', 'grassland', 'fur', 'cub', 4), ('cow', 'mammal', 'herbivore', 'farm', 'fur', 'calf', 4), ('dog', 'mammal', 'carnivore', 'home', 'fur', 'puppy', 4),
 ('cat', 'mammal', 'carnivore', 'home', 'fur', 'kitten', 4), ('horse', 'mammal', 'herbivore', 'farm', 'hair', 'foal', 4), ('sheep', 'mammal', 'herbivore', 'farm', 'wool', 'lamb', 4), ('whale', 'mammal', 'carnivore', 'ocean', 'skin', 'calf', 0),
 ('bat', 'mammal', 'omnivore', 'caves', 'fur', 'pup', 2), ('bear', 'mammal', 'omnivore', 'forest', 'fur', 'cub', 4), ('camel', 'mammal', 'herbivore', 'desert', 'fur', 'calf', 4), ('giraffe', 'mammal', 'herbivore', 'grassland', 'fur', 'calf', 4),
 ('polar bear', 'mammal', 'carnivore', 'Arctic', 'fur', 'cub', 4), ('rabbit', 'mammal', 'herbivore', 'grassland', 'fur', 'kit', 4), ('eagle', 'bird', 'carnivore', 'mountains', 'feathers', 'eaglet', 2), ('penguin', 'bird', 'carnivore', 'Antarctic', 'feathers', 'chick', 2),
 ('owl', 'bird', 'carnivore', 'forest', 'feathers', 'owlet', 2), ('hen', 'bird', 'omnivore', 'farm', 'feathers', 'chick', 2), ('parrot', 'bird', 'herbivore', 'rainforest', 'feathers', 'chick', 2), ('ostrich', 'bird', 'omnivore', 'grassland', 'feathers', 'chick', 2),
 ('duck', 'bird', 'omnivore', 'pond', 'feathers', 'duckling', 2), ('shark', 'fish', 'carnivore', 'ocean', 'scales', 'pup', 0), ('salmon', 'fish', 'carnivore', 'river', 'scales', 'fry', 0), ('goldfish', 'fish', 'omnivore', 'pond', 'scales', 'fry', 0),
 ('snake', 'reptile', 'carnivore', 'desert', 'scales', 'hatchling', 0), ('crocodile', 'reptile', 'carnivore', 'river', 'scales', 'hatchling', 4), ('tortoise', 'reptile', 'herbivore', 'desert', 'scales', 'hatchling', 4),
 ('lizard', 'reptile', 'carnivore', 'desert', 'scales', 'hatchling', 4), ('frog', 'amphibian', 'carnivore', 'pond', 'skin', 'tadpole', 4), ('toad', 'amphibian', 'carnivore', 'pond', 'skin', 'tadpole', 4), ('newt', 'amphibian', 'carnivore', 'pond', 'skin', 'eft', 4),
 ('bee', 'insect', 'herbivore', 'meadow', 'exoskeleton', 'larva', 6), ('ant', 'insect', 'omnivore', 'soil', 'exoskeleton', 'larva', 6), ('butterfly', 'insect', 'herbivore', 'meadow', 'exoskeleton', 'caterpillar', 6),
 ('beetle', 'insect', 'omnivore', 'soil', 'exoskeleton', 'larva', 6), ('spider', 'arachnid', 'carnivore', 'garden', 'exoskeleton', 'spiderling', 8), ('scorpion', 'arachnid', 'carnivore', 'desert', 'exoskeleton', 'scorpling', 8),
 ('snail', 'mollusc', 'herbivore', 'garden', 'shell', 'hatchling', 0), ('earthworm', 'annelid', 'herbivore', 'soil', 'skin', 'worm', 0)]
VERT = {'mammal', 'bird', 'fish', 'reptile', 'amphibian'}
GROUP_FACT = {'mammal': 'has hair or fur and feeds its young on milk', 'bird': 'has feathers, a beak and lays hard-shelled eggs', 'fish': 'lives in water, breathes with gills and has fins',
 'reptile': 'has dry scaly skin and lays eggs on land', 'amphibian': 'lives in water and on land and has moist skin', 'insect': 'has six legs and three body parts'}
PLANT = [('roots', 'take in water and minerals and hold the plant in the soil'), ('stem', 'carries water and holds the plant up'), ('leaves', 'make food by photosynthesis'), ('flower', 'helps the plant reproduce'),
 ('petals', 'attract insects'), ('seeds', 'grow into new plants'), ('fruit', 'protects seeds and helps spread them'), ('stamen', 'makes pollen'), ('stigma', 'catches pollen'), ('ovary', 'contains ovules that become seeds')]
ORGANS = [('heart', 'pumps blood around the body', 'circulatory'), ('lungs', 'take in oxygen and remove carbon dioxide', 'respiratory'), ('stomach', 'breaks down food with acid', 'digestive'),
 ('brain', 'controls the body and thinking', 'nervous'), ('kidneys', 'clean the blood and make urine', 'excretory'), ('small intestine', 'absorbs nutrients into the blood', 'digestive'), ('skin', 'protects the body and senses touch', 'skin'),
 ('liver', 'cleans the blood and stores energy', 'digestive'), ('bones', 'support and protect the body', 'skeletal'), ('muscles', 'move bones', 'muscular'), ('blood vessels', 'carry blood', 'circulatory'), ('large intestine', 'absorbs water from waste', 'digestive')]
FOOD = [('bread', 'carbohydrate'), ('rice', 'carbohydrate'), ('pasta', 'carbohydrate'), ('potatoes', 'carbohydrate'), ('fish', 'protein'), ('eggs', 'protein'), ('beans', 'protein'), ('chicken', 'protein'),
 ('butter', 'fat'), ('oil', 'fat'), ('oranges', 'vitamins'), ('carrots', 'vitamins'), ('spinach', 'vitamins'), ('milk', 'calcium'), ('cheese', 'calcium')]
NUTR = {'carbohydrate': 'gives energy', 'protein': 'helps growth and repair', 'fat': 'stores energy and keeps us warm', 'vitamins': 'keep us healthy', 'calcium': 'builds strong bones and teeth'}
# material: natural, magnetic, conductor, transparent, waterproof, flexible, absorbent
MAT = {'wood': (1, 0, 0, 0, 0, 0, 0), 'metal (steel)': (0, 1, 1, 0, 1, 0, 0), 'glass': (0, 0, 0, 1, 1, 0, 0), 'plastic': (0, 0, 0, 0, 1, 1, 0), 'rubber': (1, 0, 0, 0, 1, 1, 0), 'paper': (0, 0, 0, 0, 0, 1, 1),
 'wool': (1, 0, 0, 0, 0, 1, 1), 'cotton': (1, 0, 0, 0, 0, 1, 1), 'stone': (1, 0, 0, 0, 1, 0, 0), 'aluminium': (0, 0, 1, 0, 1, 1, 0), 'copper': (0, 0, 1, 0, 1, 1, 0), 'iron': (0, 1, 1, 0, 1, 0, 0), 'sponge': (0, 0, 0, 0, 0, 1, 1), 'clay': (1, 0, 0, 0, 0, 1, 0)}
PROPS = ['natural', 'magnetic', 'an electrical conductor', 'transparent', 'waterproof', 'flexible', 'absorbent']
USES = [('window', 'glass', 'it is transparent'), ('saucepan', 'metal (steel)', 'it conducts heat and does not melt easily'), ('raincoat', 'plastic', 'it is waterproof'), ('towel', 'cotton', 'it is absorbent'),
 ('tyre', 'rubber', 'it is flexible and grips the road'), ('electrical wire', 'copper', 'it conducts electricity'), ('jumper', 'wool', 'it is warm and soft'), ('chair', 'wood', 'it is strong and rigid'), ('cable covering', 'plastic', 'it is an electrical insulator'), ('wall', 'stone', 'it is hard and strong')]
STATES = [('ice', 'solid'), ('water', 'liquid'), ('steam', 'gas'), ('rock', 'solid'), ('milk', 'liquid'), ('oxygen', 'gas'), ('wood', 'solid'), ('juice', 'liquid'), ('air', 'gas'), ('sand', 'solid'), ('oil', 'liquid'),
 ('carbon dioxide', 'gas'), ('salt', 'solid'), ('honey', 'liquid'), ('helium', 'gas'), ('coin', 'solid'), ('vinegar', 'liquid'), ('water vapour', 'gas')]
STATE_FACT = {'solid': 'keeps its own shape', 'liquid': 'flows and takes the shape of its container', 'gas': 'spreads out to fill any space'}
PROC = [('melting', 'solid to liquid'), ('freezing', 'liquid to solid'), ('evaporation', 'liquid to gas'), ('condensation', 'gas to liquid'), ('boiling', 'liquid to gas, quickly, at the boiling point')]
CHANGE = [('melting ice', 1), ('freezing water', 1), ('dissolving sugar', 1), ('melting chocolate', 1), ('boiling water', 1), ('condensation on a window', 1), ('mixing sand and water', 1),
 ('burning wood', 0), ('baking a cake', 0), ('frying an egg', 0), ('rusting iron', 0), ('toasting bread', 0), ('burning a candle wick', 0), ('mixing vinegar and baking soda', 0)]
SOL = [('salt', 1), ('sugar', 1), ('instant coffee', 1), ('bath salts', 1), ('jelly cubes', 1), ('sand', 0), ('chalk', 0), ('flour', 0), ('pebbles', 0), ('pepper', 0), ('oil', 0), ('rice', 0)]
SEP = [('sand and water', 'filtering'), ('salt from salt water', 'evaporation'), ('iron filings and sand', 'using a magnet'), ('stones and soil', 'sieving'), ('rice and flour', 'sieving'), ('sugar from a sugar solution', 'evaporation'),
 ('paper clips and sawdust', 'using a magnet'), ('chalk and water', 'filtering'), ('peas and water', 'sieving')]
LIGHTSRC = [('the Sun', 1), ('a torch', 1), ('a candle flame', 1), ('a lamp', 1), ('a firework', 1), ('a TV screen', 1), ('the Moon', 0), ('a mirror', 0), ('a cat’s eyes', 0), ('a shiny spoon', 0), ('a book', 0)]
OPAQ = [('clear glass', 'transparent'), ('cling film', 'transparent'), ('water', 'transparent'), ('tissue paper', 'translucent'), ('frosted glass', 'translucent'), ('greaseproof paper', 'translucent'), ('wood', 'opaque'), ('cardboard', 'opaque'), ('metal', 'opaque'), ('brick', 'opaque')]
FORCE = [('a magnet attracting a nail', 'magnetism'), ('an apple falling from a tree', 'gravity'), ('a bike slowing when you brake', 'friction'), ('a parachute slowing a fall', 'air resistance'),
 ('a boat floating', 'upthrust'), ('opening a drawer', 'pull'), ('kicking a ball', 'push'), ('a sledge slowing on sand', 'friction'), ('a swimmer slowed by the water', 'water resistance'), ('a ball rolling down a slope', 'gravity')]
CIRC = [('copper', 1), ('steel', 1), ('aluminium foil', 1), ('a coin', 1), ('graphite (pencil lead)', 1), ('a paper clip', 1), ('plastic', 0), ('rubber', 0), ('wood', 0), ('glass', 0), ('paper', 0), ('wool', 0)]
SYMB = [('cell', 'a long and a short parallel line'), ('bulb (lamp)', 'a circle with a cross inside'), ('open switch', 'a line with a gap and a raised arm'), ('buzzer', 'a semicircle shape on two lines'), ('wire', 'a straight line'), ('motor', 'a circle with M inside')]
PITCH = [('a short guitar string', 'higher'), ('a long guitar string', 'lower'), ('a tight drum skin', 'higher'), ('a loose drum skin', 'lower'), ('a small bell', 'higher'), ('a large bell', 'lower'), ('a short ruler twanged', 'higher'), ('a long ruler twanged', 'lower')]
PLANETS = ['Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune']
PFACT = [('the largest planet', 'Jupiter'), ('the planet closest to the Sun', 'Mercury'), ('the planet famous for its rings', 'Saturn'), ('the “red planet”', 'Mars'), ('the hottest planet', 'Venus'), ('the planet furthest from the Sun', 'Neptune'), ('the planet we live on', 'Earth')]
TIME = [('Earth to spin once', 'about 24 hours (1 day)'), ('Earth to orbit the Sun', 'about 365 days (1 year)'), ('the Moon to orbit the Earth', 'about 28 days (1 month)')]
ROCKS = [('granite', 'igneous'), ('basalt', 'igneous'), ('pumice', 'igneous'), ('sandstone', 'sedimentary'), ('limestone', 'sedimentary'), ('chalk', 'sedimentary'), ('marble', 'metamorphic'), ('slate', 'metamorphic')]
ROCKF = {'igneous': 'forms when magma or lava cools', 'sedimentary': 'forms from layers of sediment pressed together and may contain fossils', 'metamorphic': 'forms when rock is changed by heat and pressure'}
ENERGY = [('solar', 1), ('wind', 1), ('hydroelectric', 1), ('tidal', 1), ('geothermal', 1), ('wave', 1), ('coal', 0), ('oil', 0), ('natural gas', 0)]
WEATHER = [('thermometer', 'temperature'), ('rain gauge', 'rainfall'), ('wind vane', 'wind direction'), ('anemometer', 'wind speed'), ('barometer', 'air pressure')]
EQUIP = [('ruler', 'length'), ('thermometer', 'temperature'), ('stopwatch', 'time'), ('forcemeter (newton meter)', 'force'), ('measuring cylinder', 'volume of a liquid'), ('balance (scales)', 'mass'), ('data logger with a light sensor', 'light level'), ('sound meter', 'loudness')]
UNITS = [('length', 'metres (m)'), ('mass', 'kilograms (kg)'), ('time', 'seconds (s)'), ('force', 'newtons (N)'), ('temperature', 'degrees Celsius (°C)'), ('volume', 'millilitres (ml)'), ('speed', 'metres per second (m/s)')]
INVEST = [('how the height of a ramp affects how far a car rolls', 'height of the ramp', 'distance the car rolls', 'the same car'),
 ('how water temperature affects how fast sugar dissolves', 'water temperature', 'time to dissolve', 'the same amount of sugar'),
 ('how the amount of light affects plant growth', 'amount of light', 'height of the plant', 'the same amount of water'),
 ('how the size of a parachute affects falling time', 'size of the parachute', 'time to fall', 'the same drop height'),
 ('which material is the best insulator for a cup of hot water', 'type of material', 'temperature after 10 minutes', 'the same starting temperature'),
 ('how the number of cells affects bulb brightness', 'number of cells', 'brightness of the bulb', 'the same type of bulb')]

def an(w): return ('an ' if w[0] in 'aeiou' else 'a ') + w

def tf(g, stmt_true, stmt_false):
    return TF(stmt_true, True) if g.r.random() < .5 else TF(stmt_false, False, stmt_true)

def g_animals(g, k, groups, diet=True, young=True, legs=False):
    A = [a for a in ANIMALS if a[1] in groups]; out = []
    for i in range(k):
        a = g.pick(A); f = i % 6
        if f == 0: out.append(g.mc(f'Which group does {an(a[0])} belong to?', a[1], list(groups) + ['mammal', 'bird', 'fish']))
        elif f == 1 and diet: out.append(M(f'{an(a[0]).capitalize()} is a…', ['herbivore', 'carnivore', 'omnivore'], a[2], {'herbivore': 'Herbivores eat only plants.', 'carnivore': 'Carnivores eat other animals.', 'omnivore': 'Omnivores eat plants and animals.'}[a[2]]))
        elif f == 2 and young: out.append(g.mc(f'What is a baby {a[0]} called?', a[5], [x[5] for x in ANIMALS]))
        elif f == 3: out.append(g.mc(f'What covers the body of {an(a[0])}?', a[4], ['fur', 'feathers', 'scales', 'skin', 'shell', 'exoskeleton']))
        elif f == 4 and legs: out.append(M(f'How many legs does {an(a[0])} have?', ['0', '2', '4', '6', '8'], str(a[6])))
        else:
            gp = g.pick(list(groups)); r = g.pick([x[0] for x in A if x[1] == gp]); w = [x[0] for x in A if x[1] != gp]
            out.append(g.mc(f'Which animal is {"an" if gp[0] in "aeiou" else "a"} {gp}?', r, w))
    for _ in range(k // 6):
        gs = g.sample(list(groups), 2)
        out.append(C('Sort the animals.', {x.capitalize() + 's': [a[0] for a in g.sample([a for a in A if a[1] == x], 3)] for x in gs}))
    return out

def g_groupfacts(g, k, vert=False):
    out = []
    keys = list(GROUP_FACT)
    for i in range(k):
        gp = g.pick(keys)
        out.append(g.mc(f'Which group of animals {GROUP_FACT[gp]}?', gp + 's', [x + 's' for x in keys]))
    if vert:
        for i in range(k):
            a = g.pick(ANIMALS); out.append(M(f'Is {an(a[0])} a vertebrate or an invertebrate?', ['vertebrate', 'invertebrate'], 'vertebrate' if a[1] in VERT else 'invertebrate', 'Vertebrates have a backbone.'))
    return out

def g_habitat(g, k):
    adapt = [('polar bear', 'thick fur and fat to keep warm'), ('camel', 'wide feet for walking on sand'), ('fish', 'gills to breathe underwater'), ('duck', 'webbed feet for swimming'), ('giraffe', 'a long neck to reach high leaves'),
     ('cactus', 'a thick stem that stores water'), ('owl', 'large eyes to see at night'), ('penguin', 'flippers for swimming'), ('eagle', 'sharp eyesight to spot prey'), ('chameleon', 'skin that changes colour to hide')]
    out = []
    for i, (a, f) in enumerate(g.sample(adapt, k)):
        if i % 2: out.append(g.mc(f'How is {an(a)} adapted to its habitat?', f, [x[1] for x in adapt]))
        else: out.append(g.mc(f'Which living thing has {f}?', a, [x[0] for x in adapt]))
    for a in g.sample(ANIMALS, k):
        out.append(g.mc(f'Where would you most likely find {an(a[0])}?', a[3], [x[3] for x in ANIMALS]))
    return out

def g_plant(g, k, n=6):
    P = PLANT[:n]; out = []
    for i in range(k):
        p, f = g.pick(P)
        if i % 2: out.append(g.mc(f'What is the job of the {p}?', f, [x[1] for x in P]))
        else: out.append(g.mc(f'Which part of a plant {f.split(" and ")[0] if i % 4 == 0 else f}?', p, [x[0] for x in P]))
    for _ in range(k // 5): out.append(MT('Match each plant part to its job.', g.sample(P, 4)))
    return out

def g_needs(g, k):
    S = [('Plants need light to grow.', 'Plants grow best in total darkness.'), ('Plants need water to grow.', 'Plants never need water.'), ('Animals need food, water and air.', 'Animals only need food.'),
     ('Seeds need water and warmth to germinate.', 'Seeds need salt to germinate.'), ('Exercise keeps our heart healthy.', 'Exercise is bad for the heart.'), ('We should wash our hands before eating.', 'Germs cannot be washed off.'),
     ('Living things grow and reproduce.', 'Rocks grow and reproduce.'), ('All living things need water.', 'Some living things never need water at all.'), ('Too much sugar can harm our teeth.', 'Sugar makes teeth stronger.')]
    return [tf(g, a, b) for a, b in g.sample(S, k)]

def g_living(g, k):
    L = ['tree', 'dog', 'mushroom', 'grass', 'fish', 'bird', 'ant', 'flower', 'baby', 'worm']; N = ['rock', 'chair', 'car', 'cup', 'water', 'book', 'shoe', 'sand', 'pencil', 'phone']
    out = [g.mc('Which of these is living?', g.pick(L), N) for _ in range(k)] + [g.mc('Which of these was never alive?', g.pick(N), L) for _ in range(k // 2)]
    out += [C('Sort into living and non-living.', {'Living': g.sample(L, 3), 'Non-living': g.sample(N, 3)}) for _ in range(k // 4)]
    return out

def g_senses(g, k):
    S = [('eyes', 'see'), ('ears', 'hear'), ('nose', 'smell'), ('tongue', 'taste'), ('skin', 'touch')]
    ex = [('a rainbow', 'sight'), ('music', 'hearing'), ('perfume', 'smell'), ('lemon', 'taste'), ('a soft blanket', 'touch'), ('thunder', 'hearing'), ('baking bread', 'smell'), ('a hot cup', 'touch'), ('stars', 'sight'), ('sweets', 'taste')]
    out = []
    for p, s in S: out.append(g.mc(f'What do we use our {p} for?', s, [x[1] for x in S]))
    for t, s in g.sample(ex, k): out.append(g.mc(f'Which sense do we mostly use to notice {t}?', s, ['sight', 'hearing', 'smell', 'taste', 'touch']))
    return out

def g_body(g, k, n=12):
    O_ = ORGANS[:n]; out = []
    for i in range(k):
        o, f, s = g.pick(O_)
        if i % 3 == 0: out.append(g.mc(f'Which organ {f}?', o, [x[0] for x in O_]))
        elif i % 3 == 1: out.append(g.mc(f'What is the job of the {o}?', f, [x[1] for x in O_]))
        else: out.append(g.mc(f'Which body system is the {o} part of?', s, [x[2] for x in ORGANS]))
    for _ in range(k // 5): out.append(MT('Match each organ to its job.', [x[:2] for x in g.sample(O_, 4)]))
    return out

def g_food(g, k):
    out = []
    for i in range(k):
        f, n = g.pick(FOOD)
        if i % 2: out.append(g.mc(f'Which nutrient is {f} mainly a source of?', n, list(NUTR)))
        else: out.append(g.mc(f'Which nutrient {NUTR[n]}?', n, list(NUTR)))
    return out

def g_chains(g, k):
    chains = [['grass', 'rabbit', 'fox'], ['leaves', 'caterpillar', 'bird', 'hawk'], ['seaweed', 'fish', 'seal', 'shark'], ['grass', 'grasshopper', 'frog', 'snake'], ['algae', 'tadpole', 'fish', 'heron'], ['acorns', 'mouse', 'owl'], ['plants', 'zebra', 'lion']]
    out = []
    for i, c in enumerate(g.sample(chains, min(k, len(chains)))):
        out.append(O('Put the food chain in order, starting with the producer.', c))
        out.append(g.mc(f'In the food chain {" → ".join(c)}, which is the producer?', c[0], c[1:]))
        out.append(g.mc(f'In the food chain {" → ".join(c)}, which is the top predator?', c[-1], c[:-1]))
        if len(c) > 2: out.append(g.mc(f'In the food chain {" → ".join(c)}, what eats the {c[1]}?', c[2], [c[0], c[1]] + ([c[3]] if len(c) > 3 else []) + ['the Sun']))
    return out[:k * 3]

def g_micro(g, k):
    S = [('Yeast is a microorganism used to make bread.', 'Yeast is a type of rock.'), ('Some bacteria cause disease.', 'All bacteria are harmful.'), ('Mould is a type of fungus.', 'Mould is a type of plant.'),
     ('Decomposers break down dead plants and animals.', 'Decomposers make food from sunlight.'), ('Washing hands helps stop germs spreading.', 'Germs cannot spread between people.'), ('Viruses can cause illnesses such as colds.', 'Antibiotics cure viruses.'),
     ('Microorganisms are too small to see without a microscope.', 'Microorganisms are as big as insects.'), ('Some bacteria are used to make yoghurt.', 'Bacteria are never useful.')]
    return [tf(g, a, b) for a, b in g.sample(S, k)]

def g_cells(g, k):
    C_ = [('nucleus', 'controls the cell', 'both'), ('cell membrane', 'controls what enters and leaves', 'both'), ('cytoplasm', 'where chemical reactions happen', 'both'), ('cell wall', 'supports and strengthens the cell', 'plant'), ('chloroplast', 'where photosynthesis happens', 'plant'), ('vacuole', 'stores cell sap', 'plant')]
    out = []
    for i in range(k):
        p, f, w = g.pick(C_)
        if i % 2: out.append(g.mc(f'Which part of a cell {f}?', p, [x[0] for x in C_]))
        else: out.append(M(f'Is the {p} found in plant cells only, or in both plant and animal cells?', ['plant cells only', 'both plant and animal cells'], 'plant cells only' if w == 'plant' else 'both plant and animal cells'))
    return out

def g_materials(g, k, props):
    out = []
    names = list(MAT)
    for i in range(k):
        pi = g.pick(props); yes = [m for m in names if MAT[m][pi]]; no = [m for m in names if not MAT[m][pi]]
        if i % 3 == 2 and yes: out.append(g.mc(f'Which material is NOT {PROPS[pi]}?', g.pick(no), yes))
        else: out.append(g.mc(f'Which material is {PROPS[pi]}?', g.pick(yes), no))
    for i in range(k // 4):
        pi = g.pick(props); P = PROPS[pi]
        out.append(C('Sort the materials.', {P.capitalize(): g.sample([m for m in names if MAT[m][pi]], 3), 'Not ' + P: g.sample([m for m in names if not MAT[m][pi]], 3)}))
    return out

def g_uses(g, k):
    out = []
    for i, (o, m, why) in enumerate(g.sample(USES, k)):
        if i % 2: out.append(g.mc(f'Which material is best for a {o}?', m, list(MAT)))
        else: out.append(g.mc(f'Why is {m} a good material for a {o}?', f'because {why}', [f'because {x[2]}' for x in USES]))
    return out

def g_states(g, k, procs=False):
    out = []
    for i in range(k):
        s, st = g.pick(STATES)
        if i % 3 == 2: out.append(g.mc(f'Which state of matter {STATE_FACT[st]}?', st, list(STATE_FACT)))
        else: out.append(M(f'At room temperature, {s} is a…', ['solid', 'liquid', 'gas'], st))
    for _ in range(k // 5): out.append(C('Sort by state at room temperature.', {x.capitalize(): [a for a, b in g.sample([y for y in STATES if y[1] == x], 3)] for x in ['solid', 'liquid', 'gas']}))
    if procs:
        for i in range(k):
            p, d = g.pick(PROC)
            if i % 2: out.append(g.mc(f'What is the name for the change from {d.split(",")[0]}?', p, [x[0] for x in PROC if x[0] != ('boiling' if p == 'evaporation' else 'evaporation')]))
            else: out.append(g.mc(f'{p.capitalize()} is the change from…', d.split(',')[0], [x[1].split(',')[0] for x in PROC]))
        S = [('Water boils at 100 °C.', 'Water boils at 50 °C.'), ('Water freezes at 0 °C.', 'Water freezes at 10 °C.'), ('Puddles dry up because water evaporates.', 'Puddles dry up because water melts.'),
             ('Condensation forms on a cold glass.', 'Condensation forms only on hot plates.'), ('Evaporation is faster when it is warm.', 'Evaporation is faster when it is cold.')]
        out += [tf(g, a, b) for a, b in S]
    return out

def g_changes(g, k):
    out = []
    for i in range(k):
        c, rv = g.pick(CHANGE); out.append(M(f'Is {c} a reversible or an irreversible change?', ['reversible', 'irreversible'], 'reversible' if rv else 'irreversible'))
    for _ in range(k // 5): out.append(C('Sort the changes.', {'Reversible': [c for c, r in g.sample([x for x in CHANGE if x[1]], 3)], 'Irreversible': [c for c, r in g.sample([x for x in CHANGE if not x[1]], 3)]}))
    return out

def g_dissolve(g, k):
    out = []
    for i in range(k):
        s, v = g.pick(SOL); out.append(M(f'Is {s} soluble or insoluble in water?', ['soluble', 'insoluble'], 'soluble' if v else 'insoluble'))
        m, meth = g.pick(SEP); out.append(g.mc(f'What is the best way to separate {m}?', meth, ['filtering', 'evaporation', 'using a magnet', 'sieving']))
    return out

def g_forces(g, k):
    out = []
    for i in range(k):
        s, f = g.pick(FORCE); out.append(g.mc(f'Which force is acting in this example: {s}?', f, list({x[1] for x in FORCE})))
    return out

def g_light(g, k, lvl=1):
    out = []
    for i in range(k):
        s, v = g.pick(LIGHTSRC); out.append(M(f'Is {s} a source of light?', ['yes', 'no'], 'yes' if v else 'no', None if v else 'It only reflects light; it does not make its own.'))
        if lvl > 1:
            m, t = g.pick(OPAQ); out.append(M(f'Is {m} transparent, translucent or opaque?', ['transparent', 'translucent', 'opaque'], t))
    return out

def g_sound(g, k):
    out = []
    for s, p in g.sample(PITCH, k): out.append(M(f'Compared with a similar object, does {s} make a higher or lower pitch?', ['higher', 'lower'], p))
    S = [('Sound is made by vibrations.', 'Sound is made by light.'), ('Sound travels through solids, liquids and gases.', 'Sound travels only through air.'), ('Sound cannot travel through a vacuum.', 'Sound travels well through space.'),
         ('Sounds get quieter further from the source.', 'Sounds get louder further from the source.'), ('Ear defenders protect our ears from loud sounds.', 'Loud sounds can never damage our ears.')]
    return out + [tf(g, a, b) for a, b in S]

def g_circuits(g, k, symbols=False):
    out = []
    for i in range(k):
        m, v = g.pick(CIRC); out.append(M(f'Is {m} an electrical conductor or an insulator?', ['conductor', 'insulator'], 'conductor' if v else 'insulator'))
    S = [('A bulb lights only if the circuit is complete.', 'A bulb lights even if a wire is cut.'), ('A switch opens and closes a circuit.', 'A switch makes electricity.'), ('Adding cells makes a bulb brighter.', 'Adding cells makes a bulb dimmer.'),
         ('Adding more bulbs in series makes each bulb dimmer.', 'Adding more bulbs in series makes each bulb brighter.'), ('Plastic covers wires to keep us safe.', 'Plastic covers wires so electricity flows faster.')]
    out += [tf(g, a, b) for a, b in S]
    if symbols:
        for c, d in SYMB: out.append(g.mc(f'Which circuit symbol is {d}?', c, [x[0] for x in SYMB]))
    return out

def g_magnets(g, k):
    S = [('Two north poles repel each other.', 'Two north poles attract each other.'), ('A north and a south pole attract.', 'A north and a south pole repel.'), ('Iron is magnetic.', 'Aluminium is magnetic.'),
         ('Magnets can work through paper.', 'Magnets cannot work through anything.'), ('Not all metals are magnetic.', 'All metals are magnetic.'), ('A compass needle is a small magnet.', 'A compass works by gravity.')]
    out = [tf(g, a, b) for a, b in S]
    items = [('a paper clip', 1), ('an iron nail', 1), ('a steel spoon', 1), ('a copper coin', 0), ('an aluminium can', 0), ('a plastic ruler', 0), ('a wooden block', 0), ('a rubber', 0)]
    for it, v in g.sample(items, k): out.append(M(f'Will a magnet attract {it}?', ['yes', 'no'], 'yes' if v else 'no'))
    return out

def g_speed(g, k):
    out = []
    for i in range(k):
        t = g.ri(2, 20) if hasattr(g, 'ri') else g.r.randint(2, 20); v = g.r.randint(2, 15); d = v * t
        if i % 2: out.append(N(f'A cyclist travels {d} m in {t} s. What is the average speed in m/s?', v, unit='m/s', explain='speed = distance ÷ time'))
        else: out.append(N(f'A car travels at {v * 10} km/h for {t // 2 or 1} hours. How far does it go in km?', v * 10 * (t // 2 or 1), unit='km', explain='distance = speed × time'))
    return out

def g_space(g, k, lvl=1):
    out = []
    S = [('The Earth spins on its axis once a day.', 'The Sun moves round the Earth once a day.'), ('Day and night are caused by the Earth spinning.', 'Day and night are caused by clouds.'), ('The Sun is a star.', 'The Sun is a planet.'),
         ('The Moon reflects light from the Sun.', 'The Moon makes its own light.'), ('The Sun rises in the east and sets in the west.', 'The Sun rises in the west.'), ('Shadows are shortest at midday.', 'Shadows are longest at midday.')]
    out += [tf(g, a, b) for a, b in S]
    if lvl > 1:
        for what, ans in TIME: out.append(g.mc(f'How long does it take for the {what}?', ans, [x[1] for x in TIME] + ['about 7 days']))
        for d, p in PFACT: out.append(g.mc(f'Which is {d}?', p, PLANETS))
        out += [O('Order these planets from the Sun.', PLANETS[i:i + 4]) for i in range(0, 5, 2)]
        out.append(TF('Seasons are caused by the tilt of the Earth’s axis.', True)); out.append(TF('The Earth is closest to the Sun in summer everywhere.', False, 'Seasons are caused by the tilt of the Earth’s axis.'))
    return out[:k + 20]

def g_rocks(g, k):
    out = []
    for i in range(k):
        r, t = g.pick(ROCKS)
        if i % 2: out.append(M(f'What type of rock is {r}?', ['igneous', 'sedimentary', 'metamorphic'], t))
        else: out.append(g.mc(f'Which type of rock {ROCKF[t]}?', t, list(ROCKF)))
    S = [('Fossils are usually found in sedimentary rock.', 'Fossils are usually found in igneous rock.'), ('Soil contains broken rock and decayed living things.', 'Soil is made only of sand.'),
         ('Sandy soil drains water quickly.', 'Clay soil drains water fastest.'), ('Permeable rocks let water through.', 'Permeable rocks never let water through.')]
    return out + [tf(g, a, b) for a, b in S]

def g_earth(g, k):
    S = [('The Earth has a crust, mantle, outer core and inner core.', 'The Earth is solid rock all the way through.'), ('We live on the Earth’s crust.', 'We live on the Earth’s core.'), ('Earthquakes happen when tectonic plates move.', 'Earthquakes are caused by rain.'),
         ('Volcanoes erupt molten rock called magma or lava.', 'Volcanoes erupt only water.'), ('The core is the hottest layer of the Earth.', 'The crust is the hottest layer.'), ('Tectonic plates move a few centimetres each year.', 'Tectonic plates move a few kilometres each day.')]
    return [tf(g, a, b) for a, b in S] + [TF(a, True) for a, _ in S][:k]

def g_weather(g, k):
    out = []
    for i, (t, m) in enumerate(WEATHER):
        out.append(g.mc(f'What does a {t} measure?', m, [x[1] for x in WEATHER])); out.append(g.mc(f'Which instrument measures {m}?', t, [x[0] for x in WEATHER]))
    O_ = [O('Put the seasons in order, starting with spring.', ['spring', 'summer', 'autumn', 'winter']), O('Put the water cycle in order.', ['evaporation', 'condensation', 'precipitation', 'collection'])]
    return out[:k] + O_

def g_energy(g, k):
    out = []
    for i in range(k):
        e, r = g.pick(ENERGY); out.append(M(f'Is {e} energy renewable or non-renewable?', ['renewable', 'non-renewable'], 'renewable' if r else 'non-renewable'))
    S = [('Burning fossil fuels releases carbon dioxide.', 'Burning fossil fuels releases only oxygen.'), ('Planting trees can help reduce carbon dioxide.', 'Cutting down forests reduces carbon dioxide.'),
         ('Fossil fuels formed from ancient plants and animals.', 'Fossil fuels are made in factories.'), ('Climate change is linked to greenhouse gases.', 'Climate change is caused by the Moon.')]
    return out + [tf(g, a, b) for a, b in S]

def g_tws(g, k, lvl=1):
    out = []
    for i, (e, m) in enumerate(g.sample(EQUIP, min(k, len(EQUIP)))):
        out.append(g.mc(f'What does a {e} measure?', m, [x[1] for x in EQUIP])); out.append(g.mc(f'Which equipment would you use to measure {m}?', e, [x[0] for x in EQUIP]))
    if lvl > 1:
        for q, m in UNITS: out.append(g.mc(f'Which unit is used to measure {q}?', m, [x[1] for x in UNITS]))
        for t, iv, dv, cv in INVEST:
            out.append(g.mc(f'You investigate {t}. What should you change (independent variable)?', iv, [x[1] for x in INVEST] + [dv]))
            out.append(g.mc(f'You investigate {t}. What should you measure (dependent variable)?', dv, [x[2] for x in INVEST] + [iv]))
            if lvl > 2: out.append(g.mc(f'You investigate {t}. What should you keep the same (control variable)?', cv, [x[3] for x in INVEST]))
    S = [('A fair test changes only one variable.', 'A fair test changes everything at once.'), ('Repeating measurements makes results more reliable.', 'Repeating measurements makes results less reliable.'),
         ('A prediction says what you think will happen.', 'A prediction is the result you measured.'), ('A line graph is used for continuous data.', 'A line graph is best for categories like colours.'),
         ('A result that does not fit the pattern is called anomalous.', 'An anomalous result is always the correct one.'), ('Safety goggles protect your eyes.', 'Goggles help you hear better.')]
    return out + [tf(g, a, b) for a, b in S]

def plan(stage, uid, g):
    P = {
     1: {'bio': lambda: g_living(g, 14) + g_senses(g, 10) + g_animals(g, 26, ['mammal', 'bird', 'fish', 'insect'], diet=False) + g_plant(g, 8, 4) + g_needs(g, 8),
         'chem': lambda: g_materials(g, 36, [0, 3, 4, 5]) + g_uses(g, 10) + g_states(g, 8),
         'phys': lambda: g_forces(g, 14) + g_light(g, 12) + g_sound(g, 6) + g_magnets(g, 4),
         'earth': lambda: g_space(g, 4) + g_weather(g, 8) + g_rocks(g, 6),
         'tws': lambda: g_tws(g, 8)},
     2: {'bio': lambda: g_animals(g, 36, ['mammal', 'bird', 'fish', 'reptile', 'amphibian', 'insect']) + g_habitat(g, 10) + g_plant(g, 10, 6) + g_needs(g, 9) + g_food(g, 10),
         'chem': lambda: g_materials(g, 36, [0, 1, 3, 4, 5, 6]) + g_uses(g, 10) + g_changes(g, 10) + g_states(g, 6),
         'phys': lambda: g_forces(g, 18) + g_magnets(g, 8) + g_light(g, 12) + g_sound(g, 6) + g_circuits(g, 6),
         'earth': lambda: g_space(g, 6) + g_weather(g, 10) + g_rocks(g, 8),
         'tws': lambda: g_tws(g, 8)},
     3: {'bio': lambda: g_animals(g, 30, ['mammal', 'bird', 'fish', 'reptile', 'amphibian', 'insect', 'arachnid'], legs=True) + g_groupfacts(g, 10, vert=True) + g_plant(g, 12, 7) + g_food(g, 12) + g_chains(g, 4) + g_body(g, 8, 6),
         'chem': lambda: g_states(g, 30) + g_materials(g, 24, [0, 1, 2, 3, 4, 5, 6]) + g_uses(g, 10) + g_changes(g, 8),
         'phys': lambda: g_forces(g, 20) + g_magnets(g, 8) + g_light(g, 14, 2) + g_sound(g, 6),
         'earth': lambda: g_space(g, 6) + g_rocks(g, 16) + g_weather(g, 8),
         'tws': lambda: g_tws(g, 8, 2)},
     4: {'bio': lambda: g_body(g, 32, 12) + g_food(g, 14) + g_animals(g, 22, ['mammal', 'bird', 'fish', 'reptile', 'amphibian', 'insect', 'arachnid', 'mollusc', 'annelid'], legs=True) + g_groupfacts(g, 10, vert=True) + g_habitat(g, 8),
         'chem': lambda: g_states(g, 26, procs=True) + g_changes(g, 12) + g_materials(g, 12, [2, 4]),
         'phys': lambda: g_circuits(g, 24, symbols=True) + g_sound(g, 8) + g_magnets(g, 6) + g_forces(g, 10),
         'earth': lambda: g_earth(g, 6) + g_rocks(g, 14) + g_weather(g, 10) + g_space(g, 8, 2),
         'tws': lambda: g_tws(g, 8, 2)},
     5: {'bio': lambda: g_plant(g, 30, 10) + g_chains(g, 7) + g_habitat(g, 10) + g_animals(g, 14, ['mammal', 'bird', 'fish', 'reptile', 'amphibian', 'insect']) + g_needs(g, 9),
         'chem': lambda: g_dissolve(g, 22) + g_states(g, 16, procs=True) + g_changes(g, 12),
         'phys': lambda: g_light(g, 22, 2) + g_forces(g, 12) + g_sound(g, 6) + g_circuits(g, 8),
         'earth': lambda: g_space(g, 20, 2) + g_rocks(g, 10) + g_earth(g, 6) + g_weather(g, 8),
         'tws': lambda: g_tws(g, 8, 3)},
     6: {'bio': lambda: g_cells(g, 18) + g_micro(g, 8) + g_body(g, 28, 12) + g_chains(g, 7) + g_food(g, 10) + g_groupfacts(g, 8, vert=True),
         'chem': lambda: g_changes(g, 26) + g_dissolve(g, 14) + g_states(g, 10, procs=True) + g_materials(g, 10, [1, 2, 3]),
         'phys': lambda: g_speed(g, 16) + g_forces(g, 22) + g_circuits(g, 14, symbols=True) + g_light(g, 8, 2) + g_magnets(g, 6),
         'earth': lambda: g_energy(g, 18) + g_space(g, 20, 2) + g_earth(g, 6) + g_rocks(g, 10),
         'tws': lambda: g_tws(g, 8, 3)},
    }
    f = P.get(stage, {}).get(uid)
    return f() if f else []

def extra(stage, uid):
    return plan(stage, uid, R(stage * 4447 + sum(map(ord, uid))))
