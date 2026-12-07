"""AS & A Level Physics (9702 / IAL), Chemistry (9701 / IAL) and Biology (9700 / IAL). Computed answers, original items."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from al_common import *

def NS(q, v, unit=None, explain=None, rel=0.01):
    v = v if isinstance(v, int) or v == int(v) else sf(v, 4)
    return N(q, v, tol=max(abs(v) * rel, 1e-12), unit=unit, explain=explain)
def E_(x):
    """Scientific notation with 3 s.f., e.g. 3.42 × 10⁻¹⁹."""
    if x == 0: return '0'
    e = int(math.floor(math.log10(abs(x)))); m = round(x / 10 ** e, 2)
    if abs(m) >= 10: m, e = round(m / 10, 2), e + 1
    sup = str(e).translate(str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹'))
    return f'{num(m)} × 10{sup}' if e not in (0,) else f'{num(m)}'
h, c, e_, me, NA, k_B, G, R_ = 6.63e-34, 3.00e8, 1.60e-19, 9.11e-31, 6.02e23, 1.38e-23, 6.67e-11, 8.31

# ================= PHYSICS =================
def units_q(g):
    f = g.ri(0, 3)
    if f == 0: v = g.ri(1, 999); return N(f'Convert {v} mm to metres.', v / 1000, tol=1e-9, unit='m')
    if f == 1: v = g.ri(10, 200); return NS(f'Convert {v} km h⁻¹ to m s⁻¹, to 3 s.f.', sf(v / 3.6), 'm s⁻¹')
    if f == 2: v, p = g.ri(1, 999), g.pick([('μ', 1e-6), ('n', 1e-9), ('m', 1e-3), ('k', 1e3), ('M', 1e6)]); return g.mc(f'What is {v} {p[0]}m in metres?', E_(v * p[1]), [E_(v * p[1] * 10 ** k) for k in (-3, 3, -1, 1, 6)])
    a, b = g.ri(10, 90), g.ri(1, 9); return NS(f'A length is measured as {a}.0 ± 0.{b} cm. Find the percentage uncertainty.', b / 10 / a * 100, '%')
def ph_kin(g):
    f = g.ri(0, 5)
    if f == 0: u, a, t = g.ri(0, 20), round(g.ri(5, 50) / 10, 1), g.ri(2, 12); return NS(f'An object has initial velocity {u} m s⁻¹ and acceleration {a} m s⁻². Find its displacement after {t} s.', u * t + 0.5 * a * t * t, 'm')
    if f == 1: v, th = g.ri(10, 40), g.pick([20, 30, 40, 50, 60]); return NS(f'A ball is thrown at {v} m s⁻¹ at {th}° above the horizontal. Find the horizontal component of velocity.', v * math.cos(math.radians(th)), 'm s⁻¹')
    if f == 2: h_ = g.ri(5, 80); return NS(f'A stone is dropped from rest from a height of {h_} m. Find the time to reach the ground (g = 9.81 m s⁻²).', math.sqrt(2 * h_ / 9.81), 's')
    if f == 3: m, v = round(g.ri(1, 50) / 10, 1), g.ri(2, 30); return NS(f'Find the momentum of a {m} kg mass moving at {v} m s⁻¹.', m * v, 'kg m s⁻¹')
    if f == 4:
        m1, m2, u1 = g.ri(1, 6), g.ri(1, 6), g.ri(2, 12)
        return NS(f'A {m1} kg trolley moving at {u1} m s⁻¹ hits a stationary {m2} kg trolley and they stick together. Find their common velocity.', m1 * u1 / (m1 + m2), 'm s⁻¹', 'conservation of momentum')
    F, t = g.ri(10, 500), round(g.ri(1, 50) / 100, 2); return NS(f'A force of {F} N acts for {t} s. Find the impulse.', F * t, 'N s')
def ph_force(g):
    f = g.ri(0, 4)
    if f == 0: m, a = g.ri(1, 2000), round(g.ri(1, 50) / 10, 1); return NS(f'Find the resultant force needed to give a {m} kg mass an acceleration of {a} m s⁻².', m * a, 'N')
    if f == 1: F, d, th = g.ri(10, 300), g.ri(1, 20), g.pick([0, 30, 45, 60]); return NS(f'A force of {F} N moves an object {d} m at {th}° to the direction of the force. Find the work done.', F * d * math.cos(math.radians(th)) if th != 90 else 0, 'J')
    if f == 2: W, t = g.ri(100, 50000), g.ri(2, 120); return NS(f'{W} J of work is done in {t} s. Find the power.', W / t, 'W')
    if f == 3: F, d = g.ri(5, 200), round(g.ri(5, 200) / 100, 2); return NS(f'A force of {F} N acts at a perpendicular distance of {d} m from a pivot. Find the moment.', F * d, 'N m')
    rho, V = g.pick([1000, 1030, 800]), round(g.ri(1, 50) / 1000, 3); return NS(f'An object of volume {V} m³ is fully submerged in a liquid of density {rho} kg m⁻³. Find the upthrust (g = 9.81).', rho * V * 9.81, 'N')
def ph_mat(g):
    f = g.ri(0, 3)
    if f == 0: m, V = round(g.ri(1, 100) / 10, 1), round(g.ri(1, 50) / 1000, 3); return NS(f'Find the density of a {m} kg object of volume {V} m³.', m / V, 'kg m⁻³')
    if f == 1: F, A = g.ri(10, 1000), g.ri(1, 50) * 1e-6; return NS(f'A wire of cross-sectional area {E_(A)} m² carries a tension of {F} N. Find the stress.', F / A, 'Pa')
    if f == 2: x, L = g.ri(1, 9) * 1e-3, round(g.ri(5, 30) / 10, 1); return NS(f'A wire of length {L} m extends by {E_(x)} m. Find the strain.', x / L)
    k, x = g.ri(10, 500), round(g.ri(1, 20) / 100, 2); return NS(f'A spring of stiffness {k} N m⁻¹ is extended by {x} m. Find the elastic potential energy stored.', 0.5 * k * x * x, 'J')
def ph_wave(g):
    f = g.ri(0, 4)
    if f == 0: fr, lam = g.ri(50, 5000), round(g.ri(5, 500) / 100, 2); return NS(f'A wave has frequency {fr} Hz and wavelength {lam} m. Find its speed.', fr * lam, 'm s⁻¹')
    if f == 1: T = round(g.ri(1, 100) / 1000, 3); return NS(f'A wave has a period of {T} s. Find its frequency.', 1 / T, 'Hz')
    if f == 2:
        lam, a, D = g.ri(400, 700) * 1e-9, g.ri(1, 9) * 1e-4, round(g.ri(10, 40) / 10, 1)
        return NS(f'In a double-slit experiment, λ = {num(lam * 1e9)} nm, slit separation {E_(a)} m and screen distance {D} m. Find the fringe spacing (m).', lam * D / a, 'm', 'x = λD/a')
    if f == 3:
        d, n, lam = 1 / (g.pick([300, 400, 500, 600]) * 1000), g.ri(1, 2), g.ri(400, 650) * 1e-9
        lines = round(1 / d / 1000); s_ = n * lam / d
        if s_ >= 1: n = 1; s_ = lam / d
        return NS(f'A grating has {lines} lines per mm. Light of wavelength {num(lam * 1e9)} nm is used. Find the angle of the order-{n} maximum (°).', math.degrees(math.asin(s_)), '°', 'd sin θ = nλ')
    I0, th = g.ri(10, 100), g.pick([30, 45, 60]); return NS(f'Polarised light of intensity {I0} W m⁻² passes through a polariser at {th}° to its plane. Find the transmitted intensity (Malus’s law).', I0 * math.cos(math.radians(th)) ** 2, 'W m⁻²')
def ph_elec(g):
    f = g.ri(0, 5)
    if f == 0: I, t = round(g.ri(1, 50) / 10, 1), g.ri(5, 600); return NS(f'A current of {I} A flows for {t} s. Find the charge passed.', I * t, 'C')
    if f == 1: V, I = g.ri(2, 240), round(g.ri(1, 50) / 10, 1); return NS(f'A {V} V supply drives {I} A through a resistor. Find the resistance.', V / I, 'Ω')
    if f == 2: rho, L, d = g.pick([1.7e-8, 4.9e-7, 1.1e-6]), round(g.ri(5, 50) / 10, 1), g.ri(2, 10) * 1e-4; return NS(f'A wire of resistivity {E_(rho)} Ω m, length {L} m and diameter {E_(d)} m. Find its resistance.', rho * L / (math.pi * d * d / 4), 'Ω')
    if f == 3: r1, r2 = g.ri(1, 50), g.ri(1, 50); return NS(f'Find the combined resistance of {r1} Ω and {r2} Ω in parallel.', 1 / (1 / r1 + 1 / r2), 'Ω')
    if f == 4: V, r1, r2 = g.ri(3, 24), g.ri(1, 20) * 100, g.ri(1, 20) * 100; return NS(f'A potential divider has {r1} Ω and {r2} Ω in series across {V} V. Find the p.d. across the {r2} Ω resistor.', V * r2 / (r1 + r2), 'V')
    E, r, R2 = g.ri(3, 24), round(g.ri(1, 30) / 10, 1), g.ri(2, 50); return NS(f'A cell of e.m.f. {E} V and internal resistance {r} Ω is connected to a {R2} Ω resistor. Find the current.', E / (R2 + r), 'A', 'I = E/(R + r)')
def ph_particle(g):
    f = g.ri(0, 2)
    if f == 0: A, Z = g.ri(20, 238), g.ri(8, 92); return N(f'A nucleus has nucleon number {A} and proton number {Z}. How many neutrons does it have?', A - Z)
    if f == 1: return qa(g, [('What is the quark composition of a proton?', 'uud'), ('What is the quark composition of a neutron?', 'udd'), ('What is the charge of an up quark?', '+2/3 e'), ('What is the charge of a down quark?', '−1/3 e'), ('Which particle is emitted in β⁻ decay with the electron?', 'an electron antineutrino'), ('Which particle is emitted in β⁺ decay with the positron?', 'an electron neutrino')])
    return TF('In β⁻ decay a down quark changes into an up quark.', True)
def ph_circ(g):
    f = g.ri(0, 2); m, r, v = round(g.ri(1, 50) / 10, 1), round(g.ri(2, 50) / 10, 1), g.ri(2, 30)
    if f == 0: return NS(f'A {m} kg mass moves in a circle of radius {r} m at {v} m s⁻¹. Find the centripetal force.', m * v * v / r, 'N')
    if f == 1: T = round(g.ri(5, 100) / 10, 1); return NS(f'An object completes one revolution every {T} s. Find its angular speed.', 2 * math.pi / T, 'rad s⁻¹')
    return NS(f'Find the centripetal acceleration of an object moving at {v} m s⁻¹ in a circle of radius {r} m.', v * v / r, 'm s⁻²')
def ph_grav(g):
    f = g.ri(0, 3); M_ = g.pick([5.97e24, 6.42e23, 7.35e22, 1.90e27]); r = g.ri(2, 50) * 1e6
    if f == 0: return NS(f'Find the gravitational field strength at {E_(r)} m from the centre of a planet of mass {E_(M_)} kg (G = 6.67 × 10⁻¹¹).', G * M_ / r ** 2, 'N kg⁻¹')
    if f == 1: return NS(f'Find the gravitational potential at {E_(r)} m from a planet of mass {E_(M_)} kg (J kg⁻¹).', -G * M_ / r, 'J kg⁻¹')
    if f == 2: return NS(f'Find the orbital speed of a satellite at radius {E_(r)} m around a planet of mass {E_(M_)} kg.', math.sqrt(G * M_ / r), 'm s⁻¹')
    m1, m2, d = g.ri(10, 900), g.ri(10, 900), g.ri(1, 20); return NS(f'Find the gravitational force between masses of {m1} kg and {m2} kg that are {d} m apart.', G * m1 * m2 / d ** 2, 'N')
def ph_therm(g):
    f = g.ri(0, 4)
    if f == 0: m, c_, dT = round(g.ri(1, 50) / 10, 1), g.pick([4200, 900, 390, 2100]), g.ri(2, 60); return NS(f'Find the energy needed to raise {m} kg of a substance with specific heat capacity {c_} J kg⁻¹ K⁻¹ by {dT} K.', m * c_ * dT, 'J')
    if f == 1: m, L = round(g.ri(1, 30) / 10, 1), g.pick([3.34e5, 2.26e6]); return NS(f'Find the energy needed to change the state of {m} kg of water (latent heat {E_(L)} J kg⁻¹).', m * L, 'J')
    if f == 2: p, V, T = g.ri(80, 300) * 1000, round(g.ri(1, 50) / 1000, 3), g.ri(250, 400); return NS(f'An ideal gas has pressure {p} Pa, volume {V} m³ and temperature {T} K. Find the number of moles (R = 8.31).', p * V / (R_ * T), 'mol')
    if f == 3: T = g.ri(200, 1000); return NS(f'Find the mean kinetic energy of a gas molecule at {T} K (k = 1.38 × 10⁻²³ J K⁻¹).', 1.5 * k_B * T, 'J')
    Tc = g.ri(-50, 300); return N(f'Convert {Tc} °C to kelvin.', Tc + 273, tol=0.2, unit='K')
def ph_osc(g):
    f = g.ri(0, 3); A, fr = round(g.ri(1, 50) / 100, 2), round(g.ri(5, 100) / 10, 1); w = 2 * math.pi * fr
    if f == 0: return NS(f'A body oscillates with SHM, amplitude {A} m and frequency {fr} Hz. Find its maximum speed.', w * A, 'm s⁻¹')
    if f == 1: return NS(f'A body oscillates with SHM, amplitude {A} m and frequency {fr} Hz. Find its maximum acceleration.', w * w * A, 'm s⁻²')
    if f == 2: L = round(g.ri(2, 30) / 10, 1); return NS(f'Find the period of a simple pendulum of length {L} m (g = 9.81).', 2 * math.pi * math.sqrt(L / 9.81), 's')
    m, k = round(g.ri(1, 30) / 10, 1), g.ri(10, 400); return NS(f'Find the period of a {m} kg mass on a spring of stiffness {k} N m⁻¹.', 2 * math.pi * math.sqrt(m / k), 's')
def ph_fields(g):
    f = g.ri(0, 5)
    if f == 0: V, d = g.ri(100, 5000), round(g.ri(1, 50) / 1000, 3); return NS(f'Two parallel plates {d} m apart have a p.d. of {V} V. Find the electric field strength.', V / d, 'V m⁻¹')
    if f == 1: Q, r = g.ri(1, 50) * 1e-9, round(g.ri(1, 50) / 100, 2); return NS(f'Find the electric field strength {r} m from a point charge of {E_(Q)} C (1/4πε₀ = 8.99 × 10⁹).', 8.99e9 * Q / r ** 2, 'N C⁻¹')
    if f == 2: C, V = g.ri(1, 999) * 1e-6, g.ri(2, 50); return NS(f'A {num(C * 1e6)} μF capacitor is charged to {V} V. Find the energy stored.', 0.5 * C * V * V, 'J')
    if f == 3: R2, C = g.ri(1, 100) * 1000, g.ri(1, 100) * 1e-6; return NS(f'Find the time constant of a {num(R2 / 1000)} kΩ resistor with a {num(C * 1e6)} μF capacitor.', R2 * C, 's')
    if f == 4: B, I, L = round(g.ri(1, 50) / 100, 2), round(g.ri(1, 50) / 10, 1), round(g.ri(5, 50) / 100, 2); return NS(f'A wire of length {L} m carrying {I} A lies at right angles to a field of {B} T. Find the force on it.', B * I * L, 'N')
    B, v = round(g.ri(1, 50) / 100, 2), g.ri(1, 9) * 1e6; return NS(f'An electron moves at {E_(v)} m s⁻¹ perpendicular to a {B} T field. Find the radius of its path (m).', me * v / (e_ * B), 'm', 'r = mv/(Bq)')
def ph_mod(g):
    f = g.ri(0, 5)
    if f == 0: lam = g.ri(200, 700) * 1e-9; return NS(f'Find the energy of a photon of wavelength {num(lam * 1e9)} nm (h = 6.63 × 10⁻³⁴, c = 3.00 × 10⁸).', h * c / lam, 'J')
    if f == 1: v = g.ri(1, 9) * 1e6; return NS(f'Find the de Broglie wavelength of an electron moving at {E_(v)} m s⁻¹ (mₑ = 9.11 × 10⁻³¹ kg).', h / (me * v), 'm')
    if f == 2: T, t = g.ri(2, 30), None; n = g.ri(1, 5); return NS(f'A sample has a half-life of {T} days. What fraction remains after {n * T} days?', 0.5 ** n)
    if f == 3: T = g.ri(2, 5000); return NS(f'Find the decay constant for a half-life of {T} s.', math.log(2) / T, 's⁻¹')
    if f == 4: phi_, lam = round(g.ri(20, 50) / 10, 1), g.ri(150, 300) * 1e-9; return NS(f'Light of wavelength {num(lam * 1e9)} nm falls on a metal of work function {phi_} eV. Find the maximum kinetic energy of the photoelectrons (eV).', h * c / lam / e_ - phi_, 'eV')
    dm = round(g.ri(1, 50) / 1000, 3); return NS(f'A mass defect of {dm} u is converted to energy. Find the energy in MeV (1 u = 931.5 MeV).', dm * 931.5, 'MeV')
def ph_astro(g):
    f = g.ri(0, 2)
    if f == 0: T = g.ri(3000, 30000); return NS(f'A star has surface temperature {T} K. Find the peak wavelength (Wien: λT = 2.9 × 10⁻³ m K).', 2.9e-3 / T, 'm')
    if f == 1: d = g.ri(10, 900); return NS(f'A galaxy is {d} Mpc away. Find its recession speed (H₀ = 70 km s⁻¹ Mpc⁻¹), in km s⁻¹.', 70 * d, 'km s⁻¹')
    z = round(g.ri(1, 50) / 1000, 3); return NS(f'A galaxy has redshift z = {z}. Find its recession speed (km s⁻¹).', z * 3e5, 'km s⁻¹', 'v ≈ zc')
PH_AS = [('scalar', 'a quantity with magnitude only'), ('vector', 'a quantity with magnitude and direction'), ('systematic error', 'an error that shifts all readings by the same amount'), ('random error', 'scatter of readings about the true value'), ('precision', 'how close repeated readings are to each other'),
 ('accuracy', 'how close a reading is to the true value'), ('Newton’s first law', 'a body stays at rest or constant velocity unless a resultant force acts'), ('elastic collision', 'a collision in which kinetic energy is conserved'), ('Young modulus', 'stress divided by strain'), ('elastic limit', 'the point beyond which a material does not return to its original shape'),
 ('progressive wave', 'a wave that transfers energy'), ('stationary wave', 'a wave formed by superposition of two waves travelling in opposite directions'), ('coherent sources', 'sources with a constant phase difference'), ('diffraction', 'the spreading of a wave through a gap or around an obstacle'), ('e.m.f.', 'energy converted into electrical energy per unit charge'),
 ('Kirchhoff’s first law', 'the sum of currents into a junction equals the sum out'), ('Kirchhoff’s second law', 'the sum of e.m.f.s equals the sum of p.d.s around a loop'), ('hadron', 'a particle made of quarks'), ('lepton', 'a fundamental particle such as an electron or neutrino'), ('alpha particle', 'a helium nucleus')]
PH_A2 = [('centripetal force', 'the resultant force towards the centre of a circle'), ('gravitational potential', 'work done per unit mass bringing a mass from infinity'), ('geostationary orbit', 'an orbit with a 24-hour period above the equator'), ('internal energy', 'the sum of random kinetic and potential energies of molecules'), ('specific latent heat', 'energy to change the state of 1 kg without temperature change'),
 ('simple harmonic motion', 'acceleration proportional to displacement and towards the equilibrium position'), ('resonance', 'maximum amplitude when driving frequency equals natural frequency'), ('damping', 'loss of energy from an oscillating system'), ('capacitance', 'charge stored per unit p.d.'), ('magnetic flux density', 'force per unit current per unit length on a wire at right angles to the field'),
 ('Faraday’s law', 'induced e.m.f. equals the rate of change of flux linkage'), ('Lenz’s law', 'the induced current opposes the change producing it'), ('root-mean-square current', 'the steady current giving the same power as the alternating current'), ('photoelectric effect', 'emission of electrons from a metal when light shines on it'), ('work function', 'the minimum energy needed to remove an electron from a surface'),
 ('binding energy', 'energy needed to separate a nucleus into its nucleons'), ('half-life', 'time for half the nuclei in a sample to decay'), ('standard candle', 'an object of known luminosity'), ('Hubble’s law', 'recession speed is proportional to distance'), ('piezo-electric transducer', 'a crystal that produces ultrasound when a p.d. is applied')]
def physics_as():
    g = R(631001); T = defs2(g, PH_AS); t = lambda *w: [x for x in T if any(k in x.get('_k', x['q']) for k in w)]
    return [('measure', 'Physical quantities and measurement', t('scalar', 'vector', 'error', 'precision', 'accuracy') + gen(g, [units_q], 60)),
            ('kinematics', 'Kinematics and dynamics', gen(g, [ph_kin], 120) + t('Newton', 'collision')), ('forces', 'Forces, work, energy and power', gen(g, [ph_force], 100)),
            ('materials', 'Deformation of solids', gen(g, [ph_mat], 60) + t('Young', 'elastic limit')), ('waves', 'Waves and superposition', gen(g, [ph_wave], 100) + t('wave', 'coherent', 'diffraction')),
            ('electricity', 'Electricity and d.c. circuits', gen(g, [ph_elec], 120) + t('e.m.f', 'Kirchhoff')), ('particles', 'Particle physics', gen(g, [ph_particle], 40) + t('hadron', 'lepton', 'alpha'))]
def physics_a2():
    g = R(632001); T = defs2(g, PH_A2); t = lambda *w: [x for x in T if any(k in x.get('_k', x['q']) for k in w)]
    return [('circular', 'Motion in a circle and gravitation', gen(g, [ph_circ, ph_grav], 110) + t('centripetal', 'gravitational', 'geostationary')), ('thermal', 'Thermal physics and ideal gases', gen(g, [ph_therm], 90) + t('internal', 'latent')),
            ('oscillations', 'Oscillations', gen(g, [ph_osc], 70) + t('harmonic', 'resonance', 'damping')), ('fields', 'Electric and magnetic fields, capacitance', gen(g, [ph_fields], 120) + t('capacitance', 'flux', 'Faraday', 'Lenz', 'root-mean')),
            ('quantum', 'Quantum and nuclear physics', gen(g, [ph_mod], 110) + t('photoelectric', 'work function', 'binding', 'half-life')), ('astro', 'Medical physics and astronomy', gen(g, [ph_astro], 40) + t('candle', 'Hubble', 'piezo'))]

# ================= CHEMISTRY =================
AR = {'H': 1.0, 'C': 12.0, 'N': 14.0, 'O': 16.0, 'Na': 23.0, 'Mg': 24.3, 'Al': 27.0, 'S': 32.1, 'Cl': 35.5, 'K': 39.1, 'Ca': 40.1, 'Fe': 55.8, 'Cu': 63.5}
CMP = [('H₂O', {'H': 2, 'O': 1}), ('CO₂', {'C': 1, 'O': 2}), ('NaCl', {'Na': 1, 'Cl': 1}), ('CaCO₃', {'Ca': 1, 'C': 1, 'O': 3}), ('H₂SO₄', {'H': 2, 'S': 1, 'O': 4}), ('NH₃', {'N': 1, 'H': 3}), ('C₂H₅OH', {'C': 2, 'H': 6, 'O': 1}), ('MgO', {'Mg': 1, 'O': 1}),
       ('NaOH', {'Na': 1, 'O': 1, 'H': 1}), ('CuSO₄', {'Cu': 1, 'S': 1, 'O': 4}), ('Fe₂O₃', {'Fe': 2, 'O': 3}), ('KCl', {'K': 1, 'Cl': 1}), ('C₆H₁₂O₆', {'C': 6, 'H': 12, 'O': 6}), ('Al₂O₃', {'Al': 2, 'O': 3}), ('HCl', {'H': 1, 'Cl': 1}), ('CH₄', {'C': 1, 'H': 4})]
mr = lambda d: sum(AR[k] * v for k, v in d.items())
def ch_mole(g):
    f = g.ri(0, 5); n_, d = g.pick(CMP)
    if f == 0: return NS(f'Find the relative formula mass of {n_}.', round(mr(d), 1), rel=0.002)
    if f == 1: m = g.ri(1, 200); return NS(f'How many moles are in {m} g of {n_}?', m / mr(d), 'mol')
    if f == 2: n = round(g.ri(1, 50) / 10, 1); return NS(f'Find the mass of {n} mol of {n_}.', n * mr(d), 'g')
    if f == 3: c_, v = round(g.ri(1, 20) / 10, 1), g.ri(10, 250); return NS(f'How many moles of solute are in {v} cm³ of a {c_} mol dm⁻³ solution?', c_ * v / 1000, 'mol')
    if f == 4: n = round(g.ri(1, 50) / 100, 2); return NS(f'Find the volume of {n} mol of gas at room conditions (24.0 dm³ mol⁻¹).', n * 24.0, 'dm³')
    el = g.pick([k for k in d]); return NS(f'Find the percentage by mass of {el} in {n_}.', AR[el] * d[el] / mr(d) * 100, '%')
def ch_gas(g):
    f = g.ri(0, 2); p, V, T = g.ri(80, 300) * 1000, g.ri(1, 50) * 1e-3, g.ri(250, 500)
    if f == 0: return NS(f'Find the amount of gas with p = {p} Pa, V = {E_(V)} m³, T = {T} K (R = 8.31).', p * V / (R_ * T), 'mol')
    if f == 1: n = round(g.ri(1, 30) / 10, 1); return NS(f'Find the pressure of {n} mol of gas in {E_(V)} m³ at {T} K (R = 8.31).', n * R_ * T / V, 'Pa')
    pa = g.ri(100, 900) * 1000; return NS(f'A gas at {pa} Pa and {T} K is heated at constant volume to {T + 100} K. Find the new pressure.', pa * (T + 100) / T, 'Pa')
def ch_energy(g):
    f = g.ri(0, 3)
    if f == 0: m, dT, n = g.ri(25, 200), round(g.ri(5, 300) / 10, 1), round(g.ri(5, 100) / 1000, 3); return NS(f'{m} g of water rises by {dT} K when {n} mol of a substance reacts. Find |ΔH| in kJ mol⁻¹ (c = 4.18 J g⁻¹ K⁻¹).', m * 4.18 * dT / n / 1000, 'kJ mol⁻¹')
    if f == 1: a, b, c_ = g.ri(-400, 100), g.ri(-400, 100), g.ri(-400, 100); return N(f'ΔH₁ = {a} kJ mol⁻¹ and ΔH₂ = {b} kJ mol⁻¹. By Hess’s law the target reaction = reaction 1 − reaction 2. Find ΔH.', a - b, unit='kJ mol⁻¹')
    if f == 2: br, mk = g.ri(500, 3000), g.ri(500, 3000); return N(f'Bonds broken total {br} kJ mol⁻¹ and bonds formed total {mk} kJ mol⁻¹. Find ΔH.', br - mk, unit='kJ mol⁻¹')
    return M('An exothermic reaction has…', ['a negative ΔH', 'a positive ΔH', 'ΔH = 0', 'no activation energy'], 'a negative ΔH')
def ch_eq(g):
    f = g.ri(0, 2)
    if f == 0: a, b, cc = [round(g.ri(1, 50) / 100, 2) for _ in range(3)]; return NS(f'For A + B ⇌ C, at equilibrium [A] = {a}, [B] = {b} and [C] = {cc} mol dm⁻³. Find Kc.', cc / (a * b), 'dm³ mol⁻¹')
    if f == 1: return qa(g, [('What happens to the equilibrium position when pressure increases?', 'it shifts to the side with fewer gas molecules'), ('What is the effect of a catalyst on the equilibrium position?', 'no effect'), ('An exothermic forward reaction is heated. What happens to the yield?', 'it decreases'), ('Adding more reactant shifts the equilibrium…', 'to the right')])
    return [TF('A catalyst increases the rate of the forward and reverse reactions equally.', True), TF('Kc changes when concentrations change at constant temperature.', False, 'Kc only changes with temperature.')]
def ch_redox(g):
    P = [('Mn in MnO₄⁻', 7), ('Cr in Cr₂O₇²⁻', 6), ('S in SO₄²⁻', 6), ('N in NO₃⁻', 5), ('Cl in ClO⁻', 1), ('S in SO₂', 4), ('Fe in Fe₂O₃', 3), ('N in NH₄⁺', -3), ('C in CO', 2), ('Cl in ClO₃⁻', 5), ('Mn in MnO₂', 4), ('H in NaH', -1), ('O in H₂O₂', -1)]
    s_, v = g.pick(P); return N(f'What is the oxidation number of {s_}?', v)
ORG = [('alkane', 'C–C single bonds only', 'CₙH₂ₙ₊₂'), ('alkene', 'C=C', 'CₙH₂ₙ'), ('alcohol', '–OH', 'CₙH₂ₙ₊₁OH'), ('aldehyde', '–CHO', 'RCHO'), ('ketone', 'C=O within the chain', 'RCOR′'), ('carboxylic acid', '–COOH', 'RCOOH'), ('ester', '–COO–', 'RCOOR′'), ('amine', '–NH₂', 'RNH₂'), ('nitrile', '–C≡N', 'RCN'), ('halogenoalkane', 'C–X (X = halogen)', 'RX')]
def ch_org(g):
    f = g.ri(0, 3)
    if f == 0: n_, grp, _ = g.pick(ORG); return g.mc(f'Which functional group is present in a(n) {n_}?', grp, [x[1] for x in ORG])
    if f == 1: n = g.ri(1, 10); return N(f'How many hydrogen atoms are in an alkane with {n} carbon atoms?', 2 * n + 2)
    if f == 2: return qa(g, [('Which reagent oxidises a primary alcohol to a carboxylic acid?', 'acidified potassium dichromate(VI), heat under reflux'), ('Which test distinguishes aldehydes from ketones?', 'Tollens’ reagent (silver mirror)'), ('Which reagent tests for C=C?', 'bromine water (decolourised)'), ('What type of reaction converts an alkene to an alkane with H₂?', 'addition (hydrogenation)'), ('What type of mechanism do halogenoalkanes undergo with OH⁻?', 'nucleophilic substitution'), ('What type of mechanism do alkenes undergo with HBr?', 'electrophilic addition')])
    return M('Which isomerism arises from restricted rotation about C=C?', ['geometric (cis/trans) isomerism', 'optical isomerism', 'chain isomerism', 'position isomerism'], 'geometric (cis/trans) isomerism')
def ch_ph(g):
    f = g.ri(0, 4)
    if f == 0: cH = round(g.ri(1, 99) / 10, 1) * 10 ** -g.ri(1, 5); return NS(f'Find the pH of a solution with [H⁺] = {E_(cH)} mol dm⁻³.', -math.log10(cH), rel=0.003)
    if f == 1: c_ = round(g.ri(1, 50) / 100, 2); return NS(f'Find the pH of {c_} mol dm⁻³ NaOH (Kw = 1.0 × 10⁻¹⁴).', 14 + math.log10(c_), rel=0.003)
    if f == 2: Ka, c_ = g.pick([1.7e-5, 1.3e-5, 6.3e-5, 1.8e-4]), round(g.ri(1, 50) / 100, 2); return NS(f'A weak acid has Ka = {E_(Ka)} mol dm⁻³. Find the pH of a {c_} mol dm⁻³ solution.', -math.log10(math.sqrt(Ka * c_)), rel=0.003)
    if f == 3: Ka, ra = g.pick([1.7e-5, 6.3e-5, 1.8e-4]), g.pick([0.5, 1, 2, 4]); return NS(f'A buffer contains a weak acid (Ka = {E_(Ka)}) and its salt in the ratio [acid] : [salt] = {ra} : 1. Find the pH.', -math.log10(Ka * ra), rel=0.003)
    s_ = g.ri(1, 99) * 1e-5; return NS(f'The solubility of AgCl-type salt MX is {E_(s_)} mol dm⁻³. Find Ksp.', s_ * s_, 'mol² dm⁻⁶')
def ch_a2en(g):
    f = g.ri(0, 3)
    if f == 0: dH, dS, T = g.ri(-300, 200), g.ri(-300, 300), g.ri(250, 1200); return NS(f'ΔH = {dH} kJ mol⁻¹, ΔS = {dS} J K⁻¹ mol⁻¹, T = {T} K. Find ΔG (kJ mol⁻¹).', dH - T * dS / 1000, 'kJ mol⁻¹', rel=0.002) if abs(dH - T * dS / 1000) > 0.5 else N(f'ΔH = {dH} kJ mol⁻¹, ΔS = {dS} J K⁻¹ mol⁻¹, T = {T} K. Find ΔG (kJ mol⁻¹), to 1 d.p.', round(dH - T * dS / 1000, 1), tol=0.1)
    if f == 1: e1, e2 = round(g.ri(-300, 200) / 100, 2), round(g.ri(-300, 200) / 100, 2); hi_, lo = max(e1, e2), min(e1, e2); return N(f'Two half-cells have E° = {e1} V and {e2} V. Find the standard cell e.m.f.', round(hi_ - lo, 2), tol=0.005, unit='V')
    if f == 2: k, a = g.ri(1, 9) * 10 ** -g.ri(1, 4), round(g.ri(1, 50) / 100, 2); return NS(f'Rate = k[A]² with k = {E_(k)} dm³ mol⁻¹ s⁻¹ and [A] = {a} mol dm⁻³. Find the rate.', k * a * a, 'mol dm⁻³ s⁻¹')
    o = g.pick([0, 1, 2]); return M(f'Doubling [A] multiplies the rate by {2 ** o}. What is the order with respect to A?', ['0', '1', '2', '3'], str(o))
CH_AS = [('relative atomic mass', 'weighted mean mass of an atom compared with 1/12 of carbon-12'), ('isotopes', 'atoms with the same proton number but different numbers of neutrons'), ('first ionisation energy', 'energy to remove one electron from each atom in a mole of gaseous atoms'), ('electronegativity', 'the power of an atom to attract the bonding electrons in a covalent bond'),
 ('dative covalent bond', 'a shared pair where both electrons come from one atom'), ('hydrogen bond', 'an attraction between a δ+ H on N, O or F and a lone pair on N, O or F'), ('enthalpy change of formation', 'enthalpy change when 1 mol of a compound forms from its elements in standard states'), ('activation energy', 'the minimum energy for a reaction to occur'),
 ('dynamic equilibrium', 'forward and reverse rates are equal and concentrations are constant'), ('Brønsted–Lowry acid', 'a proton donor'), ('oxidation', 'loss of electrons or increase in oxidation number'), ('homologous series', 'compounds with the same functional group and general formula'),
 ('structural isomers', 'same molecular formula, different structural formula'), ('nucleophile', 'an electron-pair donor'), ('electrophile', 'an electron-pair acceptor'), ('free radical', 'a species with an unpaired electron')]
CH_A2 = [('lattice energy', 'enthalpy change when 1 mol of an ionic solid forms from its gaseous ions'), ('entropy', 'a measure of the dispersal of energy or disorder'), ('Gibbs free energy', 'ΔG = ΔH − TΔS; negative for a feasible reaction'), ('standard electrode potential', 'e.m.f. of a half-cell against the standard hydrogen electrode'),
 ('buffer solution', 'a solution that resists changes in pH on adding small amounts of acid or alkali'), ('solubility product', 'the product of ion concentrations in a saturated solution, raised to their powers'), ('rate-determining step', 'the slowest step in a mechanism'), ('half-life (first order)', 'constant time for the concentration to halve'),
 ('transition element', 'a d-block element forming at least one stable ion with a partly filled d subshell'), ('ligand', 'a species that donates a lone pair to a central metal ion'), ('chiral centre', 'a carbon atom bonded to four different groups'), ('electrophilic substitution', 'typical reaction mechanism of benzene'),
 ('condensation polymer', 'a polymer formed with loss of a small molecule such as water'), ('chemical shift', 'the position of an NMR signal relative to TMS'), ('Rf value', 'distance moved by a spot divided by distance moved by the solvent'), ('partition coefficient', 'ratio of concentrations of a solute in two immiscible solvents')]
def chemistry_as():
    g = R(641001); T = defs2(g, CH_AS); t = lambda *w: [x for x in T if any(k in x.get('_k', x['q']) for k in w)]
    return [('atoms', 'Atomic structure and bonding', t('atomic', 'isotopes', 'ionisation', 'electronegativity', 'dative', 'hydrogen bond') + [N(f'How many neutrons are in {s}?', n) for s, n in [('¹²C', 6), ('¹⁴C', 8), ('³⁵Cl', 18), ('³⁷Cl', 20), ('²³Na', 12), ('⁵⁶Fe', 30), ('²⁷Al', 14), ('¹⁶O', 8), ('⁴⁰Ca', 20), ('²³⁵U', 143)]] + qa(g, [('What is the shape of CH₄?', 'tetrahedral'), ('What is the shape of NH₃?', 'trigonal pyramidal'), ('What is the shape of H₂O?', 'bent (non-linear)'), ('What is the shape of CO₂?', 'linear'), ('What is the shape of BF₃?', 'trigonal planar'), ('What is the shape of SF₆?', 'octahedral')]) + qa(g, [('What is the bond angle in CH₄?', '109.5°'), ('What is the bond angle in NH₃?', '107°'), ('What is the bond angle in H₂O?', '104.5°'), ('What is the bond angle in BF₃?', '120°'), ('What is the bond angle in CO₂?', '180°')])),
            ('moles', 'Moles and equations', gen(g, [ch_mole], 150)), ('gases', 'States of matter', gen(g, [ch_gas], 60)), ('energetics', 'Chemical energetics', gen(g, [ch_energy], 80) + t('formation', 'activation')),
            ('equilibria', 'Equilibria, acids and redox', gen(g, [ch_eq, ch_redox], 100) + t('equilibrium', 'Brønsted', 'oxidation')), ('organic', 'Organic chemistry', gen(g, [ch_org], 100) + t('homologous', 'isomers', 'nucleophile', 'electrophile', 'radical'))]
def chemistry_a2():
    g = R(642001); T = defs2(g, CH_A2); t = lambda *w: [x for x in T if any(k in x.get('_k', x['q']) for k in w)]
    return [('energetics2', 'Lattice energy, entropy and Gibbs energy', gen(g, [ch_a2en], 70) + t('lattice', 'entropy', 'Gibbs')), ('electrochem', 'Electrochemistry', gen(g, [lambda g: ch_a2en(g) if g.ri(0, 1) else ch_redox(g)], 60) + t('electrode')),
            ('acids2', 'Acids, bases, buffers and Ksp', gen(g, [ch_ph], 120) + t('buffer', 'solubility')), ('kinetics', 'Reaction kinetics', gen(g, [ch_a2en], 60) + t('rate-determining', 'half-life')),
            ('transition', 'Transition elements', t('transition', 'ligand') + qa(g, [('What colour is [Cu(H₂O)₆]²⁺?', 'pale blue'), ('What colour is [CuCl₄]²⁻?', 'yellow-green'), ('What is the coordination number in [Cu(NH₃)₄(H₂O)₂]²⁺?', '6'), ('Which shape has a coordination number of 4 in [CuCl₄]²⁻?', 'tetrahedral'), ('What colour is the Fe³⁺ hydroxide precipitate?', 'red-brown'), ('What colour is the Fe²⁺ hydroxide precipitate?', 'green')]) + [N(f'How many d electrons does {ion} have?', n) for ion, n in [('Fe²⁺', 6), ('Fe³⁺', 5), ('Cu²⁺', 9), ('Cr³⁺', 3), ('Mn²⁺', 5), ('Co²⁺', 7), ('Ni²⁺', 8), ('Zn²⁺', 10), ('Ti³⁺', 1), ('V³⁺', 2), ('Cu⁺', 10), ('Sc³⁺', 0)]]),
            ('organic2', 'Organic chemistry and analysis', gen(g, [ch_org], 80) + t('chiral', 'electrophilic substitution', 'condensation', 'chemical shift', 'Rf', 'partition'))]

# ================= BIOLOGY =================
def bi_calc(g, f=None):
    f = g.ri(0, 6) if f is None else f
    if f == 0: img, act = g.ri(10, 120), g.ri(1, 200); return NS(f'An image is {img} mm long and the actual object is {act} μm long. Find the magnification.', img * 1000 / act, '×')
    if f == 1: img, mag = g.ri(10, 120), g.pick([400, 1000, 5000, 20000]); return NS(f'An image is {img} mm long at ×{mag}. Find the actual size in μm.', img * 1000 / mag, 'μm')
    if f == 2: q = round(g.ri(5, 95) / 100, 2); return NS(f'In a population the recessive allele frequency q = {q}. Find the frequency of heterozygotes (2pq).', 2 * q * (1 - q), explain='Hardy–Weinberg')
    if f == 3: hom = round(g.ri(1, 40) / 100, 2); q = math.sqrt(hom); return NS(f'{num(hom * 100)}% of a population shows a recessive phenotype. Find the frequency of the recessive allele.', q)
    if f == 4: co2, o2 = round(g.ri(5, 30) / 10, 1), round(g.ri(5, 30) / 10, 1); return NS(f'An organism produces {co2} cm³ of CO₂ and uses {o2} cm³ of O₂. Find the respiratory quotient.', co2 / o2)
    if f == 5:
        ns = [g.ri(1, 20) for _ in range(g.ri(3, 5))]; Ntot = sum(ns)
        return NS(f'A sample contains species with {", ".join(map(str, ns))} individuals. Find Simpson’s index of diversity, D = 1 − Σ(n/N)².', 1 - sum((n / Ntot) ** 2 for n in ns), rel=0.005)
    d1, d2 = g.ri(5, 60), g.ri(61, 100); return NS(f'In chromatography a pigment moves {d1} mm and the solvent front {d2} mm. Find the Rf value.', d1 / d2)
def bi_chi(g):
    o = [g.ri(20, 120) for _ in range(2)]; ratio = g.pick([(3, 1), (1, 1)]); tot = sum(o); e = [tot * r / sum(ratio) for r in ratio]
    return NS(f'Observed {o[0]} and {o[1]}; expected ratio {ratio[0]} : {ratio[1]}. Calculate χ².', sum((a - b) ** 2 / b for a, b in zip(o, e)), rel=0.01)
def bi_cross(g):
    P = [('Aa × Aa', 'dominant phenotype', '3/4'), ('Aa × aa', 'recessive phenotype', '1/2'), ('AA × aa', 'heterozygous', '1'), ('Aa × Aa', 'homozygous recessive', '1/4'), ('AaBb × aabb', 'aabb', '1/4'), ('AaBb × AaBb', 'both dominant phenotypes', '9/16'), ('AaBb × AaBb', 'both recessive phenotypes', '1/16'), ('XᴴXʰ × XᴴY', 'son with haemophilia (of all children)', '1/4')]
    p, w, a = g.pick(P); return g.mc(f'In the cross {p}, what proportion of offspring are {w}?', a, ['1/4', '1/2', '3/4', '1', '9/16', '1/16', '3/16', '0'])
BI_AS = [('resolution', 'the ability to distinguish two points as separate'), ('organelle', 'a membrane-bound structure with a specific function'), ('glycosidic bond', 'bond between two monosaccharides formed by condensation'), ('peptide bond', 'bond between amino acids'), ('ester bond', 'bond between glycerol and a fatty acid'),
 ('active site', 'the region of an enzyme where the substrate binds'), ('competitive inhibitor', 'a molecule that competes with the substrate for the active site'), ('Vmax', 'the maximum rate of an enzyme reaction'), ('Km', 'the substrate concentration at half Vmax'), ('fluid mosaic model', 'phospholipid bilayer with proteins scattered through it'),
 ('osmosis', 'net movement of water from higher to lower water potential across a partially permeable membrane'), ('active transport', 'movement against a concentration gradient using ATP'), ('mitosis', 'nuclear division producing two genetically identical nuclei'), ('semi-conservative replication', 'each new DNA molecule has one old and one new strand'), ('transcription', 'making mRNA from a DNA template'),
 ('translation', 'assembling a polypeptide at a ribosome using mRNA'), ('transpiration', 'loss of water vapour from leaves'), ('translocation', 'movement of assimilates in the phloem'), ('Bohr shift', 'oxygen dissociation curve moves right at higher CO₂'), ('antibody', 'a protein produced by plasma cells that binds a specific antigen'),
 ('active immunity', 'immunity produced by the body’s own immune response'), ('passive immunity', 'immunity from antibodies made by another organism'), ('cardiac cycle', 'the sequence of events in one heartbeat'), ('alveolus', 'site of gas exchange in the lungs')]
BI_A2 = [('ATP', 'the universal energy currency of cells'), ('glycolysis', 'splitting glucose into two pyruvate in the cytoplasm'), ('Krebs cycle', 'series of reactions in the mitochondrial matrix producing CO₂, NADH and FADH₂'), ('oxidative phosphorylation', 'ATP synthesis using the electron transport chain'), ('chemiosmosis', 'ATP synthesis driven by a proton gradient through ATP synthase'),
 ('light-dependent stage', 'photolysis and ATP and NADPH production on the thylakoids'), ('Calvin cycle', 'fixation of CO₂ by rubisco in the stroma'), ('limiting factor', 'the factor in shortest supply that limits a rate'), ('homeostasis', 'maintaining a constant internal environment'), ('negative feedback', 'a change triggers a response that reverses it'),
 ('ultrafiltration', 'filtering blood under pressure in the glomerulus'), ('selective reabsorption', 'taking useful substances back into the blood in the proximal tubule'), ('action potential', 'rapid depolarisation and repolarisation of a neurone membrane'), ('synapse', 'junction between two neurones'), ('auxin', 'a plant hormone that stimulates cell elongation'),
 ('codominance', 'both alleles expressed in the heterozygote'), ('epistasis', 'one gene affects the expression of another'), ('genetic drift', 'random change in allele frequencies in a small population'), ('speciation', 'formation of a new species'), ('PCR', 'a technique to make many copies of DNA'),
 ('gel electrophoresis', 'separating DNA fragments by size in an electric field'), ('restriction enzyme', 'an enzyme that cuts DNA at a specific sequence'), ('genetic engineering', 'changing the genome of an organism'), ('three-domain system', 'Archaea, Bacteria and Eukarya')]
def biology_as():
    g = R(651001); T = defs2(g, BI_AS); t = lambda *w: [x for x in T if any(k in x.get('_k', x['q']) for k in w)]
    CELL = qa(g, [('Which organelle is the site of aerobic respiration?', 'mitochondrion'), ('Which organelle carries out photosynthesis?', 'chloroplast'), ('Which organelle synthesises proteins?', 'ribosome'), ('Which organelle modifies and packages proteins?', 'Golgi body'), ('Which organelle contains hydrolytic enzymes?', 'lysosome'), ('Which structure organises spindle fibres in animal cells?', 'centriole'), ('Which structure is the site of lipid synthesis?', 'smooth endoplasmic reticulum'), ('What size are prokaryotic ribosomes?', '70S'), ('What size are eukaryotic cytoplasmic ribosomes?', '80S')])
    return [('cells', 'Cell structure and microscopy', CELL + t('resolution', 'organelle') + gen(g, [lambda g: bi_calc(g, 0), lambda g: bi_calc(g, 1)], 120) + [N(f'An eyepiece graticule division equals {d} μm at this magnification. A cell spans {n} divisions. Find its length (μm).', d * n) for d, n in [(g.pick([2.5, 4, 10, 25]), g.ri(3, 40)) for _ in range(30)]]),
            ('molecules', 'Biological molecules', t('bond') + [N(f'How many water molecules are released when {n} amino acids join to form one polypeptide?', n - 1) for n in range(3, 60, 2)] + [N(f'A polypeptide has {n} amino acids. How many mRNA bases code for it (excluding the stop codon)?', 3 * n) for n in range(20, 400, 13)] + qa(g, [('Which test detects reducing sugars?', 'Benedict’s test (brick-red)'), ('Which test detects starch?', 'iodine (blue-black)'), ('Which test detects protein?', 'biuret (purple)'), ('Which test detects lipids?', 'emulsion test (cloudy white)'), ('Which bond holds the two strands of DNA together?', 'hydrogen bonds'), ('What is the monomer of starch?', 'α-glucose'), ('Which bond joins nucleotides in a strand?', 'phosphodiester bonds'), ('Which polysaccharide has α-1,6 branches and is found in plants?', 'amylopectin'), ('Which level of protein structure is the amino acid sequence?', 'primary structure'), ('Which bonds stabilise the α-helix?', 'hydrogen bonds'), ('Which protein is fibrous and found in tendons?', 'collagen'), ('Which protein carries oxygen in red blood cells?', 'haemoglobin'), ('How many fatty acids are in a triglyceride?', '3'), ('What property of water allows sweating to cool the body?', 'high latent heat of vaporisation'), ('What is the monomer of cellulose?', 'β-glucose'), ('Which polysaccharide is stored in animals?', 'glycogen')])),
            ('enzymes', 'Enzymes', t('active site', 'inhibitor', 'Vmax', 'Km') + [NS(f'{p} cm³ of product forms in {s_} s. Find the rate of reaction (cm³ s⁻¹).', p / s_) for p, s_ in [(g.ri(5, 60), g.ri(10, 120)) for _ in range(30)]] + tfs(g, [('Enzymes lower activation energy.', 'Enzymes raise activation energy.'), ('High temperature can denature an enzyme.', 'Enzymes work faster at every temperature.'), ('A non-competitive inhibitor binds away from the active site.', 'A non-competitive inhibitor binds to the active site.')])),
            ('membranes', 'Cell membranes and transport', t('mosaic', 'osmosis', 'active transport') + [N(f'A cell has solute potential {a} kPa and pressure potential {b} kPa. Find its water potential (kPa).', a + b) for a, b in [(-g.ri(200, 1200), g.ri(0, 600)) for _ in range(40)]] + [g.mc(f'Cell A has ψ = {a} kPa and cell B has ψ = {b} kPa. Which way does water move?', 'from A to B' if a > b else 'from B to A', ['from A to B', 'from B to A', 'no net movement']) for a, b in [(-g.ri(100, 900), -g.ri(100, 900)) for _ in range(30)] if a != b] + [NS(f'A cube cell has sides of {x} μm. Find its surface area to volume ratio.', 6 / x) for x in range(1, 21)] + qa(g, [('A cell in a solution of lower water potential will…', 'lose water by osmosis'), ('Which process moves large molecules into a cell in vesicles?', 'endocytosis'), ('What is facilitated diffusion?', 'passive movement through channel or carrier proteins')])),
            ('division', 'Cell cycle, nucleic acids and protein synthesis', t('mitosis', 'replication', 'transcription', 'translation') + [g.mc(f'Which is the complementary DNA base to {b}?', c_, ['A', 'T', 'C', 'G']) for b, c_ in [('A', 'T'), ('T', 'A'), ('C', 'G'), ('G', 'C')]] + [O('Put the stages of mitosis in order.', ['prophase', 'metaphase', 'anaphase', 'telophase'])] + [N(f'A DNA sample has {p}% adenine. What percentage is guanine?', (100 - 2 * p) / 2, tol=0.01) for p in range(10, 41, 2)]),
            ('transport', 'Transport in plants and mammals', t('transpiration', 'translocation', 'Bohr', 'cardiac', 'alveolus') + qa(g, [('Which vessel carries blood away from the heart?', 'artery'), ('Which chamber pumps blood to the body?', 'left ventricle'), ('Where is the pacemaker (SAN)?', 'wall of the right atrium'), ('Which tissue carries water in plants?', 'xylem'), ('Which tissue carries sucrose in plants?', 'phloem')]) + [N(f'Stroke volume is {sv} cm³ and heart rate is {hr} beats min⁻¹. Find the cardiac output (cm³ min⁻¹).', sv * hr) for sv, hr in [(g.ri(50, 100), g.ri(55, 120)) for _ in range(25)]]),
            ('infection', 'Infectious diseases and immunity', t('antibody', 'immunity') + qa(g, [('Which organism causes malaria?', 'Plasmodium'), ('Which organism causes tuberculosis?', 'Mycobacterium tuberculosis'), ('Which organism causes cholera?', 'Vibrio cholerae'), ('Which virus causes AIDS?', 'HIV'), ('Which cells produce antibodies?', 'plasma cells'), ('Which cells kill infected cells?', 'T-killer cells'), ('Why does penicillin not affect viruses?', 'viruses have no cell wall')]))]
def biology_a2():
    g = R(652001); T = defs2(g, BI_A2); t = lambda *w: [x for x in T if any(k in x.get('_k', x['q']) for k in w)]
    return [('energy', 'Energy and respiration', t('ATP', 'glycolysis', 'Krebs', 'oxidative', 'chemiosmosis') + gen(g, [lambda g: bi_calc(g, 4)], 50) + qa(g, [('How many ATP (net) are made in glycolysis per glucose?', '2'), ('Where does the Krebs cycle take place?', 'mitochondrial matrix'), ('What is the final electron acceptor in aerobic respiration?', 'oxygen'), ('What is produced in anaerobic respiration in mammals?', 'lactate'), ('What is produced in anaerobic respiration in yeast?', 'ethanol and CO₂')])),
            ('photosynthesis', 'Photosynthesis', t('light-dependent', 'Calvin', 'limiting') + gen(g, [lambda g: bi_calc(g, 6)], 50) + qa(g, [('Which enzyme fixes CO₂ in the Calvin cycle?', 'rubisco'), ('What is the first product of carbon fixation?', 'glycerate 3-phosphate (GP)'), ('Where does photolysis of water occur?', 'thylakoid membranes'), ('Which pigment is the primary pigment?', 'chlorophyll a')])),
            ('homeostasis', 'Homeostasis and coordination', t('homeostasis', 'feedback', 'ultrafiltration', 'reabsorption', 'action potential', 'synapse', 'auxin') + qa(g, [('Which hormone lowers blood glucose?', 'insulin'), ('Which hormone raises blood glucose?', 'glucagon'), ('Which hormone increases water reabsorption?', 'ADH'), ('Which gland releases ADH?', 'posterior pituitary'), ('Which ion enters the neurone during depolarisation?', 'Na⁺'), ('Which plant hormone closes stomata?', 'abscisic acid')])),
            ('inheritance', 'Inheritance', t('codominance', 'epistasis') + gen(g, [bi_cross], 60) + gen(g, [bi_chi], 40) + gen(g, [lambda g: bi_calc(g, 2), lambda g: bi_calc(g, 3)], 80)),
            ('evolution', 'Selection, evolution and biodiversity', t('drift', 'speciation', 'domain') + gen(g, [lambda g: bi_calc(g, 5)], 50) + qa(g, [('What is allopatric speciation?', 'speciation after geographical isolation'), ('What is sympatric speciation?', 'speciation without geographical isolation'), ('Which type of selection favours one extreme?', 'directional selection'), ('Which type of selection favours the average?', 'stabilising selection')])),
            ('genetech', 'Genetic technology', t('PCR', 'electrophoresis', 'restriction', 'engineering') + qa(g, [('Which enzyme joins DNA fragments?', 'DNA ligase'), ('What is a plasmid used for in genetic engineering?', 'a vector to carry the gene into bacteria'), ('Which enzyme makes DNA from mRNA?', 'reverse transcriptase'), ('In gel electrophoresis, which fragments move furthest?', 'the smallest'), ('Which temperature separates DNA strands in PCR?', 'about 95 °C')]))]

if __name__ == '__main__':
    build(11, 'physics', 'alp', physics_as()); build(12, 'physics', 'a2p', physics_a2())
    build(11, 'chemistry', 'alc', chemistry_as()); build(12, 'chemistry', 'a2c', chemistry_a2())
    build(11, 'biology', 'alb', biology_as()); build(12, 'biology', 'a2b', biology_a2())
