"""IGCSE Physics (0625/4PH1), Chemistry (0620/4CH1), Biology (0610/4BI1). Computed answers, original items."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from igc_common import *
import subj_science_ls as SL

# ================= PHYSICS =================
PDEF = [('scalar', 'a quantity with magnitude only'), ('vector', 'a quantity with magnitude and direction'), ('acceleration', 'the rate of change of velocity'), ('momentum', 'mass × velocity'), ('impulse', 'force × time, equal to change in momentum'),
 ('work done', 'force × distance moved in the direction of the force'), ('power', 'the rate of doing work or transferring energy'), ('efficiency', 'useful energy output ÷ total energy input'), ('specific heat capacity', 'energy needed to raise 1 kg of a substance by 1 °C'),
 ('latent heat', 'energy needed to change state without a change in temperature'), ('longitudinal wave', 'vibrations parallel to the direction of travel'), ('transverse wave', 'vibrations perpendicular to the direction of travel'), ('critical angle', 'the angle of incidence giving an angle of refraction of 90°'),
 ('total internal reflection', 'all light reflected inside a denser medium'), ('electromotive force (e.m.f.)', 'energy given per unit charge by a source'), ('potential difference', 'energy transferred per unit charge between two points'), ('half-life', 'time for half the unstable nuclei in a sample to decay'),
 ('isotopes', 'atoms with the same number of protons but different numbers of neutrons'), ('alpha particle', 'a helium nucleus: 2 protons and 2 neutrons'), ('beta particle', 'a fast-moving electron from the nucleus'), ('gamma radiation', 'high-energy electromagnetic waves from the nucleus'),
 ('electromagnetic induction', 'an e.m.f. induced when a conductor cuts magnetic field lines'), ('redshift', 'increase in wavelength of light from galaxies moving away'), ('light-year', 'the distance light travels in one year')]
PEXT = {'momentum', 'impulse', 'critical angle', 'redshift'}
EMS = ['radio waves', 'microwaves', 'infrared', 'visible light', 'ultraviolet', 'X-rays', 'gamma rays']
EMUSE = [('radio waves', 'TV and radio broadcasting'), ('microwaves', 'satellite communication and cooking'), ('infrared', 'remote controls and thermal imaging'), ('visible light', 'optical fibres and photography'), ('ultraviolet', 'detecting fake banknotes and sterilising water'), ('X-rays', 'medical imaging of bones'), ('gamma rays', 'sterilising equipment and treating cancer')]
PTF = [('Sound cannot travel through a vacuum.', 'Sound travels fastest in a vacuum.'), ('All electromagnetic waves travel at the same speed in a vacuum.', 'Radio waves travel faster than light in a vacuum.'), ('A moving charge in a magnetic field can experience a force.', 'Magnets never affect moving charges.'),
 ('Alpha particles are the most ionising.', 'Gamma rays are the most ionising.'), ('Gamma rays are the most penetrating.', 'Alpha particles pass through thick lead.'), ('Thermal energy flows from hotter to colder objects.', 'Heat flows from cold to hot by itself.'),
 ('Evaporation causes cooling.', 'Evaporation always warms a liquid.'), ('In a series circuit the current is the same everywhere.', 'In a series circuit the current is different in each component.'), ('A step-up transformer has more turns on the secondary coil.', 'A step-up transformer has fewer secondary turns.'),
 ('The Sun is a main-sequence star.', 'The Sun is a black hole.'), ('Objects in orbit are accelerating towards the centre.', 'Objects in a circular orbit have no acceleration.')]

def p_calc(g, k):
    out = []
    for i in range(k):
        f = i % 16
        if f == 0: u, a, t = g.ri(0, 10), g.ri(1, 5), g.ri(2, 8); out.append(N(f'A car accelerates from {u} m/s at {a} m/s² for {t} s. What is its final speed (m/s)?', u + a * t, unit='m/s'))
        elif f == 1: m, a = g.ri(2, 60), g.ri(1, 9); out.append(N(f'A resultant force acts on a {m} kg mass giving an acceleration of {a} m/s². What is the force (N)?', m * a, unit='N', explain='F = ma'))
        elif f == 2: m, v = g.ri(1, 20), g.ri(2, 15); out.append(N(f'Find the kinetic energy of a {m} kg object moving at {v} m/s (J).', num(0.5 * m * v * v), unit='J', explain='Eₖ = ½mv²'))
        elif f == 3: m, h = g.ri(1, 50), g.ri(2, 30); out.append(N(f'A {m} kg mass is lifted {h} m. Find the gain in gravitational potential energy (J). (g = 10 N/kg)', m * 10 * h, unit='J'))
        elif f == 4: F, d = g.ri(5, 200), g.ri(2, 20); out.append(N(f'A force of {F} N moves an object {d} m. Find the work done (J).', F * d, unit='J'))
        elif f == 5: E, t = g.ri(2, 50) * 100, g.ri(2, 20); out.append(N(f'A motor transfers {E} J in {t} s. Find its power (W).', num(E / t, 2), unit='W'))
        elif f == 6: tot, use = g.ri(200, 1000), None; use = g.ri(50, tot - 10); out.append(N(f'A machine uses {tot} J and gives {use} J of useful energy. Find its efficiency (%), to 1 d.p.', round(use / tot * 100, 1), tol=0.1, unit='%'))
        elif f == 7: m, c, dT = g.ri(1, 5), g.pick([4200, 900, 390, 2100]), g.ri(5, 40); out.append(N(f'How much energy is needed to raise the temperature of {m} kg of a substance (c = {c} J/kg °C) by {dT} °C (J)?', m * c * dT, unit='J', explain='E = mcΔT'))
        elif f == 8: fr, lam = g.ri(2, 500), g.pick([0.5, 1, 2, 4, 5]); out.append(N(f'A wave has frequency {fr} Hz and wavelength {lam} m. Find its speed (m/s).', num(fr * lam), unit='m/s'))
        elif f == 9: I, R_ = g.ri(1, 10), g.ri(2, 50); out.append(N(f'Find the potential difference across a {R_} Ω resistor carrying {I} A (V).', I * R_, unit='V'))
        elif f == 10: V, I = g.ri(3, 240), g.ri(1, 10); out.append(N(f'Find the power of a device using {I} A from a {V} V supply (W).', V * I, unit='W', explain='P = IV'))
        elif f == 11: r1, r2 = g.ri(2, 30), g.ri(2, 30); out.append(N(f'Two resistors of {r1} Ω and {r2} Ω are in series. Find the total resistance (Ω).', r1 + r2, unit='Ω'))
        elif f == 12: Np, Ns, Vp = g.ri(100, 1000), g.ri(10, 500), g.pick([12, 24, 120, 230, 240]); out.append(N(f'A transformer has {Np} primary turns and {Ns} secondary turns. The primary voltage is {Vp} V. Find the secondary voltage (V), to 1 d.p.', round(Vp * Ns / Np, 1), tol=0.1, unit='V'))
        elif f == 13: hl, n = g.ri(2, 30), g.ri(1, 4); a0 = g.pick([800, 1600, 3200, 6400]); out.append(N(f'A sample has an activity of {a0} Bq and a half-life of {hl} days. What is its activity after {hl * n} days (Bq)?', a0 // 2 ** n, unit='Bq'))
        elif f == 14: F, A = g.ri(10, 900), g.pick([0.1, 0.2, 0.5, 2, 4]); out.append(N(f'A force of {F} N acts on an area of {A} m². Find the pressure (Pa).', num(F / A, 2), unit='Pa'))
        else: rho, h = g.pick([1000, 1030, 800]), g.ri(1, 20); out.append(N(f'Find the pressure due to a liquid of density {rho} kg/m³ at a depth of {h} m (Pa). (g = 10 N/kg)', rho * 10 * h, unit='Pa', explain='Δp = ρgΔh'))
    return out

def p_ext(g, k):
    out = []
    for i in range(k):
        f = i % 5
        if f == 0: m, v = g.ri(1, 20), g.ri(2, 15); out.append(N(f'Find the momentum of a {m} kg object moving at {v} m/s (kg m/s).', m * v, unit='kg m/s'))
        elif f == 1: r1, r2 = g.pick([(6, 3), (4, 4), (12, 6), (10, 15), (20, 30), (6, 12)]); out.append(N(f'Two resistors of {r1} Ω and {r2} Ω are in parallel. Find the combined resistance (Ω).', num(r1 * r2 / (r1 + r2), 2), unit='Ω'))
        elif f == 2: p1, V1, V2 = g.ri(100, 300), g.ri(2, 10), g.ri(1, 9); out.append(N(f'A gas at {p1} kPa has volume {V1} m³. It is compressed at constant temperature to {V2} m³. Find the new pressure (kPa), to 1 d.p.', round(p1 * V1 / V2, 1), tol=0.1, unit='kPa'))
        elif f == 3: i_, r_ = g.pick([(30, 20), (40, 25), (50, 30), (60, 35), (45, 28)]); out.append(N(f'Light passes from air into glass. Angle of incidence {i_}°, angle of refraction {r_}°. Find the refractive index to 2 d.p.', round(math.sin(math.radians(i_)) / math.sin(math.radians(r_)), 2), tol=0.01))
        else: r, T = g.ri(1, 9) * 10 ** 6, g.ri(1, 30) * 3600; out.append(N(f'A satellite orbits at radius {r:,} m with period {T:,} s. Find its orbital speed (m/s), to 3 s.f.', float(f'{2 * math.pi * r / T:.3g}'), tol=1, unit='m/s', explain='v = 2πr/T'))
    return out

def p_em(g, k):
    out = [O('Order the electromagnetic spectrum from longest to shortest wavelength.', EMS)]
    for i in range(k):
        w, u = g.pick(EMUSE); out.append(g.mc(f'Which part of the electromagnetic spectrum is used for {u}?', w, EMS))
    for _ in range(k // 2):
        a, b = g.sample(EMS, 2); hi = a if EMS.index(a) > EMS.index(b) else b; out.append(g.mc(f'Which has the higher frequency: {a} or {b}?', hi, [a, b]))
    return out

def p_nuclear(g, k):
    out = []
    for _ in range(k):
        Z, A = g.ri(6, 92), None; A = 2 * Z + g.ri(0, 50)
        f = g.ri(0, 2)
        if f == 0: out.append(N(f'A nucleus has proton number {Z} and nucleon number {A}. How many neutrons does it have?', A - Z))
        elif f == 1: out.append(g.mc(f'A nucleus (A = {A}, Z = {Z}) emits an alpha particle. What are the new A and Z?', f'A = {A - 4}, Z = {Z - 2}', [f'A = {A}, Z = {Z + 1}', f'A = {A - 2}, Z = {Z - 4}', f'A = {A - 4}, Z = {Z + 2}']))
        else: out.append(g.mc(f'A nucleus (A = {A}, Z = {Z}) emits a beta particle. What are the new A and Z?', f'A = {A}, Z = {Z + 1}', [f'A = {A - 4}, Z = {Z - 2}', f'A = {A}, Z = {Z - 1}', f'A = {A - 1}, Z = {Z}']))
    return out

def physics_units():
    g = R(200010)
    D = [ext(x) if any(w in x.get('q', '') for w in PEXT) else x for x in defs(g, PDEF)]
    calc = p_calc(g, 160)
    def pick(keys): return [x for x in calc if any(kw in x['q'] for kw in keys)]
    MOT = pick(['accelerates', 'resultant force', 'kinetic energy', 'potential energy', 'work done', 'power (W)', 'efficiency', 'pressure (Pa)', 'depth']) + ext(p_ext(g, 10)[:2]) + SL.g_physcalc(g, 20, 9)[:12] + [x for x in D if any(w in x['q'] for w in ['scalar', 'vector', 'acceleration', 'momentum', 'impulse', 'work', 'power', 'efficiency'])]
    THE = pick(['raise the temperature']) + tfs(g, PTF[5:7]) + [x for x in D if any(w in x['q'] for w in ['specific heat', 'latent'])] + ext([N(f'A gas at {p} kPa has volume {v} m³. It is compressed at constant temperature to {v2} m³. Find the new pressure (kPa), to 1 d.p.', round(p * v / v2, 1), tol=0.1, unit='kPa') for p, v, v2 in [(g.ri(100, 300), g.ri(2, 10), g.ri(1, 9)) for _ in range(12)]])
    WAV = pick(['wavelength']) + p_em(g, 16) + ext([x for x in p_ext(g, 25) if 'refractive' in x['q']]) + [x for x in D if any(w in x['q'] for w in ['wave', 'critical', 'internal'])] + tfs(g, PTF[:2])
    ELE = pick(['potential difference', 'supply (W)', 'series. Find', 'transformer']) + ext([x for x in p_ext(g, 25) if 'parallel' in x['q']]) + SL.g_circuit(g, 10) + [x for x in D if any(w in x['q'] for w in ['e.m.f', 'potential difference', 'induction'])] + tfs(g, PTF[2:3] + PTF[7:9])
    NUC = pick(['activity']) + p_nuclear(g, 30) + [x for x in D if any(w in x['q'] for w in ['half-life', 'isotopes', 'alpha', 'beta', 'gamma'])] + tfs(g, PTF[3:5])
    SPA = SL.MS.g_space(SL.R(5), 20, 2) + ext([x for x in p_ext(g, 25) if 'orbit' in x['q']]) + [x for x in D if any(w in x['q'] for w in ['redshift', 'light-year'])] + tfs(g, PTF[9:])
    return [('motion', 'Motion, forces and energy', MOT), ('thermal', 'Thermal physics', THE), ('waves', 'Waves, light and sound', WAV), ('electricity', 'Electricity and magnetism', ELE), ('nuclear', 'Nuclear physics', NUC), ('space', 'Space physics', SPA)]

# ================= CHEMISTRY =================
AR = {'H': 1, 'C': 12, 'N': 14, 'O': 16, 'Na': 23, 'Mg': 24, 'Al': 27, 'S': 32, 'Cl': 35.5, 'K': 39, 'Ca': 40, 'Fe': 56, 'Cu': 64, 'Zn': 65}
FORM = [('H₂O', {'H': 2, 'O': 1}), ('CO₂', {'C': 1, 'O': 2}), ('NaCl', {'Na': 1, 'Cl': 1}), ('CH₄', {'C': 1, 'H': 4}), ('NH₃', {'N': 1, 'H': 3}), ('MgO', {'Mg': 1, 'O': 1}), ('CaCO₃', {'Ca': 1, 'C': 1, 'O': 3}), ('H₂SO₄', {'H': 2, 'S': 1, 'O': 4}),
 ('NaOH', {'Na': 1, 'O': 1, 'H': 1}), ('HCl', {'H': 1, 'Cl': 1}), ('CuSO₄', {'Cu': 1, 'S': 1, 'O': 4}), ('Fe₂O₃', {'Fe': 2, 'O': 3}), ('C₂H₆', {'C': 2, 'H': 6}), ('C₂H₅OH', {'C': 2, 'H': 6, 'O': 1}), ('Al₂O₃', {'Al': 2, 'O': 3}), ('KCl', {'K': 1, 'Cl': 1}), ('ZnO', {'Zn': 1, 'O': 1}), ('MgCl₂', {'Mg': 1, 'Cl': 2})]
def mr(c): return sum(AR[e] * n for e, n in c.items())
ALK = ['meth', 'eth', 'prop', 'but', 'pent', 'hex']
SUB = str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉')
def formula(c, h): return f'C{c if c > 1 else ""}H{h}'.translate(SUB)
CDEF = [('ionic bond', 'electrostatic attraction between oppositely charged ions'), ('covalent bond', 'a shared pair of electrons between atoms'), ('metallic bond', 'attraction between positive ions and delocalised electrons'), ('isotopes', 'atoms of the same element with different numbers of neutrons'),
 ('relative atomic mass', 'the average mass of an atom compared with 1/12 of carbon-12'), ('mole', 'the amount of substance containing 6.02 × 10²³ particles'), ('electrolysis', 'breaking down an ionic compound using electricity'), ('oxidation', 'gain of oxygen or loss of electrons'),
 ('reduction', 'loss of oxygen or gain of electrons'), ('exothermic', 'a reaction that releases thermal energy'), ('endothermic', 'a reaction that absorbs thermal energy'), ('activation energy', 'the minimum energy colliding particles need to react'), ('catalyst', 'a substance that speeds up a reaction and is unchanged at the end'),
 ('dynamic equilibrium', 'forward and reverse reactions happen at the same rate'), ('homologous series', 'compounds with the same general formula and functional group'), ('isomers', 'compounds with the same molecular formula but different structures'), ('cracking', 'breaking long-chain alkanes into shorter, more useful molecules'),
 ('polymer', 'a large molecule made from many monomers'), ('alloy', 'a mixture of a metal with other elements'), ('fractional distillation', 'separating liquids with different boiling points'), ('strong acid', 'an acid that fully ionises in water'), ('salt', 'a compound formed when the H⁺ of an acid is replaced by a metal ion')]
CEXT = {'mole', 'dynamic equilibrium', 'isomers', 'strong acid', 'relative atomic mass', 'metallic bond'}
IONT = [('Cu²⁺', 'light blue precipitate with sodium hydroxide'), ('Fe²⁺', 'green precipitate with sodium hydroxide'), ('Fe³⁺', 'red-brown precipitate with sodium hydroxide'), ('Cl⁻', 'white precipitate with acidified silver nitrate'),
 ('SO₄²⁻', 'white precipitate with acidified barium nitrate'), ('CO₃²⁻', 'effervescence with dilute acid; gas turns limewater milky'), ('NH₄⁺', 'ammonia gas (turns damp red litmus blue) when warmed with NaOH'), ('Li⁺ (flame test)', 'red flame'), ('Na⁺ (flame test)', 'yellow flame'), ('K⁺ (flame test)', 'lilac flame')]
GROUPS = [('group I (alkali metals)', 'react vigorously with water to form alkaline solutions'), ('group VII (halogens)', 'diatomic non-metals that become less reactive down the group'), ('group VIII / 0 (noble gases)', 'unreactive because they have full outer shells'), ('transition elements', 'form coloured compounds and act as catalysts')]
FUNC = [('alkanes', 'C–C single bonds only (saturated)'), ('alkenes', 'a C=C double bond (unsaturated)'), ('alcohols', 'the –OH functional group'), ('carboxylic acids', 'the –COOH functional group'), ('esters', 'the –COO– link, formed from an acid and an alcohol')]
CTF = [('Bromine water turns colourless with alkenes.', 'Bromine water turns colourless with alkanes.'), ('Increasing temperature increases the rate of reaction.', 'Raising temperature always slows reactions.'), ('Metals conduct electricity because of delocalised electrons.', 'Metals conduct because of free protons.'),
 ('Ionic compounds conduct when molten or dissolved.', 'Solid ionic compounds conduct electricity well.'), ('In electrolysis, cations move to the cathode.', 'Cations move to the anode.'), ('Rusting needs both water and oxygen.', 'Iron rusts in dry air without water.'), ('Carbon dioxide and methane are greenhouse gases.', 'Nitrogen is the main greenhouse gas.'),
 ('A more reactive metal displaces a less reactive one from its salt.', 'Copper displaces magnesium from magnesium sulfate.'), ('The pH of a neutral solution is 7.', 'Neutral solutions have pH 1.')]

def c_mr(g, k):
    out = []
    for i in range(k):
        f, c = g.pick(FORM); m = num(mr(c))
        out.append(N(f'Calculate the relative formula mass (Mr) of {f}. (Ar: ' + ', '.join(f'{e} = {num(AR[e])}' for e in c) + ')', m))
    return out
def c_mole(g, k):
    out = []
    for i in range(k):
        f, c = g.pick(FORM); m = mr(c); n = g.pick([0.1, 0.2, 0.25, 0.5, 1, 2, 3])
        if i % 3 == 0: out.append(N(f'How many moles are in {num(m * n, 2)} g of {f}? (Mr = {num(m)})', n))
        elif i % 3 == 1: out.append(N(f'What is the mass of {n} mol of {f}? (Mr = {num(m)}) (g)', num(m * n, 2), unit='g'))
        else: v = g.pick([24, 48, 12, 6, 2.4]); out.append(N(f'What volume does {num(v / 24, 2)} mol of a gas occupy at room temperature and pressure (dm³)? (1 mol = 24 dm³)', v, unit='dm³'))
    return out
def c_struct(g, k):
    out = []
    for _ in range(k):
        Z = g.ri(1, 20); A = Z * 2 + g.ri(0, 4); shells = []
        n = Z
        for cap in (2, 8, 8, 2):
            shells.append(min(n, cap)); n -= min(n, cap)
            if n <= 0: break
        conf = '.'.join(map(str, [s for s in shells if s]))
        f = g.ri(0, 2)
        if f == 0: out.append(g.mc(f'What is the electronic configuration of an atom with atomic number {Z}?', conf, [conf.replace('8', '7', 1) if '8' in conf else conf + '.1', '.'.join(map(str, [Z])), '2.' + str(max(1, Z - 2))]))
        elif f == 1: out.append(N(f'An atom has mass number {A} and atomic number {Z}. How many neutrons does it have?', A - Z))
        else: out.append(N(f'How many electrons are in the outer shell of an atom with atomic number {Z}?', shells[-1] if shells[-1] else shells[-2]))
    return out
def c_organic(g, k):
    out = []
    for i in range(k):
        n = g.ri(1, 6); name = ALK[n - 1]
        if i % 3 == 0: out.append(g.mc(f'What is the formula of {name}ane?', formula(n, 2 * n + 2), [formula(n, 2 * n), formula(n, 2 * n - 2) if n > 1 else 'CH₂', formula(n + 1, 2 * n + 2)]))
        elif i % 3 == 1 and n >= 2: out.append(g.mc(f'What is the formula of {name}ene?', formula(n, 2 * n), [formula(n, 2 * n + 2), formula(n, 2 * n - 2), formula(n - 1, 2 * n)]))
        else: out.append(g.mc(f'Name the alkane with formula {formula(n, 2 * n + 2)}.', name + 'ane', [x + 'ane' for x in ALK] + [name + 'ene']))
    out += [g.mc(f'Which homologous series contains {d}?', s, [x[0] for x in FUNC]) for s, d in FUNC]
    return out

def chemistry_units():
    g = R(200020)
    D = [ext(x) if any(w in x.get('q', '') for w in CEXT) else x for x in defs(g, CDEF)]
    dsel = lambda ws: [x for x in D if any(w in x['q'] for w in ws)]
    ATM = c_struct(g, 40) + SL.g_elem(SL.R(7), 24) + dsel(['ionic', 'covalent', 'metallic', 'isotopes', 'relative atomic']) + tfs(g, CTF[2:4])
    STO = c_mr(g, 36) + ext(c_mole(g, 36)) + dsel(['mole']) + SL.g_wordeq(SL.R(8), 10)
    ELC = dsel(['electrolysis', 'oxidation', 'reduction']) + tfs(g, CTF[4:5]) + [g.mc(f'In the electrolysis of molten {s}, what forms at the cathode?', m, ['lead', 'sodium', 'zinc', 'aluminium', 'chlorine', 'bromine', 'oxygen']) for s, m in [('lead(II) bromide', 'lead'), ('sodium chloride', 'sodium'), ('zinc chloride', 'zinc'), ('aluminium oxide', 'aluminium')]] + \
          [g.mc(f'In the electrolysis of molten {s}, what forms at the anode?', m, ['lead', 'sodium', 'chlorine', 'bromine', 'oxygen', 'hydrogen']) for s, m in [('lead(II) bromide', 'bromine'), ('sodium chloride', 'chlorine'), ('zinc chloride', 'chlorine'), ('aluminium oxide', 'oxygen')]]
    ENR = dsel(['exothermic', 'endothermic', 'activation', 'catalyst', 'equilibrium']) + tfs(g, CTF[1:2]) + [N(f'Bonds broken need {a} kJ and bonds formed release {b} kJ. What is the energy change (kJ)? (negative = exothermic)', a - b) for a, b in [(g.ri(500, 2000), g.ri(500, 2000)) for _ in range(20)]] + \
          [N(f'{v} cm³ of gas was collected in {t} s. What was the mean rate (cm³/s), to 1 d.p.?', round(v / t, 1), tol=0.05) for v, t in [(g.ri(20, 120), g.ri(10, 120)) for _ in range(16)]]
    ACI = SL.g_ph(SL.R(9), 20) + dsel(['strong acid', 'salt']) + [g.mc(f'What is a positive test for {i}?', t, [x[1] for x in IONT]) for i, t in IONT] + [g.mc(f'Which ion gives: {t}?', i, [x[0] for x in IONT]) for i, t in IONT] + tfs(g, CTF[8:])
    PER = [g.mc(f'Which part of the periodic table has elements that {d}?', p, [x[0] for x in GROUPS]) for p, d in GROUPS] + SL.g_reactivity(SL.R(10), 12) + dsel(['alloy']) + tfs(g, CTF[5:6] + CTF[7:8])
    ORG = c_organic(g, 36) + dsel(['homologous', 'isomers', 'cracking', 'polymer', 'fractional']) + tfs(g, CTF[0:1] + CTF[6:7])
    return [('atoms', 'Atoms, elements, bonding', ATM), ('stoich', 'Stoichiometry and the mole', STO), ('electro', 'Electrochemistry', ELC), ('energy', 'Energetics, rates and equilibrium', ENR), ('acids', 'Acids, bases, salts and analysis', ACI), ('periodic', 'The periodic table and metals', PER), ('organic', 'Organic chemistry', ORG)]

# ================= BIOLOGY =================
BDEF = [('nutrition', 'taking in materials for energy, growth and development'), ('excretion', 'removal of waste products of metabolism'), ('homeostasis', 'maintaining a constant internal environment'), ('osmosis', 'net movement of water through a partially permeable membrane from dilute to concentrated solution'),
 ('active transport', 'movement against a concentration gradient using energy from respiration'), ('enzyme', 'a protein that acts as a biological catalyst'), ('denatured', 'when an enzyme’s active site changes shape and no longer fits its substrate'), ('photosynthesis', 'making carbohydrates from raw materials using light energy'),
 ('limiting factor', 'something present in short supply that limits the rate of a process'), ('transpiration', 'loss of water vapour from leaves'), ('translocation', 'movement of sucrose and amino acids in the phloem'), ('antibody', 'a protein that binds to a specific antigen'),
 ('pathogen', 'a disease-causing organism'), ('vaccination', 'giving weakened pathogens or antigens to trigger active immunity'), ('gene', 'a length of DNA that codes for a protein'), ('allele', 'an alternative form of a gene'), ('dominant', 'an allele expressed when present'),
 ('recessive', 'an allele only expressed when two copies are present'), ('homozygous', 'having two identical alleles of a gene'), ('heterozygous', 'having two different alleles of a gene'), ('genotype', 'the alleles an organism has'), ('phenotype', 'the observable features of an organism'),
 ('mitosis', 'cell division producing genetically identical cells'), ('meiosis', 'reduction division producing gametes with half the chromosome number'), ('natural selection', 'better-adapted individuals survive and pass on their alleles'), ('ecosystem', 'a community and its environment interacting'),
 ('trophic level', 'the position of an organism in a food chain'), ('eutrophication', 'excess nutrients in water causing algal growth and oxygen loss'), ('genetic modification', 'changing an organism’s genetic material by adding genes'), ('auxin', 'a plant hormone controlling growth towards light')]
BEXT = {'active transport', 'translocation', 'meiosis', 'auxin', 'limiting factor'}
CHAR = ['movement', 'respiration', 'sensitivity', 'growth', 'reproduction', 'excretion', 'nutrition']
ORGB = [('xylem', 'transports water and mineral ions'), ('phloem', 'transports sucrose and amino acids'), ('guard cells', 'open and close stomata'), ('villi', 'increase surface area for absorption in the small intestine'), ('alveoli', 'site of gas exchange in the lungs'),
 ('red blood cells', 'carry oxygen using haemoglobin'), ('white blood cells (phagocytes)', 'engulf pathogens'), ('lymphocytes', 'produce antibodies'), ('platelets', 'help blood clot'), ('pancreas', 'produces insulin and digestive enzymes'), ('liver', 'makes bile and breaks down excess amino acids'),
 ('kidney', 'filters blood and produces urine'), ('retina', 'contains light-sensitive cells'), ('iris', 'controls the amount of light entering the eye'), ('synapse', 'a junction between two neurones'), ('testis', 'produces sperm and testosterone'), ('ovary', 'produces eggs and oestrogen')]
ENZ = [('amylase', 'starch', 'simple sugars (maltose)'), ('protease', 'proteins', 'amino acids'), ('lipase', 'fats and oils', 'fatty acids and glycerol')]
BTF = [('Enzymes work best at an optimum temperature.', 'Enzymes work faster at any temperature, however high.'), ('Plants respire all the time.', 'Plants only respire at night.'), ('Arteries carry blood away from the heart.', 'Veins carry blood away from the heart.'),
 ('Antibiotics kill bacteria but not viruses.', 'Antibiotics cure viral infections.'), ('Insulin lowers blood glucose concentration.', 'Insulin raises blood glucose.'), ('The left ventricle has a thicker wall than the right.', 'The right ventricle has the thickest wall.'),
 ('Stomata are mostly on the lower surface of leaves.', 'Leaves have no stomata.'), ('Asexual reproduction produces genetically identical offspring.', 'Asexual reproduction produces varied offspring.'), ('Deforestation can increase carbon dioxide in the atmosphere.', 'Deforestation reduces atmospheric carbon dioxide.')]

def b_cross(g, k):
    out = []
    for i in range(k):
        L = g.pick(['T', 'B', 'R', 'G']); l = L.lower(); p1, p2 = g.pick([(L + l, L + l), (L + l, l + l), (L + L, l + l), (L + L, L + l)])
        kids = [a + b for a in p1 for b in p2]; dom = sum(1 for x in kids if L in x)
        if i % 2: out.append(N(f'Two parents {p1} × {p2} are crossed ({L} dominant). What percentage of offspring are expected to show the dominant phenotype?', dom * 25, unit='%'))
        else:
            r = f'{dom}:{4 - dom}' if 0 < dom < 4 else ('all dominant' if dom == 4 else 'all recessive')
            out.append(g.mc(f'Cross {p1} × {p2} ({L} dominant to {l}). What is the expected ratio of dominant : recessive phenotypes?', r, ['3:1', '1:1', 'all dominant', 'all recessive', '1:3']))
    return out
def b_calc(g, k):
    out = []
    for i in range(k):
        f = i % 4
        if f == 0: m, a = g.pick([40, 100, 400, 1000]), g.ri(2, 30); out.append(N(f'An image is {a * m / 1000} mm long at ×{m}. What is the actual length in µm?', a, unit='µm', explain='actual = image ÷ magnification (1 mm = 1000 µm)'))
        elif f == 1: a, b = g.ri(10, 90), g.ri(10, 90); out.append(N(f'A potato cylinder changed from {a}.0 g to {b}.0 g in a solution. Calculate the percentage change in mass (to 1 d.p.).', round((b - a) / a * 100, 1), tol=0.05, unit='%'))
        elif f == 2: e = g.ri(1000, 50000); out.append(N(f'A trophic level has {e:,} kJ of energy. About 10% passes to the next level. How much energy reaches the next level (kJ)?', e // 10, unit='kJ'))
        else: b, t = g.ri(30, 120), g.pick([1, 2, 5]); out.append(N(f'A student counts {b * t} breaths in {t} minute(s). What is the breathing rate (breaths per minute)?', b))
    return out

def biology_units():
    g = R(200030)
    D = [ext(x) if any(w in x.get('q', '') for w in BEXT) else x for x in defs(g, BDEF)]
    dsel = lambda ws: [x for x in D if any(w in x['q'] for w in ws)]
    CEL = SL.g_cells(SL.R(11), 24) + dsel(['nutrition', 'excretion', 'osmosis', 'active transport']) + [g.mc('Which is a characteristic of living organisms?', c, ['burning', 'melting', 'rusting', 'evaporating']) for c in CHAR] + [N(f'An image is {a * m / 1000} mm long at ×{m}. Actual length in µm?', a, unit='µm') for a, m in [(g.ri(2, 30), g.pick([100, 400, 1000])) for _ in range(30)]]
    MOL = dsel(['enzyme', 'denatured']) + [g.mc(f'Which enzyme breaks down {s}?', e, [x[0] for x in ENZ]) for e, s, p in ENZ] + [g.mc(f'What does {e} break {s} down into?', p, [x[2] for x in ENZ]) for e, s, p in ENZ] + \
          [g.mc(f'Which test shows the presence of {t}?', r, ['iodine (blue-black)', 'Benedict’s (brick-red when heated)', 'biuret (purple)', 'ethanol emulsion (cloudy white)']) for t, r in [('starch', 'iodine (blue-black)'), ('reducing sugars', 'Benedict’s (brick-red when heated)'), ('protein', 'biuret (purple)'), ('fats', 'ethanol emulsion (cloudy white)')]] + tfs(g, BTF[0:1])
    PLA = dsel(['photosynthesis', 'limiting', 'transpiration', 'translocation', 'auxin']) + SL.g_equations(SL.R(12), 14) + tfs(g, BTF[6:7] + BTF[1:2])
    HUM = [g.mc(f'What is the function of the {o}?', f, [x[1] for x in ORGB]) for o, f in ORGB] + [g.mc(f'Which structure {f}?', o, [x[0] for x in ORGB]) for o, f in ORGB] + dsel(['homeostasis']) + tfs(g, BTF[2:3] + BTF[4:6]) + b_calc(g, 70)
    DIS = dsel(['antibody', 'pathogen', 'vaccination']) + tfs(g, BTF[3:4]) + SL.MS.g_micro(SL.R(13), 8)
    GEN = b_cross(g, 40) + dsel(['gene', 'allele', 'dominant', 'recessive', 'zygous', 'genotype', 'phenotype', 'mitosis', 'meiosis', 'natural selection', 'genetic modification']) + tfs(g, BTF[7:8])
    ENV = dsel(['ecosystem', 'trophic', 'eutrophication']) + SL.MS.g_chains(SL.R(14), 7) + tfs(g, BTF[8:]) + [x for x in b_calc(g, 40) if 'trophic' in x['q']]
    return [('cells', 'Organisms and cells', CEL), ('molecules', 'Biological molecules and enzymes', MOL), ('plants', 'Plant nutrition and transport', PLA), ('human', 'Human physiology', HUM), ('disease', 'Disease and immunity', DIS), ('genetics', 'Reproduction, inheritance and evolution', GEN), ('environment', 'Organisms and their environment', ENV)]

if __name__ == '__main__':
    build(10, 'physics', 'ip', physics_units())
    build(10, 'chemistry', 'ic', chemistry_units())
    build(10, 'biology', 'ib', biology_units())
