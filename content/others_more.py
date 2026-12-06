"""Extra tables/generators for the five smaller subjects; imported by subj_others."""
import random
from qlib import *

REASONS = {'happy': ['their team won the match', 'they got a letter from Grandma', 'they made a new friend'], 'sad': ['their pet is ill', 'their best friend is moving away', 'they lost their favourite toy'],
 'worried': ['they have a test tomorrow', 'they can’t find their homework', 'their mum is late picking them up'], 'angry': ['someone pushed in the queue', 'their brother broke their model', 'they were blamed unfairly'],
 'nervous': ['they are starting a new school', 'they have to speak in assembly', 'they are trying out for the team'], 'proud': ['they learned to ride a bike', 'they finished a long book', 'they helped a younger child read'],
 'lonely': ['nobody played with them at break', 'they are new in town', 'their friends were all away'], 'excited': ['they are going on a school trip', 'it is the first day of the holidays', 'a cousin is coming to visit']}
HELPS = {'worried': ['make a plan and talk to a trusted adult', 'take deep breaths and prepare step by step'], 'angry': ['take a break and count to ten', 'walk away and calm down before talking'], 'sad': ['talk to someone they trust', 'do something comforting like drawing'],
 'nervous': ['practise and take slow breaths', 'remember it is normal to feel nervous'], 'lonely': ['ask someone to play or join a club', 'talk to a teacher about it']}
BAD = ['ignore everyone forever', 'shout at the first person they see', 'break something', 'stay in bed all week', 'pretend nothing is wrong and never tell anyone']
KIND = (['Well done, you worked so hard!', 'Do you want to play with us?', 'Thank you for helping me.', 'I’m sorry, that was my fault.', 'Your drawing is really creative.', 'Are you OK? Can I help?'],
 ['Go away, nobody likes you.', 'That’s a stupid idea.', 'You can’t play with us.', 'Ha ha, you got it wrong!', 'You’re so slow.', 'Whatever, I don’t care.'])
GOALS = [('I will read for 15 minutes every evening this week.', 'clear'), ('I will practise my times tables for 10 minutes each day.', 'clear'), ('I will run around the field three times on Friday.', 'clear'),
 ('I want to be better.', 'unclear'), ('I will do stuff.', 'unclear'), ('Maybe I will try something sometime.', 'unclear')]
WB2 = [('Feelings come and go; they do not last forever.', 'A bad feeling lasts forever.'), ('Breathing slowly can help us feel calmer.', 'Holding your breath is the best way to calm down.'), ('Everyone is different, and that is OK.', 'Everyone should be exactly the same.'),
 ('A healthy breakfast gives energy for learning.', 'Skipping breakfast always helps learning.'), ('Spending time in nature can improve our mood.', 'Nature always makes people unhappy.'), ('Laughing with friends can reduce stress.', 'Laughing makes stress worse.'),
 ('It is good to celebrate small successes.', 'Only big successes matter.'), ('We can learn from mistakes.', 'Mistakes mean you should give up.'), ('Personal space should be respected.', 'Personal space doesn’t matter.'), ('Helping others can make us feel good.', 'Helping others makes us feel bad.'),
 ('Our bodies need rest as well as activity.', 'Rest is never needed.'), ('We can choose how to respond to our feelings.', 'We have no control over how we act.')]

POS = ['happy', 'proud', 'excited']; NEG = ['sad', 'angry', 'bored', 'lonely']
def opp_feel(f): return (NEG if f in POS else POS) if f != 'surprised' else ['sad', 'bored', 'angry']
def wb_scen(g, k, names):
    out = []
    for i in range(k):
        f = g.pick(list(REASONS)); n = g.pick(names); r = g.pick(REASONS[f])
        if i % 2 or f not in HELPS: out.append(g.mc(f'{n} feels a strong feeling because {r}. Which word best describes how {n} might feel?', f, opp_feel(f)))
        else: out.append(g.mc(f'{n} feels {f} because {r}. What could help?', g.pick(HELPS[f]), BAD))
    return out
def wb_kind(g, k):
    out = []
    for i in range(k):
        if i % 3 == 2: out.append(C('Sort the words.', {'Kind words': g.sample(KIND[0], 3), 'Unkind words': g.sample(KIND[1], 3)}))
        else: s = g.pick(KIND[0] + KIND[1]); out.append(M(f'Are these kind or unkind words? “{s}”', ['kind', 'unkind'], 'kind' if s in KIND[0] else 'unkind'))
    out += [M(f'Is this a clear, achievable goal? “{s}”', ['clear', 'unclear'], t) for s, t in GOALS]
    return out

# ---- PE extras ----
SKILLS = [('dribbling', 'football'), ('shooting a free throw', 'basketball'), ('serving with a racket', 'tennis'), ('spiking at the net', 'volleyball'), ('bowling to a batter', 'cricket'), ('front crawl', 'swimming'), ('a handstand', 'gymnastics'), ('a chest pass', 'netball')]
MOVE = [('running', 'locomotor'), ('skipping', 'locomotor'), ('hopping', 'locomotor'), ('galloping', 'locomotor'), ('jumping forward', 'locomotor'), ('stretching', 'non-locomotor'), ('twisting', 'non-locomotor'), ('bending', 'non-locomotor'), ('balancing on one foot', 'non-locomotor'), ('throwing', 'manipulative'), ('catching', 'manipulative'), ('kicking', 'manipulative')]
def pe_points(g, k, names):
    out = []
    for i in range(k):
        f = i % 3
        if f == 0: a, b = g.ri(1, 8), g.ri(0, 5); out.append(N(f'In basketball, {g.pick(names)} scores {a} two-point baskets and {b} three-point baskets. How many points?', 2 * a + 3 * b))
        elif f == 1: a, b = g.ri(0, 5), g.ri(0, 5); out.append(g.mc(f'A football match ends {a}–{b}. What is the result for the home team?', 'win' if a > b else 'draw' if a == b else 'loss', ['win', 'draw', 'loss']))
        else: t = g.ri(20, 60); r = g.ri(2, 6); out.append(N(f'{g.pick(names)} skips {t} times a minute for {r} minutes. How many skips altogether?', t * r))
    return out
def pe_skills(g, k):
    out = [g.mc(f'In which sport would you use {s}?', sp, [x[1] for x in SKILLS]) for s, sp in g.sample(SKILLS, len(SKILLS))]
    out += [M(f'What type of movement is {m}?', ['locomotor', 'non-locomotor', 'manipulative'], t, 'Locomotor moves you from place to place; non-locomotor stays in one spot; manipulative controls an object.') for m, t in MOVE]
    return out

# ---- Global extras ----
SDG = [('No poverty', 'everyone has enough money for basic needs'), ('Zero hunger', 'everyone has enough food'), ('Good health and well-being', 'people live healthy lives'), ('Quality education', 'every child can go to a good school'),
 ('Clean water and sanitation', 'everyone has safe water and toilets'), ('Affordable and clean energy', 'energy that is cheap and does not pollute'), ('Climate action', 'tackling climate change'), ('Life below water', 'protecting oceans and sea life'), ('Life on land', 'protecting forests and wildlife')]
CULT = [('Diwali', 'a festival of lights'), ('Eid al-Fitr', 'a celebration at the end of Ramadan'), ('Lunar New Year', 'a festival celebrated in China and other countries'), ('Christmas', 'a Christian festival in December'), ('Hanukkah', 'a Jewish festival of lights')]
def gp_more(g, k, names):
    out = [g.mc(f'Which global goal is about this: {d}?', s, [x[0] for x in SDG]) for s, d in SDG] + [g.mc(f'What is {c}?', d, [x[1] for x in CULT]) for c, d in CULT]
    for i in range(k):
        a, b = g.ri(10, 60), g.ri(10, 60); n = g.pick(names)
        f = i % 3
        if f == 0: out.append(N(f'{n}’s class collected {a} kg of paper in March and {b} kg in April for recycling. How many kg altogether?', a + b, unit='kg'))
        elif f == 1: l = g.ri(5, 12); d = g.ri(2, 7); out.append(N(f'A dripping tap wastes {l} litres of water a day. How much is wasted in {d} days?', l * d, unit='litres'))
        else: c = g.ri(4, 20); out.append(N(f'{c} pupils walk to school instead of being driven, every day for 5 days. How many car journeys are saved?', c * 5))
    return out

# ---- Art extras ----
SYM = [('square', 4), ('rectangle', 2), ('equilateral triangle', 3), ('circle', 'infinitely many'), ('regular hexagon', 6), ('heart shape', 1), ('letter A', 1), ('letter H', 2)]
def art_more(g, k):
    out = [g.mc(f'How many lines of symmetry does a {s} have?', str(n), ['0', '1', '2', '3', '4', '6', 'infinitely many']) for s, n in SYM]
    for i in range(k):
        w, h, f = g.ri(2, 9), g.ri(2, 9), g.pick([2, 3, 4])
        if i % 2: out.append(N(f'You enlarge a {w} cm × {h} cm picture by scale factor {f}. What is the new width in cm?', w * f, unit='cm'))
        else:
            seq = g.sample(['red', 'blue', 'yellow', 'green', 'purple'], g.ri(2, 3)); show = (seq * 3)[:len(seq) * 2 + 1]
            out.append(M(f'A printed border repeats colours: {", ".join(show)}, … What comes next?', list(dict.fromkeys(seq + ['orange']))[:4], seq[(len(seq) * 2 + 1) % len(seq)]))
    return out
