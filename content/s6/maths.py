import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from qlib import *
from gen_maths import *
g = G(606)
U1 = place_value(g, 1000000, 9999999, 5) + write_number(g, 100001, 999999, 2) + rounding(g, 100001, 999999, 10000, 3) + [
 M('Round 3.462 to one decimal place.', ['3.4', '3.5', '3.46', '3.0'], '3.5'), M('Round 7.849 to two decimal places.', ['7.84', '7.85', '7.8', '7.9'], '7.85'),
 M('What is the value of the 6 in 4.163?', ['6 tenths', '6 hundredths', '6 thousandths', '6 ones'], '6 hundredths'),
 O('Order from smallest to largest.', ['0.045', '0.405', '0.45', '0.504', '0.54']), N('What is 3.27 × 100?', 327), N('What is 45 ÷ 1,000?', 0.045),
 N('The temperature is −4 °C and rises by 9 degrees. What is the new temperature in °C?', 5), N('What is −3 − 5?', -8), TF('−12 is less than −11.', True),
]
U2 = [N(f'Work out {a} × {b}.', a * b) for a, b in [(g.ri(1100, 4999), g.ri(12, 48)) for _ in range(4)]] + [N(f'Work out {a * b} ÷ {b}.', a) for a, b in [(g.ri(105, 999), g.ri(12, 25)) for _ in range(4)]] + [
 M('3 + 4 × 2 = ?', ['14', '11', '10', '24'], '11', 'Multiply before adding: 4 × 2 = 8, then 3 + 8 = 11.'), M('(3 + 4) × 2 = ?', ['14', '11', '10', '24'], '14'),
 M('20 − 12 ÷ 4 = ?', ['2', '17', '8', '5'], '17'), N('Work out 36 − (4 + 8) × 2.', 12),
 M('Which number is a prime number?', ['39', '41', '45', '49'], '41'), M('Which is a common factor of 18 and 24?', ['4', '6', '8', '9'], '6'), M('What is the lowest common multiple of 4 and 6?', ['10', '12', '24', '2'], '12'),
 M('What is 7 squared (7²)?', ['14', '49', '77', '21'], '49'), M('What is the cube of 3 (3³)?', ['9', '27', '6', '33'], '27'), N('Work out 2.4 × 6.', 14.4), N('Work out 7.2 ÷ 3.', 2.4),
 C('Sort these numbers.', {'Prime': ['2', '13', '23', '31'], 'Not prime': ['1', '15', '21', '27']}),
]
U3 = [
 M('What is 3/4 + 1/8?', ['4/12', '7/8', '4/8', '1'], '7/8', '3/4 = 6/8, and 6/8 + 1/8 = 7/8.'), M('What is 2/3 − 1/6?', ['1/3', '1/2', '1/6', '3/6'], '1/2'),
 M('Simplify 18/24.', ['3/4', '2/3', '9/12', '6/8'], '3/4'), M('What is 2/5 × 3?', ['6/15', '6/5', '2/15', '5/6'], '6/5'), M('Write 2 3/5 as an improper fraction.', ['13/5', '10/5', '6/5', '23/5'], '13/5'),
 M('What is 15% of 80?', ['8', '12', '15', '20'], '12', '10% of 80 is 8 and 5% is 4, so 15% is 12.'), M('What is 3/8 as a decimal?', ['0.38', '0.375', '0.83', '3.8'], '0.375'),
 M('Write 0.65 as a percentage.', ['6.5%', '65%', '650%', '0.65%'], '65%'), N('What is 40% of 250?', 100), N('A jacket costs $60. It is reduced by 25%. What is the new price in dollars?', 45),
 M('The ratio of boys to girls is 2 : 3. There are 30 children. How many girls?', ['12', '15', '18', '20'], '18'), M('Share $40 in the ratio 3 : 5. How much is the larger share?', ['$15', '$24', '$25', '$30'], '$25'),
 N('3 pens cost $4.50. How much do 7 pens cost in dollars?', 10.5), O('Order from smallest to largest.', ['1/4', '0.3', '35%', '2/5', '0.45']),
 MT('Match each fraction to its percentage.', [['1/5', '20%'], ['3/4', '75%'], ['1/8', '12.5%'], ['2/5', '40%']]),
] + fraction_of(g, [3, 5, 6, 8, 12], 4, 12)
U4 = [
 M('How many millilitres are in 2.75 litres?', ['275', '2,750', '27,500', '27.5'], '2,750'), M('How many kilometres is 4,500 m?', ['0.45 km', '4.5 km', '45 km', '450 km'], '4.5 km'),
 N('A triangle has a base of 10 cm and a height of 6 cm. What is its area in cm²?', 30, unit='cm²'), N('A parallelogram has a base of 8 cm and a height of 5 cm. What is its area in cm²?', 40, unit='cm²'),
 N('A cuboid is 4 cm by 3 cm by 2 cm. What is its volume in cm³?', 24, unit='cm³'), N('A train leaves at 13:45 and arrives at 16:20. How many minutes is the journey?', 155),
 M('Which is about 1 mile?', ['1.6 km', '16 km', '0.6 km', '160 m'], '1.6 km'), TF('The area of a triangle is half of base × height.', True),
] + perim_area(g, 6, 20, 4)
U5 = [
 M('The angles in a triangle add up to…', ['90°', '180°', '270°', '360°'], '180°'), N('Two angles in a triangle are 50° and 60°. What is the third angle in degrees?', 70),
 M('The angles in a quadrilateral add up to…', ['180°', '270°', '360°', '540°'], '360°'), N('Angles around a point add up to how many degrees?', 360),
 M('Which point is in the second quadrant?', ['(3, 4)', '(−3, 4)', '(−3, −4)', '(3, −4)'], '(−3, 4)'),
 M('(2, 5) is reflected in the y-axis. Where is it now?', ['(−2, 5)', '(2, −5)', '(−2, −5)', '(5, 2)'], '(−2, 5)'),
 M('The radius of a circle is 7 cm. What is the diameter?', ['3.5 cm', '7 cm', '14 cm', '21 cm'], '14 cm'),
 M('A shape that is a translation of another is…', ['moved without turning', 'turned', 'flipped', 'made bigger'], 'moved without turning'),
 TF('Vertically opposite angles are equal.', True), MT('Match each part of a circle.', [['radius', 'centre to edge'], ['diameter', 'edge to edge through the centre'], ['circumference', 'the distance around'], ['chord', 'a line joining two points on the edge']]),
]
U6 = [
 N('Find the mean of 4, 7, 9 and 12.', 8), N('Find the median of 3, 9, 4, 7, 5.', 5), N('Find the range of 23, 11, 37, 18.', 26),
 M('The mode of 2, 3, 3, 5, 6, 6, 6 is…', ['3', '5', '6', '31'], '6'), M('A fair dice is rolled. The probability of a 6 is…', ['1/2', '1/3', '1/6', '6'], '1/6'),
 M('A bag has 3 red and 7 blue balls. Probability of red?', ['3/7', '3/10', '7/10', '1/3'], '3/10'), M('Which graph is best for showing parts of a whole?', ['pie chart', 'line graph', 'tally chart', 'pictogram'], 'pie chart'),
 TF('A probability can be bigger than 1.', False, 'Probabilities go from 0 (impossible) to 1 (certain).'),
 O('Order from least likely to most likely.', ['rolling a 7 on a 1–6 dice', 'rolling a 6', 'getting heads on a coin', 'rolling a number less than 7']),
 E('A survey of 20 children found 8 like football. Explain how you would show this on a pie chart.', '8 out of 20 is 2/5, so the football slice is 2/5 of 360° = 144°.', 2),
]
build(6, 'maths', 'm6', [('num', 'Place value, decimals and negatives', U1), ('calc', 'Calculation and number properties', U2), ('frac', 'Fractions, percentages and ratio', U3), ('measure', 'Measure, area and volume', U4), ('geo', 'Angles, circles and position', U5), ('stats', 'Statistics and probability', U6)],
 [('ex1', 'Stage 6 Checkpoint-style Practice', 45, [N('Work out 2,346 × 23.', 53958), N('Work out 4,536 ÷ 12.', 378), M('3 + 5 × 4 = ?', ['32', '23', '17', '27'], '23'), M('Simplify 15/20.', ['3/4', '1/2', '5/4', '3/5'], '3/4'), N('What is 35% of 60?', 21), N('Two angles in a triangle are 75° and 45°. Third angle?', 60), N('A cuboid is 5 by 4 by 3 cm. Volume in cm³?', 60), N('Find the mean of 6, 8, 10, 12, 14.', 10), M('Round 6.375 to two decimal places.', ['6.37', '6.38', '6.4', '6.3'], '6.38'), M('Share $36 in the ratio 1 : 2. Smaller share?', ['$12', '$18', '$24', '$9'], '$12'), TF('All prime numbers are odd.', False, '2 is prime and even.'), E('Explain why 0.5 and 1/2 and 50% are the same.', 'They all mean one out of two equal parts: 1 ÷ 2 = 0.5 = 50/100 = 50%.', 2)])])
