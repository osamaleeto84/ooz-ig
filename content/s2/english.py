import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from qlib import *
from gen_english import *
g = R(202)
U1 = [
 M('Which word has the “ai” sound as in rain?', ['train', 'tree', 'trip', 'trap'], 'train'), M('Which word has the “igh” sound?', ['night', 'net', 'nut', 'not'], 'night'),
 M('Which word has the “oa” sound?', ['boat', 'bat', 'bit', 'but'], 'boat'), M('Which spelling is correct?', ['rain', 'rane', 'rayn', 'rian'], 'rain'),
 M('Which spelling is correct?', ['light', 'lite', 'lyt', 'ligt'], 'light'), M('Which word has a split vowel “a-e”?', ['cake', 'cat', 'cap', 'can'], 'cake'),
 C('Sort the words by vowel sound.', {'ee (as in see)': ['tree', 'sea', 'key'], 'oo (as in moon)': ['blue', 'room', 'glue']}),
 M('How many syllables are in “rabbit”?', ['1', '2', '3', '4'], '2'), M('How many syllables are in “banana”?', ['1', '2', '3', '4'], '3'),
 F('Add “ing”: jump → ____', 'jumping'), F('Add “ed”: play → ____', 'played'), M('Add “er” to make a comparing word: tall →', ['taller', 'tallest', 'talling', 'talls'], 'taller'),
] + plurals(g, ['box', 'dish', 'fox', 'bus', 'church'])
U2 = [
 M('Which word is a noun?', ['garden', 'quickly', 'jump', 'green'], 'garden'), M('Which word is a verb?', ['climb', 'tree', 'tall', 'slowly'], 'climb'),
 M('Which word is an adjective?', ['fluffy', 'cat', 'sleep', 'under'], 'fluffy'), M('Choose the best adjective: “The ___ elephant.”', ['huge', 'run', 'happily', 'and'], 'huge'),
 M('Which word joins the sentence? “I was hungry ___ I ate a sandwich.”', ['so', 'but', 'or', 'if'], 'so'), M('“I wanted to play ___ it was raining.”', ['but', 'and', 'so', 'or'], 'but'),
 C('Sort the words.', {'Nouns': ['teacher', 'river', 'pencil'], 'Verbs': ['shout', 'write', 'swim'], 'Adjectives': ['shiny', 'cold', 'tiny']}),
 M('Which word is the verb in “The bird sings.”?', ['sings', 'bird', 'the', 'none'], 'sings'), TF('“Yesterday I walk to school.” is correct.', False, 'Yesterday I walked to school.'),
] + past(g, ['jump', 'play', 'go', 'see', 'run', 'eat']) + opposites(g, [5, 6, 7, 8, 9])
U3 = [
 M('Which sentence is a question?', ['Where is my hat?', 'My hat is red.', 'Find my hat!', 'I like hats.'], 'Where is my hat?'),
 M('Which mark ends a question?', ['?', '.', '!', ','], '?'), M('Which sentence is an exclamation?', ['What a big dog!', 'The dog is big.', 'Is the dog big?', 'dog big'], 'What a big dog!'),
 M('Which sentence is a command?', ['Close the door.', 'The door is closed.', 'Is the door closed?', 'What a door!'], 'Close the door.'),
 M('Which words need capital letters? “on monday sam went to london.”', ['Monday, Sam, London', 'on, went', 'sam only', 'went, to'], 'Monday, Sam, London'),
 M('Which list uses commas correctly?', ['I bought eggs, milk and bread.', 'I bought, eggs milk and bread.', 'I bought eggs milk, and, bread.', 'I, bought eggs milk and bread'], 'I bought eggs, milk and bread.'),
 C('Sort the sentences.', {'Question': ['Can you swim?', 'Who is there?'], 'Statement': ['I can swim.', 'It is late.'], 'Command': ['Sit down.', 'Wash your hands.']}),
 S('Write the question word that asks about a place.', 'where', 'Where'),
]
U4 = passage('The Lost Shoe', 'Maya could not find her shoe. She looked under her bed. She looked behind the door. At last she found it in the garden. Her puppy, Biscuit, had carried it there!', [
 M('What was Maya looking for?', ['her shoe', 'her puppy', 'her bed', 'her hat'], 'her shoe'), M('Where did she look first?', ['under her bed', 'in the garden', 'behind the door', 'in the kitchen'], 'under her bed'),
 M('Where was the shoe?', ['in the garden', 'under the bed', 'behind the door', 'in the bath'], 'in the garden'), M('Who took the shoe?', ['Biscuit', 'Maya', 'Mum', 'a bird'], 'Biscuit'),
 M('What is Biscuit?', ['a puppy', 'a cat', 'a friend', 'a cake'], 'a puppy'), M('Which word tells us the search took a long time?', ['At last', 'could', 'under', 'there'], 'At last'),
]) + passage('Frogs', 'A frog starts life as a tiny egg in a pond. The egg hatches into a tadpole with a long tail. Slowly the tadpole grows legs and loses its tail. Then it is a frog and can hop on land.', [
 M('Where are frog eggs laid?', ['in a pond', 'in a tree', 'in a nest', 'on a rock'], 'in a pond'), M('What hatches from the egg?', ['a tadpole', 'a frog', 'a fish', 'a bird'], 'a tadpole'),
 O('Put the life cycle in order.', ['egg', 'tadpole', 'tadpole with legs', 'frog']), TF('A grown frog has a long tail.', False, 'The tadpole loses its tail.'),
 M('Is this text fiction or non-fiction?', ['non-fiction', 'fiction', 'a poem', 'a joke'], 'non-fiction'),
])
U5 = [
 M('Instructions often begin with a…', ['bossy verb', 'question', 'name', 'number word only'], 'bossy verb'), M('Which is a good opening for a story?', ['Once upon a time…', 'The end.', 'Goodbye!', 'Fold the paper.'], 'Once upon a time…'),
 M('Which word tells the order of steps?', ['First', 'Happy', 'Under', 'Red'], 'First'), O('Put the time words in order.', ['First', 'Next', 'Then', 'Finally']),
 M('A poem often has words that…', ['rhyme', 'are numbers', 'are capital letters only', 'are questions only'], 'rhyme'),
 E('Write two sentences about a trip to the beach. Use “and” or “but”.', 'We went to the beach and we built a sandcastle. I wanted to swim but the water was cold.', 3),
 E('Write two instructions for making a sandwich.', 'First, put butter on the bread. Next, add cheese and close the sandwich.', 2),
] + synonyms(g, [0, 1, 2, 3])
build(2, 'english', 'e2', [('phonics', 'Spelling and sounds', U1), ('grammar', 'Word classes and tenses', U2), ('punct', 'Sentences and punctuation', U3), ('reading', 'Reading comprehension', U4), ('writing', 'Writing', U5)],
 [('ex1', 'Stage 2 Practice Test', 30, [M('Which word has the “ai” sound?', ['snail', 'snap', 'snip', 'snow'], 'snail'), M('Which word is an adjective?', ['soft', 'sing', 'sock', 'so'], 'soft'), M('Past tense of “run”?', ['ran', 'runned', 'runs', 'running'], 'ran'), M('Which is a question?', ['Are you ready?', 'I am ready.', 'Get ready.', 'ready now'], 'Are you ready?'), M('“I was tired ___ I went to bed.”', ['so', 'but', 'or', 'if'], 'so'), M('Plural of “dish”?', ['dishes', 'dishs', 'dishies', 'dish'], 'dishes'), O('Put the time words in order.', ['First', 'Next', 'Then', 'Finally']), E('Write a sentence with a list of three fruits.', 'I like apples, bananas and grapes.', 2)])])
