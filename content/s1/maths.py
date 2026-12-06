import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from qlib import *
from gen_maths import *
g = G(101)
U1 = write_number(g, 11, 20, 3) + compare(g, 0, 20, 5) + order(g, 0, 20, 2, 4) + sequences(g, [1, 2], 0, 10, 4) + [
 M('How many fingers are on two hands?', ['5', '8', '10', '12'], '10'),
 M('Which number comes just after 15?', ['14', '16', '17', '50'], '16'),
 M('Which number comes just before 10?', ['8', '9', '11', '1'], '9'),
 M('Which number is the biggest?', ['12', '7', '19', '15'], '19'),
 TF('13 is more than 31.', False, '31 is more: it has 3 tens, 13 has only 1 ten.'),
 TF('20 is the same as 2 tens.', True),
 F('10 and ____ more make 17.', ['7', 'seven']),
 N('Count in twos: 2, 4, 6, 8, … What is the next number?', 10),
 MT('Match each number to its word.', [['3', 'three'], ['8', 'eight'], ['11', 'eleven'], ['20', 'twenty']]),
 C('Sort the numbers.', {'Odd': ['1', '5', '9', '13'], 'Even': ['2', '6', '10', '14']}),
]
U2 = add(g, 1, 10, 8) + sub(g, 1, 10, 8) + missing(g, 1, 9, 3) + word_add(g, 2, 9, 4) + [
 M('Which pair makes 10?', ['3 and 6', '4 and 6', '5 and 4', '2 and 7'], '4 and 6'),
 M('Double 4 is…', ['6', '8', '10', '44'], '8'),
 M('Half of 10 is…', ['2', '4', '5', '20'], '5'),
 TF('5 + 3 is the same as 3 + 5.', True),
 MT('Match each sum to its answer.', [['6 + 4', '10'], ['7 + 2', '9'], ['5 + 3', '8'], ['9 + 3', '12']]),
]
U3 = [
 M('How many sides does a triangle have?', ['2', '3', '4', '5'], '3'),
 M('How many sides does a square have?', ['3', '4', '5', '6'], '4'),
 M('Which shape is round and flat?', ['square', 'circle', 'triangle', 'rectangle'], 'circle'),
 M('Which 3D shape looks like a ball?', ['cube', 'cone', 'sphere', 'cylinder'], 'sphere'),
 M('Which 3D shape looks like a dice?', ['cube', 'sphere', 'cone', 'pyramid'], 'cube'),
 M('A tin of beans is the shape of a…', ['cube', 'cylinder', 'sphere', 'cone'], 'cylinder'),
 M('An ice-cream cone is the shape of a…', ['cone', 'cube', 'cylinder', 'sphere'], 'cone'),
 TF('A rectangle has 4 corners.', True),
 TF('A circle has 2 corners.', False, 'A circle has no corners.'),
 C('Sort the shapes.', {'2D (flat)': ['circle', 'square', 'triangle'], '3D (solid)': ['cube', 'sphere', 'cylinder']}),
 MT('Match each shape to its number of sides.', [['triangle', '3'], ['square', '4'], ['pentagon', '5'], ['hexagon', '6']]),
 M('The cat is ____ the box. (The cat is sitting on top.)', ['on', 'under', 'behind', 'next to'], 'on'),
 M('Which word means the opposite of "left"?', ['up', 'right', 'down', 'front'], 'right'),
]
U4 = time_q(g, 1, 4) + [
 M('Which is longer?', ['a pencil', 'a bus', 'a crayon', 'an ant'], 'a bus'),
 M('Which is heavier?', ['a feather', 'a leaf', 'an elephant', 'a paper clip'], 'an elephant'),
 M('Which holds the most water?', ['a cup', 'a spoon', 'a bath', 'a bottle cap'], 'a bath'),
 M('Which day comes after Monday?', ['Sunday', 'Tuesday', 'Wednesday', 'Friday'], 'Tuesday'),
 M('How many days are in a week?', ['5', '6', '7', '10'], '7'),
 M('Which do we do in the morning?', ['eat breakfast', 'eat dinner', 'go to bed', 'watch the stars'], 'eat breakfast'),
 TF('A week has 7 days.', True),
 O('Put the days in order.', ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']),
 O('Put these in order from shortest to longest.', ['ant', 'mouse', 'cat', 'horse']),
 C('Sort the coins and notes.', {'Coins': ['1 cent', '5 cents', '10 cents'], 'Notes': ['5 dollars', '10 dollars', '20 dollars']}),
]
U5 = data_q(g, 2) + [
 M('In a pictogram each smiley face means 1 child. There are 5 faces next to "apple". How many children like apples?', ['1', '4', '5', '10'], '5'),
 M('A tally of |||| means…', ['3', '4', '5', '6'], '4'),
 TF('A tally of |||| with a line across it means 5.', True),
]
build(1, 'maths', 'm1', [('num', 'Numbers to 20', U1), ('addsub', 'Adding and subtracting', U2), ('shape', 'Shapes and position', U3), ('measure', 'Time and measure', U4), ('data', 'Sorting and data', U5)],
 [('ex1', 'Stage 1 Practice Test', 20, [N('Work out 6 + 7.', 13), N('Work out 15 − 4.', 11), M('How many sides does a triangle have?', ['2', '3', '4', '5'], '3'), M('Which number is the biggest?', ['14', '9', '17', '11'], '17'), F('10 and ____ make 18.', ['8']), M('Which 3D shape looks like a ball?', ['cube', 'sphere', 'cone', 'cylinder'], 'sphere'), TF('8 is an even number.', True), N('Double 6 is…', 12), O('Put in order, smallest first.', ['3', '8', '12', '19']), M('How many days are in a week?', ['5', '7', '10', '12'], '7')])])
