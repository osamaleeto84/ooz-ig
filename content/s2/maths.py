import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from qlib import *
from gen_maths import *
g = G(202)
U1 = place_value(g, 21, 99, 5) + write_number(g, 21, 99, 3) + compare(g, 10, 99, 4) + order(g, 10, 99, 2) + sequences(g, [2, 5, 10], 0, 40, 5) + [
 M('Which number has 6 tens and 3 ones?', ['36', '63', '603', '9'], '63'),
 F('47 = 40 + ____', ['7']),
 C('Sort the numbers.', {'Odd': ['15', '27', '33', '49'], 'Even': ['12', '28', '34', '50']}),
 TF('All numbers that end in 0 or 5 are in the 5 times table.', True),
]
U2 = add(g, 10, 50, 8) + sub(g, 10, 99, 8) + missing(g, 10, 40, 3) + word_add(g, 10, 45, 4) + [
 M('Which pair makes 100?', ['40 and 50', '70 and 30', '60 and 30', '55 and 55'], '70 and 30'),
 MT('Match each pair that makes 20.', [['12', '8'], ['15', '5'], ['11', '9'], ['6', '14']]),
 TF('If 8 + 7 = 15, then 15 − 7 = 8.', True),
]
U3 = times(g, [2, 5, 10], 10) + divide(g, [2, 5, 10], 6) + word_mul(g, 4) + [
 M('Which is the same as 3 groups of 5?', ['3 + 5', '3 × 5', '5 − 3', '5 ÷ 3'], '3 × 5'),
 M('Half of 18 is…', ['8', '9', '10', '36'], '9'),
 TF('4 × 2 is the same as 2 × 4.', True),
]
U4 = fraction_of(g, [2, 4], 5, 5) + [
 M('A pizza is cut into 4 equal parts. One part is…', ['one half', 'one quarter', 'one third', 'one whole'], 'one quarter'),
 M('Which fraction is the same as one half?', ['1/4', '2/4', '3/4', '1/3'], '2/4'),
 TF('Two quarters make one half.', True),
 TF('A shape cut into 2 unequal parts shows halves.', False, 'Halves must be 2 equal parts.'),
 MT('Match each fraction to its name.', [['1/2', 'one half'], ['1/4', 'one quarter'], ['3/4', 'three quarters'], ['1/3', 'one third']]),
]
U5 = time_q(g, 2, 4) + money(g, 5, 40, 4) + [
 M('How many centimetres are in 1 metre?', ['10', '50', '100', '1,000'], '100'),
 M('Which unit is best to measure the length of a classroom?', ['centimetres', 'metres', 'kilograms', 'litres'], 'metres'),
 M('Which unit measures how heavy something is?', ['metres', 'litres', 'kilograms', 'hours'], 'kilograms'),
 M('How many minutes are in one hour?', ['30', '60', '100', '24'], '60'),
 M('How many months are in a year?', ['10', '12', '7', '52'], '12'),
 O('Put the months in order.', ['January', 'February', 'March', 'April', 'May']),
 N('How many minutes are in half an hour?', 30),
]
U6 = [
 M('How many faces does a cube have?', ['4', '6', '8', '12'], '6'),
 M('How many corners (vertices) does a rectangle have?', ['3', '4', '5', '6'], '4'),
 M('A shape with 5 sides is a…', ['hexagon', 'pentagon', 'octagon', 'square'], 'pentagon'),
 M('A shape with 6 sides is a…', ['hexagon', 'pentagon', 'octagon', 'triangle'], 'hexagon'),
 M('A quarter turn is also called a…', ['right angle', 'full turn', 'half turn', 'straight line'], 'right angle'),
 M('Which letter has a line of symmetry down the middle?', ['F', 'A', 'G', 'R'], 'A'),
 TF('A cylinder has 2 flat faces and 1 curved surface.', True),
 MT('Match each 3D shape to an object.', [['cube', 'dice'], ['sphere', 'football'], ['cylinder', 'tin can'], ['cone', 'party hat']]),
] + data_q(g, 2)
build(2, 'maths', 'm2', [('num', 'Numbers to 100', U1), ('addsub', 'Addition and subtraction', U2), ('muldiv', 'Multiplying and dividing', U3), ('frac', 'Halves and quarters', U4), ('measure', 'Time, money and measure', U5), ('shape', 'Shapes and data', U6)],
 [('ex1', 'Stage 2 Practice Test', 30, [N('Work out 34 + 25.', 59), N('Work out 72 − 18.', 54), N('Work out 5 × 6.', 30), N('Work out 40 ÷ 10.', 4), M('What is the value of the 7 in 73?', ['7', '70', '700', '3'], '70'), N('What is 1/4 of 20?', 5), M('How many centimetres are in 1 metre?', ['10', '100', '1,000', '60'], '100'), M('A shape with 6 sides is a…', ['pentagon', 'hexagon', 'octagon', 'triangle'], 'hexagon'), F('Count in 5s: 15, 20, ____, 30', ['25']), TF('Half past 3 is the same as 3:30.', True)])])
