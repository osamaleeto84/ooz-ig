import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from qlib import *
from gen_english import *
g = R(606)
U1 = [
 M('Which spelling is correct?', ['accommodate', 'accomodate', 'acommodate', 'acomodate'], 'accommodate'), M('Which spelling is correct?', ['embarrass', 'embarass', 'embaras', 'embarrasss'], 'embarrass'),
 M('Which spelling is correct?', ['definitely', 'definately', 'definitly', 'defanitely'], 'definitely'), M('Choose: “The weather will ___ our plans.”', ['affect', 'effect', 'afect', 'efect'], 'affect'),
 M('Choose: “The medicine had a good ___.”', ['effect', 'affect', 'efect', 'affekt'], 'effect'), M('Choose: “I would ___ the invitation.”', ['accept', 'except', 'expect', 'acept'], 'accept'),
 M('Which word ends in “-cial”?', ['official', 'partial', 'initial', 'essential'], 'official'), M('Which suffix makes “adore” an adjective meaning “can be adored”?', ['-able', '-ible', '-ous', '-ful'], '-able'),
 M('Which is a synonym for “reluctant”?', ['unwilling', 'eager', 'happy', 'quick'], 'unwilling'), M('Which is an antonym for “scarce”?', ['plentiful', 'rare', 'little', 'few'], 'plentiful'),
 MT('Match each word to its meaning.', [['ambiguous', 'having more than one meaning'], ['frugal', 'careful with money'], ['vivid', 'bright and clear'], ['obsolete', 'no longer used']]),
]
U2 = [
 M('Which sentence uses the subjunctive?', ['If I were you, I would apologise.', 'If I was you, I apologise.', 'I am you.', 'You were me.'], 'If I were you, I would apologise.'),
 M('Which is the past perfect?', ['She had left before we arrived.', 'She left.', 'She has left.', 'She is leaving.'], 'She had left before we arrived.'),
 M('Which sentence is more formal?', ['The results will be announced tomorrow.', 'We’ll tell you the results tomorrow, yeah?', 'Results tmrw!', 'Gonna tell results tomorrow.'], 'The results will be announced tomorrow.'),
 M('Which uses the passive to hide who did the action?', ['Mistakes were made.', 'I made mistakes.', 'We made mistakes.', 'He made a mistake.'], 'Mistakes were made.'),
 M('Which word is a conjunctive adverb that shows result?', ['therefore', 'however', 'meanwhile', 'although'], 'therefore'),
 M('Which sentence has correct subject–verb agreement?', ['The team of players is ready.', 'The team of players are ready.', 'The team of players be ready.', 'The team of players were ready is.'], 'The team of players is ready.'),
 M('What is the word class of “swiftly” in “The fox ran swiftly”?', ['adverb', 'adjective', 'noun', 'verb'], 'adverb'), M('What is the word class of “beauty”?', ['abstract noun', 'adjective', 'verb', 'adverb'], 'abstract noun'),
 C('Sort the linking words.', {'Contrast': ['however', 'whereas', 'on the other hand'], 'Addition': ['furthermore', 'moreover', 'in addition'], 'Cause/effect': ['therefore', 'consequently', 'as a result']}),
]
U3 = [
 M('Which uses a semicolon correctly?', ['It was late; we went home.', 'It was; late we went home.', 'It was late we; went home.', 'It; was late we went home.'], 'It was late; we went home.'),
 M('Which uses a colon correctly?', ['You will need three things: a pen, a ruler and paper.', 'You will: need three things a pen.', 'You: will need three things.', 'You will need three: things.'], 'You will need three things: a pen, a ruler and paper.'),
 M('Which uses a hyphen to avoid confusion?', ['a man-eating shark', 'a man eating-shark', 'a-man eating shark', 'a man eating shark-'], 'a man-eating shark'),
 M('Which bullet list is punctuated consistently?', ['• eggs • flour • sugar', '• Eggs. • flour • Sugar,', '• eggs, • Flour. • sugar;', '• EGGS • flour. • Sugar'], '• eggs • flour • sugar'),
 M('Which uses an ellipsis for suspense?', ['The door creaked open… and then silence.', 'The door… creaked… open… and… then.', '…The door.', 'The door creaked open.'], 'The door creaked open… and then silence.'),
 TF('A semicolon can join two closely related main clauses.', True),
]
U4 = passage('The Last Tree', 'In the year 2190, Kai lived in a city of glass towers where nothing green grew. His grandfather kept a secret: a single potted lemon tree, hidden behind a curtain. “Your great-grandmother planted the seed,” Grandfather whispered, as if the walls might hear. Kai touched a leaf. It was cool and waxy, nothing like the smooth plastic plants that lined the streets. That night Kai could not sleep. If one tree could survive, he wondered, why not a thousand?', [
 M('When is the story set?', ['in the future', 'in the past', 'today', 'in prehistoric times'], 'in the future'),
 M('Why does Grandfather whisper?', ['The tree is a secret.', 'He has a sore throat.', 'Kai is asleep.', 'He is tired.'], 'The tree is a secret.'),
 M('What is the effect of comparing the real leaf with “smooth plastic plants”?', ['It shows how special and real the tree is.', 'It shows plastic is better.', 'It describes the weather.', 'It explains the city’s history.'], 'It shows how special and real the tree is.'),
 M('What does the final question suggest about Kai?', ['He is beginning to hope for change.', 'He is angry with Grandfather.', 'He wants to sell the tree.', 'He is scared of trees.'], 'He is beginning to hope for change.'),
 M('What genre is this extract?', ['science fiction', 'fairy tale', 'recipe', 'biography'], 'science fiction'),
 E('How does the writer make the city seem unwelcoming? Use evidence.', 'The writer says it is a city of glass towers where nothing green grew and plants are plastic, which makes it seem cold and lifeless.', 3),
]) + passage('Should Phones Be Allowed in Schools?', 'Supporters argue that phones help students research, stay in touch with parents and learn digital skills. Critics, however, point out that phones can distract pupils and may lead to cyberbullying. Some schools have found a middle path: phones are handed in at the start of the day and returned at home time. Research on whether this improves results is still mixed.', [
 M('What type of text is this?', ['a balanced discussion', 'a story', 'a poem', 'instructions'], 'a balanced discussion'),
 M('Which is an argument FOR phones?', ['They help students research.', 'They distract pupils.', 'They cause cyberbullying.', 'They are expensive.'], 'They help students research.'),
 M('What is the “middle path” described?', ['handing phones in during the day', 'banning phones forever', 'allowing phones in lessons', 'buying everyone a phone'], 'handing phones in during the day'),
 M('What does “mixed” mean in the last sentence?', ['not clearly one way or the other', 'stirred together', 'very positive', 'finished'], 'not clearly one way or the other'),
])
U5 = [
 M('Which opening best hooks the reader?', ['Nobody believed me when I said the river had vanished.', 'This is my story.', 'I am going to write about a river.', 'Rivers have water.'], 'Nobody believed me when I said the river had vanished.'),
 M('A writer uses short sentences in an action scene mainly to…', ['build pace and tension', 'explain facts', 'slow the reader down', 'add humour only'], 'build pace and tension'),
 M('What is the purpose of a topic sentence?', ['to introduce the main idea of a paragraph', 'to end the text', 'to list facts', 'to ask a question only'], 'to introduce the main idea of a paragraph'),
 M('Which is the best synonym for “said” to show anger?', ['snapped', 'murmured', 'giggled', 'sighed'], 'snapped'), M('Which viewpoint uses “I”?', ['first person', 'second person', 'third person', 'no person'], 'first person'),
 M('Which is a rhetorical question?', ['Do we really want a world without forests?', 'What time is it?', 'Where is the library?', 'How old are you?'], 'Do we really want a world without forests?'),
 E('Write a persuasive paragraph for a leaflet encouraging people to cycle to work.', 'Imagine streets free of traffic jams and air you can breathe deeply. Cycling saves money, keeps you fit and protects the planet. Why sit in traffic when you could glide past it?', 4),
 E('Write a tense paragraph where a character hears a noise at night. Vary your sentence lengths.', 'A creak. Mia froze. Somewhere below, slow footsteps crossed the kitchen floor, pausing at the foot of the stairs. She held her breath and listened.', 4),
]
build(6, 'english', 'e6', [('vocab', 'Spelling and vocabulary', U1), ('grammar', 'Advanced grammar', U2), ('punct', 'Punctuation for effect', U3), ('reading', 'Reading: analysis and inference', U4), ('writing', 'Writing for purpose', U5)],
 [('ex1', 'Stage 6 Checkpoint-style Practice', 50, [M('Which spelling is correct?', ['occurred', 'occured', 'ocurred', 'occurrd'], 'occurred'), M('“The noise will ___ my sleep.”', ['affect', 'effect', 'afect', 'efect'], 'affect'), M('Subjunctive?', ['If she were taller, she could reach.', 'If she was taller she reach.', 'She is tall.', 'She were.'], 'If she were taller, she could reach.'), M('Which shows contrast?', ['however', 'therefore', 'moreover', 'furthermore'], 'however'), M('Colon used correctly?', ['Bring the following: a hat, water and lunch.', 'Bring: the following a hat.', 'Bring the: following.', 'Bring the following a: hat.'], 'Bring the following: a hat, water and lunch.'), M('Short sentences in action scenes…', ['build tension', 'slow the pace', 'give facts', 'are mistakes'], 'build tension'), TF('A rhetorical question expects a real answer.', False, 'It is asked for effect.'), E('Explain the effect of the metaphor “Her words were daggers.”', 'It shows her words were sharp and hurtful, as if they could wound like a blade.', 3)])])
