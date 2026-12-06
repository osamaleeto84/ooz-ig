"""Global Perspectives, Art & Design, Music, PE and Wellbeing (stages 1-6). Original items."""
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
def tfs(g, pairs): return [tf(g, a, b) for a, b in pairs] + [TF(a, True) for a, b in pairs] + [TF(b, False, a) for a, b in pairs]
def defs(g, P, k, what='Which word means'):
    out = []
    for i, (w, d) in enumerate(g.sample(P, k)):
        if i % 2: out.append(g.mc(f'What does “{w}” mean?', d, [x[1] for x in P]))
        else: out.append(g.mc(f'{what} “{d}”?', w, [x[0] for x in P]))
    out += [MT('Match each word to its meaning.', g.sample(P, 4)) for _ in range(k // 6)]
    return out
from others_more import *
NAMES = ['Sara', 'Omar', 'Lily', 'Yusuf', 'Mia', 'Ali', 'Zara', 'Leo', 'Noor', 'Adam']

# ================= GLOBAL PERSPECTIVES =================
GP_FO = (['About 70% of the Earth’s surface is covered by water.', 'Plastic can take hundreds of years to break down.', 'Bicycles do not burn fuel.', 'Trees take in carbon dioxide.', 'Some countries get very little rain.', 'Many phones contain metals that are mined.', 'Walking is a form of exercise.', 'Recycling paper saves trees.'],
 ['Cycling is the best way to travel.', 'Everyone should become vegetarian.', 'Our town is the prettiest in the world.', 'Video games are a waste of time.', 'Plastic bags are the worst invention ever.', 'Summer holidays should be longer.', 'Football is more important than art.', 'Online shopping is more fun than going to shops.'])
GP_SCALE = [('a park in your town needs cleaning', 'local'), ('your school wants a new playground', 'local'), ('a river in your country is polluted', 'national'), ('your country chooses a new government', 'national'),
 ('climate change', 'global'), ('plastic in the world’s oceans', 'global'), ('a disease spreading between many countries', 'global'), ('a traffic jam on your street', 'local'), ('a law about school uniforms across your country', 'national'), ('people around the world without clean water', 'global')]
GP_CE = [('Too many cars on the roads', 'air pollution and traffic jams'), ('Cutting down forests', 'animals lose their homes'), ('Dropping litter', 'drains block and animals are harmed'), ('Not enough rain for months', 'crops fail (drought)'),
 ('Eating too much sugar', 'tooth decay'), ('Leaving lights on all day', 'wasted energy and higher bills'), ('Planting trees', 'more shade and cleaner air'), ('Recycling cans', 'less metal needs to be mined'), ('Washing hands often', 'fewer germs spread')]
GP_SOL = [('reduce plastic waste', 'use refillable bottles and bags'), ('save water', 'turn off the tap while brushing teeth'), ('save energy', 'switch off lights in empty rooms'), ('reduce traffic', 'walk, cycle or share lifts'), ('help local wildlife', 'plant flowers and build bird boxes'),
 ('reduce food waste', 'plan meals and use leftovers'), ('include everyone at break time', 'invite new pupils to play'), ('stay healthy', 'eat fruit and vegetables and exercise')]
GP_SKILL = [('research', 'finding information from different sources'), ('analysis', 'looking closely at information to find patterns and causes'), ('evaluation', 'judging how good or reliable something is'), ('reflection', 'thinking about what you learned and how you could improve'),
 ('collaboration', 'working well with others in a team'), ('communication', 'sharing ideas clearly with others'), ('perspective', 'a point of view'), ('issue', 'an important problem that people discuss'), ('sustainable', 'able to continue without harming the future'), ('evidence', 'facts or information that support an idea')]
GP_PERS = [('a new road through a forest', ['a driver who wants a faster journey', 'a farmer whose land is crossed', 'a scientist who studies the forest’s animals']), ('banning sweets at school', ['a dentist', 'a pupil who likes sweets', 'a shop owner who sells sweets']),
 ('building a new factory in town', ['a person looking for a job', 'a family living next door', 'an environmental group']), ('making school days longer', ['a pupil', 'a parent who works late', 'a teacher'])]
GP_TEAM = [('Everyone has a role in the group.', 'One person should do all the work.'), ('Listening to others helps the team.', 'Interrupting others helps the team.'), ('It is fine to disagree politely.', 'Disagreeing is always rude.'), ('Groups should share ideas before deciding.', 'Groups should never discuss ideas.'),
 ('Reflecting helps you improve next time.', 'Reflecting is a waste of time.'), ('Using several sources makes research stronger.', 'One website is always enough.'), ('Survey questions should be clear.', 'Survey questions should be confusing.')]
def gp_data(g, k):
    out = []
    for i in range(k):
        items = g.sample(['walk', 'bus', 'car', 'bike', 'scooter'], 4); v = g.sample(range(2, 20), 4); tab = ', '.join(f'{a}: {b}' for a, b in zip(items, v))
        f = i % 3
        if f == 0: out.append(g.mc(f'A class survey asked “How do you get to school?” Results: {tab}. Which is the most popular?', items[v.index(max(v))], items))
        elif f == 1: out.append(N(f'Survey results: {tab}. How many pupils answered the survey?', sum(v)))
        else: out.append(N(f'Survey results: {tab}. How many more pupils chose {items[v.index(max(v))]} than {items[v.index(min(v))]}?', max(v) - min(v)))
    return out
def global_units(stage):
    g = R(4400 + stage); n = lambda a: a + stage * 3
    RS = [M(f'Is this a fact or an opinion? “{s}”', ['fact', 'opinion'], 'fact' if s in GP_FO[0] else 'opinion') for s in GP_FO[0] + GP_FO[1]] + [C('Sort the sentences.', {'Fact': g.sample(GP_FO[0], 2), 'Opinion': g.sample(GP_FO[1], 2)}) for _ in range(4)] + gp_data(g, n(50)) + defs(g, GP_SKILL, 12)
    AN = [M(f'Is {s} a local, national or global issue?', ['local', 'national', 'global'], t) for s, t in GP_SCALE] + [g.mc(f'What is a likely effect of: {c.lower()}?', e, [x[1] for x in GP_CE]) for c, e in GP_CE] + [g.mc(f'What could cause {e}?', c.lower(), [x[0].lower() for x in GP_CE]) for c, e in GP_CE] + gp_data(g, n(20))
    SO = [g.mc(f'Which action would help to {p}?', a, [x[1] for x in GP_SOL]) for p, a in GP_SOL] + [MT('Match each goal to an action.', g.sample(GP_SOL, 4)) for _ in range(4)] + [g.mc(f'Who might have a different perspective on {t}?', g.pick(ps), ['nobody at all', 'only the person who suggested it', 'people who are not affected']) for t, ps in GP_PERS for _ in range(3)]
    SO += gp_more(g, 50 + stage * 5, NAMES)
    TW = tfs(g, GP_TEAM) + defs(g, GP_SKILL, 10)
    return [('research', 'Research and information', RS), ('analysis', 'Analysis: causes and effects', AN), ('solutions', 'Perspectives and solutions', SO), ('team', 'Collaboration and reflection', TW)]

# ================= ART & DESIGN =================
PRIM = ['red', 'yellow', 'blue']; MIX = {frozenset(['red', 'yellow']): 'orange', frozenset(['yellow', 'blue']): 'green', frozenset(['red', 'blue']): 'purple'}
WARM = ['red', 'orange', 'yellow']; COOL = ['blue', 'green', 'purple']
ART_EL = [('line', 'a mark that joins two points'), ('shape', 'a flat (2D) area with edges'), ('form', 'a 3D object with height, width and depth'), ('texture', 'how something feels or looks like it would feel'), ('colour', 'what we see when light reflects off a surface'),
 ('tone', 'how light or dark something is'), ('pattern', 'a design that repeats'), ('space', 'the area around and between objects'), ('tint', 'a colour mixed with white'), ('shade', 'a colour mixed with black'), ('portrait', 'a picture of a person'), ('landscape', 'a picture of scenery such as hills or the sea'),
 ('still life', 'a picture of objects such as fruit or vases'), ('sculpture', 'a 3D work of art'), ('collage', 'art made by sticking materials onto a surface'), ('mosaic', 'a picture made from small pieces of tile or glass'), ('symmetry', 'when both halves match like a mirror'), ('sketch', 'a quick rough drawing'),
 ('composition', 'how things are arranged in an artwork'), ('foreground', 'the part of a picture that seems closest'), ('background', 'the part of a picture that seems furthest away'), ('complementary colours', 'colours opposite each other on the colour wheel')]
ART_TOOL = [('paint a large sky', 'a wide flat brush'), ('add tiny details', 'a thin round brush'), ('shape clay', 'your hands and modelling tools'), ('make a print', 'a roller and printing ink'), ('draw light sketch lines', 'an HB pencil'), ('draw dark shading', 'a soft 4B pencil'), ('cut paper shapes', 'scissors'), ('stick a collage', 'glue')]
ARTISTS = [('Vincent van Gogh', 'The Starry Night, with swirling brushstrokes'), ('Leonardo da Vinci', 'the Mona Lisa'), ('Claude Monet', 'paintings of water lilies in his garden'), ('Pablo Picasso', 'cubism, showing objects from many angles at once'),
 ('Katsushika Hokusai', 'The Great Wave off Kanagawa, a Japanese woodblock print'), ('Michelangelo', 'painting the ceiling of the Sistine Chapel'), ('Georgia O’Keeffe', 'huge close-up paintings of flowers'), ('Henri Matisse', 'bright paper cut-outs'), ('Piet Mondrian', 'grids of black lines with blocks of primary colours')]
ART_TF = [('Mixing red and yellow makes orange.', 'Mixing red and yellow makes blue.'), ('Primary colours cannot be made by mixing other colours.', 'Primary colours are made by mixing.'), ('Adding white makes a tint.', 'Adding white makes a shade.'),
 ('Warm colours include red and orange.', 'Blue is a warm colour.'), ('A sculpture is three-dimensional.', 'A sculpture is always flat.'), ('Artists often sketch ideas before the final piece.', 'Artists never plan their work.'), ('Clay must be dried or fired to harden.', 'Clay hardens instantly in water.'),
 ('Objects far away look smaller in a picture.', 'Objects far away should be drawn bigger.'), ('Wash brushes after using paint.', 'Leave paint to dry on brushes.')]
def art_colour(g, k):
    out = []
    for i in range(k):
        f = i % 4
        if f == 0: a, b = g.sample(PRIM, 2); r = MIX[frozenset([a, b])]; out.append(g.mc(f'What colour do you get when you mix {a} and {b}?', r, ['orange', 'green', 'purple', 'brown', 'pink', 'grey']))
        elif f == 1: r = g.pick(PRIM); out.append(g.mc('Which is a primary colour?', r, ['orange', 'green', 'purple', 'pink', 'brown']))
        elif f == 2: w = g.pick(['warm', 'cool']); r = g.pick(WARM if w == 'warm' else COOL); out.append(g.mc(f'Which is a {w} colour?', r, COOL if w == 'warm' else WARM))
        else:
            c = g.pick(['red', 'blue', 'green', 'yellow']); w = g.pick(['white', 'black']); out.append(M(f'You mix {c} with {w}. Have you made a tint or a shade?', ['tint', 'shade'], 'tint' if w == 'white' else 'shade'))
    out += [M('Which colour is opposite (complementary to) ' + a + ' on the colour wheel?', ['green', 'purple', 'orange', 'blue'], b) for a, b in [('red', 'green'), ('yellow', 'purple'), ('blue', 'orange')]]
    return out
def art_shapes(g, k):
    S2 = [('circle', 2), ('square', 2), ('triangle', 2), ('rectangle', 2), ('oval', 2)]; S3 = [('sphere', 3), ('cube', 3), ('cylinder', 3), ('cone', 3), ('pyramid', 3)]
    out = []
    for i in range(k):
        s, d = g.pick(S2 + S3); out.append(M(f'Is a {s} a 2D shape or a 3D form?', ['2D shape', '3D form'], '2D shape' if d == 2 else '3D form'))
        rep = g.sample(['●', '▲', '■', '★'], g.ri(2, 3)); seq = rep * 3; out.append(g.mc(f'What comes next in the pattern?  {" ".join(seq[:-1])} …', seq[-1], ['●', '▲', '■', '★']))
    return out
def art_units(stage):
    g = R(3300 + stage)
    C_ = art_colour(g, 70 + stage * 4)
    EL = defs(g, ART_EL[:8 + stage * 2], 20 + stage * 3) + art_shapes(g, 30)
    EL += art_more(g, 50 + stage * 5)
    MK = [g.mc(f'Which tool is best to {t}?', r, [x[1] for x in ART_TOOL]) for t, r in ART_TOOL] + tfs(g, ART_TF)
    AR = [g.mc(f'Which artist is famous for {d}?', a, [x[0] for x in ARTISTS]) for a, d in ARTISTS] + [g.mc(f'What is {a} famous for?', d, [x[1] for x in ARTISTS]) for a, d in ARTISTS] + defs(g, ART_EL[10:], 14)
    return [('colour', 'Colour', C_), ('elements', 'Line, shape, texture and pattern', EL), ('making', 'Materials and techniques', MK), ('artists', 'Artists and responding to art', AR)]

# ================= MUSIC =================
NOTES = [('semibreve (whole note)', 4), ('minim (half note)', 2), ('crotchet (quarter note)', 1), ('quaver (eighth note)', 0.5)]
DYN = [('piano (p)', 'quiet'), ('forte (f)', 'loud'), ('pianissimo (pp)', 'very quiet'), ('fortissimo (ff)', 'very loud'), ('crescendo', 'gradually getting louder'), ('diminuendo', 'gradually getting quieter'), ('mezzo forte (mf)', 'moderately loud')]
TEMPO = [('allegro', 'fast'), ('adagio', 'slow'), ('andante', 'at a walking pace'), ('presto', 'very fast'), ('largo', 'very slow'), ('accelerando', 'gradually getting faster'), ('ritardando', 'gradually getting slower')]
FAM = [('violin', 'strings'), ('cello', 'strings'), ('harp', 'strings'), ('double bass', 'strings'), ('flute', 'woodwind'), ('clarinet', 'woodwind'), ('oboe', 'woodwind'), ('bassoon', 'woodwind'), ('trumpet', 'brass'), ('trombone', 'brass'), ('tuba', 'brass'), ('French horn', 'brass'),
 ('timpani', 'percussion'), ('xylophone', 'percussion'), ('snare drum', 'percussion'), ('cymbals', 'percussion'), ('oud', 'strings'), ('ney', 'woodwind'), ('darbuka', 'percussion'), ('sitar', 'strings')]
MUS = [('pitch', 'how high or low a sound is'), ('rhythm', 'a pattern of long and short sounds'), ('beat (pulse)', 'the steady pulse of the music'), ('tempo', 'the speed of the music'), ('dynamics', 'how loud or quiet the music is'), ('melody', 'a tune made of notes one after another'),
 ('harmony', 'notes played together that sound good'), ('timbre', 'the special sound quality of an instrument or voice'), ('ostinato', 'a short pattern that repeats'), ('rest', 'a sign for silence'), ('stave (staff)', 'the five lines music is written on'), ('chorus', 'the part of a song that repeats'),
 ('duet', 'music for two performers'), ('composer', 'a person who writes music'), ('orchestra', 'a large group of instrumental players'), ('treble clef', 'the sign for higher notes on the stave')]
COMPOSERS = [('Wolfgang Amadeus Mozart', 'wrote music from the age of five and composed The Magic Flute'), ('Ludwig van Beethoven', 'kept composing even after he became deaf'), ('Johann Sebastian Bach', 'wrote many works for organ and choir in the Baroque period'),
 ('Antonio Vivaldi', 'wrote The Four Seasons'), ('Pyotr Tchaikovsky', 'wrote music for the ballet The Nutcracker'), ('Camille Saint-Saëns', 'wrote The Carnival of the Animals')]
def mus_beats(g, k):
    out = []
    for i in range(k):
        ns = [g.pick(NOTES) for _ in range(g.ri(2, 4))]; tot = sum(b for _, b in ns)
        tot = int(tot) if tot == int(tot) else tot
        out.append(N(f'How many beats altogether: {" + ".join(n.split(" (")[0] for n, _ in ns)}? (crotchet = 1 beat)', tot))
    out += [g.mc(f'How many crotchet beats is a {n} worth?', str(b if b != 0.5 else '½'), ['4', '2', '1', '½', '3']) for n, b in NOTES]
    for ts in [2, 3, 4]: out.append(N(f'In {ts}/4 time, how many crotchet beats are in each bar?', ts))
    return out
def mus_stave(g, k):
    lines, spaces = ['E', 'G', 'B', 'D', 'F'], ['F', 'A', 'C', 'E']; out = []
    for i in range(k):
        if i % 2: j = g.ri(0, 4); out.append(g.mc(f'On the treble clef, which note sits on line {j + 1} (counting from the bottom)?', lines[j], list('ABCDEFG')))
        else: j = g.ri(0, 3); out.append(g.mc(f'On the treble clef, which note is in space {j + 1} (counting from the bottom)?', spaces[j], list('ABCDEFG')))
    out += [O('Put the musical alphabet in order starting from C.', list('CDEFGAB')), M('How many lines are on a stave?', ['4', '5', '6', '7'], '5'), M('Which mnemonic helps remember the treble clef lines?', ['Every Good Boy Deserves Football', 'Fat Cats Eat Mice', 'All Cows Eat Grass', 'Big Dogs Run Fast'], 'Every Good Boy Deserves Football')]
    return out
def mus_pitch(g, k):
    P = [('a small bell', 'a big bell', 'higher'), ('a short xylophone bar', 'a long xylophone bar', 'higher'), ('a tuba', 'a flute', 'lower'), ('a mouse squeak', 'a lion roar', 'higher'), ('a double bass', 'a violin', 'lower'), ('a thin, tight string', 'a thick, loose string', 'higher')]
    return [M(f'Compared with {b}, is the sound of {a} higher or lower?', ['higher', 'lower'], r) for a, b, r in P] + [M(f'Compared with {a}, is the sound of {b} higher or lower?', ['higher', 'lower'], 'lower' if r == 'higher' else 'higher') for a, b, r in P]
def music_units(stage):
    g = R(2200 + stage)
    EL = defs(g, MUS[:6 + stage * 2], 18 + stage * 3) + [g.mc(f'What does “{a}” mean?', b, [x[1] for x in DYN]) for a, b in DYN[:3 + stage]] + [g.mc(f'What does “{a}” tell the player?', b, [x[1] for x in TEMPO]) for a, b in TEMPO[:2 + stage]] + mus_pitch(g, 6)
    RH = mus_beats(g, 70 + stage * 6) + [N(f'Clap a pattern of {a} claps, rest, then {b} claps. How many claps altogether?', a + b) for a, b in [(g.ri(2, 6), g.ri(1, 5)) for _ in range(20)]]
    IN = [M(f'Which instrument family does the {i} belong to?', ['strings', 'woodwind', 'brass', 'percussion'], f) for i, f in FAM] + [C('Sort the instruments.', {fa.capitalize(): [i for i, f in g.sample([x for x in FAM if x[1] == fa], 2)] for fa in g.sample(['strings', 'woodwind', 'brass', 'percussion'], 3)}) for _ in range(6)] + tfs(g, [('Percussion instruments are played by hitting, shaking or scraping.', 'Brass instruments are played by plucking strings.'), ('Woodwind instruments are played by blowing.', 'A violin is played by blowing.'), ('A conductor leads an orchestra.', 'A conductor tunes pianos only.')])
    NT = (mus_stave(g, 20 + stage * 2) if stage >= 3 else []) + [g.mc(f'Which composer {d}?', c, [x[0] for x in COMPOSERS]) for c, d in COMPOSERS] + mus_beats(g, 20)
    return [('elements', 'Elements of music', EL), ('rhythm', 'Rhythm and beat', RH), ('instruments', 'Instruments and sounds', IN), ('notation', 'Notation and composers', NT)]

# ================= PE =================
TEAMS = [('football', 11), ('basketball', 5), ('volleyball', 6), ('netball', 7), ('hockey', 11), ('cricket', 11), ('rugby union', 15), ('handball', 7)]
FIT = [('stamina (endurance)', 'being able to keep going for a long time'), ('strength', 'how much force your muscles can make'), ('flexibility', 'how far you can stretch and bend'), ('speed', 'how fast you can move'), ('balance', 'staying steady without falling'),
 ('agility', 'changing direction quickly'), ('coordination', 'making different body parts work together')]
FITACT = [('a long-distance run', 'stamina (endurance)'), ('lifting your body in a press-up', 'strength'), ('touching your toes', 'flexibility'), ('a 50 m sprint', 'speed'), ('standing on one leg', 'balance'), ('a zig-zag cone run', 'agility'), ('catching a ball while running', 'coordination')]
PE_TF = [('A warm-up prepares your body for exercise.', 'Warming up makes injuries more likely.'), ('Your heart beats faster when you exercise.', 'Your heart stops when you exercise.'), ('Drinking water helps during exercise.', 'You should never drink during sport.'),
 ('A cool-down helps your body recover.', 'You should stop suddenly and never cool down.'), ('Fair play means following rules and respecting others.', 'Fair play means winning at any cost.'), ('Exercise helps build strong bones and muscles.', 'Exercise makes bones weaker.'),
 ('Wearing the right shoes helps prevent injury.', 'Any shoes are safe for every sport.'), ('Children should be active for about an hour a day.', 'Children need no exercise.'), ('You breathe faster during exercise to get more oxygen.', 'You breathe slower when you sprint.'),
 ('Shaking hands after a game shows respect.', 'Arguing with the referee shows respect.'), ('Stretching can improve flexibility.', 'Stretching makes you less flexible.'), ('Sleep helps the body recover after sport.', 'Sleep is not important for athletes.')]
BODY = [('heart', 'pumps blood to the muscles'), ('lungs', 'take in oxygen'), ('muscles', 'pull on bones to make us move'), ('bones', 'give the body shape and protect organs'), ('joints', 'let bones bend and move, like knees and elbows'), ('biceps', 'bend the arm at the elbow'), ('quadriceps', 'straighten the leg at the knee'), ('hamstrings', 'bend the leg at the knee')]
OLY = [('The Olympic rings have five colours.', 'The Olympic rings have ten colours.'), ('The modern Olympic Games are held every four years.', 'The Olympics are held every month.'), ('The first Olympic Games were held in ancient Greece.', 'The first Olympics were held on the Moon.'), ('The Paralympic Games are for athletes with disabilities.', 'Paralympics are only for children.')]
def pe_hr(g, k):
    out = []
    for i in range(k):
        b = g.ri(14, 25); out.append(N(f'You count {b} heartbeats in 15 seconds. What is your heart rate in beats per minute?', b * 4, explain='× 4 because 4 × 15 s = 60 s'))
        t1, t2 = g.ri(30, 60), g.ri(30, 60); out.append(N(f'{g.pick(NAMES)} ran 100 m in {t1} seconds last week and {t2 + 0 if t2 != t1 else t2 + 3} seconds this week. What is the difference in seconds?', abs(t1 - (t2 if t2 != t1 else t2 + 3))))
        laps, m = g.ri(2, 8), g.pick([200, 400]); out.append(N(f'A running track is {m} m. How far is {laps} laps in metres?', laps * m, unit='m'))
    return out[:k]
def pe_units(stage):
    g = R(1100 + stage)
    HB = [g.mc(f'What do the {p} do during exercise?' if not p.endswith('s') or p in ('lungs', 'muscles', 'bones', 'joints', 'biceps', 'quadriceps', 'hamstrings') else f'What does the {p} do?', d, [x[1] for x in BODY]) for p, d in BODY[:4 + stage]] + pe_hr(g, 30 + stage * 6) + tfs(g, PE_TF[:6 + stage])
    FT = [g.mc(f'Which part of fitness means “{d}”?', f, [x[0] for x in FIT]) for f, d in FIT] + [g.mc(f'Which part of fitness does {a} mostly test?', f, [x[0] for x in FIT]) for a, f in FITACT] + [O('Put the parts of a PE lesson in order.', ['warm-up', 'skills practice', 'game', 'cool-down'])] * 1 + tfs(g, PE_TF[6:])
    GM = [N(f'How many players from one team are on the court/pitch in {s}?', n) for s, n in TEAMS[:3 + stage]] + [g.mc(f'In which sport do teams have {n} players on the {"court" if s in ("basketball", "volleyball", "netball", "handball") else "pitch"}?', s, [x[0] for x in TEAMS if x[1] != n]) for s, n in TEAMS[:3 + stage]] + tfs(g, OLY) + [N(f'In a race, {a} runners start and {b} drop out. How many finish?', a - b) for a, b in [(g.ri(8, 20), g.ri(1, 6)) for _ in range(20)]]
    GM += pe_points(g, 50 + stage * 5, NAMES)
    FT += pe_skills(g, 0)
    SAFE = tfs(g, [('Tie your shoelaces before running.', 'Loose laces are safer.'), ('Remove jewellery before PE.', 'Wear big rings during PE.'), ('Look around for space before you move.', 'Run with your eyes closed.'), ('Tell the teacher if you get hurt.', 'Hide injuries from the teacher.')]) + [g.mc('Which is the best way to show good sportsmanship?', 'Congratulate the other team, win or lose.', ['Shout at the referee.', 'Refuse to shake hands.', 'Blame your teammates.']) for _ in range(2)]
    return [('body', 'My body and exercise', HB), ('fitness', 'Fitness and health', FT), ('games', 'Games, rules and sports', GM), ('safety', 'Safety and fair play', SAFE)]

# ================= WELLBEING =================
FEEL = [('Your friend gives you a surprise present.', 'happy'), ('Your ice cream falls on the floor.', 'sad'), ('Someone breaks your toy on purpose.', 'angry'), ('You are about to sing on stage.', 'nervous'), ('You hear a loud bang in the dark.', 'scared'),
 ('You finish a difficult puzzle.', 'proud'), ('Tomorrow is your birthday trip.', 'excited'), ('You have nothing to do on a rainy day.', 'bored'), ('You did not expect a visitor at the door.', 'surprised'), ('Your best friend moves to another city.', 'sad')]
CALM = ['take slow, deep breaths', 'count to ten', 'talk to someone you trust', 'go for a walk', 'draw or write about how you feel', 'listen to calm music', 'have a drink of water and rest']
NOTCALM = ['shout at people', 'break things', 'keep it all inside forever', 'hit someone', 'run away without telling anyone']
GM_ = (['I can’t do it yet, but I will keep practising.', 'Mistakes help me learn.', 'I will try a different strategy.', 'This is hard, so I will ask for help.', 'I can learn from my friend’s success.'],
 ['I’m just bad at maths.', 'I give up.', 'If I make a mistake, I’m a failure.', 'I’ll never be able to do this.', 'There’s no point trying.'])
WB_TF = [('Sleep helps our brain and body stay healthy.', 'Sleep is a waste of time.'), ('It is OK to ask for help.', 'Asking for help shows weakness.'), ('Everyone feels sad sometimes.', 'Only babies feel sad.'), ('Being kind can make others and ourselves feel good.', 'Kindness never makes a difference.'),
 ('Good friends listen and respect each other.', 'Good friends always make you do things you don’t want to.'), ('Exercise can improve our mood.', 'Exercise always makes us feel worse.'), ('Talking about feelings can help.', 'Feelings should always be hidden.'),
 ('Saying “no” to something unsafe is OK.', 'You must always do what friends say.'), ('A trusted adult can help when we have a problem.', 'Problems should never be shared.'), ('Drinking water helps us concentrate.', 'Water makes it harder to think.'),
 ('Setting small goals can help us achieve big ones.', 'Goals are pointless.'), ('Gratitude means noticing good things in our lives.', 'Gratitude means complaining.'), ('People can have different opinions and still be friends.', 'Friends must agree on everything.'), ('Screens before bed can make it harder to sleep.', 'Screens help everyone fall asleep faster.')]
FRIEND = [('A new pupil is sitting alone at lunch.', 'Invite them to sit with you.', ['Ignore them.', 'Laugh at them.', 'Tell others not to talk to them.']), ('Your friend is upset about a bad mark.', 'Listen and encourage them.', ['Tell them they are stupid.', 'Show off your mark.', 'Walk away laughing.']),
 ('You and a friend both want the same toy.', 'Take turns or share it.', ['Grab it and run.', 'Break it.', 'Shout until they give up.']), ('You hurt someone’s feelings by accident.', 'Say sorry and try to make it right.', ['Pretend it never happened.', 'Blame someone else.', 'Laugh about it.']),
 ('Someone is being left out of a game.', 'Ask them to join in.', ['Tell them to go away.', 'Change the rules to keep them out.', 'Ignore it.']), ('You see someone being bullied.', 'Tell a trusted adult.', ['Join in.', 'Film it and share it.', 'Keep it a secret forever.'])]
HABITS = [('eating fruit and vegetables', 'healthy'), ('sleeping 9–11 hours a night', 'healthy'), ('playing outside', 'healthy'), ('drinking water', 'healthy'), ('washing your hands', 'healthy'), ('staying up very late every night', 'unhealthy'),
 ('eating sweets all day', 'unhealthy'), ('sitting on a screen for many hours without breaks', 'unhealthy'), ('skipping breakfast every day', 'unhealthy'), ('never going outside', 'unhealthy')]
def wellbeing_units(stage):
    g = R(1000 + stage)
    EM = wb_scen(g, 60 + stage * 5, NAMES) + [g.mc(f'How might you feel? {s}', f, opp_feel(f)) for s, f in FEEL] + [g.mc('Which is a healthy way to calm down when you feel angry?', c, NOTCALM) for c in CALM] + [g.mc('Which is NOT a good way to manage strong feelings?', b, CALM) for b in NOTCALM] + [C('Sort the actions.', {'Helps me calm down': g.sample(CALM, 3), 'Not helpful': g.sample(NOTCALM, 3)}) for _ in range(5)]
    MI = tfs(g, WB2) + [M(f'Is this a growth mindset or a fixed mindset? “{s}”', ['growth mindset', 'fixed mindset'], 'growth mindset' if s in GM_[0] else 'fixed mindset') for s in GM_[0] + GM_[1]] + [C('Sort the thoughts.', {'Growth mindset': g.sample(GM_[0], 2), 'Fixed mindset': g.sample(GM_[1], 2)}) for _ in range(5)] + tfs(g, WB_TF[10:])
    RL = wb_kind(g, 40) + [g.mc(f'What is the kindest thing to do? {s}', r, w) for s, r, w in FRIEND] + [MT('Match each situation to a kind action.', [(s, r) for s, r, _ in g.sample(FRIEND, 4)]) for _ in range(5)] + tfs(g, WB_TF[3:9])
    HL = [M(f'Is {h} a healthy or unhealthy habit?', ['healthy', 'unhealthy'], t) for h, t in HABITS] + [C('Sort the habits.', {'Healthy': [h for h, t in g.sample(HABITS[:5], 3)], 'Unhealthy': [h for h, t in g.sample(HABITS[5:], 3)]}) for _ in range(5)] + tfs(g, WB_TF[:3] + WB_TF[9:10] + WB_TF[13:]) + [N(f'{g.pick(NAMES)} goes to bed at {h} pm and wakes up at {w} am. How many hours of sleep is that?', 12 - h + w) for h, w in [(g.ri(7, 10), g.ri(6, 7)) for _ in range(30)]]
    return [('emotions', 'Feelings and emotions', EM), ('mindset', 'Growth mindset and resilience', MI), ('relationships', 'Friendships and kindness', RL), ('healthy', 'Healthy habits', HL)]

if __name__ == '__main__':
    for st in range(1, 10):
        build(st, 'global', f'g{st}', global_units(st))
        build(st, 'art', f'a{st}', art_units(st))
        build(st, 'music', f'u{st}', music_units(st))
        build(st, 'pe', f'p{st}', pe_units(st))
        build(st, 'wellbeing', f'w{st}', wellbeing_units(st))
