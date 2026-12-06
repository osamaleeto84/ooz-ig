import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from qlib import *
from gen_english import *
g = R(505)
U1 = [
 M('Which spelling is correct?', ['necessary', 'neccessary', 'necesary', 'neccesary'], 'necessary'), M('Which spelling is correct?', ['achieve', 'acheive', 'achive', 'acheve'], 'achieve'),
 M('Which follows “i before e except after c”?', ['receive', 'recieve', 'beleive', 'theif'], 'receive'), M('Choose: “The ___ of the story is clear.” (lesson)', ['moral', 'morale', 'mural', 'mortal'], 'moral'),
 M('Choose: “I need some ___ on my homework.”', ['advice', 'advise', 'advize', 'adwice'], 'advice'), M('Choose: “Please ___ me what to do.”', ['advise', 'advice', 'adviced', 'advize'], 'advise'),
 M('Which word ends in “-ible”?', ['possible', 'comfortable', 'readable', 'washable'], 'possible'), M('Which word ends in “-ous”?', ['dangerous', 'dangerus', 'dangeros', 'dangerious'], 'dangerous'),
 M('The root “aqua” means…', ['water', 'sound', 'light', 'earth'], 'water'), M('The root “tele” means…', ['far', 'small', 'write', 'sound'], 'far'),
 MT('Match each root to its meaning.', [['bio', 'life'], ['graph', 'write'], ['micro', 'small'], ['phon', 'sound']]),
]
U2 = [
 M('Which is a relative clause? “The boy who lives next door plays the drums.”', ['who lives next door', 'The boy', 'plays the drums', 'next door'], 'who lives next door'),
 M('Choose the relative pronoun: “This is the bike ___ I got for my birthday.”', ['that', 'who', 'whose', 'where'], 'that'),
 M('Which is a modal verb?', ['might', 'run', 'happy', 'quickly'], 'might'), M('Which modal verb shows the most certainty?', ['will', 'might', 'could', 'may'], 'will'),
 M('Which adverb shows possibility?', ['perhaps', 'quickly', 'loudly', 'yesterday'], 'perhaps'),
 M('Which sentence is in the passive voice?', ['The window was broken by the ball.', 'The ball broke the window.', 'The ball breaks windows.', 'Balls are round.'], 'The window was broken by the ball.'),
 M('Which uses the past progressive?', ['I was reading when you called.', 'I read a book.', 'I have read it.', 'I will read it.'], 'I was reading when you called.'),
 M('Which is a complex sentence?', ['Although she was tired, she finished the race.', 'She was tired.', 'She ran and she won.', 'Run!'], 'Although she was tired, she finished the race.'),
 M('Which word is a preposition of time?', ['during', 'under', 'beside', 'through'], 'during'),
 C('Sort the sentences.', {'Active': ['The chef cooked the meal.', 'Ali painted the fence.'], 'Passive': ['The meal was cooked by the chef.', 'The fence was painted by Ali.']}),
]
U3 = [
 M('Which uses commas to avoid confusion?', ['Let’s eat, Grandma!', 'Let’s eat Grandma!', 'Lets, eat Grandma!', 'Let’s eat Grandma, !'], 'Let’s eat, Grandma!'),
 M('Which uses dashes correctly for extra information?', ['The match – the biggest of the year – was on Sunday.', 'The match the – biggest of the year was – on Sunday.', '– The match was on Sunday –.', 'The – match was on – Sunday.'], 'The match – the biggest of the year – was on Sunday.'),
 M('Which shows parenthesis?', ['My sister, who is a doctor, works at night.', 'My sister who is a doctor works at night', 'My, sister is a doctor.', 'My sister is, a doctor.'], 'My sister, who is a doctor, works at night.'),
 M('Which is correct?', ["It's raining, so the dog stayed in its kennel.", "Its raining, so the dog stayed in it's kennel.", "It's raining, so the dog stayed in it's kennel.", "Its raining, so the dog stayed in its kennel."], "It's raining, so the dog stayed in its kennel."),
 TF('A colon can introduce a list.', True), MT('Match the punctuation.', [['( )', 'brackets'], ['–', 'dash'], [':', 'colon'], [';', 'semicolon']]),
]
U4 = passage('The Map in the Attic', 'Rain drummed on the roof as Zara pushed open the attic door. Dust danced in the thin grey light. In the corner, beneath a moth-eaten blanket, lay a wooden chest. Inside, folded into a tight square, was a map drawn in faded brown ink. A dotted line wound from her grandmother’s village to a cross marked beside an old well. Zara’s heart thudded. Grandmother had always said the family had once lost something precious.', [
 M('What is the weather like?', ['rainy', 'sunny', 'snowy', 'windy and dry'], 'rainy'), M('What does “Dust danced” suggest?', ['the dust floated and swirled in the light', 'the dust was music', 'someone was dancing', 'the room was clean'], 'the dust floated and swirled in the light'),
 M('Which phrase tells us the blanket was old and damaged?', ['moth-eaten', 'wooden chest', 'tight square', 'faded brown'], 'moth-eaten'),
 M('How does Zara feel when she sees the map?', ['excited and nervous', 'bored', 'angry', 'sleepy'], 'excited and nervous'),
 M('What does the cross on the map probably show?', ['where something is hidden', 'a hospital', 'a mistake', 'Zara’s house'], 'where something is hidden'),
 E('Why might the writer mention what Grandmother said? Explain.', 'It links the map to a family mystery and makes the reader want to know what was lost.', 2),
]) + passage('Sleep and the Brain', 'Scientists believe sleep is essential for learning. During deep sleep, the brain sorts the day’s memories, keeping important ones and clearing others. Children aged 6 to 12 are advised to sleep 9 to 12 hours a night. Screens before bed can delay sleep because their light tricks the brain into thinking it is still daytime.', [
 M('According to the text, what does the brain do during deep sleep?', ['sorts memories', 'grows taller', 'stops working', 'makes light'], 'sorts memories'),
 M('How much sleep is advised for children aged 6–12?', ['9 to 12 hours', '5 to 6 hours', '14 to 16 hours', '7 hours exactly'], '9 to 12 hours'),
 M('Why can screens delay sleep?', ['Their light makes the brain think it is daytime.', 'They are too loud.', 'They are heavy.', 'They make you hungry.'], 'Their light makes the brain think it is daytime.'),
 M('What does “essential” mean?', ['very important', 'unusual', 'harmful', 'optional'], 'very important'),
])
U5 = [
 M('Which is formal language?', ['I would be grateful if you could reply.', 'Hey, get back to me!', 'Wanna reply?', 'Txt me back'], 'I would be grateful if you could reply.'),
 M('Which is a metaphor?', ['The classroom was a zoo.', 'The classroom was like a zoo.', 'The classroom was noisy.', 'Zoos have animals.'], 'The classroom was a zoo.'),
 M('Which is alliteration?', ['Seven slippery snakes slid silently.', 'The snake was long.', 'A snake is a reptile.', 'Hiss!'], 'Seven slippery snakes slid silently.'),
 M('Which is onomatopoeia?', ['sizzle', 'happy', 'mountain', 'quickly'], 'sizzle'),
 M('In a balanced argument you should…', ['give both sides, then a conclusion', 'only give your view', 'tell a story', 'use only questions'], 'give both sides, then a conclusion'),
 E('Write a formal letter opening to your head teacher asking for a school garden.', 'Dear Mrs Ahmed, I am writing to suggest that our school creates a garden, as it would help pupils learn about nature.', 3),
 E('Write a paragraph for a balanced argument: “Should homework be banned?”', 'Some people believe homework should be banned because children need time to rest and play. Others argue it helps pupils practise. On balance, short homework is useful.', 4),
] + synonyms(g, [12, 13, 14, 15]) + opposites(g, [14, 15, 16, 17])
build(5, 'english', 'e5', [('spell', 'Spelling, roots and word choice', U1), ('grammar', 'Grammar: clauses, modals and voice', U2), ('punct', 'Punctuation', U3), ('reading', 'Reading: fiction and non-fiction', U4), ('writing', 'Writing and figurative language', U5)],
 [('ex1', 'Stage 5 Practice Test', 45, [M('Which spelling is correct?', ['believe', 'beleive', 'belive', 'beleve'], 'believe'), M('Which is a metaphor?', ['Time is a thief.', 'Time is like a thief.', 'Time passes.', 'Thieves steal.'], 'Time is a thief.'), M('Passive voice?', ['The cake was eaten by Sam.', 'Sam ate the cake.', 'Sam eats cake.', 'Cake is sweet.'], 'The cake was eaten by Sam.'), M('Relative pronoun: “The girl ___ won is my friend.”', ['who', 'which', 'where', 'when'], 'who'), M('Which modal shows least certainty?', ['might', 'will', 'must', 'shall'], 'might'), M('Root “micro” means…', ['small', 'big', 'far', 'life'], 'small'), TF('A balanced argument gives only one point of view.', False, 'It presents both sides.'), E('Rewrite in the active voice: “The match was won by our team.”', 'Our team won the match.', 2)])])
