"""Cambridge Primary Computing (ICT), stages 1-6. Code-trace answers are computed."""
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

DEV = [('keyboard', 'input'), ('mouse', 'input'), ('microphone', 'input'), ('scanner', 'input'), ('webcam', 'input'), ('touchscreen', 'input and output'), ('joystick', 'input'), ('barcode reader', 'input'),
 ('monitor', 'output'), ('printer', 'output'), ('speakers', 'output'), ('headphones', 'output'), ('projector', 'output'), ('USB flash drive', 'storage'), ('hard disk drive', 'storage'), ('SSD', 'storage'), ('memory card', 'storage'), ('CPU (processor)', 'processing')]
HWSW = [('keyboard', 'hardware'), ('monitor', 'hardware'), ('printer', 'hardware'), ('motherboard', 'hardware'), ('web browser', 'software'), ('word processor', 'software'), ('operating system', 'software'), ('game app', 'software'), ('spreadsheet program', 'software'), ('mouse', 'hardware')]
DEFS = [('algorithm', 'a set of step-by-step instructions to solve a problem'), ('program', 'an algorithm written in a language a computer understands'), ('bug', 'an error in a program'), ('debugging', 'finding and fixing errors in a program'),
 ('sequence', 'instructions carried out in order, one after another'), ('loop (iteration)', 'repeating instructions'), ('selection', 'choosing what to do using a condition (if… then… else)'), ('variable', 'a named store for data that can change'),
 ('decomposition', 'breaking a problem into smaller parts'), ('pattern recognition', 'spotting similarities between problems'), ('abstraction', 'removing unnecessary detail'), ('input', 'data that goes into a computer'),
 ('output', 'information that comes out of a computer'), ('network', 'two or more connected computers'), ('internet', 'a worldwide network of networks'), ('router', 'a device that sends data between networks'),
 ('database', 'an organised collection of data'), ('field', 'one category of data in a database, such as “Name”'), ('record', 'all the data about one item in a database'), ('spreadsheet', 'a table of cells used to calculate and organise data'),
 ('cell reference', 'the column letter and row number of a cell, such as B3'), ('formula', 'a calculation in a spreadsheet that starts with ='), ('binary', 'a number system that uses only 0 and 1'), ('bit', 'a single binary digit, 0 or 1'),
 ('byte', 'a group of 8 bits'), ('operating system', 'software that manages the computer’s hardware and programs'), ('Wi-Fi', 'a way of connecting devices to a network without wires'), ('server', 'a computer that provides services or files to other computers'),
 ('packet', 'a small piece of data sent across a network'), ('IP address', 'a number that identifies a device on a network'), ('sensor', 'a device that measures something such as light or temperature'), ('condition', 'a statement that is either true or false')]
TYPES = [('42', 'integer'), ('-7', 'integer'), ('3.14', 'real (float)'), ('0.5', 'real (float)'), ('"Hello"', 'string'), ('"Cairo"', 'string'), ('True', 'Boolean'), ('False', 'Boolean'), ('"123 Main St"', 'string'), ('100', 'integer')]
FILES = [('.docx', 'a word-processed document'), ('.xlsx', 'a spreadsheet'), ('.jpg', 'a photo/image'), ('.png', 'an image'), ('.mp3', 'a sound file'), ('.mp4', 'a video'), ('.pptx', 'a presentation'), ('.pdf', 'a document to share or print'), ('.py', 'a Python program'), ('.sb3', 'a Scratch project')]
UNITS = ['bit', 'byte', 'kilobyte (KB)', 'megabyte (MB)', 'gigabyte (GB)', 'terabyte (TB)']
ALGOS = [['Fill the kettle with water.', 'Switch the kettle on.', 'Put a tea bag in a cup.', 'Pour the hot water into the cup.'],
 ['Pick up the toothbrush.', 'Put toothpaste on the brush.', 'Brush your teeth.', 'Rinse your mouth.'],
 ['Turn on the computer.', 'Log in with your password.', 'Open the word processor.', 'Type your story.', 'Save the file.'],
 ['Open the bread bag.', 'Take out two slices.', 'Spread butter on one slice.', 'Put cheese on it.', 'Put the other slice on top.'],
 ['Start the program.', 'Ask the user for their name.', 'Store the name in a variable.', 'Output “Hello” and the name.'],
 ['Put on your shoes.', 'Open the front door.', 'Walk outside.', 'Close the door.']]
EVENTS = [('when green flag clicked', 'the program starts'), ('when space key pressed', 'the space key is pressed'), ('when this sprite clicked', 'the sprite is clicked'), ('when timer > 10', 'the timer passes 10 seconds')]
NETQ = [('The internet is a worldwide network of networks.', 'The internet is one computer in America.'), ('A router connects networks together.', 'A router is a type of printer.'), ('Data travels across networks in small packets.', 'Data always travels as one huge piece.'),
 ('Wi-Fi uses radio waves to connect devices.', 'Wi-Fi needs a cable to every device.'), ('Email lets us send messages over the internet.', 'Email only works without the internet.'), ('A web browser is used to view web pages.', 'A web browser is a type of keyboard.'),
 ('A LAN covers a small area such as a school.', 'A LAN covers the whole world.'), ('A server can store files that many users share.', 'A server can never share files.'), ('A URL is the address of a web page.', 'A URL is a type of virus.'),
 ('Passwords help keep accounts secure.', 'Passwords make accounts less secure.'), ('Cloud storage keeps files on servers on the internet.', 'Cloud storage keeps files inside real clouds.'), ('Bluetooth connects devices over short distances.', 'Bluetooth works across continents.')]
SYSQ = [('The CPU processes instructions.', 'The CPU prints documents.'), ('RAM is memory used while the computer is on.', 'RAM keeps data forever when switched off.'), ('An operating system manages hardware and software.', 'An operating system is a type of mouse.'),
 ('Sensors can be input devices.', 'Sensors are always output devices.'), ('A printer is an output device.', 'A printer is an input device.'), ('Software is a set of programs.', 'Software is a physical part you can touch.'),
 ('Embedded computers are found in things like washing machines.', 'Only laptops contain computers.'), ('Storage devices keep data when the power is off.', 'Storage devices lose data when the power is off.')]

def g_defs(g, k, hi):
    P = DEFS[:hi]; out = []
    for i, (w, d) in enumerate(g.sample(P, k)):
        if i % 2: out.append(g.mc(f'What is meant by “{w}”?', d, [x[1] for x in P]))
        else: out.append(g.mc(f'Which word means “{d}”?', w, [x[0] for x in P]))
    for _ in range(k // 6): out.append(MT('Match each word to its meaning.', g.sample(P, 4)))
    return out

def g_devices(g, k, storage=True):
    D = [d for d in DEV if storage or d[1] in ('input', 'output')]; out = []
    for i in range(k):
        d, t = g.pick(D)
        if i % 3 == 2: out.append(g.mc(f'Which of these is {"an" if t[0] in "aeiou" else "a"} {t} device?', d, [x[0] for x in D if x[1] != t]))
        else: out.append(M((f'Are {d}' if d.endswith('s') else f'Is {"an" if d[0] in "aeiou" else "a"} {d}') + f' an input, output{", storage or processing" if storage else ""} device?', (['input', 'output', 'storage', 'processing', 'input and output'] if storage else ['input', 'output', 'input and output']), t))
    for _ in range(k // 5): out.append(C('Sort the devices.', {'Input': [d for d, t in g.sample([x for x in DEV if x[1] == 'input'], 3)], 'Output': [d for d, t in g.sample([x for x in DEV if x[1] == 'output'], 3)]}))
    out += [M(f'Is {"an" if a[0] in "aeiou" else "a"} {a} hardware or software?', ['hardware', 'software'], b) for a, b in g.sample(HWSW, k // 2)]
    return out

def g_algo(g, k):
    out = []
    for a in g.sample(ALGOS, min(k, len(ALGOS))):
        out.append(O('Put the steps of the algorithm in the correct order.', a))
        i = g.ri(0, len(a) - 2); bad = a[:]; bad[i], bad[i + 1] = bad[i + 1], bad[i]
        out.append(g.mc('This algorithm has a bug: ' + ' → '.join(bad) + '  Which two steps are in the wrong order?', f'steps {i + 1} and {i + 2}', [f'steps {j + 1} and {j + 2}' for j in range(len(a) - 1)]))
    return out

def g_robot(g, k, turns=False):
    out = []
    for i in range(k):
        if not turns:
            a, b, c = g.ri(1, 5), g.ri(1, 5), g.ri(1, 4)
            out.append(N(f'A floor robot starts at 0 on a number line. It moves forward {a}, forward {b}, then back {c}. Where does it stop?', a + b - c))
        else:
            x = y = 0; d = 0; steps = []; dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
            for _ in range(g.ri(3, 5)):
                if g.r.random() < .4: t = g.pick(['left', 'right']); d = (d + (1 if t == 'right' else -1)) % 4; steps.append(f'turn {t}')
                else: n = g.ri(1, 4); x += dirs[d][0] * n; y += dirs[d][1] * n; steps.append(f'forward {n}')
            r = f'({x}, {y})'; w = [f'({y}, {x})', f'({x + 1}, {y})', f'({x}, {y - 1})', f'({-x}, {y})']
            out.append(g.mc(f'A robot starts at (0, 0) facing up (north). It follows: {", ".join(steps)}. Where does it finish? (x, y)', r, w))
    return out

def g_trace(g, k, lvl):
    out = []
    for i in range(k):
        f = i % (2 + min(lvl, 4))
        if f == 0:
            a, b = g.ri(1, 9), g.ri(1, 9); out.append(N(f'What is the output?\n\nx = {a}\nx = x + {b}\nprint(x)', a + b))
        elif f == 1:
            n, s, st = g.ri(2, 6), g.ri(1, 5), g.ri(0, 5); out.append(N(f'What is the value of score at the end?\n\nscore = {st}\nrepeat {n} times:\n    score = score + {s}', st + n * s, explain=f'{st} + {n} × {s} = {st + n * s}'))
        elif f == 2:
            age = g.ri(5, 15); lim = g.ri(8, 12); r = 'You can play' if age >= lim else 'Too young'
            out.append(M(f'What is the output?\n\nage = {age}\nif age >= {lim}:\n    print("You can play")\nelse:\n    print("Too young")', ['You can play', 'Too young'], r))
        elif f == 3:
            a, b = g.ri(2, 9), g.ri(2, 9); out.append(N(f'What is the output?\n\na = {a}\nb = {b}\na = a * b\nb = a - b\nprint(b)', a * b - b))
        elif f == 4:
            n = g.ri(3, 6); out.append(N(f'What is the value of total at the end?\n\ntotal = 0\nfor i in range(1, {n + 1}):\n    total = total + i', n * (n + 1) // 2, explain=' + '.join(map(str, range(1, n + 1))) + f' = {n * (n + 1) // 2}'))
        else:
            x = g.ri(1, 20); out.append(M(f'What is the output?\n\nx = {x}\nif x % 2 == 0:\n    print("even")\nelse:\n    print("odd")', ['even', 'odd'], 'even' if x % 2 == 0 else 'odd'))
    return out

def g_blocks(g, k):
    out = []
    for i in range(k):
        n, s = g.ri(2, 8), g.pick([5, 10, 20, 25]); out.append(N(f'A sprite runs: repeat {n} [ move {s} steps ]. How many steps does it move in total?', n * s))
        sides = g.pick([3, 4, 5, 6, 8]); out.append(N(f'To draw a regular shape with {sides} sides, a sprite repeats “move, turn”. How many times should the loop repeat?', sides))
    for e, w in EVENTS: out.append(g.mc(f'In Scratch, the block “{e}” runs the code when…', w, [x[1] for x in EVENTS]))
    return out[:k + 4]

def g_types(g, k):
    out = [M(f'What data type is {v}?', ['integer', 'real (float)', 'string', 'Boolean'], t) for v, t in g.sample(TYPES, min(k, len(TYPES)))]
    out += [g.mc(f'Which file extension is used for {d}?', e, [x[0] for x in FILES]) for e, d in g.sample(FILES, k // 2)]
    return out

def g_sheet(g, k):
    out = []
    for i in range(k):
        a, b, c = g.ri(2, 40), g.ri(2, 40), g.ri(2, 40); f = i % 4
        if f == 0: out.append(N(f'In a spreadsheet A1 = {a} and B1 = {b}. What does =A1+B1 show?', a + b))
        elif f == 1: out.append(N(f'A1 = {a}, A2 = {b}, A3 = {c}. What does =SUM(A1:A3) show?', a + b + c))
        elif f == 2: out.append(N(f'B2 = {a} and C2 = {b % 9 + 2}. What does =B2*C2 show?', a * (b % 9 + 2)))
        else:
            col, row = g.pick('ABCDEF'), g.ri(1, 20); out.append(g.mc(f'A cell is in column {col} and row {row}. What is its cell reference?', f'{col}{row}', [f'{row}{col}', f'{col}-{row}', f'{chr(ord(col) + 1)}{row}', f'{col}{row + 1}']))
    out.append(M('Which formula finds the largest value in A1 to A10?', ['=MAX(A1:A10)', '=MIN(A1:A10)', '=SUM(A1:A10)', '=AVERAGE(A1:A10)'], '=MAX(A1:A10)'))
    out.append(M('Which formula finds the mean of B1 to B5?', ['=AVERAGE(B1:B5)', '=SUM(B1:B5)', '=MAX(B1:B5)', '=COUNT(B1:B5)'], '=AVERAGE(B1:B5)'))
    return out

def g_db(g, k):
    rows = [('Lina', 10, 'Cairo'), ('Omar', 9, 'Doha'), ('Sara', 11, 'Cairo'), ('Leo', 10, 'Rome'), ('Mia', 8, 'Doha'), ('Adam', 11, 'Lagos')]
    out = []
    for i in range(k):
        rs = g.sample(rows, 4); tab = '; '.join(f'{n}, {a}, {c}' for n, a, c in rs)
        f = i % 3
        if f == 0:
            c = g.pick([r[2] for r in rs]); out.append(N(f'A database has fields Name, Age, City. Records: {tab}. How many records have City = {c}?', sum(1 for r in rs if r[2] == c)))
        elif f == 1:
            a = g.pick([9, 10]); out.append(N(f'Records (Name, Age, City): {tab}. How many records have Age > {a}?', sum(1 for r in rs if r[1] > a)))
        else: out.append(N(f'Records (Name, Age, City): {tab}. How many fields does each record have?', 3))
    return out

def g_sortsearch(g, k):
    out = []
    for i in range(k):
        xs = g.sample(range(1, 60), 6)
        if i % 2: out.append(O('Sort these numbers into ascending order (smallest first).', [str(x) for x in sorted(xs)]))
        else:
            t = g.pick(xs); out.append(N(f'A linear search checks a list one item at a time from the start: {", ".join(map(str, xs))}. How many items are checked to find {t}?', xs.index(t) + 1))
    return out

def g_binary(g, k, hi):
    out = []
    for i in range(k):
        n = g.ri(1, hi); b = bin(n)[2:]
        if i % 2: out.append(N(f'Convert the binary number {b} to denary (base 10).', n))
        else:
            w = list({bin(n + 1)[2:], bin(max(1, n - 1))[2:], b[::-1] if b[::-1] != b else bin(n + 2)[2:]} - {b})
            out.append(g.mc(f'What is {n} in binary?', b, w))
    for _ in range(3): out.append(O('Order these units from smallest to largest.', g.sample(UNITS, 6) and UNITS[:]))
    out.append(N('How many bits are in a byte?', 8))
    return out

def g_logic(g, k):
    out = []
    for i in range(k):
        a, b = g.pick([True, False]), g.pick([True, False]); op = g.pick(['AND', 'OR'])
        r = (a and b) if op == 'AND' else (a or b)
        out.append(M(f'What is {a} {op} {b}?', ['True', 'False'], str(r)))
        x, y = g.ri(1, 20), g.ri(1, 20); out.append(M(f'x = {x}, y = {y}. Is the condition (x > 10 AND y < 10) true or false?', ['True', 'False'], str(x > 10 and y < 10)))
    return out[:k]

def g_pattern(g, k):
    S = ['circle', 'square', 'triangle', 'star', 'heart']; C_ = ['red', 'blue', 'green', 'yellow']
    out = []
    for i in range(k):
        L = g.ri(2, 3); base = g.sample(S if i % 2 else C_, L); seq = (base * 4)[:L * 2 + 1]
        nxt = base[(L * 2 + 1) % L]
        out.append(g.mc(f'Spot the pattern. What comes next?  {", ".join(seq)}, …', nxt, S if i % 2 else C_, why=f'The pattern repeats: {", ".join(base)}.'))
    return out

def units(stage):
    g = R(7700 + stage); hi = [0, 10, 14, 18, 24, 28, 32, 32, 32, 32][stage]
    CT = g_defs(g, 14 + stage * 2, hi) + g_algo(g, 6) + g_robot(g, 24, turns=stage >= 4) + [tf(g, *x) for x in [('Decomposition means breaking a problem into smaller parts.', 'Decomposition means making a problem bigger.'), ('Algorithms must be precise and in the right order.', 'The order of an algorithm never matters.'), ('Abstraction means ignoring details that are not needed.', 'Abstraction means adding as much detail as possible.')]]
    PR = (g_trace(g, 40 + stage * 6, stage) if stage >= 3 else g_robot(g, 30) + [N(f'A sprite repeats “jump” {n} times, then “clap” {m} times. How many actions is that altogether?', n + m) for n, m in [(g.ri(2, 6), g.ri(1, 5)) for _ in range(20)]]) + g_blocks(g, 16 + stage * 2) + g_defs(g, 8, hi) + ([] if stage < 5 else g_logic(g, 14))
    DA = g_types(g, 10 + stage) + g_sortsearch(g, 20 + stage * 2) + (g_sheet(g, 20 + stage * 3) if stage >= 3 else []) + (g_db(g, 14 + stage * 2) if stage >= 4 else []) + (g_binary(g, 24, 15 if stage == 5 else 255) if stage >= 5 else []) + [C('Sort the data.', {'Numbers': ['42', '7', '3.5'], 'Text': ['Cairo', 'cat', 'hello']})]
    NW = [tf(g, a, b) for a, b in NETQ[:4 + stage * 2]] + g_defs(g, 10 + stage, len(DEFS)) + [TF(a, True) for a, b in NETQ[:4 + stage * 2]]
    SY = g_devices(g, 36 + stage * 4, storage=stage >= 3) + [tf(g, a, b) for a, b in SYSQ[:2 + stage]] + [TF(a, True) for a, b in SYSQ[:2 + stage]]
    if stage <= 3:
        CT = CT + g_pattern(g, 60 - stage * 10)
    if stage <= 2:
        CT = CT + g_robot(g, 30); DA = DA + g_sortsearch(g, 14)
    return [('ct', 'Computational thinking', CT), ('prog', 'Programming', PR), ('data', 'Managing data', DA), ('net', 'Networks and digital communication', NW), ('sys', 'Computer systems', SY)]

if __name__ == '__main__':
    for st in range(1, 10): build(st, 'computing', f'c{st}', units(st))
