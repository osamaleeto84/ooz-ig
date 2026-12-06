"""Advanced (Lower Secondary, stages 7-9) items added to the non-core subjects."""
import random
from qlib import *

def _mc(r, q, right, wrong):
    w = [x for x in dict.fromkeys(wrong) if x != right]; o = [right] + r.sample(w, min(3, len(w))); r.shuffle(o); return M(q, o, right)
def _defs(r, P, k):
    out = []
    for i, (w, d) in enumerate(r.sample(P, min(k, len(P)))):
        out.append(_mc(r, f'What is meant by “{w}”?', d, [x[1] for x in P]) if i % 2 else _mc(r, f'Which term means “{d}”?', w, [x[0] for x in P]))
    out += [MT('Match each term to its meaning.', r.sample(P, 4)) for _ in range(max(1, k // 6))]
    return out
def _tfs(r, P): return [TF(a, True) for a, b in P] + [TF(b, False, a) for a, b in P]

# ---------- ESL ----------
REPORTED = [('“I am tired,” said Ali.', 'Ali said that he was tired.'), ('“We are going home,” they said.', 'They said that they were going home.'), ('“I like pizza,” said Mia.', 'Mia said that she liked pizza.'),
 ('“I will call you,” said Omar.', 'Omar said that he would call me.'), ('“I can swim,” said Zara.', 'Zara said that she could swim.'), ('“I have finished,” said Leo.', 'Leo said that he had finished.')]
SECOND = [('If I ____ (have) a million dollars, I would travel the world.', 'had', ['have', 'will have', 'having']), ('If she studied harder, she ____ (pass) the exam.', 'would pass', ['will pass', 'passes', 'passed']),
 ('If we ____ (live) by the sea, we would swim every day.', 'lived', ['live', 'will live', 'living']), ('If I were you, I ____ (apologise).', 'would apologise', ['will apologise', 'apologise', 'apologised'])]
PASSIVE = [('Someone stole my bike.', 'My bike was stolen.'), ('They built the bridge in 1990.', 'The bridge was built in 1990.'), ('People speak English all over the world.', 'English is spoken all over the world.'), ('The chef is cooking dinner.', 'Dinner is being cooked by the chef.')]
GERINF = [('I enjoy ____ (read).', 'reading', 'to read'), ('She wants ____ (learn) French.', 'to learn', 'learning'), ('They decided ____ (leave) early.', 'to leave', 'leaving'), ('He finished ____ (write) the essay.', 'writing', 'to write'),
 ('We hope ____ (win) the match.', 'to win', 'winning'), ('Do you mind ____ (open) the window?', 'opening', 'to open'), ('I avoid ____ (eat) fried food.', 'eating', 'to eat'), ('She agreed ____ (help) us.', 'to help', 'helping')]
PHRASAL = [('give up', 'stop trying'), ('look after', 'take care of'), ('find out', 'discover information'), ('put off', 'postpone'), ('turn down', 'refuse an offer'), ('get on with', 'have a good relationship with'), ('run out of', 'have none left'), ('look forward to', 'feel excited about something in the future'), ('take up', 'start a new hobby'), ('carry on', 'continue')]
USED = [('When I was little, I ____ play in the garden every day.', 'used to'), ('My grandfather ____ work as a farmer.', 'used to'), ('She is ____ getting up early now.', 'used to'), ('I didn’t ____ like vegetables.', 'use to')]
def esl(r, stage):
    out = [_mc(r, f'Choose the correct reported speech: {a}', b, [x[1] for x in REPORTED]) for a, b in REPORTED]
    out += [_mc(r, q, a, w) for q, a, w in SECOND] + [_mc(r, f'Change to the passive: “{a}”', b, [x[1] for x in PASSIVE]) for a, b in PASSIVE]
    out += [M(q, [a, b], a) for q, a, b in GERINF] + _defs(r, PHRASAL, 16) + [M(q, ['used to', 'use to', 'using to', 'uses to'], a) for q, a in USED]
    return out

# ---------- Computing ----------
def computing(r, stage):
    out = []
    for _ in range(30):
        a, b = r.randint(0, 1), r.randint(0, 1); gate = r.choice(['AND', 'OR', 'XOR'] if stage >= 8 else ['AND', 'OR'])
        v = {'AND': a & b, 'OR': a | b, 'XOR': a ^ b}[gate]; out.append(M(f'What is the output of a {gate} gate when A = {a} and B = {b}?', ['0', '1'], str(v)))
        n = r.randint(0, 1); out.append(M(f'What is the output of a NOT gate when the input is {n}?', ['0', '1'], str(1 - n)))
    for _ in range(24):
        a, b = r.randint(1, 100), r.randint(1, 100); s = a + b
        if s < 256: out.append(N(f'Add the binary numbers {bin(a)[2:]} + {bin(b)[2:]}. Give the answer in denary.', s))
        h = r.randint(10, 255); out.append(_mc(r, f'What is {h} in hexadecimal?', format(h, 'X'), [format(h + 1, 'X'), format(h - 1, 'X'), format(h + 16, 'X'), str(h)]))
    for _ in range(24):
        xs = [r.randint(1, 50) for _ in range(r.randint(4, 7))]; f = r.randint(0, 2)
        if f == 0: out.append(N(f'What is the output?\n\nnums = {xs}\nprint(len(nums))', len(xs)))
        elif f == 1: out.append(N(f'What is the output?\n\nnums = {xs}\nprint(nums[2])', xs[2], explain='Lists start at index 0.'))
        else: out.append(N(f'What is the output?\n\nnums = {xs}\ntotal = 0\nfor n in nums:\n    if n > 20:\n        total = total + 1\nprint(total)', sum(1 for n in xs if n > 20)))
    for _ in range(16):
        w = r.choice(['python', 'binary', 'network', 'laptop', 'coding']); i = r.randint(0, len(w) - 1)
        out.append(_mc(r, f'What is the output?\n\nword = "{w}"\nprint(word[{i}])', w[i], list(w) + ['error']))
    P = [('HTTP', 'rules for transferring web pages'), ('HTTPS', 'secure, encrypted transfer of web pages'), ('IP', 'rules for addressing and routing packets'), ('DNS', 'turns domain names into IP addresses'), ('firewall', 'blocks unauthorised network traffic'),
         ('encryption', 'scrambling data so only authorised people can read it'), ('malware', 'software designed to cause harm'), ('bandwidth', 'how much data can be sent per second'), ('compiler', 'translates a whole program into machine code'), ('interpreter', 'translates and runs code line by line'),
         ('iteration', 'repeating a section of code'), ('function', 'a named block of code that can be reused'), ('array / list', 'a data structure holding many items'), ('Boolean', 'a data type that is True or False')]
    return out + _defs(r, P, 24)

# ---------- Digital literacy ----------
DL = [('deepfake', 'a fake video or audio made with AI to look real'), ('misinformation', 'false information shared by mistake'), ('disinformation', 'false information shared on purpose to mislead'), ('algorithm (social media)', 'rules that decide what content you see'),
 ('filter bubble', 'seeing only views similar to your own online'), ('two-factor authentication', 'a second check, such as a code, when logging in'), ('Creative Commons', 'a licence that lets others reuse work under certain conditions'), ('plagiarism', 'presenting someone else’s work as your own'),
 ('cookies', 'small files websites store to remember you'), ('privacy settings', 'options controlling who sees your information'), ('generative AI', 'software that creates text or images from prompts'), ('clickbait', 'a misleading headline designed to get clicks'), ('phishing', 'tricking people into giving personal details')]
DLTF = [('AI tools can make mistakes, so check important facts.', 'AI tools are always correct.'), ('Reverse image search can show where a photo first appeared.', 'Photos online are never edited.'), ('Lateral reading means checking other sources about a website.', 'You should only read the website itself to judge it.'),
 ('Using someone’s work may need permission or credit.', 'Anything online is free to copy.'), ('Social media algorithms can shape what you believe.', 'Algorithms show everyone the same posts.'), ('A strong password manager can improve security.', 'Reusing one password everywhere is safest.')]
def digital(r, stage):
    out = _defs(r, DL, 26) + _tfs(r, DLTF)
    for _ in range(20):
        n = r.choice(['Sara', 'Omar', 'Leo', 'Mia']); a = r.randint(200, 900); s = r.randint(5, 60)
        out.append(N(f'A post by {n} reached {a} people and {s}% shared it. How many people shared it?', a * s // 100))
    return out

# ---------- Humanities ----------
HIST = [('the Industrial Revolution begins in Britain', 1760), ('the first photograph is taken', 1826), ('the Suez Canal opens', 1869), ('the First World War begins', 1914), ('the United Nations is founded', 1945), ('the African Union (as the OAU) is founded', 1963), ('the Berlin Wall falls', 1989)]
ECON = [('supply', 'how much of a product is available'), ('demand', 'how much people want to buy'), ('inflation', 'a general rise in prices over time'), ('export', 'a good sold to another country'), ('import', 'a good bought from another country'), ('budget', 'a plan for income and spending'),
 ('profit', 'money left after costs are paid'), ('tax', 'money paid to the government for public services'), ('globalisation', 'countries becoming more connected through trade and culture'), ('urbanisation', 'more people moving to live in towns and cities'), ('migration', 'people moving from one place to another'), ('democracy', 'government by the people, usually through voting')]
def humanities(r, stage):
    out = _defs(r, ECON, 24)
    for _ in range(20):
        es = r.sample(HIST, 4); out.append(O('Put these events in chronological order (earliest first).', [e[0] for e in sorted(es, key=lambda x: x[1])]))
    for _ in range(24):
        p, a = r.randint(10, 900) * 1000, r.randint(10, 500)
        out.append(N(f'A region has a population of {p:,} and an area of {a} km². What is the population density (people per km², to the nearest whole number)?', round(p / a)))
    for _ in range(16):
        lat = r.randint(-60, 60); out.append(M(f'A place is at latitude {abs(lat)}° {"N" if lat >= 0 else "S"}. Which hemisphere is it in?', ['Northern', 'Southern'], 'Northern' if lat >= 0 else 'Southern'))
    for _ in range(16):
        c, p = r.randint(2, 30), r.randint(5, 60); out.append(N(f'A shop buys a product for ${c} and sells it for ${c + p}. What is the profit per item ($)?', p))
    return out

# ---------- Global ----------
GLB = [('interdependence', 'countries relying on each other'), ('sustainability', 'meeting today’s needs without harming the future'), ('carbon footprint', 'the greenhouse gases caused by an activity'), ('renewable resource', 'a resource that can be replaced naturally'),
 ('bias', 'unfairly favouring one side'), ('stakeholder', 'a person or group affected by a decision'), ('consensus', 'general agreement in a group'), ('primary research', 'collecting your own data, e.g. surveys'), ('secondary research', 'using information others have collected'), ('reliability', 'how far a source can be trusted')]
def glob(r, stage):
    out = _defs(r, GLB, 24)
    for _ in range(24):
        a, b = r.randint(100, 900), r.randint(10, 90); out.append(N(f'A survey of {a} people found {b}% recycle every week. How many people is that (nearest whole number)?', round(a * b / 100)))
    return out

# ---------- Art / Music / PE / Wellbeing ----------
ARTL = [('Impressionism', 'capturing light and movement with visible brushstrokes'), ('Cubism', 'showing objects from several viewpoints at once'), ('Surrealism', 'dream-like, strange images'), ('Pop Art', 'bold images from adverts and comics'), ('Renaissance', 'realistic art and perspective in 15th–16th-century Europe'),
 ('Islamic geometric art', 'complex repeating patterns based on geometry'), ('one-point perspective', 'drawing with lines meeting at a single vanishing point'), ('horizon line', 'the eye-level line in a perspective drawing'), ('chiaroscuro', 'strong contrast between light and dark'), ('abstract art', 'art that does not try to show things realistically')]
MUSL = [('interval', 'the distance between two notes'), ('octave', 'the interval of eight notes'), ('major scale', 'a pattern of tones and semitones: T T S T T T S'), ('chord', 'three or more notes played together'), ('triad', 'a chord of three notes, e.g. C–E–G'), ('syncopation', 'accents on weak beats'),
 ('sharp (♯)', 'raises a note by a semitone'), ('flat (♭)', 'lowers a note by a semitone'), ('ternary form', 'a structure in three sections: A B A'), ('binary form', 'a structure in two sections: A B'), ('pentatonic scale', 'a five-note scale')]
PEL = [('aerobic exercise', 'exercise using oxygen, such as long-distance running'), ('anaerobic exercise', 'short, intense exercise without enough oxygen, such as sprinting'), ('FITT', 'Frequency, Intensity, Time, Type'), ('progressive overload', 'gradually increasing training to improve'),
 ('recovery', 'the time the body needs to repair after exercise'), ('reaction time', 'how quickly you respond to a signal'), ('power', 'strength combined with speed'), ('resting heart rate', 'your heartbeats per minute at rest')]
WBL = [('peer pressure', 'feeling pushed to do what others do'), ('resilience', 'bouncing back after difficulties'), ('assertiveness', 'standing up for yourself calmly and respectfully'), ('empathy', 'understanding how someone else feels'), ('stress', 'feeling under pressure'),
 ('self-esteem', 'how you value yourself'), ('mindfulness', 'paying calm attention to the present moment'), ('boundary', 'a limit you set to protect yourself'), ('procrastination', 'putting off tasks you need to do')]
def art(r, stage): return _defs(r, ARTL, 24) + [N(f'In a grid enlargement, a 1 cm square becomes {f} cm. A {a} cm line becomes how long (cm)?', a * f) for a, f in [(r.randint(2, 12), r.randint(2, 5)) for _ in range(24)]]
def music(r, stage):
    out = _defs(r, MUSL, 24)
    major = ['C', 'D', 'E', 'F', 'G', 'A', 'B']
    for _ in range(24):
        i = r.randint(0, 6); n = r.randint(2, 5); out.append(_mc(r, f'In the C major scale, which note is {n} steps above {major[i]}?', major[(i + n) % 7], major))
    for bpm in [r.randint(60, 180) for _ in range(16)]:
        m = r.randint(1, 4); out.append(N(f'A piece is played at {bpm} beats per minute. How many beats are played in {m} minutes?', bpm * m))
    return out
def pe(r, stage):
    out = _defs(r, PEL, 16)
    for _ in range(30):
        age = r.randint(12, 16); out.append(N(f'Maximum heart rate is roughly 220 − age. What is it for a {age}-year-old (bpm)?', 220 - age))
        mh = 220 - age; p = r.choice([60, 70, 80]); out.append(N(f'A {age}-year-old trains at {p}% of maximum heart rate (220 − age). What is the target heart rate (bpm, nearest whole number)?', round(mh * p / 100)))
    return out
def wellbeing(r, stage):
    out = _defs(r, WBL, 20)
    S = [('Your friends dare you to do something unsafe.', 'Say no clearly and suggest something else.', ['Do it so they like you.', 'Do it but secretly.', 'Agree and feel bad later.']),
         ('You have three tests next week and feel overwhelmed.', 'Make a revision plan with short breaks.', ['Revise all night before each test.', 'Ignore it until the day.', 'Give up on all three.']),
         ('A post online makes you feel bad about your body.', 'Remember images are often edited and take a break from social media.', ['Compare yourself all day.', 'Stop eating.', 'Post mean comments.']),
         ('You keep putting off a project.', 'Break it into small steps and start with one.', ['Wait until the deadline.', 'Copy a friend’s work.', 'Tell the teacher you lost it.'])]
    out += [_mc(r, f'What is the best response? {s}', a, w) for s, a, w in S]
    return out

EXTRAS = {'esl': esl, 'computing': computing, 'digital': digital, 'humanities': humanities, 'global': glob, 'art': art, 'music': music, 'pe': pe, 'wellbeing': wellbeing}
def extra(subject, stage):
    if stage < 7 or subject not in EXTRAS: return []
    return EXTRAS[subject](random.Random(stage * 101 + len(subject)), stage)
