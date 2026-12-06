import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from qlib import *
from gen_english import *
g = R(303)
U1 = [
 M('Which prefix makes “happy” mean the opposite?', ['un', 're', 'dis', 'pre'], 'un'), M('Which prefix makes “agree” mean the opposite?', ['dis', 'un', 'in', 're'], 'dis'),
 M('“Rewrite” means…', ['write again', 'not write', 'write before', 'write badly'], 'write again'), M('Which suffix turns “care” into an adjective meaning full of care?', ['ful', 'less', 'ly', 'ness'], 'ful'),
 M('Add “ly” to “quick”:', ['quickly', 'quickely', 'quickley', 'quikly'], 'quickly'), M('Which spelling is correct?', ['beautiful', 'beautifull', 'butiful', 'beatiful'], 'beautiful'),
 M('Which word is a homophone of “sea”?', ['see', 'say', 'sew', 'sue'], 'see'), M('“I can ___ the sea.”', ['see', 'sea', 'si', 'cee'], 'see'), M('“They put ___ coats on.”', ['their', 'there', "they're", 'thier'], 'their'),
 C('Sort the words by prefix.', {'un-': ['unlock', 'unkind', 'unfair'], 're-': ['replay', 'refill', 'return'], 'dis-': ['dislike', 'disappear', 'disobey']}),
 F('Make a word ending in “ness”: kind → ____', 'kindness'), F('Make a word ending in “ment”: enjoy → ____', 'enjoyment'),
] + plurals(g, ['baby', 'city', 'lady', 'leaf', 'knife'])
U2 = [
 M('Which word is an adverb?', ['slowly', 'slow', 'snail', 'slide'], 'slowly'), M('Which word is a pronoun?', ['she', 'girl', 'tall', 'runs'], 'she'),
 M('Replace the noun with a pronoun: “Tom ate the apple.”', ['He ate the apple.', 'Him ate the apple.', 'His ate the apple.', 'They ate the apple.'], 'He ate the apple.'),
 M('Choose the correct verb: “The dogs ___ barking.”', ['are', 'is', 'was', 'be'], 'are'), M('Choose the correct verb: “She ___ to school every day.”', ['walks', 'walk', 'walking', 'walken'], 'walks'),
 M('Which is in the future tense?', ['I will visit Gran.', 'I visited Gran.', 'I visit Gran.', 'I am visiting Gran now.'], 'I will visit Gran.'),
 M('Which word is a preposition? “The cat hid under the table.”', ['under', 'cat', 'hid', 'table'], 'under'), M('Which conjunction shows time? “I brushed my teeth ___ I went to bed.”', ['before', 'because', 'but', 'or'], 'before'),
 M('“I stayed inside ___ it was raining.”', ['because', 'but', 'or', 'although'], 'because'), M('Which is the correct article? “I saw ___ elephant.”', ['an', 'a', 'the a', 'two'], 'an'),
 C('Sort the words.', {'Adverbs': ['quietly', 'often', 'bravely'], 'Pronouns': ['they', 'it', 'we'], 'Prepositions': ['above', 'behind', 'between']}),
] + past(g, ['swim', 'write', 'take', 'cry', 'hop', 'buy'])
U3 = [
 M('Which shows speech correctly?', ['“Come here,” said Mum.', 'Come here, said Mum.', '“Come here, said Mum.', 'Come here,” said Mum.'], '“Come here,” said Mum.'),
 M('Which word uses an apostrophe for a missing letter?', ["don't", "dog's", "cats'", 'dogs'], "don't"), M('“do not” shortens to…', ["don't", "dont", "do'nt", "d'ont"], "don't"),
 M('Which shows belonging correctly?', ["the girl's bag", "the girls bag", "the girl'bag", "the girls's bag"], "the girl's bag"),
 M('Which sentence uses a comma correctly after an opening phrase?', ['After lunch, we played football.', 'After, lunch we played football.', 'After lunch we, played football.', 'After lunch we played, football.'], 'After lunch, we played football.'),
 MT('Match each short form.', [["can't", 'cannot'], ["it's", 'it is'], ["I'm", 'I am'], ["we'll", 'we will']]),
 TF('The words a character says go inside inverted commas.', True),
]
U4 = passage('The Clever Crow', 'A thirsty crow found a jug with a little water at the bottom. Its beak could not reach the water. The crow thought hard. It dropped pebbles into the jug, one by one. Slowly the water rose until the crow could drink.', [
 M('What was the crow’s problem?', ['Its beak could not reach the water.', 'The jug was empty.', 'It had no food.', 'It was lost.'], 'Its beak could not reach the water.'),
 M('What did the crow drop into the jug?', ['pebbles', 'leaves', 'sticks', 'seeds'], 'pebbles'), M('Why did the water rise?', ['The pebbles took up space.', 'It rained.', 'The crow added water.', 'The jug got bigger.'], 'The pebbles took up space.'),
 M('Which word best describes the crow?', ['clever', 'lazy', 'greedy', 'rude'], 'clever'), M('What lesson does the story teach?', ['Think hard and keep trying.', 'Never drink water.', 'Crows are noisy.', 'Jugs are useful.'], 'Think hard and keep trying.'),
 M('What does “thirsty” mean?', ['needing a drink', 'needing sleep', 'very cold', 'very happy'], 'needing a drink'),
]) + passage('Camels', 'Camels live in hot, dry deserts. They can walk for days without water. Their humps store fat, which gives them energy. Long eyelashes keep sand out of their eyes, and wide feet stop them sinking into the sand.', [
 M('Where do camels live?', ['in deserts', 'in forests', 'in the sea', 'on ice'], 'in deserts'), M('What is stored in a camel’s hump?', ['fat', 'water', 'sand', 'air'], 'fat'),
 M('Why do camels have long eyelashes?', ['to keep sand out', 'to look nice', 'to see at night', 'to stay warm'], 'to keep sand out'),
 TF('The text says a camel’s hump is full of water.', False, 'The hump stores fat.'), S('Which body part stops camels sinking into sand?', 'feet', 'wide feet', 'their feet'),
])
U5 = [
 M('A paragraph is…', ['a group of sentences about one idea', 'one word', 'a title', 'a list of names'], 'a group of sentences about one idea'),
 M('Which is the best “show, don’t tell” sentence?', ['Her hands shook as she opened the door.', 'She was scared.', 'She opened the door.', 'It was a door.'], 'Her hands shook as she opened the door.'),
 M('A letter to a friend usually begins with…', ['Dear …', 'Yours faithfully', 'The end', 'Chapter 1'], 'Dear …'), M('Which is a fact?', ['Cairo is in Egypt.', 'Cairo is the best city.', 'Cairo is boring.', 'Everyone loves Cairo.'], 'Cairo is in Egypt.'),
 E('Write the opening of a story set in a dark forest. Use two adjectives.', 'The tall, silent trees blocked out the moon as Leo stepped onto the narrow path.', 3),
 E('Write a short letter inviting a friend to your party.', 'Dear Amir, Please come to my party on Saturday at 3 pm at my house. We will play games and eat cake. From, Sam', 4),
] + synonyms(g, [4, 5, 6, 7, 8]) + opposites(g, [10, 11, 12])
build(3, 'english', 'e3', [('spell', 'Spelling, prefixes and suffixes', U1), ('grammar', 'Grammar', U2), ('punct', 'Punctuation', U3), ('reading', 'Reading comprehension', U4), ('writing', 'Writing and vocabulary', U5)],
 [('ex1', 'Stage 3 Practice Test', 35, [M('Opposite of “tidy” with a prefix?', ['untidy', 'distidy', 'retidy', 'intidy'], 'untidy'), M('Which is an adverb?', ['loudly', 'loud', 'cloud', 'proud'], 'loudly'), M('“They’re”, “their” or “there”: “Put it over ___.”', ['there', 'their', "they're", 'thier'], 'there'), M('“cannot” shortens to…', ["can't", "cann't", "ca'nt", 'cant'], "can't"), M('Past tense of “write”?', ['wrote', 'writed', 'writ', 'writes'], 'wrote'), M('Which is a fact?', ['Water freezes at 0 °C.', 'Winter is the worst season.', 'Snow is pretty.', 'Ice cream is the best.'], 'Water freezes at 0 °C.'), TF('A pronoun replaces a noun.', True), E('Write one sentence with speech marks.', '“I love this book,” said Lina.', 2)])])
