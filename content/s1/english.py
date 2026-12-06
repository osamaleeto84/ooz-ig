import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from qlib import *
from gen_english import *
g = R(101)
U1 = [
 M('Which word starts with the same sound as “sun”?', ['sock', 'cat', 'map', 'dog'], 'sock'), M('Which word starts with the sound “b”?', ['ball', 'doll', 'pen', 'hat'], 'ball'),
 M('Which word ends with the sound “t”?', ['hat', 'hen', 'bus', 'cup'], 'hat'), M('Which word rhymes with “cat”?', ['hat', 'cup', 'dog', 'sit'], 'hat'),
 M('Which word rhymes with “pig”?', ['big', 'pan', 'pot', 'peg'], 'big'), M('Which word rhymes with “sun”?', ['run', 'sit', 'sad', 'son'], 'run'),
 M('What is the middle sound in “dog”?', ['d', 'o', 'g', 'a'], 'o'), M('What is the middle sound in “pin”?', ['p', 'i', 'n', 'e'], 'i'),
 F('Fill in the missing letter: c____t (an animal that says meow)', 'a'), F('Fill in the missing letter: s____n (it shines in the sky)', 'u'),
 M('Which word has the “sh” sound?', ['ship', 'chip', 'sip', 'tip'], 'ship'), M('Which word has the “ch” sound?', ['chin', 'shin', 'thin', 'tin'], 'chin'),
 M('Which word has the “ee” sound?', ['tree', 'tray', 'try', 'toy'], 'tree'), M('Which word has the “oo” sound as in moon?', ['spoon', 'spin', 'span', 'spun'], 'spoon'),
 M('How many sounds are in “frog”? (f-r-o-g)', ['2', '3', '4', '5'], '4'), C('Sort the words by their first sound.', {'s': ['sun', 'sit', 'sock'], 'm': ['map', 'mum', 'milk']}),
]
U2 = [
 M('Which letter comes after “c” in the alphabet?', ['b', 'd', 'e', 'f'], 'd'), M('Which letter comes before “m”?', ['l', 'n', 'k', 'o'], 'l'),
 O('Put the letters in alphabetical order.', ['a', 'b', 'c', 'd', 'e']), O('Put the words in alphabetical order.', ['ant', 'bee', 'cow', 'duck']),
 M('Which is a capital letter?', ['B', 'b', 'd', 'p'], 'B'), M('Which is the small letter for “G”?', ['g', 'q', 'j', 'y'], 'g'),
 MT('Match each capital letter to its small letter.', [['A', 'a'], ['D', 'd'], ['R', 'r'], ['Q', 'q']]),
 M('Which word is spelled correctly?', ['dog', 'dgo', 'odg', 'gdo'], 'dog'), M('Which word is spelled correctly?', ['the', 'teh', 'hte', 'eth'], 'the'),
 M('Which is a tricky word we must learn by sight?', ['said', 'sat', 'sad', 'sit'], 'said'),
] + plurals(g, ['cat', 'toy', 'box', 'bus'])
U3 = [
 M('Which is a full sentence?', ['The cat sat on the mat.', 'the cat sat', 'cat mat', 'On the mat'], 'The cat sat on the mat.'),
 M('A sentence starts with a…', ['capital letter', 'full stop', 'small letter', 'number'], 'capital letter'), M('A sentence often ends with a…', ['full stop', 'capital letter', 'comma', 'letter a'], 'full stop'),
 M('Which sentence is correct?', ['I like apples.', 'i like apples.', 'I like apples', 'i like apples'], 'I like apples.'),
 TF('We always write “I” as a capital letter when it means me.', True), M('Which word is a name and needs a capital letter?', ['Sara', 'dog', 'cup', 'tree'], 'Sara'),
 M('Which word joins two ideas: “I have a cat ___ a dog.”', ['and', 'the', 'is', 'on'], 'and'), F('Complete: I can ____ (play) with my ball.', ['play']),
 M('Which word is a doing word (verb)?', ['run', 'red', 'cup', 'big'], 'run'), M('Which word is a naming word (noun)?', ['book', 'jump', 'happy', 'slow'], 'book'),
 C('Sort the words.', {'Naming words': ['cat', 'bed', 'bag'], 'Doing words': ['hop', 'sing', 'eat']}), M('Which word describes the ball? “The red ball.”', ['red', 'ball', 'the', 'is'], 'red'),
] + opposites(g, [0, 1, 2, 3, 4])
U4 = passage('My Kite', 'Tom has a red kite. He takes it to the park. The wind is strong. The kite flies up high. Tom is happy.', [
 M('What colour is the kite?', ['red', 'blue', 'green', 'yellow'], 'red'), M('Where does Tom take the kite?', ['to the park', 'to school', 'to the shop', 'to the beach'], 'to the park'),
 M('Why does the kite fly high?', ['The wind is strong.', 'Tom runs fast.', 'It is raining.', 'The kite is big.'], 'The wind is strong.'),
 M('How does Tom feel?', ['happy', 'sad', 'angry', 'scared'], 'happy'), TF('Tom has a blue kite.', False, 'Tom has a red kite.'),
]) + passage('The Hen', 'A little hen lives on a farm. Every day she lays one egg. The farmer puts the eggs in a basket. On Friday there are five eggs.', [
 M('Where does the hen live?', ['on a farm', 'in a zoo', 'in a house', 'in a tree'], 'on a farm'), M('How many eggs does the hen lay each day?', ['one', 'two', 'three', 'five'], 'one'),
 M('Where does the farmer put the eggs?', ['in a basket', 'in a box', 'in a bag', 'in a cup'], 'in a basket'), N('How many eggs are there on Friday?', 5),
])
U5 = [
 M('A story usually has a beginning, a middle and an…', ['end', 'egg', 'arm', 'out'], 'end'), M('Who are the people or animals in a story called?', ['characters', 'pages', 'letters', 'titles'], 'characters'),
 M('Where a story happens is the…', ['setting', 'title', 'author', 'picture'], 'setting'), M('The name of a book is its…', ['title', 'page', 'cover', 'end'], 'title'),
 O('Put the story in order.', ['Sam plants a seed.', 'Sam waters the seed.', 'A small shoot grows.', 'A big flower opens.']),
 O('Put the steps for brushing teeth in order.', ['Put paste on the brush.', 'Brush all your teeth.', 'Rinse your mouth.', 'Wash the brush.']),
 S('Write one word that tells how you feel on your birthday.', 'happy', 'excited', 'glad', 'joyful'),
 E('Write a sentence about your favourite animal. Use a capital letter and a full stop.', 'I like dogs because they are friendly.', 2),
]
build(1, 'english', 'e1', [('phonics', 'Sounds and phonics', U1), ('letters', 'Letters and spelling', U2), ('sentences', 'Words and sentences', U3), ('reading', 'Reading and understanding', U4), ('writing', 'Stories and writing', U5)],
 [('ex1', 'Stage 1 Practice Test', 25, [M('Which word rhymes with “bed”?', ['red', 'bad', 'bud', 'bid'], 'red'), M('Which is a full sentence?', ['I can jump.', 'can jump', 'jump I', 'I can'], 'I can jump.'), O('Put the words in alphabetical order.', ['bat', 'cat', 'hat', 'mat']), M('Which is a doing word?', ['swim', 'fish', 'blue', 'pond'], 'swim'), M('What is the opposite of “up”?', ['down', 'on', 'in', 'top'], 'down'), M('Which word has the “sh” sound?', ['fish', 'fix', 'fit', 'fig'], 'fish'), TF('A sentence ends with a full stop.', True), E('Write a sentence about the weather today.', 'It is sunny and hot today.', 2)])])
