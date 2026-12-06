import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from qlib import *
from gen_english import *
g = R(404)
U1 = [
 M('Which spelling is correct?', ['separate', 'seperate', 'separete', 'seprate'], 'separate'), M('Which spelling is correct?', ['different', 'diffrent', 'diferent', 'differant'], 'different'),
 M('Which word has a silent letter?', ['knee', 'kite', 'kind', 'keep'], 'knee'), M('Which word has a silent “w”?', ['write', 'water', 'window', 'wet'], 'write'),
 M('Add “-tion”: inform →', ['information', 'informtion', 'informasion', 'informating'], 'information'), M('Which word ends in “-sion”?', ['television', 'station', 'nation', 'action'], 'television'),
 M('Which word family does “signature” belong to?', ['sign', 'sing', 'sight', 'sigh'], 'sign'), M('“Incorrect” uses which prefix?', ['in-', 'un-', 'im-', 'ir-'], 'in-'),
 M('Choose the right prefix: ___possible', ['im', 'in', 'un', 'dis'], 'im'), M('Choose the right prefix: ___regular', ['ir', 'il', 'im', 'un'], 'ir'),
 C('Sort by prefix meaning.', {'not': ['illegal', 'impolite', 'inactive'], 'again': ['rebuild', 'reheat', 'revisit'], 'before': ['preview', 'prehistoric', 'prepay']}),
] + plurals(g, ['child', 'mouse', 'tooth', 'foot', 'potato', 'wolf'])
U2 = [
 M('Which word is the subject? “The tired runner crossed the line.”', ['The tired runner', 'crossed', 'the line', 'tired'], 'The tired runner'),
 M('Which is a noun phrase?', ['the old wooden gate', 'ran quickly', 'very soon', 'and then'], 'the old wooden gate'),
 M('Which is a fronted adverbial?', ['Later that day, we went home.', 'We went home later that day.', 'We went home.', 'Home we went.'], 'Later that day, we went home.'),
 M('Which sentence uses Standard English?', ['We were playing.', 'We was playing.', 'We is playing.', 'We be playing.'], 'We were playing.'),
 M('Which sentence uses Standard English?', ['I did it.', 'I done it.', 'I doed it.', 'I have did it.'], 'I did it.'),
 M('Which is the present perfect?', ['She has finished her work.', 'She finished her work.', 'She finishes her work.', 'She will finish her work.'], 'She has finished her work.'),
 M('Which is a possessive pronoun?', ['mine', 'me', 'I', 'my self'], 'mine'), M('Choose the determiner: “___ apples are ripe.”', ['These', 'This', 'That', 'A'], 'These'),
 M('Which word is a subordinating conjunction?', ['although', 'and', 'but', 'or'], 'although'), M('Identify the main clause: “When the bell rang, the children ran outside.”', ['the children ran outside', 'When the bell rang', 'the bell rang', 'ran outside'], 'the children ran outside'),
 C('Sort the clauses.', {'Main clause (makes sense alone)': ['the dog barked', 'I ate lunch'], 'Subordinate clause': ['because it was hungry', 'after I washed my hands']}),
] + past(g, ['think', 'catch', 'fly', 'drink', 'bring'])
U3 = [
 M('Which uses the apostrophe correctly for more than one owner?', ["the boys' football", "the boy's' football", "the boys football", "the boyses football"], "the boys' football"),
 M('Which is punctuated correctly?', ['“Watch out!” shouted Dad.', '“Watch out” shouted Dad!', 'Watch out! “shouted Dad.”', '“Watch out!” Shouted Dad.'], '“Watch out!” shouted Dad.'),
 M('Where should the comma go? “If it rains we will stay in.”', ['after “rains”', 'after “If”', 'after “we”', 'after “stay”'], 'after “rains”'),
 M('Which sentence uses brackets correctly?', ['My uncle (who lives in Dubai) is a pilot.', 'My uncle who (lives in Dubai is) a pilot.', '(My uncle) who lives in Dubai is a pilot', 'My uncle is (a) pilot who lives in Dubai.'], 'My uncle (who lives in Dubai) is a pilot.'),
 TF('A new speaker in a story starts on a new line.', True), MT('Match the punctuation to its use.', [['?', 'ends a question'], ['!', 'shows strong feeling'], ["'", 'shows belonging or missing letters'], [',', 'separates items in a list']]),
]
U4 = passage('The Lighthouse Keeper', 'Every evening, old Mr Hassan climbed the one hundred and twelve steps of the lighthouse. His knees ached, but he never missed a night. One stormy evening, the lamp flickered and died. Without hesitating, he fixed the wire by candlelight, and the beam swept across the sea once more. Far away, a small fishing boat turned safely towards the harbour.', [
 M('How many steps are in the lighthouse?', ['112', '100', '120', '12'], '112'), M('What does “Without hesitating” tell us about Mr Hassan?', ['He acted at once.', 'He was slow.', 'He was confused.', 'He called for help.'], 'He acted at once.'),
 M('Why was fixing the lamp important?', ['Boats needed the light to find the harbour safely.', 'He wanted to read.', 'It was too hot.', 'The candle was too bright.'], 'Boats needed the light to find the harbour safely.'),
 M('Which phrase shows Mr Hassan was dedicated?', ['he never missed a night', 'His knees ached', 'the lamp flickered', 'a small fishing boat'], 'he never missed a night'),
 M('What does “flickered” mean?', ['shone unsteadily', 'grew brighter', 'broke into pieces', 'turned blue'], 'shone unsteadily'),
 E('How do you think Mr Hassan felt when he saw the boat turn towards the harbour? Explain.', 'Relieved and proud, because his quick work had kept the sailors safe.', 2),
]) + passage('Recycling Plastic', 'Every year, millions of tonnes of plastic are thrown away. Much of it ends up in the ocean, where it can harm turtles and seabirds. Recycling turns old plastic into new things, such as benches and clothing. However, only some types of plastic can be recycled, so it is best to use less in the first place.', [
 M('What is the main purpose of this text?', ['to inform and persuade', 'to entertain with a story', 'to give a recipe', 'to describe a person'], 'to inform and persuade'),
 M('Which animals are named as being harmed?', ['turtles and seabirds', 'dogs and cats', 'whales and sharks', 'cows and sheep'], 'turtles and seabirds'),
 M('What does the writer say is the best idea?', ['use less plastic', 'throw plastic in the sea', 'buy more benches', 'make more plastic'], 'use less plastic'),
 M('What does “However” signal?', ['a contrasting point', 'an example', 'the ending', 'a question'], 'a contrasting point'),
])
U5 = [
 M('Which features belong in a newspaper report?', ['headline, who/what/where/when, quotes', 'rhyme and rhythm', 'once upon a time', 'ingredients and method'], 'headline, who/what/where/when, quotes'),
 M('Which is the most powerful verb for “walked slowly and sadly”?', ['trudged', 'went', 'moved', 'got'], 'trudged'), M('Which is a simile?', ['as quiet as a mouse', 'the wind howled', 'bang!', 'she ran'], 'as quiet as a mouse'),
 M('Which is personification?', ['The wind whispered through the trees.', 'The wind was strong.', 'It was windy.', 'Wind is moving air.'], 'The wind whispered through the trees.'),
 M('Persuasive writing often uses…', ['questions to the reader and strong opinions', 'only numbers', 'a list of characters', 'speech marks only'], 'questions to the reader and strong opinions'),
 E('Write a newspaper headline and first sentence about a school winning a football cup.', 'LIONS ROAR TO VICTORY — On Saturday, Greenfield School won the city football cup after a thrilling 3–2 final.', 3),
 E('Describe a busy market using a simile and powerful verbs.', 'Traders bellowed their prices as shoppers squeezed between stalls piled as high as mountains with fruit.', 3),
] + synonyms(g, [9, 10, 11, 12]) + opposites(g, [13, 14, 15])
build(4, 'english', 'e4', [('spell', 'Spelling and word structure', U1), ('grammar', 'Grammar and clauses', U2), ('punct', 'Punctuation', U3), ('reading', 'Reading comprehension', U4), ('writing', 'Writing and language', U5)],
 [('ex1', 'Stage 4 Practice Test', 40, [M('Which word has a silent “k”?', ['knock', 'kick', 'kettle', 'king'], 'knock'), M('Standard English?', ['They were late.', 'They was late.', 'They is late.', 'They be late.'], 'They were late.'), M('Which is a simile?', ['as bright as the sun', 'the sun smiled', 'it was sunny', 'sunshine'], 'as bright as the sun'), M('Main clause in “Although it was cold, we swam.”', ['we swam', 'Although it was cold', 'it was cold', 'Although'], 'we swam'), M('Right prefix: ___legal', ['il', 'ir', 'im', 'un'], 'il'), M('Plural of “wolf”?', ['wolves', 'wolfs', 'wolfes', 'wolvs'], 'wolves'), TF('A fronted adverbial is followed by a comma.', True), E('Write a persuasive sentence asking people to save water.', 'Why waste a single drop? Turn off the tap while you brush your teeth and help protect our planet.', 2)])])
