"""Cambridge Primary ESL (stages 1-6): vocabulary, use of English, reading, writing, everyday English. Original items."""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qlib import *
from more_english import PLURAL, PAST, COMP, OPP, SYN, DEF, SPELL, misspell, NAMES

class R:
    def __init__(s, seed): s.r = random.Random(seed)
    def pick(s, xs): return s.r.choice(xs)
    def sample(s, xs, n): return s.r.sample(xs, min(n, len(xs)))
    def ri(s, a, b): return s.r.randint(a, b)
    def mc(s, q, right, wrong, k=3, why=None):
        w = [x for x in dict.fromkeys(wrong) if x != right]
        o = [right] + s.r.sample(w, min(k, len(w))); s.r.shuffle(o)
        return M(q, o, right, why)

TOPIC = {  # category: (min stage, words)
 'colour': (1, 'red blue green yellow pink purple orange brown black white grey'.split()),
 'animal': (1, 'cat dog cow horse sheep duck lion tiger monkey elephant rabbit snake bird fish'.split()),
 'fruit': (1, 'apple banana orange grape mango lemon pear peach cherry melon'.split()),
 'body part': (1, 'head arm leg hand foot nose mouth ear eye knee shoulder finger'.split()),
 'family member': (1, 'mother father sister brother grandma grandpa aunt uncle cousin baby'.split()),
 'school object': (1, 'pencil pen ruler rubber book bag desk chair board crayon scissors'.split()),
 'number word': (1, 'one two three four five six seven eight nine ten twelve twenty'.split()),
 'piece of clothing': (2, 'shirt dress skirt jacket coat hat scarf shoes socks trousers jumper'.split()),
 'food': (2, 'bread rice soup cheese egg chicken pasta salad pizza sandwich'.split()),
 'drink': (2, 'water milk juice tea coffee lemonade'.split()),
 'room in a house': (2, 'kitchen bedroom bathroom garden hall dining room living room'.split()),
 'weather word': (2, 'sunny rainy windy cloudy snowy stormy foggy hot cold'.split()),
 'day of the week': (2, 'Monday Tuesday Wednesday Thursday Friday Saturday Sunday'.split()),
 'job': (3, 'doctor teacher nurse farmer pilot chef driver police officer engineer dentist'.split()),
 'place in town': (3, 'hospital bank library museum cinema supermarket station park pharmacy post office'.split()),
 'means of transport': (3, 'bus train car bicycle plane boat taxi tram ship motorbike'.split()),
 'sport': (3, 'football tennis swimming basketball volleyball running cycling hockey'.split()),
 'month': (3, 'January February March April May June July August September October November December'.split()),
 'musical instrument': (4, 'piano guitar violin drum flute trumpet'.split()),
 'feeling': (4, 'happy sad angry worried excited bored nervous proud surprised'.split()),
 'natural feature': (5, 'mountain river lake forest desert island volcano valley waterfall ocean'.split()),
 'kitchen item': (5, 'fridge oven cooker sink kettle saucepan frying pan cupboard'.split()),
 'personality adjective': (6, 'friendly honest generous lazy polite rude patient shy confident'.split()),
 'environment word': (6, 'pollution recycling litter energy climate wildlife rubbish plastic'.split()),
}
OBJ = ['apple', 'egg', 'umbrella', 'orange', 'banana', 'book', 'elephant', 'hat', 'ice cream', 'owl', 'pencil', 'island', 'car', 'onion', 'dog', 'eraser', 'uniform', 'hour']
AN = {'apple', 'egg', 'umbrella', 'orange', 'elephant', 'ice cream', 'owl', 'island', 'onion', 'eraser', 'hour'}
THINGS = ['ball', 'cat', 'book', 'cup', 'bag', 'box', 'pen', 'shoe', 'hat', 'key']
PLACES_IN = [('in', 'inside'), ('on', 'on top of'), ('under', 'below'), ('next to', 'beside'), ('behind', 'at the back of'), ('in front of', 'before')]
FURN = ['table', 'bed', 'chair', 'sofa', 'desk', 'box', 'door', 'tree']
VERB3 = [('play', 'plays'), ('watch', 'watches'), ('go', 'goes'), ('study', 'studies'), ('read', 'reads'), ('swim', 'swims'), ('like', 'likes'), ('have', 'has'), ('do', 'does'), ('fly', 'flies'), ('wash', 'washes'), ('eat', 'eats')]
ING = [('run', 'running'), ('swim', 'swimming'), ('write', 'writing'), ('play', 'playing'), ('read', 'reading'), ('dance', 'dancing'), ('sit', 'sitting'), ('cook', 'cooking'), ('ride', 'riding'), ('sleep', 'sleeping')]
PP = [('see', 'seen'), ('eat', 'eaten'), ('go', 'been'), ('visit', 'visited'), ('write', 'written'), ('finish', 'finished'), ('take', 'taken'), ('break', 'broken'), ('fly', 'flown'), ('read', 'read'), ('do', 'done'), ('swim', 'swum')]
UNCOUNT = ['water', 'milk', 'rice', 'bread', 'money', 'sugar', 'juice', 'homework', 'information', 'time']
COUNT = ['apples', 'eggs', 'books', 'friends', 'chairs', 'pencils', 'students', 'cars', 'bananas', 'questions']

def g_vocab(g, stage, k):
    cats = [c for c, (s, _) in TOPIC.items() if s <= stage]; out = []
    for i in range(k):
        c = g.pick(cats); w = g.pick(TOPIC[c][1]); others = [x for o in cats if o != c for x in TOPIC[o][1]]
        if i % 3 == 0: out.append(g.mc(f'Which word is {"an" if c[0] in "aeiou" else "a"} {c}?', w, others))
        elif i % 3 == 1:
            ws = g.sample(TOPIC[c][1], 3); odd = g.pick(others); opts = ws + [odd]; g.r.shuffle(opts)
            out.append(M('Which word is the odd one out?', opts, odd, f'The other words are all {c}s.'))
        else:
            a, b = g.sample(cats, 2); out.append(C('Sort the words.', {a.capitalize() + 's': g.sample(TOPIC[a][1], 3), b.capitalize() + 's': g.sample(TOPIC[b][1], 3)}))
    return out

def g_articles(g, k):
    out = []
    for o in g.sample(OBJ, k):
        out.append(M(f'Choose: I have ____ {o}.', ['a', 'an'], 'an' if o in AN else 'a', 'Use “an” before a vowel sound.'))
    return out

def g_be(g, k):
    S = [('I', 'am'), ('You', 'are'), ('He', 'is'), ('She', 'is'), ('It', 'is'), ('We', 'are'), ('They', 'are')]
    out = []
    for i in range(k):
        p, v = g.pick(S); a = g.pick(['happy', 'tall', 'at school', 'hungry', 'ten years old', 'in the garden', 'tired'])
        if i % 2: out.append(M(f'{p} ____ {a}.', ['am', 'is', 'are'], v))
        else:
            n = g.pick(NAMES); out.append(M(f'{n} ____ my friend.', ['am', 'is', 'are'], 'is'))
    return out

def g_have(g, k):
    out = []
    for i in range(k):
        p = g.pick(['I', 'You', 'We', 'They', 'He', 'She', g.pick(NAMES)]); t = g.pick(['a red bike', 'two sisters', 'a new bag', 'long hair', 'a pet rabbit'])
        out.append(M(f'{p} ____ {t}.', ['have', 'has'], 'has' if p not in ('I', 'You', 'We', 'They') else 'have'))
    return out

def g_present(g, k):
    out = []
    for i in range(k):
        b, s = g.pick(VERB3); n = g.pick(NAMES); obj = {'play': 'football', 'watch': 'TV', 'go': 'to school', 'study': 'English', 'read': 'comics', 'swim': 'every day', 'like': 'pizza', 'have': 'a cat', 'do': 'homework', 'fly': 'kites', 'wash': 'the dishes', 'eat': 'fruit'}[b]
        f = i % 3
        if f == 0: out.append(g.mc(f'{n} ____ {obj} every week.', s, [b, b + 'ing', b + 'ed']))
        elif f == 1: out.append(g.mc(f'They ____ {obj} every week.', b, [s, b + 'ing', 'is ' + b]))
        else: out.append(g.mc(f'____ {n} {b} {obj}?', 'Does', ['Do', 'Is', 'Are']))
    return out

def g_cont(g, k):
    out = []
    for i in range(k):
        b, ing = g.pick(ING); p, be = g.pick([('I', 'am'), ('She', 'is'), ('He', 'is'), ('We', 'are'), ('They', 'are'), ('The children', 'are')])
        out.append(g.mc(f'Look! {p} ____ now.', f'{be} {ing}', [f'{be} {b}', ing, f'{b}s', f'{be} {b}ed']))
    return out

def g_can(g, k):
    abil = [('swim', 'fish', 'cow'), ('fly', 'bird', 'dog'), ('climb trees', 'monkey', 'fish'), ('run fast', 'cheetah', 'snail'), ('jump high', 'kangaroo', 'whale')]
    out = []
    for i in range(k):
        a, yes, no = g.pick(abil)
        if i % 2: out.append(M(f'A {yes} ____ {a}.', ['can', "can't"], 'can'))
        else: out.append(M(f'A {no} ____ {a}.', ['can', "can't"], "can't"))
    return out

def g_there(g, k):
    out = []
    for i in range(k):
        n = g.ri(1, 6); t = g.pick(THINGS); f = g.pick(FURN)
        noun = t if n == 1 else (t + 'es' if t.endswith(('x', 's')) else t + 's')
        out.append(M(f'There ____ {n if n > 1 else "a"} {noun} on the {f}.', ['is', 'are'], 'is' if n == 1 else 'are'))
    return out

def g_prep_place(g, k):
    out = []
    for i in range(k):
        p, desc = g.pick(PLACES_IN); t = g.pick(THINGS); f = g.pick(FURN)
        out.append(g.mc(f'The {t} is {desc} the {f}. Which word fits? The {t} is ____ the {f}.', p, [x[0] for x in PLACES_IN]))
    return out

def g_poss(g, k):
    S = [('I', 'my'), ('you', 'your'), ('he', 'his'), ('she', 'her'), ('we', 'our'), ('they', 'their'), ('it', 'its')]
    out = []
    for i in range(k):
        p, a = g.pick(S); t = g.pick(['book', 'bike', 'house', 'teacher', 'name'])
        out.append(g.mc(f'Complete: “{p.capitalize()} have a {t}. It is ____ {t}.”' if p in ('I', 'you', 'we', 'they') else f'Complete: “{p.capitalize()} has a {t}. It is ____ {t}.”', a, [x[1] for x in S]))
    return out

def g_qwords(g, k):
    Q = [('Where', 'do you live?', 'In Cairo.'), ('When', 'is your birthday?', 'In May.'), ('Who', 'is your teacher?', 'Mrs Ali.'), ('What', 'is your name?', 'Hana.'), ('How old', 'are you?', 'I am nine.'),
         ('Why', 'are you sad?', 'Because I lost my ball.'), ('How many', 'brothers have you got?', 'Two.'), ('Which', 'colour do you like, red or blue?', 'Blue.'), ('How much', 'is this bag?', 'Ten dollars.'), ('What time', 'does school start?', 'At eight o’clock.')]
    out = []
    for w, rest, ans in g.sample(Q, k): out.append(g.mc(f'Choose the question word. “____ {rest}”  Answer: “{ans}”', w, [x[0] for x in Q]))
    return out

def g_past(g, k, wasw=True):
    out = []
    for i in range(k):
        v = g.pick(list(PAST)); p = PAST[v]; n = g.pick(NAMES); t = g.pick(['yesterday', 'last week', 'last night', 'two days ago'])
        if wasw and i % 3 == 2:
            s = g.pick([('I', 'was'), ('They', 'were'), ('She', 'was'), ('We', 'were'), ('He', 'was'), ('You', 'were')])
            out.append(M(f'{s[0]} ____ at the park {t}.', ['was', 'were'], s[1]))
        else: out.append(g.mc(f'Use the past tense of “{v}”: {t.capitalize()}, {n} ____ …', p, [v, v + 'ed', v + 's', v + 'ing']))
    return out

def g_comp(g, k):
    out = []
    for i in range(k):
        b, c, s = g.pick(COMP); a1, a2 = g.sample(NAMES, 2)
        if i % 2: out.append(g.mc(f'{a1} is ____ than {a2}. ({b})', c, [s, b, b + 'er' if c != b + 'er' else 'more ' + b, 'most ' + b]))
        else: out.append(g.mc(f'{a1} is the ____ in our class. ({b})', s, [c, b, 'more ' + b]))
    return out

def g_quant(g, k):
    out = []
    for i in range(k):
        f = i % 3
        if f == 0: u = g.pick(UNCOUNT); out.append(M(f'How ____ {u} do we need?', ['much', 'many'], 'much', f'“{u}” is uncountable, so we use “much”.'))
        elif f == 1: c = g.pick(COUNT); out.append(M(f'How ____ {c} are there?', ['much', 'many'], 'many'))
        else:
            neg = g.pick([True, False]); t = g.pick(COUNT + UNCOUNT)
            out.append(M(f'{"There aren’t" if neg and t in COUNT else "There isn’t" if neg else "There are" if t in COUNT else "There is"} ____ {t} in the kitchen.', ['some', 'any'], 'any' if neg else 'some'))
    return out

def g_future(g, k):
    out = []
    for i in range(k):
        n = g.pick(NAMES); a = g.pick(['visit Grandma', 'play tennis', 'buy a new bike', 'travel to Dubai', 'watch a film'])
        if i % 2: out.append(g.mc(f'Look at those black clouds! It ____ rain.', 'is going to', ['will to', 'going', 'is go to']))
        else: out.append(g.mc(f'Next Saturday, {n} ____ {a}.', 'is going to', ['go to', 'going', 'is go to']))
    return out[:k]

def g_perfect(g, k):
    out = []
    for i in range(k):
        v, pp = g.pick(PP); p = g.pick([('I', 'have'), ('She', 'has'), ('They', 'have'), ('He', 'has'), ('We', 'have')])
        f = i % 3
        if f == 0: out.append(g.mc(f'{p[0]} ____ ({v}) already.', f'{p[1]} {pp}', [f'{p[1]} {PAST.get(v, v + "ed")}' if PAST.get(v, v + 'ed') != pp else f'{p[1]} {v}', f'{"has" if p[1] == "have" else "have"} {pp}', PAST.get(v, v + 'ed')]))
        elif f == 1: out.append(g.mc(f'Have you ____ ({v}) a lion?' if v == 'see' else f'Have you ever ____ ({v})?', pp, [v, v + 'ing', PAST.get(v, v + 'ed') if PAST.get(v, v + 'ed') != pp else v + 's']))
        else: out.append(M(f'I haven’t finished my homework ____.', ['yet', 'already', 'ever', 'since'], 'yet'))
    return out

def g_freq(g, k):
    out = []
    S = [('100%', 'always'), ('about 80%', 'usually'), ('about 50%', 'sometimes'), ('about 10%', 'rarely'), ('0%', 'never')]
    for i in range(k):
        p, w = g.pick(S); a = g.pick(['walk to school', 'eat breakfast', 'play chess', 'go swimming'])
        out.append(g.mc(f'I {a} {p} of the time. I ____ {a}.', w, [x[1] for x in S]))
    return out

def g_time_prep(g, k):
    out = []
    T = [('at', ['seven o’clock', 'night', 'midday', 'the weekend']), ('on', ['Monday', 'my birthday', '5th May', 'Friday morning']), ('in', ['July', 'the morning', '2025', 'winter', 'the evening'])]
    for i in range(k):
        p, ws = g.pick(T); out.append(M(f'We have a party ____ {g.pick(ws)}.', ['at', 'on', 'in'], p))
    return out

def g_cond(g, k):
    out = []
    F = [('If it rains,', 'we will stay at home.', ['we stay at home tomorrow.', 'we would stayed at home.', 'we stayed home.']), ('If you heat ice,', 'it melts.', ['it will melted.', 'it melting.', 'it melt.']),
         ('If I finish early,', 'I will call you.', ['I called you.', 'I calling you.', 'I would called you.']), ('If you study hard,', 'you will pass the test.', ['you passed the test.', 'you passing the test.', 'you pass the test yesterday.'])]
    for a, r, w in g.sample(F, k): out.append(g.mc(f'Complete: {a} ____', r, w))
    return out

def g_rel(g, k):
    S = [('This is the girl ____ won the race.', 'who'), ('That is the house ____ I was born.', 'where'), ('I like books ____ have pictures.', 'which'), ('He is the man ____ fixes cars.', 'who'),
         ('This is the park ____ we play football.', 'where'), ('Where is the cake ____ Mum made?', 'which'), ('She has a friend ____ speaks French.', 'who'), ('That’s the café ____ we met.', 'where')]
    return [M(s, ['who', 'which', 'where'], a) for s, a in g.sample(S, k)]

def g_modal(g, k):
    S = [('You ____ wear a seatbelt in a car. It is the law.', 'must'), ('You look tired. You ____ go to bed early.', 'should'), ('Students ____ run in the corridor.', 'mustn’t'), ('You ____ eat too many sweets.', 'shouldn’t'),
         ('It’s cold. You ____ take a coat.', 'should'), ('You ____ touch the fire. It is dangerous.', 'mustn’t')]
    return [M(s, ['must', 'should', 'mustn’t', 'shouldn’t'], a) for s, a in g.sample(S, k)]

def g_pastcont(g, k):
    out = []
    for i in range(k):
        b, ing = g.pick(ING); n = g.pick(NAMES); w = g.pick(['the phone rang', 'it started to rain', 'the lights went out', 'her friend arrived'])
        out.append(g.mc(f'{n} ____ when {w}.', f'was {ing}', [f'is {ing}', f'were {b}', f'{b}ed']))
    return out

def g_plural(g, k):
    return [g.mc(f'What is the plural of “{w}”?', PLURAL[w], [w + 's', w + 'es', w, w[:-1] + 'ies' if w.endswith('y') else w + 'ies']) for w in g.sample(list(PLURAL), k)]

def g_opp(g, k, hi):
    pool = OPP[:hi]; return [g.mc(f'What is the opposite of “{a}”?', b, [x[1] for x in pool]) for a, b in g.sample(pool, k)]

def g_syn(g, k, hi):
    pool = SYN[:hi]; return [g.mc(f'Which word has a similar meaning to “{a}”?', b, [x[1] for x in pool]) for a, b in g.sample(pool, k)]

def g_def(g, k, hi):
    pool = DEF[:hi]; return [g.mc(f'What does “{w}” mean?', d, [x[1] for x in pool]) for w, d in g.sample(pool, k)]

SENT = {1: ['I like red apples', 'The cat is on the bed', 'My name is Sam', 'This is my book', 'I can see a bird', 'We go to school'],
 2: ['She has a big dog', 'There are three cups on the table', 'My brother likes football', 'We play in the park after school', 'It is sunny today'],
 3: ['Where do you live', 'My father works in a hospital', 'We went to the beach last summer', 'Can you help me please', 'The library opens at nine'],
 4: ['I have never been to London', 'She is taller than her sister', 'We were playing when it started to rain', 'How many books did you read', 'They are going to visit their cousins'],
 5: ['If it rains we will stay inside', 'The boy who lives next door is my friend', 'You should drink more water', 'Have you finished your homework yet', 'This is the museum where we saw the dinosaur'],
 6: ['Although it was late we kept talking', 'The bridge was built in 1990', 'She asked me where I lived', 'Unless you hurry you will miss the bus', 'I would travel the world if I were rich']}
def g_wordorder(g, stage, k):
    pool = [s for st in range(max(1, stage - 1), stage + 1) for s in SENT[min(st, 6)]]; out = []
    for s in g.sample(pool, k):
        ws = s.split()
        if len(set(ws)) == len(ws): out.append(O('Put the words in order to make a sentence.', ws))
    return out

def g_caps(g, k):
    out = []
    for i in range(k):
        n = g.pick(NAMES); pl = g.pick(['Egypt', 'London', 'Kenya', 'Dubai', 'Spain']); d = g.pick(['Monday', 'Friday', 'Sunday'])
        r = f'My friend {n} lives in {pl}.' if i % 2 else f'On {d} I visited {n}.'
        w = [r.lower().capitalize(), r[0].lower() + r[1:], r.replace(n, n.lower()), r.rstrip('.')]
        out.append(g.mc('Which sentence is written correctly?', r, w))
    return out

def g_link(g, k):
    S = [('I like tea', 'I don’t like coffee', 'but'), ('It was hot', 'we went swimming', 'so'), ('I stayed at home', 'I was ill', 'because'), ('She plays the piano', 'she sings', 'and'), ('Do you want juice', 'water', 'or'),
         ('He was tired', 'he finished the race', 'but'), ('We took umbrellas', 'it was raining', 'because'), ('The film was boring', 'I fell asleep', 'so')]
    return [g.mc(f'Join the ideas: “{a} ____ {b}.”', c, ['and', 'but', 'so', 'because', 'or']) for a, b, c in g.sample(S, k)]

def g_spell(g, stage, k):
    words = SPELL[max(1, min(stage, 6) - 1)] + SPELL[min(stage, 6)]; out = []
    for w in g.sample(words, k):
        bad = misspell(w, g)
        if len(bad) >= 3: out.append(g.mc('Which word is spelled correctly?', w, bad))
    return out

FUNC = [('Someone says “Thank you!”', 'You’re welcome.', ['Goodbye.', 'I’m sorry.', 'Yes, please.']), ('You meet someone for the first time.', 'Nice to meet you.', ['See you later.', 'Excuse me.', 'Here you are.']),
 ('You want to borrow a pen.', 'Can I borrow your pen, please?', ['Give me pen.', 'Pen now!', 'You pen me.']), ('You bump into someone.', 'Sorry!', ['Well done!', 'Cheers!', 'Help!']),
 ('Someone asks “How are you?”', 'I’m fine, thanks. And you?', ['I’m ten.', 'I’m from Cairo.', 'Yes, I am.']), ('You want to know the price.', 'How much is it?', ['How many is it?', 'What is it?', 'Where is it?']),
 ('You did not hear the teacher.', 'Could you repeat that, please?', ['Stop talking.', 'Go away.', 'Me no hear.']), ('Your friend wins a prize.', 'Congratulations!', ['Bad luck!', 'Excuse me!', 'Bless you!']),
 ('Someone sneezes.', 'Bless you!', ['Well done!', 'Thank you!', 'Hello!']), ('You give someone a book.', 'Here you are.', ['Here I am.', 'There it go.', 'Take it now.']),
 ('You want to ask the way to the station.', 'Excuse me, how do I get to the station?', ['Station where?', 'Go station.', 'I am station.']), ('You offer someone a drink.', 'Would you like some juice?', ['You want juice now.', 'Juice you like?', 'Drink juice!']),
 ('Someone offers you cake and you want it.', 'Yes, please.', ['No, thank.', 'Yes, thank.', 'Please yes you.']), ('You are leaving your friend’s house.', 'Thanks for having me. Bye!', ['Hello, nice day!', 'Good morning!', 'Come in!']),
 ('You answer the phone.', 'Hello, who’s speaking?', ['Goodbye.', 'What you want?', 'Who are you not?']), ('You want to suggest an activity.', 'Let’s play football!', ['Let’s to play football!', 'Let us playing football!', 'We football play!']),
 ('You disagree politely.', 'I’m not sure I agree.', ['You are wrong, stupid.', 'No no no!', 'Whatever.']), ('You ask for permission to open the window.', 'Do you mind if I open the window?', ['Open window!', 'I open window now.', 'Window open you?'])]
DIRS = [('turn left', '⬅'), ('turn right', '➡'), ('go straight on', '⬆'), ('turn around', '↩')]
def g_func(g, k):
    out = [g.mc(f'What do you say? {s}', r, w) for s, r, w in g.sample(FUNC, k)]
    out += [MT('Match each situation to what you say.', [(s, r) for s, r, _ in g.sample(FUNC, 4)]) for _ in range(k // 6)]
    return out

def g_timetable(g, k):
    out = []
    for i in range(k):
        h = g.ri(8, 15); m = g.pick([0, 15, 30, 45]); dur = g.pick([30, 45, 60, 90]); e = h * 60 + m + dur; act = g.pick(['swimming lesson', 'art club', 'football practice', 'music lesson', 'science show'])
        day = g.pick(['Monday', 'Tuesday', 'Wednesday', 'Thursday']); room = g.pick(['Room 4', 'the hall', 'the pool', 'the library'])
        text = f'NOTICE: The {act} is on {day} in {room}. It starts at {h}:{m:02d} and finishes at {e // 60}:{e % 60:02d}. Bring a water bottle.'
        f = i % 4
        if f == 0: out.append(g.mc(f'{text}\n\nWhich day is the {act}?', day, ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']))
        elif f == 1: out.append(g.mc(f'{text}\n\nWhere is the {act}?', room, ['Room 4', 'the hall', 'the pool', 'the library', 'the playground']))
        elif f == 2: out.append(N(f'{text}\n\nHow many minutes does the {act} last?', dur, unit='minutes'))
        else: out.append(g.mc(f'{text}\n\nWhat must you bring?', 'a water bottle', ['a pencil', 'a towel', 'a lunch box', 'a coat']))
    return out

def g_profile(g, k):
    out = []
    for i in range(k):
        n = g.pick(NAMES); age = g.ri(7, 12); city = g.pick(['Cairo', 'Nairobi', 'Doha', 'Lagos', 'Muscat', 'Amman']); pet = g.pick(['a cat', 'a dog', 'a parrot', 'two fish', 'a rabbit'])
        food = g.pick(['pizza', 'rice', 'mangoes', 'pasta', 'soup']); sport = g.pick(['football', 'tennis', 'swimming', 'basketball']); sib = g.ri(0, 3)
        text = f'Hi! My name is {n}. I am {age} years old and I live in {city}. I have {sib if sib else "no"} {"brother" if sib == 1 else "brothers"} and {pet}. My favourite food is {food} and I love playing {sport}.'
        f = i % 5
        if f == 0: out.append(N(f'{text}\n\nHow old is {n}?', age))
        elif f == 1: out.append(g.mc(f'{text}\n\nWhere does {n} live?', city, ['Cairo', 'Nairobi', 'Doha', 'Lagos', 'Muscat', 'Amman']))
        elif f == 2: out.append(g.mc(f'{text}\n\nWhat is {n}’s favourite food?', food, ['pizza', 'rice', 'mangoes', 'pasta', 'soup']))
        elif f == 3: out.append(N(f'{text}\n\nHow many brothers has {n} got?', sib))
        else: out.append(g.mc(f'{text}\n\nWhich sport does {n} love?', sport, ['football', 'tennis', 'swimming', 'basketball']))
    return out

PASS = [
 (1, 'My Pet', 'I have a little dog. His name is Max. He is brown and white. Max likes to run in the garden. He sleeps in a red basket.', [
  M('What is the dog’s name?', ['Max', 'Sam', 'Ben', 'Rex'], 'Max'), M('What colour is Max?', ['brown and white', 'black', 'red', 'grey'], 'brown and white'), M('Where does Max sleep?', ['in a red basket', 'on the bed', 'in the garden', 'in a box'], 'in a red basket'), TF('Max likes to run in the garden.', True)]),
 (2, 'A Busy Morning', 'Every morning, Amal gets up at seven o’clock. She washes her face and brushes her teeth. Then she eats bread and cheese and drinks milk. Her mother takes her to school by car.', [
  M('What time does Amal get up?', ['seven o’clock', 'six o’clock', 'eight o’clock', 'nine o’clock'], 'seven o’clock'), M('What does Amal drink?', ['milk', 'juice', 'tea', 'water'], 'milk'), M('How does Amal go to school?', ['by car', 'by bus', 'on foot', 'by bike'], 'by car'), TF('Amal eats eggs for breakfast.', False, 'She eats bread and cheese.')]),
 (3, 'The School Trip', 'Last Thursday, Class 3 went to the science museum. They travelled by bus and arrived at ten o’clock. First, they saw a huge dinosaur skeleton. After lunch, they watched a show about the planets. Everyone was tired but happy when they got back to school.', [
  M('Where did Class 3 go?', ['the science museum', 'the zoo', 'the beach', 'a farm'], 'the science museum'), M('When did they go?', ['last Thursday', 'last Monday', 'yesterday', 'next week'], 'last Thursday'), M('What did they see first?', ['a dinosaur skeleton', 'a show about planets', 'a robot', 'a film'], 'a dinosaur skeleton'),
  M('How did they feel at the end?', ['tired but happy', 'angry', 'bored', 'scared'], 'tired but happy'), M('How did they travel?', ['by bus', 'by train', 'by car', 'on foot'], 'by bus')]),
 (4, 'An Email to a Pen Friend', 'Hi Lucas, Thanks for your email! I’m really excited because next month my family is going to visit Mount Kilimanjaro. My dad has climbed it before, but I haven’t. We’re going to stay in a small hotel near the mountain. I’ll send you photos! Write soon, Amani', [
  M('Why is Amani excited?', ['She is going to visit Mount Kilimanjaro.', 'She got a new phone.', 'Lucas is visiting her.', 'She won a prize.'], 'She is going to visit Mount Kilimanjaro.'), M('Who has climbed the mountain before?', ['her dad', 'Amani', 'Lucas', 'her mum'], 'her dad'),
  M('Where will they stay?', ['in a small hotel near the mountain', 'in a tent on top', 'at Lucas’s house', 'in a big city hotel'], 'in a small hotel near the mountain'), M('When is the trip?', ['next month', 'next year', 'tomorrow', 'last month'], 'next month'), TF('Amani has climbed the mountain before.', False, 'She hasn’t climbed it yet.')]),
 (5, 'The Recycling Project', 'Our school started a recycling project in September. Each class has three bins: one for paper, one for plastic and one for cans. Every Friday, two pupils from each class weigh the rubbish and record it on a chart. So far, we have collected more than 300 kilograms of paper! The money we earn will be used to plant trees around the playground.', [
  M('When did the project start?', ['in September', 'in January', 'last Friday', 'in the summer'], 'in September'), M('How many bins does each class have?', ['three', 'two', 'four', 'one'], 'three'), M('What happens every Friday?', ['Pupils weigh the rubbish.', 'The bins are painted.', 'Trees are planted.', 'There is a test.'], 'Pupils weigh the rubbish.'),
  M('What will the money be used for?', ['planting trees', 'buying sweets', 'a school trip', 'new computers'], 'planting trees'), N('How many kilograms of paper have they collected (more than)?', 300, unit='kg')]),
 (6, 'A Day Without Electricity', 'When a storm cut the power in our town last winter, I realised how much we depend on electricity. We couldn’t charge our phones, the fridge stopped working and, worst of all, there was no hot water. However, something unexpected happened. Without screens, my family spent the evening playing board games by candlelight and telling stories. Although the power returned the next morning, we decided to have one “screen-free evening” every week.', [
  M('What caused the power cut?', ['a storm', 'a fire', 'an earthquake', 'a flood'], 'a storm'), M('What was the worst problem for the writer?', ['no hot water', 'no phone charge', 'no TV', 'no lights'], 'no hot water'),
  M('What does “unexpected” mean here?', ['surprising', 'boring', 'dangerous', 'planned'], 'surprising'), M('What did the family decide?', ['to have a screen-free evening every week', 'to buy a generator', 'to move house', 'to stop using phones forever'], 'to have a screen-free evening every week'),
  E('Do you think a screen-free evening is a good idea? Give two reasons.', 'Yes: families talk and play together, and people rest their eyes and sleep better.', 2)]),
]
def g_pass(stage):
    out = []
    for st, t, text, qs in PASS:
        if st == stage:
            for x in qs: x = dict(x); x['q'] = f'Read “{t}”.\n\n{text}\n\n' + x['q']; out.append(x)
    return out

def units(stage, seed=None):
    g = R(seed or 9000 + stage)
    V = g_vocab(g, stage, 90 if stage < 3 else 60) + g_opp(g, 14 + stage * 2, 14 + stage * 5) + (g_syn(g, 10 + stage * 2, 10 + stage * 6) if stage > 1 else []) + (g_def(g, 12, 8 + stage * 5) if stage > 2 else []) + g_plural(g, 10 + stage)
    G_ = {1: lambda: g_articles(g, 16) + g_be(g, 16) + g_have(g, 12) + g_can(g, 12) + g_there(g, 12) + g_prep_place(g, 12),
          2: lambda: g_articles(g, 12) + g_present(g, 18) + g_cont(g, 14) + g_there(g, 10) + g_prep_place(g, 12) + g_poss(g, 12) + g_can(g, 8),
          3: lambda: g_present(g, 14) + g_cont(g, 10) + g_past(g, 22) + g_qwords(g, 10) + g_comp(g, 10) + g_poss(g, 8) + g_time_prep(g, 10),
          4: lambda: g_past(g, 18) + g_comp(g, 14) + g_quant(g, 14) + g_future(g, 10) + g_freq(g, 10) + g_time_prep(g, 10) + g_qwords(g, 10),
          5: lambda: g_perfect(g, 18) + g_cond(g, 4) + g_rel(g, 8) + g_modal(g, 6) + g_pastcont(g, 12) + g_quant(g, 12) + g_future(g, 10) + g_comp(g, 10),
          6: lambda: g_perfect(g, 18) + g_cond(g, 4) + g_rel(g, 8) + g_modal(g, 6) + g_pastcont(g, 14) + g_quant(g, 10) + g_past(g, 14) + g_freq(g, 8)}[min(stage, 6)]()
    Rd = g_pass(stage) + g_profile(g, 25 + stage * 3) + (g_timetable(g, 20 + stage * 3) if stage > 1 else g_profile(g, 15))
    W = g_wordorder(g, stage, 14) + g_caps(g, 14) + g_spell(g, stage, 20) + (g_link(g, 8) if stage > 1 else [])
    Ev = g_func(g, 18)
    return [('vocab', 'Vocabulary', V), ('grammar', 'Use of English (grammar)', G_), ('reading', 'Reading', Rd), ('writing', 'Writing and spelling', W), ('everyday', 'Everyday English', Ev)]

if __name__ == '__main__':
    for st in range(1, 10): build(st, 'esl', f'l{st}', units(st))
