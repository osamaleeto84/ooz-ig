"""AS & A Level Computer Science (9618 / IAL) and Information Technology (9626 / IAL). Computed answers, original items."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from al_common import *

def NS(q, v, unit=None, explain=None, rel=0.005):
    v = v if isinstance(v, int) or v == int(v) else sf(v, 4)
    return N(q, v, tol=max(abs(v) * rel, 1e-9), unit=unit, explain=explain)

# ================= COMPUTER SCIENCE =================
def cs_data(g):
    f = g.ri(0, 8); n = g.ri(1, 255)
    if f == 0: return S(f'Convert the denary number {n} to 8-bit binary.', format(n, '08b'))
    if f == 1: return N(f'Convert the binary number {format(n, "08b")} to denary.', n)
    if f == 2: return S(f'Convert the denary number {n} to hexadecimal.', format(n, 'X'), format(n, 'x'))
    if f == 3: v = g.ri(-128, -1); return S(f'Write {v} as an 8-bit two’s complement binary number.', format(v & 0xFF, '08b'))
    if f == 4: v = g.ri(-128, -1); return N(f'The 8-bit two’s complement number {format(v & 0xFF, "08b")} represents which denary value?', v)
    if f == 5: w, h_, d = g.pick([640, 800, 1024, 1920]), g.pick([480, 600, 768, 1080]), g.pick([1, 8, 16, 24]); return NS(f'An image is {w} × {h_} pixels with a colour depth of {d} bits. Find the file size in KiB (1 KiB = 1024 bytes).', w * h_ * d / 8 / 1024, 'KiB')
    if f == 6: sr, bits, sec, ch = g.pick([8000, 22050, 44100]), g.pick([8, 16, 24]), g.ri(5, 120), g.pick([1, 2]); return NS(f'Sound is sampled at {sr} Hz with {bits}-bit resolution for {sec} s in {ch} channel(s). Find the file size in MB (1 MB = 10⁶ bytes).', sr * bits * sec * ch / 8 / 1e6, 'MB')
    if f == 7: d = g.ri(0, 99); return S(f'Write {d} in BCD (two 4-bit groups, no space).', format(d // 10, '04b') + format(d % 10, '04b'))
    b = g.ri(1, 6); return N(f'How many different values can be represented with {b + 4} bits?', 2 ** (b + 4))
def cs_logic(g):
    ops = {'AND': lambda a, b: a & b, 'OR': lambda a, b: a | b, 'XOR': lambda a, b: a ^ b, 'NAND': lambda a, b: 1 - (a & b), 'NOR': lambda a, b: 1 - (a | b)}
    o1, o2 = g.sample(list(ops), 2); a, b, c = g.ri(0, 1), g.ri(0, 1), g.ri(0, 1)
    return M(f'A = {a}, B = {b}, C = {c}. What is the output of (A {o1} B) {o2} C?', ['0', '1'], str(ops[o2](ops[o1](a, b), c)))
def cs_trace(g):
    f = g.ri(0, 3)
    if f == 0: n = g.ri(3, 9); return N(f'Total ← 0; FOR i ← 1 TO {n}: Total ← Total + i; NEXT i. What is Total?', n * (n + 1) // 2)
    if f == 1: n = g.ri(3, 8); return N(f'X ← 1; FOR i ← 1 TO {n}: X ← X * 2; NEXT i. What is X?', 2 ** n)
    if f == 2: a = [g.ri(1, 50) for _ in range(6)]; return N(f'Max ← A[1]; FOR i ← 2 TO 6: IF A[i] > Max THEN Max ← A[i]. A = {a}. What is Max?', max(a))
    n = g.ri(2, 7); return N(f'FUNCTION F(n): IF n = 0 THEN RETURN 1 ELSE RETURN n * F(n − 1). What is F({n})?', math.factorial(n), explain='recursion')
def cs_search(g):
    n = g.pick([16, 32, 64, 100, 128, 500, 1000, 1024]); return [N(f'What is the maximum number of comparisons a binary search needs on {n} sorted items?', math.floor(math.log2(n)) + 1), N(f'What is the maximum number of comparisons a linear search needs on {n} items?', n)]
def cs_fp(g):
    m, e = g.ri(0, 7), g.ri(1, 4)
    bits = '1' + format(m, '03b') + '000'
    return NS(f'A floating-point number has the 8-bit mantissa 0.{bits} (binary point after the first bit) and exponent {e} (denary). Find its denary value.', (0.5 + m / 16) * 2 ** e)
CS_AS = [('bit', 'a single binary digit'), ('kibibyte', '1024 bytes'), ('lossy compression', 'compression that permanently removes some data'), ('lossless compression', 'compression where the original can be reconstructed exactly'), ('run-length encoding', 'storing a repeated value once with a count'), ('vector graphic', 'an image stored as objects and their properties'),
 ('IP address', 'a numeric address identifying a device on a network'), ('packet switching', 'data split into packets that may take different routes'), ('router', 'a device that forwards packets between networks'), ('cache memory', 'fast memory holding frequently used data near the CPU'), ('MAR', 'register holding the address of the memory location being accessed'),
 ('MDR', 'register holding data read from or written to memory'), ('program counter', 'register holding the address of the next instruction'), ('interrupt', 'a signal that causes the processor to pause its current task'), ('assembler', 'translates assembly language into machine code'), ('compiler', 'translates the whole high-level program before running it'),
 ('interpreter', 'translates and runs a program one statement at a time'), ('firewall', 'monitors and controls network traffic by rules'), ('encryption', 'making data unreadable without a key'), ('primary key', 'a field that uniquely identifies each record'), ('foreign key', 'a field linking to the primary key of another table'),
 ('first normal form', 'no repeating groups of attributes'), ('abstraction', 'removing unnecessary detail'), ('decomposition', 'breaking a problem into smaller parts'), ('stack', 'a last-in, first-out data structure'), ('queue', 'a first-in, first-out data structure')]
CS_A2 = [('normalised floating point', 'mantissa starts 01 or 10 for maximum precision'), ('overflow', 'a result too large for the available bits'), ('TCP/IP', 'protocol stack with application, transport, internet and link layers'), ('circuit switching', 'a dedicated path is set up for the whole communication'), ('half adder', 'adds two bits producing sum and carry'),
 ('flip-flop', 'a circuit that stores one bit'), ('Karnaugh map', 'a grid used to simplify Boolean expressions'), ('RISC', 'a processor with a small set of simple instructions'), ('pipelining', 'overlapping the stages of several instructions'), ('virtual memory', 'using secondary storage as an extension of RAM'),
 ('paging', 'dividing memory into fixed-size blocks'), ('digital certificate', 'an electronic document verifying ownership of a public key'), ('symmetric encryption', 'the same key encrypts and decrypts'), ('asymmetric encryption', 'a public key encrypts and a private key decrypts'), ('supervised learning', 'machine learning from labelled data'),
 ('Dijkstra’s algorithm', 'finds the shortest path in a weighted graph'), ('A* algorithm', 'a shortest-path algorithm using a heuristic'), ('linked list', 'a dynamic structure where each node points to the next'), ('binary tree', 'a structure where each node has at most two children'), ('hash table', 'a structure that maps keys to locations with a hash function'),
 ('inheritance', 'a class taking the attributes and methods of a parent class'), ('polymorphism', 'a method behaving differently in different classes'), ('encapsulation', 'keeping data and methods together and hiding data'), ('declarative programming', 'stating facts and rules, as in Prolog'), ('exception handling', 'dealing with run-time errors without crashing')]
def cs_as():
    g = R(661001); T = defs2(g, CS_AS); t = lambda *w: [x for x in T if any(k in x.get('_k', x['q']) for k in w)]
    return [('data', 'Information representation', gen(g, [cs_data], 180) + t('bit', 'kibibyte', 'compression', 'encoding', 'vector')), ('comms', 'Communication', t('IP', 'packet', 'router') + qa(g, [('Which topology connects every device to a central node?', 'star'), ('Which protocol sends web pages securely?', 'HTTPS'), ('Which protocol sends email between servers?', 'SMTP'), ('Which device converts domain names into IP addresses?', 'DNS server'), ('How many bits are in an IPv4 address?', '32'), ('How many bits are in an IPv6 address?', '128')])),
            ('hardware', 'Hardware and processor fundamentals', t('cache', 'MAR', 'MDR', 'counter', 'interrupt') + gen(g, [cs_logic], 60) + [O('Put the fetch stage in order.', ['PC → MAR', 'MAR address sent to memory', 'instruction copied to MDR', 'MDR → CIR', 'PC incremented'])]),
            ('software', 'System software and security', t('assembler', 'compiler', 'interpreter', 'firewall', 'encryption')), ('databases', 'Databases', t('key', 'normal form') + qa(g, [('Which SQL keyword filters rows?', 'WHERE'), ('Which SQL keyword sorts results?', 'ORDER BY'), ('Which SQL keyword combines rows from two tables?', 'JOIN'), ('Which SQL command adds a new record?', 'INSERT INTO'), ('Which SQL command changes existing data?', 'UPDATE'), ('Which SQL function counts rows?', 'COUNT()')])),
            ('algorithms', 'Algorithms and programming', gen(g, [cs_trace, cs_search], 120) + t('abstraction', 'decomposition', 'stack', 'queue'))]
def cs_a2():
    g = R(662001); T = defs2(g, CS_A2); t = lambda *w: [x for x in T if any(k in x.get('_k', x['q']) for k in w)]
    return [('representation2', 'Data representation', gen(g, [cs_fp, cs_data], 100) + t('floating', 'overflow')), ('comms2', 'Communication and Internet technologies', t('TCP', 'circuit') + qa(g, [('Which TCP/IP layer contains HTTP?', 'application layer'), ('Which TCP/IP layer contains TCP?', 'transport layer'), ('Which TCP/IP layer contains IP?', 'internet (network) layer'), ('Which protocol transfers files?', 'FTP'), ('Which protocol retrieves email and keeps it on the server?', 'IMAP'), ('What is BitTorrent an example of?', 'a peer-to-peer protocol'), ('What does a router use to forward packets?', 'a routing table')])),
            ('hardware2', 'Hardware, Boolean algebra and processors', gen(g, [cs_logic], 60) + t('adder', 'flip-flop', 'Karnaugh', 'RISC', 'pipelining') + qa(g, [('Simplify A + A·B.', 'A'), ('Simplify A·(A + B).', 'A'), ('What is NOT(A + B) by De Morgan’s law?', 'NOT A · NOT B'), ('What is NOT(A · B) by De Morgan’s law?', 'NOT A + NOT B'), ('Simplify A + NOT A.', '1'), ('Simplify A · NOT A.', '0')])),
            ('os2', 'System software and security', t('virtual', 'paging', 'certificate', 'symmetric', 'asymmetric')), ('ai', 'Artificial intelligence', t('supervised', 'Dijkstra', 'A*') + qa(g, [('Which learning uses rewards and penalties?', 'reinforcement learning'), ('Which learning finds patterns in unlabelled data?', 'unsupervised learning'), ('What is a neural network layer between input and output called?', 'a hidden layer'), ('What is deep learning?', 'machine learning using many-layered neural networks'), ('What is back propagation used for?', 'adjusting weights to reduce error')]) + [N(f'Graph edges: A–B {a}, B–C {b}, A–C {c}. What is the shortest distance from A to C?', min(c, a + b)) for a, b, c in [(g.ri(1, 9), g.ri(1, 9), g.ri(2, 20)) for _ in range(30)]]),
            ('structures', 'Data structures and algorithms', t('linked', 'tree', 'hash') + gen(g, [cs_trace, cs_search], 100) + qa(g, [('What is the time complexity of binary search?', 'O(log n)'), ('What is the time complexity of linear search?', 'O(n)'), ('What is the worst-case complexity of bubble sort?', 'O(n²)'), ('What is the average complexity of merge sort?', 'O(n log n)')])),
            ('paradigms', 'Programming paradigms', t('inheritance', 'polymorphism', 'encapsulation', 'declarative', 'exception'))]

# ================= INFORMATION TECHNOLOGY =================
def it_sheet(g):
    v = [g.ri(1, 99) for _ in range(5)]; f = g.ri(0, 5); cells = 'A1:A5 = ' + ', '.join(map(str, v))
    if f == 0: return N(f'{cells}. What is =SUM(A1:A5)?', sum(v))
    if f == 1: return NS(f'{cells}. What is =AVERAGE(A1:A5)?', sum(v) / 5)
    if f == 2: k = g.ri(20, 80); return N(f'{cells}. What is =COUNTIF(A1:A5,">{k}")?', sum(1 for x in v if x > k))
    if f == 3: return N(f'{cells}. What is =MAX(A1:A5)−MIN(A1:A5)?', max(v) - min(v))
    if f == 4: k = g.ri(20, 80); x = g.pick(v); return M(f'A1 = {x}. What does =IF(A1>={k},"Pass","Fail") show?', ['Pass', 'Fail'], 'Pass' if x >= k else 'Fail')
    p, r = g.ri(10, 500), g.pick([5, 10, 15, 20]); return NS(f'B2 = {p} and C2 = {r}%. What is =B2*(1+C2)?', p * (1 + r / 100))
def it_cpa(g):
    a, b, c_, d = g.ri(2, 12), g.ri(2, 12), g.ri(2, 12), g.ri(2, 12)
    return N(f'Tasks: A ({a} days), then B ({b} days) and C ({c_} days) both after A, then D ({d} days) after both B and C. What is the shortest project duration (days)?', a + max(b, c_) + d, explain='critical path')
def it_net(g):
    f = g.ri(0, 1); size, bw = g.ri(1, 900), g.pick([2, 8, 10, 50, 100])
    if f == 0: return NS(f'How many seconds does it take to download a {size} MB file at {bw} Mbps? (1 byte = 8 bits)', size * 8 / bw, 's')
    return NS(f'A video stream uses {bw} Mbps. How many GB does a {size // 10 + 1}-minute stream use? (1 GB = 1000 MB)', bw * 60 * (size // 10 + 1) / 8 / 1000, 'GB')
IT_AS = [('expert system', 'software that mimics a human expert using a knowledge base and inference engine'), ('knowledge base', 'the facts and rules of an expert system'), ('inference engine', 'the part of an expert system that applies rules to facts'), ('sensor', 'an input device that measures a physical quantity'), ('actuator', 'a device that produces movement from a signal'),
 ('monitoring system', 'a system that records data without taking action'), ('control system', 'a system that uses feedback to change conditions'), ('validation', 'checking that data is reasonable and allowed'), ('verification', 'checking that data has been copied or entered accurately'), ('range check', 'checking data lies between limits'),
 ('relational database', 'a database of linked tables'), ('flat-file database', 'a database stored in a single table'), ('referential integrity', 'a foreign key must match an existing primary key'), ('absolute reference', 'a cell reference that does not change when copied, e.g. $A$1'), ('relative reference', 'a cell reference that changes when copied'),
 ('utility software', 'programs that maintain or protect the computer'), ('mail merge', 'combining a template letter with data from a file'), ('phishing', 'fake messages trying to steal personal data'), ('cloud computing', 'storing and processing data on remote servers'), ('LAN', 'a network covering a small area')]
IT_A2 = [('critical path', 'the longest sequence of dependent tasks'), ('Gantt chart', 'a bar chart showing tasks against time'), ('PERT chart', 'a network diagram of task dependencies'), ('waterfall model', 'development in strict sequential stages'), ('agile development', 'development in short iterative cycles'),
 ('parallel changeover', 'running the old and new systems together'), ('direct changeover', 'replacing the old system immediately'), ('pilot changeover', 'introducing the system in one part of an organisation first'), ('phased changeover', 'introducing the system one module at a time'), ('tweening', 'creating frames between two key frames'),
 ('vector animation', 'animation of objects defined mathematically'), ('virtual reality', 'a computer-generated 3D environment'), ('augmented reality', 'digital content overlaid on the real world'), ('telemedicine', 'providing health care at a distance'), ('e-commerce', 'buying and selling online'),
 ('VPN', 'an encrypted connection over a public network'), ('biometrics', 'identification by physical characteristics'), ('data protection law', 'rules for collecting and storing personal data'), ('copyright', 'legal protection for original work'), ('RFID', 'tags read by radio waves')]
def ict_as():
    g = R(671001); T = defs2(g, IT_AS); t = lambda *w: [x for x in T if any(k in x.get('_k', x['q']) for k in w)]
    return [('systems', 'Data, information and hardware', t('utility', 'cloud', 'LAN') + gen(g, [it_net], 60)), ('monitoring', 'Monitoring, control and expert systems', t('expert', 'knowledge', 'inference', 'sensor', 'actuator', 'monitoring', 'control')),
            ('quality', 'Quality of information, validation and verification', t('validation', 'verification', 'range') + qa(g, [('Which check ensures a field is not left empty?', 'presence check'), ('Which check ensures data has the right pattern, e.g. AB123?', 'format check'), ('Which check uses an extra digit calculated from the others?', 'check digit'), ('Which method compares two typed copies of data?', 'double entry')])),
            ('spreadsheets', 'Spreadsheets', gen(g, [it_sheet], 140) + t('reference')), ('databases', 'Database, file concepts and communication', t('database', 'integrity', 'mail merge', 'phishing') + qa(g, [('Which file type stores data separated by commas?', 'CSV'), ('Which database relationship links one record to many?', 'one-to-many'), ('Which query finds records matching criteria?', 'a select query'), ('What is a composite key?', 'a key made from two or more fields'), ('What is a lookup?', 'choosing a value from another table or list'), ('What is an indexed sequential file?', 'a sequential file with an index for direct access')]))]
def ict_a2():
    g = R(672001); T = defs2(g, IT_A2); t = lambda *w: [x for x in T if any(k in x.get('_k', x['q']) for k in w)]
    return [('project', 'Project management', gen(g, [it_cpa], 80) + t('critical', 'Gantt', 'PERT')), ('lifecycle', 'System life cycle', t('waterfall', 'agile', 'changeover')),
            ('graphics', 'Graphics and animation', t('tweening', 'vector') + [N(f'An animation runs at {fps} fps for {s} s. How many frames are needed?', fps * s) for fps, s in [(g.pick([12, 24, 25, 30, 60]), g.ri(2, 60)) for _ in range(30)]]),
            ('emerging', 'Emerging technologies and IT in society', t('virtual', 'augmented', 'telemedicine', 'commerce', 'RFID') + gen(g, [it_net], 60)), ('security', 'Networks, security and law', t('VPN', 'biometrics', 'protection', 'copyright')), ('spreadsheets2', 'Advanced spreadsheets', gen(g, [it_sheet], 100))]

if __name__ == '__main__':
    build(11, 'cs', 'alx', cs_as()); build(12, 'cs', 'a2x', cs_a2())
    build(11, 'ict', 'alt', ict_as()); build(12, 'ict', 'a2t', ict_a2())
