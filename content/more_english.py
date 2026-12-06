"""Extra English questions from word lists and sentence frames (all original). extra(stage, unit)."""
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

# ---------- word banks ----------
NOUN = 'cat dog house tree river teacher pencil garden window school mountain bridge kitten basket rocket island castle doctor farmer table bottle cloud ocean jungle market pirate dragon village library forest desert'.split()
VERB = 'run jump swim write sing climb shout whisper build carry throw catch read draw laugh cry dance explore discover borrow invent decide wander gallop crawl'.split()
ADJ = 'happy tall tiny green noisy soft brave clever shiny ancient fierce gentle huge muddy curious enormous delicious silent fragile dazzling cosy gloomy'.split()
ADV = 'quickly slowly quietly loudly happily carefully bravely gently suddenly often never soon nervously proudly eagerly silently'.split()
PRON = 'he she it they we you I them him her us'.split()
PREP = 'under over behind beside between through across above below near inside during towards'.split()
CONJ = 'and but so because when although if until while unless'.split()

PLURAL = {'cat': 'cats', 'dog': 'dogs', 'box': 'boxes', 'bus': 'buses', 'baby': 'babies', 'leaf': 'leaves', 'child': 'children', 'mouse': 'mice', 'tooth': 'teeth', 'foot': 'feet', 'dish': 'dishes', 'fox': 'foxes',
 'city': 'cities', 'knife': 'knives', 'man': 'men', 'woman': 'women', 'sheep': 'sheep', 'potato': 'potatoes', 'tomato': 'tomatoes', 'wolf': 'wolves', 'lady': 'ladies', 'toy': 'toys', 'church': 'churches', 'brush': 'brushes',
 'party': 'parties', 'key': 'keys', 'goose': 'geese', 'fish': 'fish', 'half': 'halves', 'shelf': 'shelves', 'witch': 'witches', 'glass': 'glasses', 'story': 'stories', 'day': 'days', 'person': 'people', 'hero': 'heroes', 'deer': 'deer', 'cactus': 'cacti', 'roof': 'roofs', 'chief': 'chiefs'}
PAST = {'jump': 'jumped', 'play': 'played', 'go': 'went', 'see': 'saw', 'run': 'ran', 'eat': 'ate', 'swim': 'swam', 'hop': 'hopped', 'cry': 'cried', 'write': 'wrote', 'take': 'took', 'buy': 'bought', 'think': 'thought',
 'catch': 'caught', 'fly': 'flew', 'drink': 'drank', 'make': 'made', 'stop': 'stopped', 'carry': 'carried', 'teach': 'taught', 'bring': 'brought', 'sing': 'sang', 'give': 'gave', 'come': 'came', 'find': 'found', 'tell': 'told',
 'sit': 'sat', 'begin': 'began', 'break': 'broke', 'choose': 'chose', 'drive': 'drove', 'fall': 'fell', 'feel': 'felt', 'hide': 'hid', 'keep': 'kept', 'leave': 'left', 'ride': 'rode', 'shake': 'shook', 'sleep': 'slept', 'speak': 'spoke',
 'steal': 'stole', 'throw': 'threw', 'wake': 'woke', 'wear': 'wore', 'win': 'won', 'plan': 'planned', 'hurry': 'hurried', 'smile': 'smiled', 'grab': 'grabbed', 'study': 'studied', 'dance': 'danced', 'climb': 'climbed'}
OPP = [('hot', 'cold'), ('big', 'small'), ('happy', 'sad'), ('up', 'down'), ('fast', 'slow'), ('open', 'closed'), ('full', 'empty'), ('light', 'dark'), ('early', 'late'), ('strong', 'weak'), ('wet', 'dry'), ('old', 'new'),
 ('top', 'bottom'), ('day', 'night'), ('loud', 'quiet'), ('first', 'last'), ('in', 'out'), ('hard', 'soft'), ('rich', 'poor'), ('clean', 'dirty'), ('long', 'short'), ('thick', 'thin'), ('young', 'old'), ('push', 'pull'),
 ('ancient', 'modern'), ('generous', 'mean'), ('include', 'exclude'), ('rough', 'smooth'), ('increase', 'decrease'), ('arrive', 'depart'), ('brave', 'cowardly'), ('visible', 'invisible'), ('victory', 'defeat'), ('expand', 'shrink'),
 ('accept', 'refuse'), ('permanent', 'temporary'), ('scarce', 'plentiful'), ('artificial', 'natural'), ('maximum', 'minimum'), ('reveal', 'conceal'), ('praise', 'criticise'), ('optimistic', 'pessimistic'), ('ascend', 'descend'), ('innocent', 'guilty')]
SYN = [('big', 'large'), ('happy', 'glad'), ('little', 'tiny'), ('quick', 'fast'), ('begin', 'start'), ('shout', 'yell'), ('look', 'gaze'), ('angry', 'furious'), ('scared', 'frightened'), ('clever', 'intelligent'),
 ('enormous', 'gigantic'), ('whisper', 'murmur'), ('brave', 'courageous'), ('tired', 'exhausted'), ('rare', 'uncommon'), ('wealthy', 'rich'), ('end', 'finish'), ('shut', 'close'), ('cold', 'chilly'), ('jump', 'leap'),
 ('silly', 'foolish'), ('kind', 'caring'), ('easy', 'simple'), ('sad', 'unhappy'), ('pretty', 'beautiful'), ('help', 'assist'), ('choose', 'select'), ('quiet', 'silent'), ('wet', 'damp'), ('grab', 'seize'),
 ('ancient', 'old'), ('reply', 'answer'), ('difficult', 'hard'), ('famous', 'well-known'), ('fix', 'repair'), ('hurry', 'rush'), ('odd', 'strange'), ('weep', 'sob'), ('glance', 'peek'), ('vast', 'huge'),
 ('reluctant', 'unwilling'), ('abundant', 'plentiful'), ('vanish', 'disappear'), ('peculiar', 'unusual'), ('furious', 'enraged'), ('diligent', 'hard-working'), ('ponder', 'think'), ('fragile', 'delicate'), ('elated', 'overjoyed'), ('timid', 'shy')]
RHYME = [['cat', 'hat', 'mat', 'bat', 'sat'], ['pig', 'big', 'dig', 'wig', 'fig'], ['sun', 'run', 'fun', 'bun', 'won'], ['bed', 'red', 'fed', 'shed', 'said'], ['cake', 'lake', 'make', 'bake', 'snake'],
 ['light', 'night', 'bite', 'kite', 'white'], ['moon', 'spoon', 'soon', 'noon', 'tune'], ['tree', 'bee', 'see', 'key', 'sea'], ['book', 'look', 'cook', 'hook', 'took'], ['ring', 'king', 'sing', 'wing', 'thing'],
 ['boat', 'coat', 'goat', 'note', 'wrote'], ['rain', 'train', 'plane', 'chain', 'lane'], ['star', 'car', 'far', 'jar', 'bar'], ['frog', 'log', 'dog', 'fog', 'jog'], ['mouse', 'house', 'blouse', 'grouse', 'spouse']]
SYLL = [('cat', 1), ('dog', 1), ('sun', 1), ('rabbit', 2), ('pencil', 2), ('window', 2), ('tiger', 2), ('garden', 2), ('banana', 3), ('elephant', 3), ('dinosaur', 3), ('umbrella', 3), ('computer', 3), ('butterfly', 3),
 ('caterpillar', 4), ('watermelon', 4), ('helicopter', 4), ('television', 4), ('alligator', 4), ('hippopotamus', 5), ('school', 1), ('jumping', 2), ('beautiful', 3), ('kangaroo', 3), ('calculator', 4)]
PH = {'sh': 'ship shop fish shell brush sheep'.split(), 'ch': 'chip chin lunch chair cheese bench'.split(), 'th': 'thin moth bath thumb three teeth'.split(), 'ee': 'tree bee feet green sleep seed'.split(),
 'oo': 'moon spoon food roof zoo boot'.split(), 'ai': 'rain tail snail paint train wait'.split(), 'oa': 'boat coat road soap goat toast'.split(), 'igh': 'night light high bright fight sigh'.split(), 'ar': 'car star park farm card shark'.split(), 'or': 'fork corn horse storm short sport'.split()}
SPELL = {1: 'the said was you they are my here like have come some'.split(),
 2: 'because people friend could would should water again every after many beautiful'.split(),
 3: 'answer believe caught different early enough February guard heard island knowledge minute'.split(),
 4: 'accident actually address breath business calendar centre certain difficult disappear experience famous'.split(),
 5: 'accommodate achieve aggressive amateur ancient apparent attached available bargain category committee communicate'.split(),
 6: 'conscience conscious controversy convenience correspond criticise curiosity definite desperate determined embarrass environment'.split()}
def misspell(w, r):
    out = set()
    for i in range(len(w) - 1):
        if w[i] == w[i + 1]: out.add(w[:i] + w[i + 1:])
    if 'ie' in w: out.add(w.replace('ie', 'ei', 1))
    if 'ei' in w: out.add(w.replace('ei', 'ie', 1))
    for a, b in [('c', 's'), ('s', 'c'), ('ph', 'f'), ('ou', 'ow'), ('e', 'a'), ('a', 'e'), ('i', 'y'), ('ent', 'ant'), ('ise', 'ize'), ('our', 'or'), ('k', 'c')]:
        if a in w: out.add(w.replace(a, b, 1))
    for i in range(1, len(w) - 1):
        if w[i] in 'bcdfgklmnprst' and w[i] != w[i - 1] and (i + 1 >= len(w) or w[i] != w[i + 1]): out.add(w[:i] + w[i] + w[i:]); break
    for i in range(1, len(w) - 1):
        if w[i] in 'aeiou': out.add(w[:i] + w[i + 1:]); break
    out.discard(w)
    return list(out)
HOMO = [('there', 'their', "they're", '____ coats are on the hook.', 'their'), ('there', 'their', "they're", 'Put the box over ____.', 'there'), ('there', 'their', "they're", '____ going to the park later.', "they're"),
 ('to', 'too', 'two', 'I have ____ brothers.', 'two'), ('to', 'too', 'two', 'This soup is ____ hot.', 'too'), ('to', 'too', 'two', 'We walked ____ the shop.', 'to'), ('see', 'sea', None, 'Fish swim in the ____.', 'sea'),
 ('hear', 'here', None, 'Come over ____!', 'here'), ('hear', 'here', None, 'I can ____ the birds.', 'hear'), ('write', 'right', None, 'Turn ____ at the corner.', 'right'), ('knew', 'new', None, 'I got ____ shoes.', 'new'),
 ('knight', 'night', None, 'The owl hunts at ____.', 'night'), ('blue', 'blew', None, 'The wind ____ my hat off.', 'blew'), ('pair', 'pear', None, 'I ate a juicy ____.', 'pear'), ('flour', 'flower', None, 'Bake bread with ____.', 'flour'),
 ('whether', 'weather', None, 'The ____ is sunny today.', 'weather'), ("it's", 'its', None, 'The dog wagged ____ tail.', 'its'), ("it's", 'its', None, '____ raining again.', "it's"), ('your', "you're", None, '____ my best friend.', "you're"),
 ('your', "you're", None, 'Is this ____ bag?', 'your'), ('accept', 'except', None, 'Everyone came ____ Tom.', 'except'), ('affect', 'effect', None, 'The rain had a big ____ on the match.', 'effect'), ('affect', 'effect', None, 'Noise can ____ your sleep.', 'affect'),
 ('principal', 'principle', None, 'The school ____ gave a speech.', 'principal'), ('stationary', 'stationery', None, 'The car was ____ at the lights.', 'stationary'), ('passed', 'past', None, 'We walked ____ the old mill.', 'past'),
 ('passed', 'past', None, 'She ____ her exam.', 'passed'), ('aloud', 'allowed', None, 'Phones are not ____ in class.', 'allowed'), ('break', 'brake', None, 'Press the ____ to stop the bike.', 'brake'), ('piece', 'peace', None, 'Can I have a ____ of cake?', 'piece')]
PREF = {'un': 'happy kind lock tidy fair well safe zip done able'.split(), 'dis': 'agree like appear obey honest connect trust please'.split(), 're': 'build play write fill visit heat turn read'.split(),
 'mis': 'spell behave lead understand place'.split(), 'pre': 'view heat pay school historic'.split(), 'im': 'possible patient polite perfect mature'.split(), 'in': 'correct visible active complete secure'.split(),
 'il': 'legal logical literate'.split(), 'ir': 'regular responsible relevant'.split(), 'over': 'flow cook sleep load'.split(), 'anti': 'clockwise social septic'.split(), 'auto': 'graph pilot biography'.split()}
REAL = set('overplay overheat replace misplace reread misread repay overpay overwrite rewrite prepay reconnect disconnect unsafe misuse overload reload unload overcook precook unlock relock unfair untidy unkind replay misbehave mistrust distrust overdone undone redone rebuild prebuild unwell overflow overturn return reappear disappear'.split())
SUFF = [('care', 'ful', 'careful'), ('hope', 'less', 'hopeless'), ('kind', 'ness', 'kindness'), ('enjoy', 'ment', 'enjoyment'), ('quick', 'ly', 'quickly'), ('happy', 'ness', 'happiness'), ('happy', 'ly', 'happily'),
 ('beauty', 'ful', 'beautiful'), ('teach', 'er', 'teacher'), ('wash', 'able', 'washable'), ('danger', 'ous', 'dangerous'), ('fame', 'ous', 'famous'), ('inform', 'ation', 'information'), ('act', 'ion', 'action'),
 ('comfort', 'able', 'comfortable'), ('humour', 'ous', 'humorous'), ('sense', 'ible', 'sensible'), ('electric', 'ian', 'electrician'), ('magic', 'ian', 'magician'), ('excite', 'ment', 'excitement'), ('gentle', 'ly', 'gently'),
 ('basic', 'ally', 'basically'), ('child', 'hood', 'childhood'), ('friend', 'ship', 'friendship'), ('pay', 'ment', 'payment'), ('large', 'est', 'largest'), ('big', 'er', 'bigger'), ('hop', 'ing', 'hopping'), ('make', 'ing', 'making'), ('fly', 'es', 'flies')]
CONTR = [('do not', "don't"), ('can not', "can't"), ('I am', "I'm"), ('it is', "it's"), ('we will', "we'll"), ('they are', "they're"), ('she is', "she's"), ('did not', "didn't"), ('would not', "wouldn't"), ('I have', "I've"),
 ('you are', "you're"), ('could not', "couldn't"), ('will not', "won't"), ('should have', "should've"), ('he would', "he'd"), ('let us', "let's"), ('is not', "isn't"), ('they have', "they've")]
COMP = [('tall', 'taller', 'tallest'), ('big', 'bigger', 'biggest'), ('happy', 'happier', 'happiest'), ('fast', 'faster', 'fastest'), ('good', 'better', 'best'), ('bad', 'worse', 'worst'), ('funny', 'funnier', 'funniest'),
 ('hot', 'hotter', 'hottest'), ('small', 'smaller', 'smallest'), ('beautiful', 'more beautiful', 'most beautiful'), ('far', 'further', 'furthest'), ('little', 'less', 'least'), ('brave', 'braver', 'bravest'), ('noisy', 'noisier', 'noisiest')]
NAMES = ['Sara', 'Omar', 'Lily', 'Yusuf', 'Mia', 'Ali', 'Zara', 'Leo', 'Noor', 'Adam', 'Hana', 'Sam']
PLACES = ['Cairo', 'London', 'Dubai', 'Paris', 'Nairobi', 'Tokyo', 'Khartoum', 'Riyadh']
DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
STATE = ['the dog barked at the postman', 'my sister likes painting', 'we went to the beach', 'the train was late', 'it rained all night', 'the class planted seeds', 'grandad told a funny story', 'the shop opens at nine']
QUES = ['where is my bag', 'can you help me', 'what time is it', 'who ate the cake', 'why is the sky blue', 'how old are you', 'when does the film start', 'which book is yours']
CMD = ['close the door', 'wash your hands', 'sit down please', 'pass me the salt', 'turn off the light', 'line up quietly', 'tidy your room', 'listen carefully']
EXCL = ['what a huge wave', 'how beautiful the sunset is', 'what a mess', 'how fast she runs', 'what an amazing goal']
FIG = {'simile': ['as cold as ice', 'as busy as a bee', 'ran like the wind', 'as light as a feather', 'swam like a fish', 'as brave as a lion', 'her eyes shone like stars', 'as quiet as a mouse'],
 'metaphor': ['the classroom was a zoo', 'time is a thief', 'he is a night owl', 'her heart was a stone', 'the snow was a white blanket', 'life is a rollercoaster', 'the moon was a silver coin'],
 'personification': ['the wind whispered', 'the sun smiled down', 'the leaves danced', 'the old door groaned', 'the stars winked', 'the river sang softly', 'thunder grumbled overhead'],
 'alliteration': ['slippery slimy snake', 'big brown bear', 'Peter picked plums', 'wild wet wind', 'six sizzling sausages', 'clever cats climb'],
 'onomatopoeia': ['buzz', 'crash', 'sizzle', 'hiss', 'splash', 'bang', 'whoosh', 'crackle', 'thud']}
DEF = [('enormous', 'very big'), ('timid', 'shy and easily scared'), ('ancient', 'very old'), ('furious', 'very angry'), ('exhausted', 'very tired'), ('fragile', 'easily broken'), ('generous', 'happy to give'),
 ('curious', 'wanting to know'), ('drowsy', 'sleepy'), ('peculiar', 'strange'), ('vast', 'very wide or large'), ('wander', 'walk with no fixed plan'), ('gleam', 'shine softly'), ('swift', 'quick'), ('soar', 'fly high'),
 ('cautious', 'careful to avoid danger'), ('reluctant', 'not wanting to do something'), ('abandon', 'leave behind for good'), ('triumph', 'a great success'), ('nimble', 'quick and light in movement'),
 ('gloomy', 'dark or sad'), ('hasty', 'done too quickly'), ('loyal', 'always supporting someone'), ('marvellous', 'wonderful'), ('obstacle', 'something in the way'), ('predict', 'say what will happen'), ('scarce', 'hard to find'),
 ('tremble', 'shake slightly'), ('vivid', 'bright and clear'), ('weary', 'tired'), ('anxious', 'worried'), ('brittle', 'hard but easily snapped'), ('dense', 'thick and close together'), ('elegant', 'graceful and stylish'),
 ('inquisitive', 'eager to find things out'), ('meagre', 'small in amount'), ('obstinate', 'stubborn'), ('ominous', 'suggesting something bad will happen'), ('resilient', 'able to recover quickly'), ('serene', 'calm and peaceful')]
FACT = ['Paris is the capital of France.', 'Water boils at 100 °C.', 'Spiders have eight legs.', 'The Nile is a river in Africa.', 'There are seven days in a week.', 'Bees make honey.', 'The Moon orbits the Earth.', 'Penguins cannot fly.', 'A triangle has three sides.', 'The school opened in 1998.']
OPIN = ['Paris is the most beautiful city.', 'Maths is the best subject.', 'Spiders are horrible.', 'Football is more fun than tennis.', 'Summer is the nicest season.', 'Honey tastes better than jam.', 'This film is boring.', 'Cats make the best pets.', 'Homework is a waste of time.', 'Blue is a lovely colour.']
TEXTS = [('recipe', 'ingredients and numbered steps'), ('newspaper report', 'headline, who/what/when/where and quotes'), ('letter', 'greeting such as “Dear …” and a sign-off'), ('poem', 'lines, rhythm and often rhyme'),
 ('instructions', 'bossy (imperative) verbs and ordered steps'), ('diary', 'first person, past tense and feelings'), ('dictionary', 'words in alphabetical order with meanings'), ('advert', 'persuasive slogans and offers'),
 ('biography', 'the life story of a real person in third person'), ('fairy tale', 'once upon a time, magic and a happy ending'), ('play script', 'characters’ names, dialogue and stage directions'), ('non-chronological report', 'facts in sections with subheadings')]
FORMAL = ['I would be grateful for your help.', 'Please find the report attached.', 'We regret to inform you of the delay.', 'Pupils must arrive by 8 am.', 'I am writing to request information.', 'Thank you for your prompt reply.']
INFORMAL = ['Hey, wanna hang out?', 'Cheers for that!', 'Gonna be late, sorry!', 'That film was awesome.', 'See ya later!', 'No worries, mate.']

# ---------- generators ----------
def g_class(g, k, kinds):
    banks = {'noun': NOUN, 'verb': VERB, 'adjective': ADJ, 'adverb': ADV, 'pronoun': PRON, 'preposition': PREP, 'conjunction': CONJ}
    out = []
    for i in range(k):
        kd = kinds[i % len(kinds)]; right = g.pick(banks[kd]); wrong = [g.pick(banks[o]) for o in kinds if o != kd] + [g.pick(banks[o]) for o in banks if o not in kinds and o != kd]
        out.append(g.mc(f'Which word is {"an" if kd[0] in "aeiou" else "a"} {kd}?', right, wrong))
    for i in range(k // 4):
        ks = g.sample(kinds, min(3, len(kinds)))
        out.append(C('Sort the words by word class.', {f'{x.capitalize()}s': g.sample(banks[x], 3) for x in ks}))
    return out

def g_plural(g, k):
    out = []
    for w in g.sample(list(PLURAL), k):
        p = PLURAL[w]; wrong = [w + 's', w + 'es', (w[:-1] + 'ies') if w.endswith('y') else w + 'ies', (w[:-1] + 'ves') if w.endswith('f') else w + 'en', w]
        out.append(g.mc(f'What is the plural of “{w}”?', p, wrong))
    return out

def g_past(g, k):
    out = []
    for i, v in enumerate(g.sample(list(PAST), k)):
        p = PAST[v]; wrong = [v + 'ed', v + 'd', v + 's', v + 'ing', v + v[-1] + 'ed', p + 'ed']
        if i % 3 == 2: out.append(F(f'Yesterday I ____ ({v}).', [p]))
        else: out.append(g.mc(f'Choose the past tense of “{v}”.', p, wrong))
    return out

def g_opp(g, k, lo, hi):
    out, pool = [], OPP[lo:hi]
    for a, b in g.sample(pool, k):
        out.append(g.mc(f'What is the opposite of “{a}”?', b, [x[1] for x in pool] + [x[0] for x in pool if x[0] != a]))
    return out

def g_syn(g, k, lo, hi):
    out, pool = [], SYN[lo:hi]
    for a, b in g.sample(pool, k):
        out.append(g.mc(f'Which word means almost the same as “{a}”?', b, [x[1] for x in pool] + [o for _, o in OPP[:20]]))
    if len(pool) >= 4:
        for _ in range(k // 5): out.append(MT('Match each word to a word with a similar meaning.', g.sample(pool, 4)))
    return out

def g_rhyme(g, k):
    out = []
    for _ in range(k):
        fam = g.pick(RHYME); a, b = g.sample(fam, 2); others = [w for f in RHYME if f is not fam for w in f]
        out.append(g.mc(f'Which word rhymes with “{a}”?', b, others))
    return out

def g_syll(g, k):
    out = []
    for w, n in g.sample(SYLL, k):
        out.append(M(f'How many syllables are in “{w}”?', ['1', '2', '3', '4', '5'] if n == 5 else ['1', '2', '3', '4'], str(n)))
    return out

def g_phon(g, k):
    out = []
    keys = list(PH)
    for i in range(k):
        s = g.pick(keys); right = g.pick(PH[s]); wrong = [g.pick(PH[o]) for o in keys if o != s]
        out.append(g.mc(f'Which word has the “{s}” sound?', right, wrong))
    for _ in range(k // 5):
        a, b = g.sample(keys, 2); out.append(C('Sort the words by sound.', {f'“{a}”': g.sample(PH[a], 3), f'“{b}”': g.sample(PH[b], 3)}))
    return out

def g_spell(g, stages, k):
    out = []
    words = [w for s in stages for w in SPELL[s]]
    for w in g.sample(words, k):
        bad = misspell(w, g)
        if len(bad) >= 3: out.append(g.mc('Which word is spelled correctly?', w, bad))
    return out

def g_alpha(g, k, src):
    out = []
    for _ in range(k):
        ws = g.sample(src, 4)
        if len({w[0] for w in ws}) < 4 and len(ws[0]) < 3: continue
        out.append(O('Put the words in alphabetical order.', sorted(ws, key=str.lower)))
    return out

def g_homo(g, k):
    out = []
    for a, b, c, s, r in g.sample(HOMO, k):
        o = [x for x in (a, b, c) if x]
        out.append(M(f'Choose the right word: {s}', o, r))
    return out

def g_prefix(g, k, keys):
    out = []
    for i in range(k):
        p = g.pick(keys); w = g.pick(PREF[p])
        if i % 2: out.append(F(f'Add a prefix to “{w}” to make a new word: ____{w}', [p], explain=f'{p} + {w} = {p}{w}'))
        else:
            ok = {q + w for q in PREF if w in PREF[q]} | REAL
            out.append(g.mc(f'Which prefix can go before “{w}”?', p, [x for x in list(keys) + ['un', 're', 'dis', 'im', 'mis', 'pre'] if x + w not in ok and x != p]))
    return out

def g_suffix(g, k):
    out = []
    for b, s, r in g.sample(SUFF, k):
        wrong = [b + s, b + s + s[-1], r[:-1], r + 'l', r.replace('i', 'y', 1)]
        out.append(g.mc(f'Add “{s}” to “{b}”. Which spelling is correct?', r, wrong))
    return out

def g_contr(g, k):
    out = []
    for i, (a, b) in enumerate(g.sample(CONTR, k)):
        wrong = [b.replace("'", ''), b.replace("'", '') [:-1] + "'" + b.replace("'", '')[-1], a.replace(' ', "'"), b[:-2] + "'" + b[-2:] if len(b) > 4 else b + "'s"]
        if i % 2: out.append(g.mc(f'What is the short form of “{a}”?', b, wrong))
        else: out.append(g.mc(f'What does “{b}” stand for?', a, [x[0] for x in CONTR]))
    return out

def g_comp(g, k):
    out = []
    for i, (b, c, s) in enumerate(g.sample(COMP, k)):
        if i % 2: out.append(g.mc(f'Which word compares two things? ({b})', c, [s, b + 'er', b + 'est', 'more ' + c]))
        else: out.append(g.mc(f'“She is the ____ in the class.” ({b})', s, [c, b + 'est', 'most ' + b, b]))
    return out

def cap(s): return s[0].upper() + s[1:]
def g_sentence_type(g, k):
    out = []
    for i in range(k):
        kind = i % 4; base = g.pick([STATE, QUES, CMD, EXCL][kind]); mark = '.?.!'[kind]
        s = cap(base) + mark
        out.append(M(f'What type of sentence is this? “{s}”', ['statement', 'question', 'command', 'exclamation'], ['statement', 'question', 'command', 'exclamation'][kind]))
    return out

def g_punct(g, k):
    out = []
    for i in range(k):
        if i % 2:
            b = g.pick(QUES); r = cap(b) + '?'; w = [b + '?', cap(b) + '.', cap(b)]
            out.append(g.mc('Which sentence is punctuated correctly?', r, w))
        else:
            nm, pl, d = g.pick(NAMES), g.pick(PLACES), g.pick(DAYS)
            r = f'On {d}, {nm} flew to {pl}.'; w = [f'on {d}, {nm} flew to {pl}.', f'On {d.lower()}, {nm} flew to {pl}.', f'On {d}, {nm.lower()} flew to {pl.lower()}.', f'On {d}, {nm} flew to {pl}']
            out.append(g.mc('Which sentence uses capital letters and punctuation correctly?', r, w))
    return out

def g_speech(g, k):
    out = []
    lines = ['Come inside', 'Where are my keys', 'Look at that rainbow', 'I am hungry', 'Hurry up', 'Can we go now', 'That was amazing']
    for _ in range(k):
        l = g.pick(lines); n = g.pick(NAMES); end = '?' if l.split()[0] in ('Where', 'Can') else '!' if l.split()[0] in ('Look', 'Hurry', 'That') else ','
        r = f'“{l}{end}” said {n}.'; w = [f'“{l}” said {n}{end}', f'{l}{end} said {n}.', f'“{l}{end} said {n}.”', f'“{l}{end}” Said {n}.']
        out.append(g.mc('Which sentence punctuates the speech correctly?', r, w))
    return out

def g_apos(g, k):
    out = []
    owners = [('girl', 'girls'), ('dog', 'dogs'), ('teacher', 'teachers'), ('boy', 'boys'), ('cat', 'cats')]
    items = ['bag', 'ball', 'book', 'bowl', 'coat']
    for i in range(k):
        s, p = g.pick(owners); it = g.pick(items)
        if i % 2: out.append(g.mc(f'Show that the {it} belongs to one {s}.', f"the {s}'s {it}", [f'the {s}s {it}', f"the {s}s' {it}", f"the {s}'{it}"]))
        else: out.append(g.mc(f'Show that the {it}s belong to several {p}.', f"the {p}' {it}s", [f"the {p}'s {it}s", f"the {s}'s {it}s", f'the {p} {it}s']))
    return out

def g_conj(g, k):
    frames = [('I was cold', 'I put on a jumper', 'so'), ('I wanted to play outside', 'it was raining', 'but'), ('We stayed inside', 'it was raining', 'because'), ('You can have juice', 'you can have milk', 'or'),
     ('I brushed my teeth', 'I went to bed', 'and'), ('She kept running', 'she was tired', 'although'), ('Wait here', 'I come back', 'until'), ('We will go to the park', 'it stops raining', 'if'),
     ('He read a book', 'he waited for the bus', 'while'), ('You cannot play', 'you finish your homework', 'unless')]
    out = []
    for a, b, c in g.sample(frames, k):
        out.append(g.mc(f'Choose the best joining word: “{a} ____ {b}.”', c, ['so', 'but', 'because', 'or', 'and', 'although', 'if', 'until']))
    return out

def g_fig(g, k):
    out = []
    kinds = list(FIG)
    for i in range(k):
        kd = g.pick(kinds); ex = g.pick(FIG[kd])
        out.append(M(f'Which technique is used in “{ex}”?', kinds, kd))
    return out

def g_def(g, k, lo, hi):
    out, pool = [], DEF[lo:hi]
    for i, (w, d) in enumerate(g.sample(pool, k)):
        if i % 2: out.append(g.mc(f'What does “{w}” mean?', d, [x[1] for x in pool]))
        else: out.append(g.mc(f'Which word means “{d}”?', w, [x[0] for x in pool]))
    for _ in range(k // 6): out.append(MT('Match each word to its meaning.', g.sample(pool, 4)))
    return out

def g_factop(g, k):
    out = []
    for i in range(k):
        if i % 3 == 2: out.append(C('Sort the sentences.', {'Fact': g.sample(FACT, 2), 'Opinion': g.sample(OPIN, 2)}))
        else:
            s = g.pick(FACT if i % 2 else OPIN); out.append(M(f'Is this a fact or an opinion? “{s}”', ['fact', 'opinion'], 'fact' if s in FACT else 'opinion'))
    return out

def g_texts(g, k):
    out = []
    for i, (t, f) in enumerate(g.sample(TEXTS, k)):
        if i % 2: out.append(g.mc(f'Which type of text usually has {f}?', t, [x[0] for x in TEXTS]))
        else: out.append(g.mc(f'What features would you expect in a {t}?', f, [x[1] for x in TEXTS]))
    return out

def g_formal(g, k):
    out = []
    for i in range(k):
        if i % 3 == 2: out.append(C('Sort the sentences.', {'Formal': g.sample(FORMAL, 2), 'Informal': g.sample(INFORMAL, 2)}))
        else: out.append(g.mc('Which sentence is the most formal?', g.pick(FORMAL), INFORMAL))
    return out

def g_order_story(g, k):
    stories = [['Ben woke up late.', 'He rushed to get dressed.', 'He ran to the bus stop.', 'The bus had already gone.'],
     ['Mum mixed flour, eggs and milk.', 'She poured the mix into a tin.', 'The cake baked in the oven.', 'We ate it after dinner.'],
     ['A seed was planted.', 'Rain watered the soil.', 'A green shoot appeared.', 'A sunflower bloomed.'],
     ['The knight left the castle.', 'He crossed the dark forest.', 'He found the dragon’s cave.', 'He made friends with the dragon.'],
     ['Put on your shoes.', 'Walk to the door.', 'Open the door.', 'Step outside.'],
     ['The caterpillar hatched from an egg.', 'It ate lots of leaves.', 'It made a chrysalis.', 'A butterfly came out.']]
    return [O('Put the sentences in the right order.', s) for s in g.sample(stories, k)]

def g_improve(g, k):
    frames = [('The dog went across the road.', 'dashed', ['went', 'was', 'had']), ('The food was nice.', 'delicious', ['nice', 'okay', 'good']), ('She said, “Help!”', 'screamed', ['said', 'told', 'went']),
     ('The house was big.', 'enormous', ['big', 'fine', 'there']), ('He looked at the stars.', 'gazed', ['looked', 'saw', 'had']), ('It was a bad storm.', 'ferocious', ['bad', 'big', 'nice']),
     ('The baby cried.', 'wailed', ['cried', 'did', 'went']), ('They walked up the hill slowly.', 'trudged', ['walked', 'went', 'got'])]
    out = []
    for s, r, w in g.sample(frames, k):
        out.append(g.mc(f'Which word would make this sentence more powerful? “{s}”', r, w))
    return out

def g_voice(g, k):
    pairs = [('The cat chased the mouse.', 'The mouse was chased by the cat.'), ('Sam broke the vase.', 'The vase was broken by Sam.'), ('The chef cooked the meal.', 'The meal was cooked by the chef.'),
     ('The storm destroyed the bridge.', 'The bridge was destroyed by the storm.'), ('Our class won the prize.', 'The prize was won by our class.'), ('The wind blew the leaves.', 'The leaves were blown by the wind.')]
    out = []
    for i, (a, p) in enumerate(g.sample(pairs, k)):
        s = g.pick([a, p]); out.append(M(f'Is this sentence active or passive? “{s}”', ['active', 'passive'], 'active' if s == a else 'passive'))
    return out

def g_tense(g, k):
    out = []
    v = [('walk', 'walked', 'will walk', 'is walking'), ('play', 'played', 'will play', 'is playing'), ('cook', 'cooked', 'will cook', 'is cooking'), ('paint', 'painted', 'will paint', 'is painting'), ('jump', 'jumped', 'will jump', 'is jumping')]
    for i in range(k):
        b, p, f, c = g.pick(v); n = g.pick(NAMES); form = i % 3
        s = [f'{n} {p} home.', f'{n} {f} home.', f'{n} {c} now.'][form]
        out.append(M(f'Which tense is this? “{s}”', ['past', 'future', 'present progressive', 'present simple'], ['past', 'future', 'present progressive'][form]))
    return out

def g_clause(g, k):
    S = [('When the bell rang', 'the children ran outside'), ('Although it was late', 'we kept reading'), ('Because she was hungry', 'Lina ate an apple'), ('If it snows', 'school will close'),
     ('After the match finished', 'the fans went home'), ('Before he left', 'Tom locked the door'), ('While the cake baked', 'we washed up'), ('Unless you hurry', 'you will miss the bus')]
    out = []
    for i, (sub, main) in enumerate(g.sample(S, k)):
        s = f'{sub}, {main}.'
        if i % 2: out.append(M(f'Which part is the main clause? “{s}”', [main, sub, sub.split()[0], main.split()[-1]], main))
        else: out.append(M(f'Which part is the subordinate clause? “{s}”', [sub, main, main.split()[0], sub.split()[-1]], sub))
    return out

def g_modal(g, k):
    out = []
    for i in range(k):
        out.append(g.mc('Which modal verb shows the most certainty?', g.pick(['will', 'must']), ['might', 'could', 'may']))
        out.append(g.mc('Which modal verb shows possibility, not certainty?', g.pick(['might', 'could', 'may']), ['will', 'must', 'shall']))
    return out[:k]

# ---------- passages ----------
from passages import PASSAGES
def g_read(stage):
    out = []
    for st, title, text, qs in PASSAGES:
        if st != stage: continue
        head = f'Read “{title}”.\n\n{text}\n\n'
        for x in qs:
            x = dict(x); x['q'] = head + x['q']; out.append(x)
    return out

def plan(stage, uid, g):
    r = lambda: g_read(stage) + g_factop(g, 8 + stage) + g_texts(g, 6 + stage) + g_def(g, 8 + stage * 2, 0, 12 + stage * 5)
    P = {
     1: {'phonics': lambda: g_phon(g, 40) + g_rhyme(g, 30) + g_syll(g, 10),
         'letters': lambda: g_alpha(g, 20, NOUN[:12] + ['ant', 'egg', 'owl', 'yak', 'zip']) + g_spell(g, [1], 12) + g_plural(g, 18) + [M(f'Which letter comes after “{c}”?', *(lambda o, a: (o, a))([chr(ord(c) + d) for d in (1, -1, 2, 3)], chr(ord(c) + 1))) for c in 'bcdfghjklmnprst'],
         'sentences': lambda: g_class(g, 30, ['noun', 'verb', 'adjective']) + g_punct(g, 16) + g_opp(g, 18, 0, 24) + g_sentence_type(g, 10),
         'reading': r, 'writing': lambda: g_order_story(g, 6) + g_improve(g, 6) + g_texts(g, 6) + g_syn(g, 10, 0, 14)},
     2: {'phonics': lambda: g_phon(g, 30) + g_spell(g, [1, 2], 20) + g_syll(g, 14) + g_suffix(g, 12) + g_plural(g, 16),
         'grammar': lambda: g_class(g, 32, ['noun', 'verb', 'adjective', 'adverb']) + g_past(g, 24) + g_comp(g, 10) + g_conj(g, 8),
         'punct': lambda: g_sentence_type(g, 24) + g_punct(g, 20) + g_contr(g, 10),
         'reading': r, 'writing': lambda: g_order_story(g, 6) + g_improve(g, 8) + g_syn(g, 20, 0, 24) + g_opp(g, 16, 0, 28)},
     3: {'spell': lambda: g_spell(g, [2, 3], 24) + g_prefix(g, 20, ['un', 'dis', 're', 'mis', 'pre']) + g_suffix(g, 20) + g_homo(g, 18) + g_plural(g, 14),
         'grammar': lambda: g_class(g, 30, ['noun', 'verb', 'adjective', 'adverb', 'pronoun', 'preposition']) + g_past(g, 20) + g_conj(g, 10) + g_tense(g, 12) + g_comp(g, 8),
         'punct': lambda: g_speech(g, 16) + g_contr(g, 16) + g_apos(g, 14) + g_punct(g, 14) + g_sentence_type(g, 10),
         'reading': r, 'writing': lambda: g_improve(g, 8) + g_syn(g, 24, 0, 32) + g_opp(g, 18, 10, 36) + g_order_story(g, 6) + g_fig(g, 10)},
     4: {'spell': lambda: g_spell(g, [3, 4], 24) + g_prefix(g, 22, ['im', 'in', 'il', 'ir', 'mis', 'pre', 'dis']) + g_suffix(g, 20) + g_homo(g, 20) + g_plural(g, 16),
         'grammar': lambda: g_class(g, 30, ['noun', 'verb', 'adjective', 'adverb', 'pronoun', 'preposition', 'conjunction']) + g_clause(g, 8) + g_past(g, 18) + g_tense(g, 14) + g_conj(g, 10),
         'punct': lambda: g_speech(g, 18) + g_apos(g, 18) + g_contr(g, 14) + g_punct(g, 12),
         'reading': r, 'writing': lambda: g_fig(g, 24) + g_improve(g, 8) + g_syn(g, 24, 8, 40) + g_opp(g, 20, 20, 44) + g_formal(g, 8)},
     5: {'spell': lambda: g_spell(g, [4, 5], 24) + g_homo(g, 24) + g_suffix(g, 22) + g_prefix(g, 22, ['im', 'in', 'il', 'ir', 'anti', 'auto', 'over', 'mis']) + g_def(g, 12, 10, 30),
         'grammar': lambda: g_clause(g, 8) + g_modal(g, 14) + g_voice(g, 18) + g_tense(g, 14) + g_class(g, 24, ['noun', 'verb', 'adjective', 'adverb', 'pronoun', 'preposition', 'conjunction']) + g_conj(g, 10),
         'punct': lambda: g_speech(g, 16) + g_apos(g, 18) + g_contr(g, 14) + g_punct(g, 12),
         'reading': r, 'writing': lambda: g_fig(g, 28) + g_formal(g, 16) + g_syn(g, 24, 14, 50) + g_opp(g, 22, 24, 44) + g_improve(g, 8)},
     6: {'vocab': lambda: g_spell(g, [5, 6], 24) + g_def(g, 30, 14, 40) + g_homo(g, 24) + g_syn(g, 24, 20, 50) + g_opp(g, 22, 24, 44),
         'grammar': lambda: g_clause(g, 8) + g_voice(g, 18) + g_modal(g, 14) + g_tense(g, 14) + g_class(g, 28, ['noun', 'verb', 'adjective', 'adverb', 'pronoun', 'preposition', 'conjunction']) + g_conj(g, 10),
         'punct': lambda: g_speech(g, 16) + g_apos(g, 18) + g_contr(g, 14) + g_punct(g, 14),
         'reading': r, 'writing': lambda: g_fig(g, 30) + g_formal(g, 18) + g_improve(g, 8) + g_texts(g, 12) + g_order_story(g, 6)},
    }
    f = P.get(stage, {}).get(uid)
    return f() if f else []

def extra(stage, uid):
    return plan(stage, uid, R(stage * 7919 + sum(map(ord, uid))))
