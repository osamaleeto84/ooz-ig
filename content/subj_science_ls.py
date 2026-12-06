"""Cambridge Lower Secondary Science, stages 7-9: biology, chemistry, physics, Earth & space, scientific enquiry."""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qlib import *
import more_science as MS

class R(MS.R):
    def ri(s, a, b): return s.r.randint(a, b)
def tf(g, t, f): return TF(t, True) if g.r.random() < .5 else TF(f, False, t)
def tfs(g, P): return [tf(g, a, b) for a, b in P] + [TF(a, True) for a, b in P] + [TF(b, False, a) for a, b in P]
def defs(g, P, k):
    out = []
    for i, (w, d) in enumerate(g.sample(P, k)):
        out.append(g.mc(f'What is meant by “{w}”?', d, [x[1] for x in P]) if i % 2 else g.mc(f'Which term means “{d}”?', w, [x[0] for x in P]))
    out += [MT('Match each term to its meaning.', g.sample(P, 4)) for _ in range(k // 6)]
    return out

ELEM = [('H', 'hydrogen'), ('He', 'helium'), ('C', 'carbon'), ('N', 'nitrogen'), ('O', 'oxygen'), ('Na', 'sodium'), ('Mg', 'magnesium'), ('Al', 'aluminium'), ('S', 'sulfur'), ('Cl', 'chlorine'), ('K', 'potassium'), ('Ca', 'calcium'),
 ('Fe', 'iron'), ('Cu', 'copper'), ('Zn', 'zinc'), ('Ag', 'silver'), ('Au', 'gold'), ('Pb', 'lead'), ('Ne', 'neon'), ('Si', 'silicon'), ('P', 'phosphorus'), ('I', 'iodine')]
METALS = {'sodium', 'magnesium', 'aluminium', 'potassium', 'calcium', 'iron', 'copper', 'zinc', 'silver', 'gold', 'lead'}
REACT = ['potassium', 'sodium', 'calcium', 'magnesium', 'aluminium', 'zinc', 'iron', 'lead', 'copper', 'silver', 'gold']
COMPOUNDS = [('water', 'H₂O', 'hydrogen and oxygen'), ('carbon dioxide', 'CO₂', 'carbon and oxygen'), ('sodium chloride', 'NaCl', 'sodium and chlorine'), ('methane', 'CH₄', 'carbon and hydrogen'),
 ('iron oxide', 'Fe₂O₃', 'iron and oxygen'), ('magnesium oxide', 'MgO', 'magnesium and oxygen'), ('calcium carbonate', 'CaCO₃', 'calcium, carbon and oxygen'), ('ammonia', 'NH₃', 'nitrogen and hydrogen')]
PH = [('lemon juice', 2, 'acid'), ('vinegar', 3, 'acid'), ('stomach acid', 1, 'acid'), ('pure water', 7, 'neutral'), ('salt solution', 7, 'neutral'), ('baking soda solution', 9, 'alkali'), ('soap', 10, 'alkali'), ('oven cleaner', 13, 'alkali'), ('milk', 6, 'acid'), ('bleach', 12, 'alkali')]
WORDEQ = [('magnesium + oxygen', 'magnesium oxide'), ('iron + oxygen', 'iron oxide'), ('hydrochloric acid + sodium hydroxide', 'sodium chloride + water'), ('zinc + hydrochloric acid', 'zinc chloride + hydrogen'),
 ('calcium carbonate + hydrochloric acid', 'calcium chloride + water + carbon dioxide'), ('methane + oxygen', 'carbon dioxide + water'), ('copper oxide + sulfuric acid', 'copper sulfate + water'), ('magnesium + hydrochloric acid', 'magnesium chloride + hydrogen')]
GAS_TEST = [('hydrogen', 'a lighted splint gives a squeaky pop'), ('oxygen', 'a glowing splint relights'), ('carbon dioxide', 'limewater turns milky')]
CHEM_DEF = [('atom', 'the smallest particle of an element'), ('element', 'a substance made of only one type of atom'), ('compound', 'two or more elements chemically joined'), ('mixture', 'substances mixed but not chemically joined'),
 ('molecule', 'two or more atoms bonded together'), ('proton', 'a positive particle in the nucleus'), ('neutron', 'a neutral particle in the nucleus'), ('electron', 'a negative particle orbiting the nucleus'),
 ('diffusion', 'particles spreading from high to low concentration'), ('solvent', 'the liquid that dissolves a solute'), ('solute', 'the substance that dissolves'), ('saturated solution', 'a solution that cannot dissolve any more solute'),
 ('exothermic reaction', 'a reaction that gives out heat'), ('endothermic reaction', 'a reaction that takes in heat'), ('neutralisation', 'an acid reacting with an alkali to make a salt and water'), ('chromatography', 'separating dissolved substances, such as inks'),
 ('distillation', 'separating a liquid from a solution by boiling and condensing'), ('catalyst', 'a substance that speeds up a reaction without being used up'), ('group (periodic table)', 'a column of elements with similar properties'), ('period (periodic table)', 'a row of the periodic table')]
BIO_DEF = [('cell', 'the basic unit of all living things'), ('tissue', 'a group of similar cells working together'), ('organ', 'a group of tissues working together'), ('organ system', 'a group of organs working together'),
 ('photosynthesis', 'how plants make glucose from carbon dioxide and water using light'), ('aerobic respiration', 'releasing energy from glucose using oxygen'), ('anaerobic respiration', 'releasing energy from glucose without oxygen'), ('enzyme', 'a biological catalyst'),
 ('diffusion', 'movement of particles from high to low concentration'), ('chromosome', 'a long strand of DNA in the nucleus'), ('gene', 'a section of DNA that codes for a characteristic'), ('variation', 'differences between individuals'),
 ('natural selection', 'better-adapted organisms survive and reproduce more'), ('extinction', 'when a species no longer exists'), ('ecosystem', 'living things and their environment interacting'), ('food web', 'many linked food chains'),
 ('stomata', 'tiny pores on leaves for gas exchange'), ('alveoli', 'tiny air sacs in the lungs for gas exchange'), ('red blood cells', 'carry oxygen'), ('white blood cells', 'fight infection'), ('platelets', 'help blood to clot'), ('vaccination', 'giving a harmless form of a pathogen to build immunity'),
 ('pathogen', 'a microorganism that causes disease'), ('fertilisation', 'the joining of a male and female sex cell'), ('puberty', 'the time when the body develops sexually')]
CELLP = [('nucleus', 'contains genetic material and controls the cell'), ('cell membrane', 'controls what enters and leaves the cell'), ('cytoplasm', 'where most chemical reactions happen'), ('mitochondria', 'where aerobic respiration happens'),
 ('cell wall', 'made of cellulose; supports the plant cell'), ('chloroplast', 'contains chlorophyll; where photosynthesis happens'), ('vacuole', 'stores cell sap and keeps the cell firm'), ('ribosome', 'where proteins are made')]
SPEC = [('red blood cell', 'has no nucleus and a dimpled shape to carry more oxygen'), ('nerve cell', 'is long to carry electrical impulses'), ('root hair cell', 'has a long extension to absorb water'), ('sperm cell', 'has a tail to swim'), ('ciliated cell', 'has tiny hairs to move mucus'), ('palisade cell', 'has many chloroplasts for photosynthesis')]
PHY_DEF = [('force', 'a push or a pull, measured in newtons'), ('mass', 'the amount of matter in an object, in kg'), ('weight', 'the force of gravity on a mass, in N'), ('pressure', 'force per unit area'),
 ('current', 'the flow of charge, measured in amperes'), ('voltage (potential difference)', 'the push that drives current, in volts'), ('resistance', 'how much a component opposes current, in ohms'), ('frequency', 'the number of waves per second, in hertz'),
 ('amplitude', 'the height of a wave from the middle; links to loudness'), ('reflection', 'light or sound bouncing off a surface'), ('refraction', 'light bending as it changes medium'), ('dispersion', 'white light splitting into colours'),
 ('conduction', 'heat transfer through a solid by vibrating particles'), ('convection', 'heat transfer by moving fluid currents'), ('radiation (thermal)', 'heat transfer by infrared waves'), ('moment', 'the turning effect of a force'),
 ('density', 'mass per unit volume'), ('energy dissipation', 'energy spreading out to the surroundings, often as heat'), ('renewable energy', 'energy from a source that will not run out'), ('magnetic field', 'the area around a magnet where it has an effect')]
STORES = [('a stretched spring', 'elastic'), ('a battery', 'chemical'), ('food', 'chemical'), ('a moving car', 'kinetic'), ('a book on a high shelf', 'gravitational potential'), ('a hot cup of tea', 'thermal'), ('a charged-up phone', 'chemical'), ('a raised hammer', 'gravitational potential')]
EARTH = [('The atmosphere is about 78% nitrogen.', 'The atmosphere is mostly oxygen.'), ('Oxygen makes up about 21% of the air.', 'Oxygen makes up about 90% of the air.'), ('The rock cycle links igneous, sedimentary and metamorphic rocks.', 'Rocks never change type.'),
 ('Weathering breaks rocks down where they are.', 'Weathering always moves rocks far away.'), ('Erosion moves broken rock away.', 'Erosion glues rocks together.'), ('The greenhouse effect keeps the Earth warm.', 'The greenhouse effect cools the Earth to −50 °C.'),
 ('Burning fossil fuels adds carbon dioxide to the air.', 'Burning fossil fuels removes carbon dioxide.'), ('The Sun is one star in the Milky Way galaxy.', 'The Sun is at the centre of the universe.'), ('A light-year is a distance.', 'A light-year is a unit of time.'),
 ('The Moon’s gravity causes tides.', 'Tides are caused by fish.'), ('Tectonic plates move on the mantle.', 'Tectonic plates float on the inner core.'), ('Fossils show how life has changed over time.', 'Fossils are made in factories.')]

def g_ph(g, k):
    out = []
    for i in range(k):
        s, p, t = g.pick(PH)
        out.append(M(f'{s.capitalize()} has a pH of about {p}. Is it acidic, neutral or alkaline?', ['acidic', 'neutral', 'alkaline'], {'acid': 'acidic', 'neutral': 'neutral', 'alkali': 'alkaline'}[t]))
        p2 = g.ri(0, 14); out.append(M(f'A solution has pH {p2}. Is it acidic, neutral or alkaline?', ['acidic', 'neutral', 'alkaline'], 'acidic' if p2 < 7 else 'neutral' if p2 == 7 else 'alkaline'))
        out.append(g.mc('What colour does universal indicator turn in a strong acid?', 'red', ['green', 'purple', 'blue']))
    return out[:k]

def g_elem(g, k):
    out = []
    for i in range(k):
        s, n = g.pick(ELEM); f = i % 3
        if f == 0: out.append(g.mc(f'What is the chemical symbol for {n}?', s, [x[0] for x in ELEM]))
        elif f == 1: out.append(g.mc(f'Which element has the symbol {s}?', n, [x[1] for x in ELEM]))
        else: out.append(M(f'Is {n} a metal or a non-metal?', ['metal', 'non-metal'], 'metal' if n in METALS else 'non-metal'))
    for c, f, e in COMPOUNDS: out.append(g.mc(f'Which elements are in {c} ({f})?', e, [x[2] for x in COMPOUNDS]))
    for c, f, e in COMPOUNDS: out.append(g.mc(f'What is the formula of {c}?', f, [x[1] for x in COMPOUNDS]))
    return out

def g_reactivity(g, k):
    out = []
    for _ in range(k):
        a, b = g.sample(REACT, 2); more = a if REACT.index(a) < REACT.index(b) else b
        out.append(g.mc(f'Which is more reactive: {a} or {b}?', more, [a, b]))
        hi, lo = (a, b) if more == a else (b, a)
        if g.r.random() < .5: out.append(M(f'Will {lo} displace {hi} from a solution of {hi} sulfate?', ['yes', 'no'], 'no', 'A less reactive metal cannot displace a more reactive one.'))
        else: out.append(M(f'Will {hi} displace {lo} from a solution of {lo} sulfate?', ['yes', 'no'], 'yes', 'A more reactive metal displaces a less reactive one.'))
    out.append(O('Order these metals from most to least reactive.', [m for m in REACT if m in ('potassium', 'magnesium', 'iron', 'copper', 'gold')]))
    return out

def g_wordeq(g, k):
    out = [g.mc(f'Complete the word equation: {r} → ?', p, [x[1] for x in WORDEQ]) for r, p in g.sample(WORDEQ, len(WORDEQ))]
    out += [g.mc(f'Which test shows the gas is {gas}?', t, [x[1] for x in GAS_TEST]) for gas, t in GAS_TEST]
    for _ in range(k):
        a, b = g.ri(5, 40), g.ri(2, 30); out.append(N(f'{a} g of magnesium reacts with {b} g of oxygen. What mass of magnesium oxide forms? (conservation of mass)', a + b, unit='g'))
    return out

def g_conc(g, k):
    out = []
    for _ in range(k):
        m, v = g.ri(5, 50), g.pick([100, 200, 250, 500, 1000]); c = round(m / (v / 1000), 1)
        c = int(c) if c == int(c) else c
        out.append(N(f'{m} g of salt is dissolved to make {v} cm³ of solution. What is the concentration in g/dm³? (1 dm³ = 1000 cm³)', c, unit='g/dm³'))
    return out

def g_physcalc(g, k, lvl):
    out = []
    for i in range(k):
        f = i % (6 if lvl >= 8 else 3)
        if f == 0: m = g.ri(2, 80); out.append(N(f'What is the weight of a {m} kg mass on Earth? (g = 10 N/kg)', m * 10, unit='N'))
        elif f == 1: s, t = g.ri(2, 30), g.ri(2, 20); out.append(N(f'An object travels {s * t} m in {t} s. What is its speed (m/s)?', s, unit='m/s'))
        elif f == 2: d, v = g.ri(1, 12), g.ri(2, 30); out.append(N(f'A block has mass {d * v} g and volume {v} cm³. What is its density (g/cm³)?', d, unit='g/cm³'))
        elif f == 3: F, A = g.ri(2, 20) * 10, g.pick([2, 4, 5, 10]); out.append(N(f'A force of {F * A} N acts on an area of {A} m². What is the pressure (N/m²)?', F, unit='N/m²'))
        elif f == 4: I, R_ = g.ri(1, 6), g.ri(2, 20); out.append(N(f'A current of {I} A flows through a {R_} Ω resistor. What is the voltage (V = I × R)?', I * R_, unit='V'))
        else: F, d = g.ri(2, 20), g.ri(1, 5); out.append(N(f'A force of {F} N acts {d} m from a pivot. What is the moment (N m)?', F * d, unit='N m'))
    return out

def g_circuit(g, k):
    out = []
    for i in range(k):
        a, b = g.ri(1, 6), g.ri(1, 6); v1, v2 = g.ri(1, 6), g.ri(1, 6)
        if i % 2: out.append(N(f'In a parallel circuit, the branch currents are {a} A and {b} A. What is the total current?', a + b, unit='A'))
        else: out.append(N(f'In a series circuit with two bulbs, one has {v1} V across it and the other {v2} V. What is the supply voltage?', v1 + v2, unit='V'))
    return out

def g_stores(g, k):
    return [g.mc(f'Which energy store is mainly in {o}?', s, ['kinetic', 'chemical', 'elastic', 'thermal', 'gravitational potential']) for o, s in g.sample(STORES, len(STORES))] + \
        [N(f'A device uses {a} J and wastes {b} J as heat. How much energy is usefully transferred (J)?', a - b, unit='J') for a, b in [(g.ri(50, 500), g.ri(5, 45)) for _ in range(k)]]

def g_waves(g, k):
    out = []
    for i in range(k):
        f, lam = g.ri(2, 50), g.ri(2, 20)
        if i % 2: out.append(N(f'A wave has frequency {f} Hz and wavelength {lam} m. What is its speed (m/s)? (v = f × λ)', f * lam, unit='m/s'))
        else: d = g.ri(170, 1020); out.append(N(f'Sound travels at 340 m/s. How long does it take to travel {d - d % 34} m (s, to 1 d.p.)?', round((d - d % 34) / 340, 1), tol=0.05, unit='s'))
    return out

def g_cells(g, k):
    out = []
    for i in range(k):
        p, f = g.pick(CELLP)
        out.append(g.mc(f'What is the function of the {p}?', f, [x[1] for x in CELLP]) if i % 2 else g.mc(f'Which cell part {f}?', p, [x[0] for x in CELLP]))
    out += [g.mc(f'How is a {c} adapted?', a, [x[1] for x in SPEC]) for c, a in SPEC]
    out += [O('Order the levels of organisation from smallest to largest.', ['cell', 'tissue', 'organ', 'organ system', 'organism'])]
    for _ in range(k // 2):
        m, a = g.pick([40, 100, 400]), g.ri(2, 20); out.append(N(f'A cell image is {a * m} µm wide at magnification ×{m}. What is the real size (µm)?', a, unit='µm', explain='real size = image size ÷ magnification'))
    return out

def g_equations(g, k):
    out = [M('Which is the word equation for photosynthesis?', ['carbon dioxide + water → glucose + oxygen', 'glucose + oxygen → carbon dioxide + water', 'oxygen + water → glucose + carbon dioxide', 'glucose → lactic acid'], 'carbon dioxide + water → glucose + oxygen'),
           M('Which is the word equation for aerobic respiration?', ['glucose + oxygen → carbon dioxide + water', 'carbon dioxide + water → glucose + oxygen', 'glucose → ethanol + oxygen', 'oxygen → carbon dioxide'], 'glucose + oxygen → carbon dioxide + water'),
           M('What is produced in anaerobic respiration in human muscles?', ['lactic acid', 'ethanol', 'oxygen', 'starch'], 'lactic acid'), M('Where does photosynthesis take place?', ['chloroplasts', 'mitochondria', 'nucleus', 'cell wall'], 'chloroplasts')]
    for _ in range(k):
        a, b = g.ri(5, 30), g.ri(5, 30); out.append(N(f'A plant gave off {a} bubbles per minute at one light level and {a + b} at a brighter level. By how many bubbles per minute did the rate increase?', b))
    return out

def units(stage):
    g = R(66000 + stage); L = stage
    BIO = defs(g, BIO_DEF[:12 + (L - 7) * 6], 24 + L * 2) + g_cells(g, 20) + g_equations(g, 12) + MS.g_body(g, 20, 12) + MS.g_food(g, 10) + MS.g_chains(g, 7) + MS.g_micro(g, 8) + tfs(g, [('Vaccines help the body build immunity.', 'Vaccines are a type of antibiotic.'), ('Smoking damages the lungs and heart.', 'Smoking improves fitness.'), ('Genes are passed from parents to offspring.', 'Genes are only found in plants.'), ('Variation can be caused by genes and the environment.', 'Variation is never caused by the environment.')])
    CHE = defs(g, CHEM_DEF[:10 + (L - 7) * 5], 24 + L * 2) + g_elem(g, 30) + g_ph(g, 20) + (g_reactivity(g, 10) if L >= 8 else []) + g_wordeq(g, 12) + (g_conc(g, 12) if L >= 9 else []) + MS.g_states(g, 10, procs=True) + MS.g_changes(g, 8) + MS.g_dissolve(g, 8)
    PHY = defs(g, PHY_DEF[:10 + (L - 7) * 5], 24 + L * 2) + g_physcalc(g, 40 + L * 4, L) + g_circuit(g, 14) + g_stores(g, 16) + g_waves(g, 14 if L >= 8 else 6) + MS.g_forces(g, 10) + MS.g_light(g, 6, 2)
    EAR = tfs(g, EARTH) + MS.g_rocks(g, 10) + MS.g_space(g, 20, 2) + MS.g_energy(g, 12) + MS.g_earth(g, 6)
    ENQ = MS.g_tws(g, 8, 3) + [N(f'Results of three repeats: {a}, {b}, {c}. What is the mean (to 1 d.p.)?', round((a + b + c) / 3, 1), tol=0.05) for a, b, c in [(g.ri(10, 30), g.ri(10, 30), g.ri(10, 30)) for _ in range(24)]] + \
          [N(f'Readings were {", ".join(map(str, v))}. What is the range?', max(v) - min(v)) for v in [[g.ri(5, 60) for _ in range(5)] for _ in range(16)]]
    return [('biology', 'Biology: cells, life processes and ecosystems', BIO), ('chemistry', 'Chemistry: matter, elements and reactions', CHE), ('physics', 'Physics: forces, energy, electricity and waves', PHY), ('earth', 'Earth and space', EAR), ('enquiry', 'Thinking and working scientifically', ENQ)]

if __name__ == '__main__':
    for st in (7, 8, 9): build(st, 'science', f'sc{st}', units(st))
