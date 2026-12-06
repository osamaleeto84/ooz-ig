"""IGCSE English Language (0500 / 4EA1) and ESL (0510 / 4ES1). Original passages."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from igc_common import *
import subj_english_ls as EL, subj_esl as ESL, ls_extras as LX, more_english as ME

PASS = [
 ('The Flood', 'By the third day the river had stopped behaving like a river. It sprawled across the fields, brown and indifferent, swallowing fence posts and the low stone wall my grandfather had built the summer I was born. From the bedroom window I watched a chicken coop drift past, slowly turning, as if it were taking one last look at the farm. Mother did not cry. She simply folded the good tablecloth into the top of the wardrobe, the way you might put away something you expected to need again.', [
   M('What does “stopped behaving like a river” suggest?', ['the water had spread far beyond its normal limits', 'the river had dried up', 'the river was frozen', 'the river was clean'], 'the water had spread far beyond its normal limits'),
   M('What is the effect of describing the river as “indifferent”?', ['it seems not to care about the damage it causes', 'it seems friendly', 'it seems confused', 'it seems small'], 'it seems not to care about the damage it causes'),
   M('Why might the writer mention the wall built “the summer I was born”?', ['to show the flood is destroying personal history', 'to describe building materials', 'to give a date', 'to show the wall was new'], 'to show the flood is destroying personal history'),
   M('What does the image of the coop “taking one last look” convey?', ['a sad, almost human farewell', 'excitement', 'humour only', 'speed'], 'a sad, almost human farewell'),
   E('How does the writer present the mother’s reaction? Explain using the text.', 'She stays calm and practical (“did not cry”, folds the tablecloth), suggesting quiet strength and hope that life will return to normal.', 4)]),
 ('Is Space Tourism Worth It?', 'For a few minutes of weightlessness, today’s space tourists pay more than most people earn in a lifetime. Supporters argue that this money funds reusable rockets that will one day make spaceflight cheap for everyone. Critics reply that each launch releases soot high into the atmosphere, where its warming effect lasts far longer than at ground level. Both sides agree on one thing: the industry is growing faster than the rules that govern it.', [
   M('What is the purpose of this text?', ['to present a balanced debate', 'to tell a story', 'to give instructions', 'to describe a person'], 'to present a balanced debate'),
   M('What contrast is made in the first sentence?', ['a few minutes of experience versus a lifetime of earnings', 'rich versus poor countries', 'old versus new rockets', 'day versus night'], 'a few minutes of experience versus a lifetime of earnings'),
   M('What is the supporters’ main argument?', ['the money funds technology that will make spaceflight cheaper', 'space is beautiful', 'rockets are clean', 'tourists enjoy it'], 'the money funds technology that will make spaceflight cheaper'),
   M('Why is soot high in the atmosphere a concern?', ['its warming effect lasts longer there', 'it blocks radio signals', 'it makes rockets slower', 'it falls as rain'], 'its warming effect lasts longer there'),
   M('What do both sides agree on?', ['regulation has not kept up with the industry', 'space tourism should stop', 'rockets are cheap', 'soot is harmless'], 'regulation has not kept up with the industry')]),
 ('The Market at Dawn', 'Before the sun had properly decided to rise, the market was already arguing with itself. Fishermen slapped their catch onto ice; a woman with forearms like ship ropes hurled watermelons to a boy who caught each one without looking. Steam from the tea stall curled upward and vanished, and the whole street smelled of salt, diesel and cardamom — the smell, I would later realise, of every morning I was happy.', [
   M('What does “the market was already arguing with itself” suggest?', ['it was noisy and full of bargaining', 'people were fighting', 'it was empty', 'it was silent'], 'it was noisy and full of bargaining'),
   M('Which technique is “forearms like ship ropes”?', ['simile', 'metaphor', 'onomatopoeia', 'alliteration'], 'simile'),
   M('What does the boy catching melons “without looking” show?', ['skill from long practice', 'carelessness', 'fear', 'boredom'], 'skill from long practice'),
   M('How does the final clause change the mood?', ['it becomes nostalgic and personal', 'it becomes frightening', 'it becomes formal', 'it becomes angry'], 'it becomes nostalgic and personal'),
   E('Explain how the writer uses the senses to bring the market to life.', 'Sound (“slapped”, arguing), sight (steam curling, flying melons) and smell (salt, diesel, cardamom) build a vivid, busy scene.', 4)]),
 ('Letter to the Editor', 'Sir, I write to object to the council’s plan to replace the Riverside Library with a car park. The library is not merely a building full of books; it is the only free, warm, quiet space in our district where students can study and elderly residents can read the newspaper without spending money. A car park will earn the council a modest income. Closing the library will cost the community far more.', [
   M('What is the writer’s purpose?', ['to persuade the council to keep the library', 'to advertise a car park', 'to describe a river', 'to apply for a job'], 'to persuade the council to keep the library'),
   M('What is the effect of “not merely a building full of books”?', ['it argues the library has wider value', 'it describes the shelves', 'it criticises books', 'it gives a statistic'], 'it argues the library has wider value'),
   M('Which groups does the writer say benefit?', ['students and elderly residents', 'drivers only', 'council workers', 'tourists'], 'students and elderly residents'),
   M('What technique is used in the last two sentences?', ['contrast between a small gain and a large loss', 'rhetorical question', 'onomatopoeia', 'a list of facts'], 'contrast between a small gain and a large loss'),
   M('What is the register of the letter?', ['formal', 'informal', 'slang', 'poetic'], 'formal')]),
]

FORMS = [('Name', 'Layla Hassan'), ('Age', '15'), ('Email', 'layla.h@mail.com'), ('Preferred activity', 'swimming')]
def esl_exam(g, k):
    out = []
    for i in range(k):
        n = g.pick(['Layla', 'Omar', 'Chen', 'Sofia', 'Kofi']); a = g.ri(13, 17); act = g.pick(['swimming', 'drama', 'robotics', 'football', 'photography']); day = g.pick(['Monday', 'Wednesday', 'Saturday']); t = g.pick(['3 pm', '4.30 pm', '10 am'])
        text = f'Hi, I’m {n} and I’m {a}. I’d like to join the {act} club. I’m free on {day}s after {t}, and I’d prefer a beginners’ group because I’ve only tried it twice.'
        f = i % 4
        if f == 0: out.append(N(f'Complete the club form from this message.\n\n“{text}”\n\nAge:', a))
        elif f == 1: out.append(g.mc(f'“{text}”\n\nWhich activity does {n} want to join?', act, ['swimming', 'drama', 'robotics', 'football', 'photography']))
        elif f == 2: out.append(g.mc(f'“{text}”\n\nWhich group level is preferred?', 'beginners', ['advanced', 'intermediate', 'beginners', 'competition']))
        else: out.append(g.mc(f'“{text}”\n\nWhen is {n} available?', f'{day}s after {t}', [f'{d}s after {t}' for d in ['Monday', 'Wednesday', 'Saturday']] + [f'{day}s before {t}']))
    return out

def english_units():
    U = EL.units(9, seed=310010)
    g = R(300010); extra = []
    for t, text, qs in PASS:
        for x in qs: x = dict(x); x['q'] = f'Read “{t}”.\n\n{text}\n\n' + x['q']; extra.append(x)
    U = [(a, b, (c + extra) if a == 'reading' else c) for a, b, c in U]
    U.append(('summary', 'Summary and directed writing', [E(f'In no more than 80 words, summarise the arguments for and against {topic}.', model, 6) for topic, model in [
        ('space tourism', 'For: funds reusable rockets and could make spaceflight cheaper. Against: very expensive and launches release soot whose warming lasts longer high in the atmosphere; rules lag behind growth.'),
        ('replacing a library with a car park', 'For: modest income for the council. Against: loses a free, warm, quiet study space for students and elderly residents; the community loses more than the council gains.'),
        ('school uniforms', 'For: equality, belonging, fewer distractions. Against: cost, less self-expression, discomfort.'),
        ('banning phones in schools', 'For: fewer distractions and less cyberbullying. Against: phones help research, safety contact and digital skills.')]] +
        [M('In a summary you should…', ['use your own words and include only the key points', 'copy long quotations', 'add your own opinions', 'include every example'], 'use your own words and include only the key points'),
         M('Directed writing asks you to…', ['use ideas from the text for a given purpose and audience', 'write a poem', 'list spelling mistakes', 'copy the text'], 'use ideas from the text for a given purpose and audience')] + ME.g_formal(g, 12)))
    return U

def esl_units():
    U = ESL.units(9, seed=310020); g = R(300020)
    extra = LX.esl(g.r, 9)
    U = [(a, b, (c + extra) if a == 'grammar' else (c + esl_exam(g, 40)) if a == 'reading' else c) for a, b, c in U]
    return U

if __name__ == '__main__':
    build(10, 'english', 'ie', english_units())
    build(10, 'esl', 'il', esl_units())
