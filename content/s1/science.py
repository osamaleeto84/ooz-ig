import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from qlib import *
B = [
 M('Which of these is living?', ['a tree', 'a rock', 'a chair', 'a cup'], 'a tree'), M('Which of these was never alive?', ['a stone', 'a cat', 'a flower', 'a fish'], 'a stone'),
 M('What do plants need to grow?', ['water and light', 'sand only', 'darkness', 'plastic'], 'water and light'), M('Which part of a plant takes in water from the soil?', ['roots', 'petals', 'flowers', 'fruit'], 'roots'),
 M('Which part of a plant is usually green and flat?', ['leaf', 'root', 'seed', 'stem'], 'leaf'), MT('Match the body part to the sense.', [['eyes', 'see'], ['ears', 'hear'], ['nose', 'smell'], ['tongue', 'taste']]),
 M('Which sense do we use to feel if something is rough?', ['touch', 'sight', 'hearing', 'taste'], 'touch'), M('Which animal has feathers?', ['parrot', 'dog', 'frog', 'snake'], 'parrot'),
 M('Which animal lives in water?', ['fish', 'horse', 'lion', 'rabbit'], 'fish'), C('Sort into living and non-living.', {'Living': ['bird', 'grass', 'ant'], 'Non-living': ['spoon', 'car', 'book']}),
 TF('All living things need water.', True), M('A baby cat is called a…', ['kitten', 'puppy', 'calf', 'chick'], 'kitten'), M('A baby frog is a…', ['tadpole', 'kitten', 'foal', 'lamb'], 'tadpole'),
 M('Which food is healthy to eat every day?', ['fruit', 'sweets', 'crisps', 'fizzy drinks'], 'fruit'), M('Why do we wash our hands?', ['to remove germs', 'to make them cold', 'to make them grow', 'to change colour'], 'to remove germs'),
]
Ch = [
 M('What is a spoon usually made of?', ['metal', 'paper', 'wool', 'glass'], 'metal'), M('Which material is see-through?', ['glass', 'wood', 'brick', 'metal'], 'glass'),
 M('Which material is soft?', ['wool', 'stone', 'metal', 'wood'], 'wool'), M('Which material is best for a raincoat?', ['plastic', 'paper', 'cotton wool', 'bread'], 'plastic'),
 M('Which material is bendy?', ['rubber', 'glass', 'brick', 'stone'], 'rubber'), C('Sort the objects by material.', {'Wood': ['table', 'pencil', 'door'], 'Metal': ['key', 'coin', 'spoon']}),
 TF('A window is made of glass so we can see through it.', True), M('What happens to ice when it gets warm?', ['it melts', 'it grows', 'it burns', 'it freezes more'], 'it melts'),
 M('What happens to water in a freezer?', ['it turns to ice', 'it disappears', 'it boils', 'it turns to sand'], 'it turns to ice'), M('Which word describes a brick?', ['hard', 'stretchy', 'soft', 'see-through'], 'hard'),
]
P = [
 M('A push or a pull is called a…', ['force', 'light', 'sound', 'colour'], 'force'), M('Opening a drawer is a…', ['pull', 'push', 'twist', 'sound'], 'pull'),
 M('Kicking a ball is a…', ['push', 'pull', 'light', 'magnet'], 'push'), M('Which object rolls easily?', ['a ball', 'a box', 'a book', 'a brick'], 'a ball'),
 M('Which makes a sound when you hit it?', ['a drum', 'a pillow', 'a sock', 'a sponge'], 'a drum'), M('We hear sounds with our…', ['ears', 'eyes', 'hands', 'feet'], 'ears'),
 M('Which gives us light?', ['the Sun', 'the Moon’s rocks', 'a mirror in the dark', 'a stone'], 'the Sun'), TF('A loud sound gets quieter as you move away from it.', True),
 M('Which is a source of light?', ['a torch', 'a book', 'a shoe', 'a spoon'], 'a torch'), C('Sort the actions.', {'Push': ['kick a ball', 'close a door', 'press a button'], 'Pull': ['open a drawer', 'pull a rope', 'pick an apple']}),
]
ES = [
 M('What do we see in the sky during the day?', ['the Sun', 'the stars only', 'nothing', 'the Moon only'], 'the Sun'), M('When is it dark?', ['at night', 'at noon', 'in the morning', 'after breakfast'], 'at night'),
 M('Which is NOT safe to look at directly?', ['the Sun', 'a tree', 'a cloud', 'a book'], 'the Sun'), M('Which kind of weather has falling water?', ['rain', 'sun', 'wind', 'fog'], 'rain'),
 M('What should you wear on a cold day?', ['a coat', 'a swimsuit', 'sandals only', 'a sun hat only'], 'a coat'), O('Put the day in order.', ['morning', 'afternoon', 'evening', 'night']),
 M('Rocks, soil and sand are found…', ['on Earth', 'only on the Moon', 'in the sky', 'in the Sun'], 'on Earth'),
]
W = [
 M('To find out which ball bounces highest, we should…', ['test each ball the same way', 'guess', 'only look at the colours', 'ask a friend'], 'test each ball the same way'),
 M('Which tool measures how long something is?', ['ruler', 'clock', 'cup', 'spoon'], 'ruler'), M('What is a good question to test?', ['Which paper towel soaks up most water?', 'Is blue nice?', 'What is my name?', 'Do I like cake?'], 'Which paper towel soaks up most water?'),
 TF('Scientists look closely and record what they see.', True), M('A magnifying glass helps us to…', ['see small things bigger', 'hear sounds', 'feel heat', 'smell flowers'], 'see small things bigger'),
]
build(1, 'science', 'sc1', [('bio', 'Living things and the body', B), ('chem', 'Materials', Ch), ('phys', 'Forces, sound and light', P), ('earth', 'Earth, sky and weather', ES), ('tws', 'Working scientifically', W)],
 [('ex1', 'Stage 1 Practice Test', 25, [M('Which is living?', ['a bird', 'a stone', 'a cup', 'a key'], 'a bird'), M('What do plants need?', ['water and light', 'sand', 'sugar', 'plastic'], 'water and light'), M('Which is see-through?', ['glass', 'wood', 'metal', 'brick'], 'glass'), M('Opening a door towards you is a…', ['pull', 'push', 'sound', 'light'], 'pull'), M('We see with our…', ['eyes', 'ears', 'nose', 'hands'], 'eyes'), M('Ice in the sun…', ['melts', 'grows', 'freezes', 'burns'], 'melts'), TF('The Sun is a source of light.', True), E('Name two things a pet needs to stay healthy.', 'Food and water (also shelter, exercise, care).', 2)])])
