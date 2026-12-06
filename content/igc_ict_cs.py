"""IGCSE ICT (0417 / 4IT1) and Computer Science (0478 / 4CP0). Computed answers."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from igc_common import *
import subj_computing as SC, ls_extras as LX

# ---------------- ICT ----------------
IDEF = [('RAM', 'volatile memory holding data and programs in use'), ('ROM', 'non-volatile memory holding start-up instructions'), ('operating system', 'software that manages hardware and provides a user interface'), ('GUI', 'a graphical user interface with windows, icons, menus and pointers'),
 ('CLI', 'a command line interface where users type instructions'), ('LAN', 'a network covering a small area such as a building'), ('WAN', 'a network covering a large geographical area'), ('WLAN', 'a wireless local area network'), ('intranet', 'a private network used inside an organisation'),
 ('extranet', 'part of an intranet that selected outsiders can access'), ('cloud storage', 'storing files on remote servers accessed through the internet'), ('encryption', 'scrambling data so it cannot be understood without a key'), ('firewall', 'hardware or software that monitors and filters network traffic'),
 ('phishing', 'fake emails that trick users into revealing personal details'), ('pharming', 'malicious code that redirects users to a fake website'), ('smishing', 'phishing using text messages'), ('biometrics', 'identification using physical features such as fingerprints'),
 ('validation', 'a computer check that data is reasonable and sensible'), ('verification', 'checking data has been copied or entered accurately'), ('range check', 'checks data lies between set limits'), ('presence check', 'checks that data has been entered'), ('format check', 'checks data follows a set pattern'),
 ('length check', 'checks data has the correct number of characters'), ('check digit', 'an extra digit calculated from the others to detect errors'), ('corporate house style', 'a consistent style used in an organisation’s documents'), ('primary key', 'a field that uniquely identifies each record'),
 ('absolute cell reference', 'a reference that does not change when copied, e.g. $A$1'), ('relative cell reference', 'a reference that changes when copied, e.g. A1'), ('expert system', 'software that mimics a human expert using a knowledge base and rules'), ('RFID', 'reading data from tags using radio waves')]
LIFE = ['analysis', 'design', 'development and testing', 'implementation', 'documentation', 'evaluation']
IMPL = [('direct changeover', 'the old system stops and the new one starts at once'), ('parallel running', 'old and new systems run together for a time'), ('pilot running', 'the new system is tried in one part of the organisation first'), ('phased implementation', 'the new system is introduced one part at a time')]
FIELD = [('a date of birth', 'date/time'), ('a telephone number like 01234 567890', 'text'), ('the number of items in stock', 'number (integer)'), ('a price such as 4.99', 'number (currency/decimal)'), ('whether a member has paid', 'Boolean (yes/no)'), ('a customer’s surname', 'text')]
HTML = [('<h1>', 'the largest heading'), ('<p>', 'a paragraph'), ('<a href="…">', 'a hyperlink'), ('<img src="…">', 'an image'), ('<table>', 'a table'), ('<li>', 'a list item'), ('<ol>', 'an ordered (numbered) list'), ('<ul>', 'an unordered (bulleted) list'), ('<br>', 'a line break'), ('<title>', 'the text shown in the browser tab')]
CSS = [('color', 'text colour'), ('background-color', 'background colour'), ('font-family', 'typeface'), ('font-size', 'text size'), ('text-align', 'horizontal alignment'), ('border', 'a line around an element')]
ITF = [('RAM is volatile.', 'ROM loses its contents when switched off.'), ('A strong password mixes letters, numbers and symbols.', 'Using your name is a secure password.'), ('Verification can be done by double entry.', 'Validation proves data is correct.'),
 ('Proofreading is a form of verification.', 'Spell checkers find every error.'), ('Copying software without a licence breaks copyright law.', 'All software can be copied freely.'), ('Backups protect against data loss.', 'Backups make data less safe.'),
 ('Sitting correctly can reduce back problems.', 'Poor posture has no health effects.'), ('Trailing cables are a safety hazard.', 'Trailing cables are perfectly safe.'), ('HTTPS encrypts data sent to a website.', 'HTTP is more secure than HTTPS.'), ('Two-factor authentication improves security.', 'One password is always enough.')]

def sheet(g, k):
    out = []
    for i in range(k):
        v = [g.ri(1, 99) for _ in range(5)]; tab = ', '.join(f'A{j + 1} = {x}' for j, x in enumerate(v)); f = i % 8
        if f == 0: out.append(N(f'{tab}. What does =SUM(A1:A5) return?', sum(v)))
        elif f == 1: out.append(N(f'{tab}. What does =MAX(A1:A5) return?', max(v)))
        elif f == 2: out.append(N(f'{tab}. What does =MIN(A1:A5) return?', min(v)))
        elif f == 3: out.append(N(f'{tab}. What does =AVERAGE(A1:A5) return? (to 1 d.p.)', round(sum(v) / 5, 1), tol=0.05))
        elif f == 4: t = g.ri(20, 80); out.append(N(f'{tab}. What does =COUNTIF(A1:A5,">{t}") return?', sum(1 for x in v if x > t)))
        elif f == 5: t = g.ri(20, 80); out.append(g.mc(f'A1 = {v[0]}. What does =IF(A1>={t},"Pass","Fail") return?', 'Pass' if v[0] >= t else 'Fail', ['Pass', 'Fail', 'TRUE', 'FALSE']))
        elif f == 6: r = g.ri(2, 9); out.append(g.mc(f'The formula =B2*$C$1 in D2 is copied to D{r}. What does it become?', f'=B{r}*$C$1', [f'=B{r}*$C${r}', f'=B2*$C$1', f'=B{r}*C{r}']))
        else: out.append(N(f'{tab}. What does =ROUND(A1/7,1) return?', round(v[0] / 7, 1), tol=0.01))
    return out

def storage(g, k):
    out = []
    for i in range(k):
        f = i % 3
        if f == 0: n, s = g.ri(5, 40), g.pick([2, 4, 5, 8]); out.append(N(f'Each photo is {s} MB. How many fit on a {n * s / 1000:g} GB card? (1 GB = 1000 MB)', n))
        elif f == 1: mb, sp = g.ri(10, 500), g.pick([2, 5, 10, 20]); out.append(N(f'A {mb * sp} MB file downloads at {sp} MB per second. How many seconds does it take?', mb))
        else: out.append(O('Order these storage capacities from smallest to largest.', ['bit', 'byte', 'kilobyte', 'megabyte', 'gigabyte', 'terabyte']))
    return out

def validate(g, k):
    out = []
    checks = [('An age must be between 11 and 18.', 'range check'), ('A form must not be left blank.', 'presence check'), ('A postcode must match the pattern AA99 9AA.', 'format check'), ('A password must be exactly 8 characters.', 'length check'), ('A quantity must be a whole number.', 'type check')]
    for i in range(k):
        r, c = g.pick(checks); out.append(g.mc(f'Which validation check is described? “{r}”', c, [x[1] for x in checks]))
        lo, hi, v = 11, 18, g.ri(5, 25); out.append(M(f'A range check accepts ages from {lo} to {hi} inclusive. Is {v} accepted?', ['accepted', 'rejected'], 'accepted' if lo <= v <= hi else 'rejected'))
    return out

def ict_units():
    g = R(400010)
    D = defs(g, IDEF)
    ds = lambda ws: [x for x in D if any(w in x['q'] for w in ws)]
    HW = SC.g_devices(SC.R(1), 40, storage=True) + ds(['RAM', 'ROM', 'operating system', 'GUI', 'CLI', 'RFID']) + storage(g, 20) + tfs(g, ITF[0:1])
    NET = ds(['LAN', 'WAN', 'WLAN', 'intranet', 'extranet', 'cloud']) + LX.computing(g.r, 9)[-28:]
    SAF = ds(['encryption', 'firewall', 'phishing', 'pharming', 'smishing', 'biometrics']) + tfs(g, ITF[1:2] + ITF[4:10])
    SLC = [O('Put the stages of the systems life cycle in order.', LIFE)] + [g.mc(f'Which implementation method is this: {d}?', m, [x[0] for x in IMPL]) for m, d in IMPL] + ds(['validation', 'verification', 'check']) + validate(g, 20) + tfs(g, ITF[2:4])
    DB = [g.mc(f'Which field type is best for {f}?', t, list({x[1] for x in FIELD}) + ['text']) for f, t in FIELD] + ds(['primary key']) + SC.g_db(SC.R(2), 24)
    SS = sheet(g, 80) + ds(['cell reference'])
    WEB = [g.mc(f'What does the HTML tag {t} create?', d, [x[1] for x in HTML]) for t, d in HTML] + [g.mc(f'Which HTML tag creates {d}?', t, [x[0] for x in HTML]) for t, d in HTML] + [g.mc(f'Which CSS property sets the {d}?', p, [x[0] for x in CSS]) for p, d in CSS] + ds(['house style'])
    return [('hardware', 'Hardware, software and storage', HW), ('networks', 'Networks and communication', NET), ('safety', 'Safety, security and the effects of IT', SAF), ('lifecycle', 'Systems life cycle and data checks', SLC), ('databases', 'Databases', DB), ('spreadsheets', 'Spreadsheets', SS), ('web', 'Web authoring and document production', WEB)]

# ---------------- Computer Science ----------------
CDEF = [('ALU', 'performs arithmetic and logic operations'), ('control unit', 'manages the fetch–decode–execute cycle'), ('program counter (PC)', 'holds the address of the next instruction'), ('MAR', 'holds the address of the memory location being accessed'), ('MDR', 'holds data fetched from or written to memory'),
 ('accumulator', 'stores results from the ALU'), ('cache', 'fast memory holding frequently used instructions'), ('interrupt', 'a signal asking the CPU for attention'), ('compiler', 'translates a whole high-level program into machine code before running'), ('interpreter', 'translates and runs a program one line at a time'),
 ('assembler', 'translates assembly language into machine code'), ('IDE', 'software with tools such as an editor and debugger for writing programs'), ('parity check', 'an error check using an extra bit to make the number of 1s odd or even'), ('checksum', 'a value calculated from data to detect transmission errors'),
 ('ARQ', 'automatic repeat request: resending data if no acknowledgement arrives'), ('symmetric encryption', 'the same key encrypts and decrypts'), ('asymmetric encryption', 'a public key encrypts and a private key decrypts'), ('lossy compression', 'reduces file size by permanently removing data'), ('lossless compression', 'reduces file size without losing any data'),
 ('DNS', 'translates domain names into IP addresses'), ('cookie', 'a small file stored by a website on the user’s device'), ('DDoS attack', 'flooding a server with traffic so it cannot respond'), ('brute-force attack', 'trying every possible password'), ('primary key (SQL)', 'a field that uniquely identifies each record'),
 ('robot', 'a mechanical device that performs tasks under program control'), ('artificial intelligence', 'computer systems that simulate intelligent behaviour'), ('serial transmission', 'sending bits one after another on one wire'), ('parallel transmission', 'sending several bits at once on several wires')]
def twos(g, k):
    out = []
    for i in range(k):
        n = g.ri(-120, -1); b = format(n & 0xFF, '08b')
        if i % 2: out.append(N(f'What denary value does the 8-bit two’s complement number {b} represent?', n))
        else: out.append(g.mc(f'What is {n} as an 8-bit two’s complement binary number?', b, [format(-n, '08b'), format((n + 1) & 0xFF, '08b'), format((n - 1) & 0xFF, '08b')]))
    return out
def shifts(g, k):
    out = []
    for _ in range(k):
        n, s = g.ri(1, 31), g.ri(1, 3); d = g.pick(['left', 'right'])
        r = (n << s) & 0xFF if d == 'left' else n >> s
        out.append(N(f'The 8-bit binary number {format(n, "08b")} is shifted {s} place(s) to the {d}. What is the result in denary?', r))
    return out
def filesize(g, k):
    out = []
    for i in range(k):
        f = i % 3
        if f == 0: w, h, d = g.pick([100, 200, 400, 800]), g.pick([100, 200, 300, 600]), g.pick([1, 8, 16, 24]); out.append(N(f'An image is {w} × {h} pixels with a colour depth of {d} bits. What is its file size in bytes?', w * h * d // 8, explain='width × height × colour depth ÷ 8'))
        elif f == 1: sr, bd, t = g.pick([8000, 22050, 44100]), g.pick([8, 16]), g.ri(2, 10); out.append(N(f'Sound is sampled at {sr} Hz with a {bd}-bit resolution for {t} s (mono). File size in bytes?', sr * bd * t // 8))
        else: b = g.ri(2, 64); out.append(N(f'How many bits are in {b} bytes?', b * 8))
    return out
def parity(g, k):
    out = []
    for _ in range(k):
        bits = ''.join(g.pick('01') for _ in range(7)); typ = g.pick(['even', 'odd']); ones = bits.count('1')
        p = (ones % 2) if typ == 'even' else (1 - ones % 2)
        out.append(M(f'Using {typ} parity, what parity bit should be added to {bits}?', ['0', '1'], str(p)))
    return out
def logic_expr(g, k):
    out = []
    for _ in range(k):
        A, B, C = g.ri(0, 1), g.ri(0, 1), g.ri(0, 1); f = g.ri(0, 3)
        if f == 0: e, v = '(A AND B) OR C', (A & B) | C
        elif f == 1: e, v = 'NOT (A OR B)', 1 - (A | B)
        elif f == 2: e, v = '(A OR B) AND NOT C', (A | B) & (1 - C)
        else: e, v = 'A XOR (B AND C)', A ^ (B & C)
        out.append(M(f'A = {A}, B = {B}, C = {C}. What is the output of {e}?', ['0', '1'], str(v)))
    for g_, rows in [('NAND', [(0, 0, 1), (0, 1, 1), (1, 0, 1), (1, 1, 0)]), ('NOR', [(0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 0)])]:
        for a, b, o in rows: out.append(M(f'What is the output of a {g_} gate when A = {a} and B = {b}?', ['0', '1'], str(o)))
    return out
def pseudo(g, k):
    out = []
    for i in range(k):
        f = i % 4
        if f == 0: n = g.ri(3, 8); out.append(N(f'What is output?\n\nTotal ← 0\nFOR Count ← 1 TO {n}\n    Total ← Total + Count\nNEXT Count\nOUTPUT Total', n * (n + 1) // 2))
        elif f == 1: x = g.ri(1, 30); out.append(N(f'What is output?\n\nX ← {x}\nWHILE X < 50 DO\n    X ← X * 2\nENDWHILE\nOUTPUT X', next(x * 2 ** j for j in range(10) if x * 2 ** j >= 50)))
        elif f == 2:
            a = [g.ri(1, 50) for _ in range(5)]; out.append(N(f'What is output?\n\nArr ← {a}\nMax ← Arr[1]\nFOR i ← 2 TO 5\n    IF Arr[i] > Max THEN Max ← Arr[i]\nNEXT i\nOUTPUT Max', max(a), explain='Pseudocode arrays here start at index 1.'))
        else: m = g.ri(5, 40); n = g.ri(2, 7); out.append(N(f'What is output?\n\nOUTPUT {m} MOD {n}', m % n))
    out += [N(f'What is output?\n\nOUTPUT {m} DIV {n}', m // n) for m, n in [(g.ri(10, 99), g.ri(2, 9)) for _ in range(12)]]
    return out
def sql(g, k):
    rows = [('Ali', 15, 'Cairo', 72), ('Mia', 16, 'Doha', 85), ('Sam', 15, 'Cairo', 64), ('Noor', 14, 'Amman', 91), ('Leo', 16, 'Cairo', 58), ('Zara', 15, 'Doha', 77)]
    out = []
    for i in range(k):
        rs = g.sample(rows, 5); tab = '; '.join(f'{a},{b},{c},{d}' for a, b, c, d in rs); f = i % 3
        if f == 0: c = g.pick([r[2] for r in rs]); out.append(N(f'Table STUDENTS(Name, Age, City, Score): {tab}.\nSELECT Name FROM STUDENTS WHERE City = "{c}";\nHow many names are returned?', sum(1 for r in rs if r[2] == c)))
        elif f == 1: s = g.ri(55, 90); out.append(N(f'Table STUDENTS(Name, Age, City, Score): {tab}.\nSELECT COUNT(*) FROM STUDENTS WHERE Score > {s};\nWhat is returned?', sum(1 for r in rs if r[3] > s)))
        else: a = g.pick([14, 15, 16]); out.append(N(f'Table STUDENTS(Name, Age, City, Score): {tab}.\nSELECT SUM(Score) FROM STUDENTS WHERE Age = {a};\nWhat is returned?', sum(r[3] for r in rs if r[1] == a)))
    return out
def cs_units():
    g = R(400020); D = defs(g, CDEF); ds = lambda ws: [x for x in D if any(w in x['q'] for w in ws)]
    DATA = SC.g_binary(SC.R(3), 30, 255) + twos(g, 20) + shifts(g, 16) + filesize(g, 24) + [x for x in LX.computing(g.r, 9) if 'hexadecimal' in x['q'] or 'binary numbers' in x['q']] + ds(['compression'])
    TRAN = parity(g, 20) + ds(['parity', 'checksum', 'ARQ', 'encryption', 'serial', 'parallel'])
    HARD = ds(['ALU', 'control unit', 'program counter', 'MAR', 'MDR', 'accumulator', 'cache']) + [O('Put the fetch–decode–execute cycle in order.', ['PC sends address to MAR', 'instruction fetched into MDR', 'PC incremented', 'instruction decoded by CU', 'instruction executed'])] + SC.g_devices(SC.R(4), 20, storage=True)
    SOFT = ds(['interrupt', 'compiler', 'interpreter', 'assembler', 'IDE'])
    INT = ds(['DNS', 'cookie', 'DDoS', 'brute-force', 'robot', 'artificial intelligence'])
    ALG = pseudo(g, 60) + SC.g_trace(SC.R(5), 30, 6) + SC.g_sortsearch(SC.R(6), 16)
    DB = sql(g, 30) + ds(['primary key']) + logic_expr(g, 30)
    return [('data', 'Data representation', DATA), ('transmission', 'Data transmission', TRAN), ('hardware', 'Hardware and the CPU', HARD), ('software', 'Software', SOFT), ('internet', 'The internet, security and emerging technologies', INT), ('algorithms', 'Algorithms and programming', ALG), ('dblogic', 'Databases and Boolean logic', DB)]

if __name__ == '__main__':
    build(10, 'ict', 'it', ict_units())
    build(10, 'cs', 'ics', cs_units())
