"""Cambridge Primary Digital Literacy, stages 1-6. Original scenario-based items."""
import sys, os, random, string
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

PRIVATE = ['home address', 'password', 'phone number', 'school name and uniform photo', 'date of birth', 'bank card number', 'current location', 'full name with your address']
OKSHARE = ['favourite colour', 'favourite book', 'a drawing of a cat', 'your opinion about a film', 'a joke', 'your favourite sport', 'a photo of a sunset']
SCEN = [  # situation, best action, wrong actions
 ('A stranger online asks for your home address.', 'Do not reply and tell a trusted adult.', ['Send the address.', 'Ask for their address first.', 'Send a photo of your house.']),
 ('Someone sends you unkind messages again and again.', 'Do not reply, save the messages and tell a trusted adult.', ['Send unkind messages back.', 'Delete your account and say nothing.', 'Share the messages with everyone.']),
 ('A pop-up says “You won a prize! Click here!”', 'Do not click it and close the window.', ['Click it quickly.', 'Enter your parents’ card details.', 'Send it to friends.']),
 ('A game asks you to make an account.', 'Ask a trusted adult before signing up.', ['Use your full name and address.', 'Use your parent’s password.', 'Sign up without asking anyone.']),
 ('You see something online that upsets you.', 'Close it and tell a trusted adult.', ['Keep watching it.', 'Share it with friends.', 'Keep it secret.']),
 ('An online friend asks to meet you in person.', 'Say no and tell a trusted adult.', ['Meet them alone.', 'Meet them at night.', 'Give them your phone number.']),
 ('A friend asks for your password.', 'Keep it private and do not share it.', ['Tell them.', 'Write it on the board.', 'Post it online.']),
 ('An email asks you to “confirm your password” with a strange link.', 'Do not click the link; it may be phishing.', ['Click and type your password.', 'Reply with your password.', 'Forward it to all your contacts.']),
 ('You want to use a photo you found online in your project.', 'Check you are allowed to use it and say where it came from.', ['Copy it and say you took it.', 'Use any photo without thinking.', 'Remove the name of the person who took it.']),
 ('You have been on a tablet for three hours.', 'Take a break and do something active.', ['Keep going all night.', 'Skip meals to keep playing.', 'Hide the tablet under your pillow.']),
 ('Someone posts an embarrassing photo of a classmate.', 'Do not share it and report it.', ['Share it with the class.', 'Add a funny comment.', 'Save it to your phone.']),
 ('You forget to log out of a school computer.', 'Go back and log out so nobody can use your account.', ['Leave it.', 'Tell everyone your password.', 'Switch off the screen only.']),
 ('A website asks to know your location.', 'Say no unless a trusted adult agrees.', ['Always say yes.', 'Type your home address too.', 'Share your location with everyone.']),
 ('You receive a message from an unknown number with a link.', 'Do not open the link and tell a trusted adult.', ['Open the link.', 'Reply with your name.', 'Send it to your friends.'])]
SHORT = [('Ctrl + C', 'copy'), ('Ctrl + V', 'paste'), ('Ctrl + X', 'cut'), ('Ctrl + Z', 'undo'), ('Ctrl + S', 'save'), ('Ctrl + P', 'print'), ('Ctrl + B', 'bold'), ('Ctrl + A', 'select all'), ('Ctrl + F', 'find'), ('Ctrl + I', 'italic')]
TOOLS = [('write a story', 'a word processor'), ('make a slideshow for a talk', 'presentation software'), ('work out totals for a class budget', 'a spreadsheet'), ('edit a photo', 'a photo editor'), ('search for information', 'a web browser and search engine'),
 ('send a message to a teacher', 'email'), ('draw a picture', 'a paint program'), ('record your voice', 'a sound recorder'), ('make a short film', 'video-editing software'), ('store files online', 'cloud storage')]
PARTS = [('To', 'the email address of the person receiving the email'), ('Subject', 'a short title saying what the email is about'), ('CC', 'sends a copy to another person'), ('Attachment', 'a file sent with the email'), ('Reply all', 'answers everyone who received the email'), ('Forward', 'sends an email you received to someone new')]
NETI = [('Use polite language online.', 'Writing in CAPITAL LETTERS is polite.'), ('Think before you post.', 'Posts can always be completely deleted forever.'), ('Ask before sharing a photo of someone.', 'You can share anyone’s photo without asking.'),
 ('Your digital footprint is the trail of what you do online.', 'Nothing you do online leaves a trace.'), ('Strong passwords mix letters, numbers and symbols.', 'Your pet’s name is a strong password.'), ('Not everything online is true.', 'Everything on the internet is true.'),
 ('A trusted adult can help with online problems.', 'You should never tell anyone about online problems.'), ('Taking breaks from screens is healthy.', 'Screens are good for you all day and night.'), ('Reliable websites often show an author and a date.', 'A website with lots of adverts is always reliable.'),
 ('You should credit the creator when you use their work.', 'Copying someone’s work is always allowed.'), ('Two-step verification makes accounts safer.', 'Two-step verification makes accounts less safe.'), ('Software updates can fix security problems.', 'Updates always make devices less secure.'),
 ('Cyberbullying is bullying that happens online.', 'Cyberbullying is harmless because it is online.'), ('Fake news is false information made to look real.', 'Fake news is always easy to spot.'), ('Private information should stay private.', 'Your password is fine to share with friends.')]
SOURCES = [('a government health website (.gov)', 'reliable'), ('a museum’s official website', 'reliable'), ('an encyclopedia written by experts', 'reliable'), ('a university website (.edu / .ac)', 'reliable'),
 ('an anonymous post with no date or author', 'unreliable'), ('a page full of adverts saying “miracle cure!”', 'unreliable'), ('a social media rumour', 'unreliable'), ('a quiz site where anyone can edit answers', 'unreliable')]
SEARCH = [('the life cycle of a frog', 'frog life cycle'), ('how tall the Eiffel Tower is', 'Eiffel Tower height'), ('what penguins eat', 'penguin diet'), ('the capital city of Kenya', 'capital of Kenya'),
 ('when the first Moon landing was', 'first Moon landing date'), ('how volcanoes erupt', 'how volcanoes erupt'), ('the population of Egypt', 'Egypt population'), ('how many legs a spider has', 'spider legs number')]

def g_scen(g, k):
    out = [g.mc(f'What should you do? {s}', r, w) for s, r, w in g.sample(SCEN, k)]
    out += [MT('Match each situation to the best action.', [(s, r) for s, r, _ in g.sample(SCEN, 4)]) for _ in range(k // 5)]
    return out

def g_private(g, k):
    out = []
    for i in range(k):
        if i % 3 == 2: out.append(C('Sort the information.', {'Keep private': g.sample(PRIVATE, 3), 'OK to share with friends': g.sample(OKSHARE, 3)}))
        elif i % 2: out.append(g.mc('Which information should you keep private online?', g.pick(PRIVATE), OKSHARE))
        else: out.append(g.mc('Which is safe to share with friends online?', g.pick(OKSHARE), PRIVATE))
    return out

def pw(g, strong):
    if strong:
        w = g.pick(['Tiger', 'Moon', 'River', 'Cactus', 'Falcon', 'Rocket']) + g.pick(['Blue', 'Jump', 'Sky', 'Rain']) + str(g.ri(10, 99)) + g.pick('!#$%&?')
        return ''.join(w)
    return g.pick([g.pick(['password', '123456', 'qwerty', 'abc123', '111111', 'letmein']), g.pick(['sara', 'omar', 'leo', 'mia']) + str(g.ri(1, 12)), g.pick(['cat', 'dog', 'ball'])])

def g_pw(g, k):
    out = []
    for i in range(k):
        s = pw(g, True); weak = [pw(g, False) for _ in range(5)]
        out.append(g.mc('Which password is the strongest?', s, weak, why='Long passwords mixing upper and lower case letters, numbers and symbols are hardest to guess.'))
    return out

def g_short(g, k):
    out = []
    for i, (c, a) in enumerate(g.sample(SHORT, k)):
        if i % 2: out.append(g.mc(f'What does the shortcut {c} do?', a, [x[1] for x in SHORT]))
        else: out.append(g.mc(f'Which shortcut is used to {a}?', c, [x[0] for x in SHORT]))
    return out

def g_tools(g, k):
    return [g.mc(f'Which tool is best to {t}?', r, [x[1] for x in TOOLS]) for t, r in g.sample(TOOLS, k)]

def g_email(g, k):
    out = [g.mc(f'In an email, what is the “{p}”?' if p not in ('Reply all', 'Forward') else f'What does “{p}” do in an email?', d, [x[1] for x in PARTS]) for p, d in g.sample(PARTS, k)]
    for _ in range(k // 3):
        n = g.pick(['sara', 'omar', 'leo', 'mia']); d = g.pick(['school.org', 'mail.com'])
        out.append(g.mc('Which is a correctly written email address?', f'{n}.k@{d}', [f'{n}.k.{d}', f'{n} k@{d}', f'@{n}{d}', f'{n}@@{d}']))
    return out

def g_sources(g, k):
    return [M(f'Is {s} likely to be a reliable or an unreliable source?', ['reliable', 'unreliable'], r) for s, r in g.sample(SOURCES, k)] + [C('Sort the sources.', {'More reliable': [s for s, r in g.sample(SOURCES[:4], 2)], 'Less reliable': [s for s, r in g.sample(SOURCES[4:], 2)]})]

def g_search(g, k):
    out = []
    for t, kw in g.sample(SEARCH, k):
        w = [f'I want to know about {t} please', t.split()[-1], f'{t} and other things too', 'search the internet']
        out.append(g.mc(f'Which keywords are best for searching for {t}?', kw, w))
    return out

def g_files(g, k):
    out = []
    for i in range(k):
        subj = g.pick(['science', 'maths', 'history', 'art']); topic = g.pick(['volcano', 'fractions', 'pyramids', 'portrait']); n = g.ri(1, 5)
        if i % 3 == 0: out.append(g.mc('Which is the best file name for your project?', f'{subj}-{topic}-draft{n}', ['document1', 'aaaa', 'new new final FINAL', 'untitled']))
        elif i % 3 == 1:
            f, s = g.ri(2, 5), g.ri(2, 4); out.append(N(f'You have {f} folders. Each folder has {s} files. How many files is that?', f * s))
        else: out.append(M(f'Where is the best place to save your {subj} homework?', [f'in a folder called “{subj.capitalize()}”', 'on the desktop with everything else', 'in the Recycle Bin', 'nowhere — do not save it'], f'in a folder called “{subj.capitalize()}”'))
    return out

def g_phish(g, k):
    flags = [('“URGENT! Your account will close in 1 hour!”', 'it creates panic to rush you'), ('a sender address like support@amaz0n-help.biz', 'the address looks fake'), ('“Dear customer, send your password to verify”', 'real companies never ask for your password'),
     ('lots of spelling mistakes', 'scam messages often have errors'), ('“You won a free phone! Pay $5 delivery”', 'prizes you did not enter for are often scams'), ('a link that does not match the company’s real website', 'the link may lead to a fake site')]
    out = []
    for f, why in g.sample(flags, k):
        out.append(g.mc(f'A message contains {f}. Why is this a warning sign?', why, [x[1] for x in flags]))
    return out

def g_wellbeing(g, k):
    S = [('Stop using screens about an hour before bed.', 'Use your phone in bed until you fall asleep.'), ('Sit up straight and keep the screen at eye level.', 'Lie on your front to use a laptop for hours.'), ('Look away from the screen every 20 minutes.', 'Stare at the screen without blinking.'),
         ('Balance screen time with outdoor play.', 'Replace all outdoor play with games.'), ('Turn off notifications when doing homework.', 'Check every notification during homework.')]
    out = [tf(g, a, b) for a, b in S]
    out += [g.mc('Which is a healthy screen habit?', a, [b for _, b in S]) for a, _ in g.sample(S, k)]
    return out

def g_footprint(g, k):
    acts = [('posting a photo', 'adds to your digital footprint'), ('commenting on a video', 'adds to your digital footprint'), ('searching on a website', 'can add to your digital footprint'), ('reading a paper book', 'does not add to your digital footprint'), ('playing football in the park (no phone)', 'does not add to your digital footprint')]
    return [g.mc(f'Does {a} add to your digital footprint?', r, list({x[1] for x in acts})) for a, r in g.sample(acts, k)]

def g_parts(g, k):
    P = [('the screen', 'shows pictures and words'), ('the keyboard', 'types letters and numbers'), ('the mouse / trackpad', 'moves the pointer'), ('the speakers', 'play sound'), ('the camera', 'takes photos and videos'), ('the power button', 'turns the device on and off'), ('the charger', 'charges the battery'), ('the microphone', 'records sound')]
    out = []
    for i, (p, f) in enumerate(g.sample(P, k)):
        out.append(g.mc(f'What does {p} do?' if i % 2 else f'Which part {f}?', f if i % 2 else p, [x[1] for x in P] if i % 2 else [x[0] for x in P]))
    return out

NAMES = ['Sara', 'Omar', 'Lily', 'Yusuf', 'Mia', 'Ali', 'Zara', 'Leo', 'Noor', 'Adam']
def g_paths(g, k):
    F = ['Documents', 'School', 'Year 5', 'Science', 'Projects', 'Photos', 'Trips', 'Maths', 'Homework', 'Art']
    out = []
    for i in range(k):
        d = g.sample(F, g.ri(2, 5)); f = g.pick(['volcano.docx', 'trip.jpg', 'budget.xlsx', 'talk.pptx', 'song.mp3'])
        path = ' > '.join(d + [f])
        if i % 2: out.append(N(f'A file is saved here: {path}. How many folders is it inside?', len(d)))
        else: out.append(g.mc(f'A file is saved here: {path}. Which folder is the file directly inside?', d[-1], d[:-1] + [f]))
    return out

def g_screen(g, k):
    out = []
    days = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri']
    for i in range(k):
        n = g.pick(NAMES); v = g.sample(range(20, 150, 5), 5); tab = ', '.join(f'{d} {m} min' for d, m in zip(days, v))
        f = i % 3
        if f == 0: out.append(g.mc(f'{n}’s screen time: {tab}. On which day was screen time the highest?', days[v.index(max(v))], days))
        elif f == 1: out.append(N(f'{n}’s screen time: {tab}. What is the total in minutes?', sum(v), unit='minutes'))
        else:
            a, b = g.ri(20, 70), g.ri(20, 70); out.append(N(f'{n} uses a tablet for {a} minutes before school and {b} minutes after school. How many minutes is that altogether?', a + b, unit='minutes'))
    return out

def g_storage(g, k):
    out = []
    for i in range(k):
        size = g.pick([2, 3, 4, 5]); total = size * g.ri(5, 40)
        if i % 2: out.append(N(f'Each photo is {size} MB. How many photos fit in {total} MB?', total // size))
        else:
            v = g.ri(300, 1900); out.append(M(f'A video is {v:,} MB. Is that more than 1 GB? (1 GB = 1,000 MB)', ['yes', 'no'], 'yes' if v > 1000 else 'no'))
    return out

def g_req(g, k):
    T = [('{n} gets a friend request from someone they have never met.', 'Ignore or decline it and tell a trusted adult.', ['Accept it straight away.', 'Send them your address.', 'Send them photos.']),
         ('{n}’s friend shares a funny but unkind meme about a classmate.', 'Do not share it and support the classmate.', ['Share it with everyone.', 'Like and comment on it.', 'Print it out.']),
         ('{n} sees an advert saying “Free game coins — enter your parent’s card number!”', 'Close it; never enter card details.', ['Enter the card number.', 'Ask a friend for their card number.', 'Share the advert.']),
         ('{n} wants to download a new app.', 'Ask a trusted adult and use an official app store.', ['Download it from any website.', 'Turn off the antivirus first.', 'Use a friend’s password.']),
         ('{n} gets a message: “Don’t tell your parents we are talking.”', 'Stop chatting and tell a trusted adult immediately.', ['Keep it secret.', 'Reply with personal details.', 'Delete only that message.'])]
    out = []
    for i in range(k):
        t, r, w = g.pick(T); out.append(g.mc('What should they do? ' + t.format(n=g.pick(NAMES)), r, w))
    return out

def units(stage):
    g = R(6600 + stage); n = lambda a: a + stage * 2
    SF = g_req(g, 30) + g_scen(g, n(10)) + g_private(g, n(24)) + g_pw(g, n(16)) + g_phish(g, 6 if stage >= 3 else 0)
    CZ = g_screen(g, 30) + [tf(g, a, b) for a, b in NETI[:7 + stage]] + [TF(a, True) for a, b in NETI[:7 + stage]] + [TF(b, False, a) for a, b in NETI[:7 + stage]] + g_wellbeing(g, 5) + g_footprint(g, 5) + g_scen(g, n(8))
    IN = (g_sources(g, 8) + g_search(g, 8) if stage >= 2 else []) + [tf(g, a, b) for a, b in NETI[5:10]] + [M(f'You copy a sentence from a website into your report. What should you do?', ['Say where it came from (give credit).', 'Pretend you wrote it.', 'Change one word and keep it secret.', 'Nothing.'], 'Say where it came from (give credit).')] + g_pw(g, n(10))
    TL = g_tools(g, 10) + g_files(g, n(30)) + g_paths(g, 24) + (g_storage(g, 16) if stage >= 4 else []) + (g_short(g, 10) if stage >= 2 else []) + g_parts(g, 8)
    CM = g_email(g, n(18)) + [g.mc('Which message is the most polite?', 'Hi Mr Ali, could you please check my homework? Thank you.', ['CHECK MY HOMEWORK NOW', 'hw?? asap', 'Why haven’t you checked it yet?!']) for _ in range(3)] + g_scen(g, 6)
    if stage <= 2: IN = IN + g_parts(g, 8) + g_private(g, 20)
    return [('safety', 'Staying safe online', SF), ('citizen', 'Digital citizenship and wellbeing', CZ), ('info', 'Finding and judging information', IN), ('tools', 'Devices, tools and files', TL), ('comm', 'Communication and collaboration', CM)]

if __name__ == '__main__':
    for st in range(1, 10): build(st, 'digital', f'd{st}', units(st))
