import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from qlib import *
from gen_maths import *
g = G(303)
U1 = place_value(g, 101, 999, 6) + write_number(g, 101, 999, 3) + compare(g, 100, 999, 3) + order(g, 100, 999, 2) + rounding(g, 11, 99, 10, 3) + sequences(g, [3, 4, 50, 100], 0, 200, 5) + [
 F('586 = 500 + ____ + 6', ['80']), M('What is 10 more than 395?', ['396', '405', '495', '305'], '405'), M('What is 100 less than 1,000?', ['990', '900', '100', '999'], '900'),
 TF('Every number in the 4 times table is even.', True),
]
U2 = add(g, 100, 499, 8) + sub(g, 100, 999, 8) + missing(g, 50, 300, 3) + word_add(g, 100, 400, 4) + [
 M('Which is the best estimate for 298 + 403?', ['500', '600', '700', '800'], '700', '298 is about 300 and 403 is about 400; 300 + 400 = 700.'),
 TF('You can check 652 − 238 = 414 by adding 414 + 238.', True),
]
U3 = times(g, [2, 3, 4, 5, 8, 10], 10) + divide(g, [2, 3, 4, 5, 8, 10], 6) + word_mul(g, 4) + [
 M('Which number is a multiple of 3?', ['13', '20', '24', '31'], '24'), N('What is 20 × 3?', 60), N('What is 40 × 4?', 160), N('Work out 25 ÷ 4. Give only the remainder.', 1),
 MT('Match each calculation to its answer.', [['6 × 4', '24'], ['7 × 3', '21'], ['5 × 5', '25'], ['8 × 4', '32']]),
]
U4 = fraction_of(g, [2, 3, 4, 5, 10], 6, 8) + [
 M('Which fraction is the largest?', ['1/2', '1/3', '1/4', '1/10'], '1/2', 'With the same numerator, the smaller the denominator, the bigger the parts.'),
 M('Which fraction is equivalent to 1/2?', ['2/3', '3/6', '1/4', '2/5'], '3/6'),
 F('1/4 + 1/4 = ____/4', ['2']), TF('3/3 is the same as one whole.', True), TF('1/5 is bigger than 1/3.', False, '1/3 is bigger: a whole cut into 3 gives bigger parts than cut into 5.'),
 O('Order from smallest to largest.', ['1/10', '1/5', '1/4', '1/2']),
]
U5 = time_q(g, 2, 3) + money(g, 10, 90, 4) + perim_area(g, 2, 9, 3, area=False) + [
 M('How many grams are in 1 kilogram?', ['10', '100', '1,000', '60'], '1,000'), M('How many millilitres are in 1 litre?', ['100', '500', '1,000', '10'], '1,000'),
 N('How many days are in 2 weeks?', 14), M('A lesson starts at 9:15 and lasts 45 minutes. When does it end?', ['9:60', '10:00', '10:15', '9:45'], '10:00'),
 M('Which is the longest time?', ['100 seconds', '1 minute', '50 seconds', '90 seconds'], '100 seconds'),
 M('The perimeter is…', ['the distance around a shape', 'the space inside a shape', 'the number of corners', 'the height of a shape'], 'the distance around a shape'),
 C('Sort the units.', {'Length': ['mm', 'cm', 'm', 'km'], 'Mass': ['g', 'kg'], 'Capacity': ['ml', 'l']}),
]
U6 = [
 M('An angle smaller than a right angle is…', ['acute', 'obtuse', 'straight', 'reflex'], 'acute'),
 M('How many right angles make a full turn?', ['2', '3', '4', '6'], '4'),
 M('Which shape has 8 sides?', ['hexagon', 'heptagon', 'octagon', 'pentagon'], 'octagon'),
 M('Lines that never meet are…', ['parallel', 'perpendicular', 'curved', 'diagonal'], 'parallel'),
 M('A square-based pyramid has how many faces?', ['4', '5', '6', '8'], '5'),
 TF('A square has 4 lines of symmetry.', True), TF('A right angle is half a full turn.', False, 'A right angle is a quarter turn.'),
 MT('Match each turn to its angle.', [['quarter turn', '90°'], ['half turn', '180°'], ['three-quarter turn', '270°'], ['full turn', '360°']]),
 M('North, East, South, West… If you face North and make a quarter turn clockwise, you face…', ['East', 'West', 'South', 'North'], 'East'),
] + data_q(g, 2) + [M('Which chart uses bars of different heights to show data?', ['bar chart', 'pictogram', 'Venn diagram', 'tally chart'], 'bar chart'), M('In a Carroll diagram, 12 goes in the box for…', ['even and more than 10', 'odd and more than 10', 'even and less than 10', 'odd and less than 10'], 'even and more than 10')]
build(3, 'maths', 'm3', [('num', 'Numbers to 1,000', U1), ('addsub', 'Addition and subtraction', U2), ('muldiv', 'Multiplication and division', U3), ('frac', 'Fractions', U4), ('measure', 'Time, money and measure', U5), ('shape', 'Shapes, angles and data', U6)],
 [('ex1', 'Stage 3 Practice Test', 35, [N('Work out 356 + 247.', 603), N('Work out 800 − 365.', 435), N('Work out 8 × 7.', 56), N('Work out 36 ÷ 4.', 9), N('What is 1/3 of 24?', 8), M('Round 67 to the nearest 10.', ['60', '70', '65', '100'], '70'), N('How many grams are in 2 kg?', 2000), M('An angle smaller than a right angle is…', ['acute', 'obtuse', 'reflex', 'straight'], 'acute'), F('Count in 4s: 12, 16, ____, 24', ['20']), N('A rectangle is 5 cm by 3 cm. What is its perimeter in cm?', 16)])])
