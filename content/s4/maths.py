import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from qlib import *
from gen_maths import *
g = G(404)
U1 = place_value(g, 1001, 9999, 6) + write_number(g, 1001, 9999, 3) + compare(g, 1000, 9999, 3) + order(g, 1000, 9999, 2) + rounding(g, 101, 999, 100, 3) + rounding(g, 1001, 9999, 1000, 2) + [
 M('Which temperature is colder?', ['−5 °C', '−2 °C', '0 °C', '3 °C'], '−5 °C'), N('Count back 4 from 1. What number do you reach?', -3),
 O('Order from smallest to largest.', ['−6', '−1', '0', '4', '9']), TF('−3 is greater than −7.', True), M('What is 1,000 more than 6,450?', ['6,550', '7,450', '6,460', '16,450'], '7,450'),
]
U2 = add(g, 1000, 4999, 6) + sub(g, 1000, 9999, 6) + word_add(g, 100, 900, 2) + [N('A shop sold 1,245 cakes on Saturday and 987 on Sunday. How many in total?', 2232), N('A school has 1,350 books. 476 are lent out. How many are left?', 874)]
U3 = times(g, [6, 7, 8, 9, 11, 12], 10) + divide(g, [6, 7, 8, 9], 6) + word_mul(g, 4, big=True) + [
 N('Work out 34 × 6.', 204), N('Work out 125 × 4.', 500), N('Work out 96 ÷ 4.', 24), M('Which number is a factor of 24?', ['5', '7', '8', '9'], '8'),
 C('Sort these numbers.', {'Multiples of 6': ['12', '30', '42', '54'], 'Not multiples of 6': ['14', '20', '33', '50']}), TF('Any number × 1 is the same number.', True), TF('Any number × 0 is 0.', True),
]
U4 = fraction_of(g, [3, 4, 5, 6, 8, 10], 5, 10) + [
 M('What is 0.7 as a fraction?', ['7/100', '7/10', '1/7', '70/10'], '7/10'), M('Which decimal is equal to 1/2?', ['0.2', '0.5', '1.2', '0.12'], '0.5'),
 M('Which fraction is equivalent to 3/4?', ['6/8', '4/3', '3/8', '6/4'], '6/8'), F('2/5 + 1/5 = ____/5', ['3']), F('7/8 − 3/8 = ____/8', ['4']),
 O('Order from smallest to largest.', ['0.1', '0.3', '0.5', '0.8', '1.2']), TF('0.9 is bigger than 0.10.', True, explain='0.9 is 9 tenths; 0.10 is only 1 tenth.'),
 MT('Match each fraction to its decimal.', [['1/10', '0.1'], ['3/10', '0.3'], ['1/2', '0.5'], ['1/4', '0.25']]),
]
U5 = time_q(g, 3, 4) + perim_area(g, 3, 12, 6) + [
 N('How many minutes are in 2 hours?', 120), N('How many seconds are in 3 minutes?', 180), N('How many metres are in 4 km?', 4000), N('How many centimetres are in 6 m?', 600),
 M('Which is the best estimate for the capacity of a teacup?', ['20 ml', '250 ml', '2 litres', '20 litres'], '250 ml'),
 F('2 kg 500 g = ____ g', ['2,500', '2500']),
]
U6 = [
 M('An angle bigger than a right angle but smaller than a straight line is…', ['acute', 'obtuse', 'reflex', 'right'], 'obtuse'),
 M('How many lines of symmetry does an equilateral triangle have?', ['0', '1', '2', '3'], '3'), M('Which triangle has two equal sides?', ['scalene', 'isosceles', 'equilateral', 'right-angled'], 'isosceles'),
 M('Which shape has 4 equal sides and no right angles?', ['square', 'rhombus', 'rectangle', 'kite'], 'rhombus'),
 M('The point (4, 2) is how far across?', ['2', '4', '6', '8'], '4'), M('A triangular prism has how many faces?', ['4', '5', '6', '9'], '5'),
 TF('Perpendicular lines meet at a right angle.', True), TF('A rectangle has 4 lines of symmetry.', False, 'A rectangle (that is not a square) has 2 lines of symmetry.'),
 MT('Match each shape to its number of edges.', [['cube', '12'], ['square-based pyramid', '8'], ['triangular prism', '9'], ['tetrahedron', '6']]),
] + data_q(g, 2) + [M('Which graph is best to show the temperature during one day?', ['line graph', 'pictogram', 'Venn diagram', 'Carroll diagram'], 'line graph'), M('The mode is the value that…', ['appears most often', 'is in the middle', 'is the biggest', 'is the smallest'], 'appears most often')]
build(4, 'maths', 'm4', [('num', 'Numbers to 10,000 and negatives', U1), ('addsub', 'Addition and subtraction', U2), ('muldiv', 'Multiplication and division', U3), ('frac', 'Fractions and decimals', U4), ('measure', 'Time, area and measure', U5), ('shape', 'Shapes, position and data', U6)],
 [('ex1', 'Stage 4 Practice Test', 40, [N('Work out 3,456 + 2,789.', 6245), N('Work out 7,000 − 2,345.', 4655), N('Work out 7 × 8.', 56), N('Work out 63 ÷ 9.', 7), N('Work out 47 × 5.', 235), M('Round 4,650 to the nearest 1,000.', ['4,000', '5,000', '4,700', '4,600'], '5,000'), N('What is 3/5 of 40?', 24), M('What is 0.3 as a fraction?', ['3/10', '3/100', '1/3', '30/10'], '3/10'), N('A rectangle is 7 cm by 4 cm. What is its area in cm²?', 28), M('An obtuse angle is…', ['less than 90°', 'between 90° and 180°', 'exactly 90°', 'more than 180°'], 'between 90° and 180°'), TF('−8 °C is colder than −3 °C.', True)])])
