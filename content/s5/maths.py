import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from qlib import *
R = random.Random(505)

def opts_num(a, spread):
    s = {a}
    while len(s) < 4: s.add(a + R.choice(spread))
    o = sorted(s); R.shuffle(o); return [f'{x:,}' for x in o], f'{a:,}'

# ---------- Unit 1: Place value and rounding ----------
U1 = [
 M('What is the value of the digit 7 in 374,512?', ['7', '700', '7,000', '70,000'], '70,000'),
 M('Which number is four hundred and six thousand and fifty?', ['406,050', '460,050', '406,500', '400,650'], '406,050'),
 M('Round 48,362 to the nearest thousand.', ['48,000', '48,400', '49,000', '50,000'], '48,000'),
 M('Round 7,850 to the nearest hundred.', ['7,800', '7,900', '8,000', '7,850'], '7,900', 'The tens digit is 5, so round up: 7,850 → 7,900.'),
 M('Round 6.47 to the nearest whole number.', ['6', '6.5', '7', '6.4'], '6'),
 M('Round 12.5 to the nearest whole number.', ['12', '13', '12.5', '10'], '13'),
 M('What is 10 times 3.7?', ['0.37', '37', '370', '3.70'], '37'),
 M('What is 4,500 ÷ 100?', ['4.5', '45', '450', '45,000'], '45'),
 M('What is the value of the digit 3 in 12.35?', ['3 ones', '3 tenths', '3 hundredths', '3 tens'], '3 tenths'),
 M('Which decimal is the largest?', ['0.7', '0.65', '0.09', '0.701'], '0.701'),
 TF('0.5 is greater than 0.45.', True),
 TF('3.08 is greater than 3.8.', False, '3.8 is greater: 8 tenths is more than 0 tenths.'),
 TF('Rounding 2,499 to the nearest thousand gives 3,000.', False, 'The hundreds digit is 4, so 2,499 rounds down to 2,000.'),
 F('325,000 = 300,000 + ____ + 5,000', ['20,000', '20000']),
 F('6.4 × 100 = ____', ['640']),
 F('The number one thousand less than 50,200 is ____.', ['49,200', '49200']),
 N('Write in digits: two hundred and three thousand, four hundred and eight.', 203408),
 N('What is 72 ÷ 10?', 7.2),
 N('What is 0.6 × 10?', 6),
 O('Order these numbers from smallest to largest.', ['0.09', '0.3', '0.35', '0.5', '0.62']),
 O('Order these numbers from smallest to largest.', ['45,099', '45,909', '45,990', '54,099']),
 MT('Match each number to its rounded value (nearest ten).', [['234', '230'], ['235', '240'], ['1,298', '1,300'], ['67', '70']]),
 M('A town has 26,481 people. About how many is this to the nearest ten thousand?', ['20,000', '26,000', '30,000', '27,000'], '30,000'),
 S('Which digit is in the hundredths place in 4.29?', '9'),
]
# ---------- Unit 2: Counting, sequences and negative numbers ----------
U2 = [
 M('What comes next? 3, 7, 11, 15, …', ['17', '18', '19', '20'], '19', 'The rule is add 4.'),
 M('What comes next? 50, 43, 36, 29, …', ['21', '22', '23', '20'], '22', 'The rule is subtract 7.'),
 M('What is the rule? 1.5, 2, 2.5, 3, …', ['add 0.5', 'add 5', 'double', 'add 1'], 'add 0.5'),
 M('Which temperature is the coldest?', ['−3 °C', '−8 °C', '0 °C', '2 °C'], '−8 °C'),
 M('The temperature is 4 °C. It falls by 6 degrees. What is the new temperature?', ['−2 °C', '2 °C', '−10 °C', '10 °C'], '−2 °C'),
 M('Which number is halfway between −4 and 6?', ['0', '1', '2', '−1'], '1'),
 TF('−5 is greater than −2.', False, '−2 is greater because it is closer to zero.'),
 TF('The sequence 2, 4, 8, 16 is made by doubling.', True),
 F('Fill in the missing term: 12, 21, ____, 39, 48', ['30']),
 F('Fill in the missing term: 1, 4, 9, 16, ____', ['25'], explain='These are square numbers: 1×1, 2×2, 3×3, 4×4, 5×5.'),
 N('Count on from −7 in steps of 3. What is the fourth number? (−7, −4, …)', 2),
 N('What is the 10th term of the sequence 5, 10, 15, 20, …?', 50),
 O('Order these temperatures from coldest to warmest.', ['−9 °C', '−4 °C', '−1 °C', '3 °C', '7 °C']),
 C('Sort these numbers.', {'Square numbers': ['4', '25', '49', '81'], 'Not square numbers': ['8', '20', '50', '90']}),
 M('Which of these is a square number?', ['12', '36', '40', '45'], '36'),
 S('What is the next square number after 64?', '81'),
]
# ---------- Unit 3: Multiplication and division ----------
U3 = []
for _ in range(8):
    a, b = R.randint(120, 899), R.randint(3, 9)
    o, ans = opts_num(a * b, [-100, -10, 10, 100, -b, b, 1000])
    U3.append(M(f'Work out {a} × {b}.', o, ans))
for _ in range(6):
    a, b = R.randint(12, 49), R.randint(12, 39)
    U3.append(N(f'Work out {a} × {b}.', a * b))
for _ in range(6):
    b = R.randint(3, 9); a = b * R.randint(21, 120)
    U3.append(N(f'Work out {a} ÷ {b}.', a // b))
U3 += [
 M('What is 95 ÷ 4? Give the answer with a remainder.', ['23 r 1', '23 r 3', '24 r 1', '22 r 7'], '23 r 3'),
 M('Which number is a multiple of both 4 and 6?', ['18', '20', '24', '30'], '24'),
 M('Which of these is a factor of 36?', ['5', '8', '9', '10'], '9'),
 M('Which number is a prime number?', ['21', '27', '29', '33'], '29'),
 TF('Every multiple of 10 is also a multiple of 5.', True),
 TF('7 is a factor of 54.', False, '54 ÷ 7 = 7 r 5, so 7 is not a factor of 54.'),
 F('6 × 7 = 42, so 60 × 7 = ____', ['420']),
 F('8 × ____ = 96', ['12']),
 C('Sort the numbers.', {'Multiples of 3': ['12', '27', '33', '45'], 'Not multiples of 3': ['14', '25', '31', '44']}),
 MT('Match each calculation to its answer.', [['25 × 4', '100'], ['125 × 8', '1,000'], ['15 × 6', '90'], ['50 × 12', '600']]),
 N('A box holds 24 pencils. How many pencils are in 15 boxes?', 360),
 N('148 children are put into teams of 6. How many full teams can be made?', 24),
 N('A bus has 52 seats. How many buses are needed for 300 people?', 6, explain='300 ÷ 52 = 5 r 40, so 5 buses are not enough; 6 buses are needed.'),
 E('Explain how you can use 12 × 15 = 180 to work out 12 × 16.', '12 × 16 is one more group of 12 than 12 × 15, so 180 + 12 = 192.', 2),
]
# ---------- Unit 4: Fractions, decimals and percentages ----------
U4 = [
 M('Which decimal is equal to 3/4?', ['0.34', '0.75', '0.43', '3.4'], '0.75', '3/4 = 3 ÷ 4 = 0.75, which is 75 hundredths.'),
 M('Which fraction is equivalent to 2/3?', ['4/5', '6/9', '3/2', '2/6'], '6/9'),
 M('What is 1/4 of 48?', ['8', '12', '16', '24'], '12'),
 M('What is 3/5 of 40?', ['8', '15', '24', '30'], '24', '1/5 of 40 is 8, so 3/5 is 3 × 8 = 24.'),
 M('Which is 0.3 written as a fraction?', ['3/100', '3/10', '1/3', '30/10'], '3/10'),
 M('What is 50% of 86?', ['43', '40', '86', '50'], '43'),
 M('What is 25% of 200?', ['25', '40', '50', '75'], '50'),
 M('Which fraction is the largest?', ['1/2', '3/8', '5/8', '1/4'], '5/8'),
 M('2/7 + 3/7 = ?', ['5/14', '5/7', '6/7', '1/7'], '5/7'),
 M('7/9 − 4/9 = ?', ['3/9', '3/0', '11/9', '4/9'], '3/9'),
 M('Which mixed number is equal to 11/4?', ['2 3/4', '3 1/4', '2 1/4', '1 3/4'], '2 3/4'),
 TF('1/2, 50% and 0.5 are all equal.', True),
 TF('3/10 is greater than 0.4.', False, '3/10 = 0.3, which is less than 0.4.'),
 TF('10% of 70 is 7.', True),
 F('1/5 = ____ %', ['20']),
 F('0.25 = ____ %', ['25']),
 F('4/10 = 2/____', ['5']),
 N('What is 1/3 of 27?', 9),
 N('A pizza is cut into 8 equal slices. Sam eats 3 slices. What fraction is left? Give the number of slices left.', 5),
 MT('Match each fraction to the equal decimal.', [['1/2', '0.5'], ['1/4', '0.25'], ['1/10', '0.1'], ['3/4', '0.75']]),
 MT('Match each percentage to the equal fraction.', [['50%', '1/2'], ['25%', '1/4'], ['10%', '1/10'], ['75%', '3/4']]),
 O('Order from smallest to largest.', ['1/10', '0.2', '30%', '1/2', '0.8']),
 C('Sort these fractions.', {'Equal to 1/2': ['2/4', '3/6', '5/10', '4/8'], 'Not equal to 1/2': ['2/3', '3/5', '4/10', '1/3']}),
 M('For every 2 red beads there are 3 blue beads. There are 10 red beads. How many blue beads are there?', ['12', '15', '13', '20'], '15', 'The ratio is 2 : 3. 10 is 5 × 2, so blue beads are 5 × 3 = 15.'),
 E('Ali says 1/3 is bigger than 1/2 because 3 is bigger than 2. Is he right? Explain.', 'No. When the numerator is 1, a bigger denominator means the whole is cut into more, smaller parts, so 1/3 is smaller than 1/2.', 2),
]
# ---------- Unit 5: Measure, time, area and perimeter ----------
U5 = [
 M('How many millilitres are in 2.5 litres?', ['25', '250', '2,500', '25,000'], '2,500'),
 M('How many metres are in 3.2 km?', ['32', '320', '3,200', '32,000'], '3,200'),
 M('Which is the best estimate for the mass of an apple?', ['15 g', '150 g', '1.5 kg', '15 kg'], '150 g'),
 M('What is 17:45 in 12-hour time?', ['5:45 am', '5:45 pm', '7:45 pm', '7:45 am'], '5:45 pm'),
 M('A film starts at 14:50 and lasts 1 hour 25 minutes. When does it end?', ['15:75', '16:15', '16:05', '15:15'], '16:15'),
 M('What is the perimeter of a rectangle 8 cm long and 5 cm wide?', ['13 cm', '26 cm', '40 cm', '21 cm'], '26 cm'),
 M('What is the area of a rectangle 8 cm long and 5 cm wide?', ['13 cm²', '26 cm²', '40 cm²', '45 cm²'], '40 cm²'),
 M('A square has a perimeter of 36 cm. How long is each side?', ['6 cm', '9 cm', '12 cm', '18 cm'], '9 cm'),
 TF('1 kg = 100 g.', False, '1 kg = 1,000 g.'),
 TF('There are 60 minutes in an hour and 60 seconds in a minute.', True),
 F('4 m 35 cm = ____ cm', ['435']),
 F('3 kg 200 g = ____ g', ['3,200', '3200']),
 N('How many minutes are there in 3 hours?', 180),
 N('A rectangle has an area of 54 cm² and a length of 9 cm. What is its width in cm?', 6, unit='cm'),
 N('A garden is 12 m long and 7 m wide. What is its area in m²?', 84, unit='m²'),
 MT('Match each unit to what it measures.', [['millilitre', 'capacity'], ['kilogram', 'mass'], ['centimetre', 'length'], ['square metre', 'area']]),
 O('Order these lengths from shortest to longest.', ['45 mm', '8 cm', '0.5 m', '120 cm', '2 m']),
 E('Two rectangles both have an area of 24 cm². Give the length and width of each, and say whether their perimeters are the same.', 'For example 6 cm × 4 cm (perimeter 20 cm) and 8 cm × 3 cm (perimeter 22 cm). The areas are the same but the perimeters are different.', 3),
]
# ---------- Unit 6: Shapes, angles and position ----------
U6 = [
 M('An angle of 120° is…', ['acute', 'right', 'obtuse', 'reflex'], 'obtuse'),
 M('An angle of 45° is…', ['acute', 'right', 'obtuse', 'straight'], 'acute'),
 M('How many degrees are in a right angle?', ['45°', '90°', '180°', '360°'], '90°'),
 M('Angles on a straight line add up to…', ['90°', '180°', '270°', '360°'], '180°'),
 M('Two angles on a straight line are 65° and x. What is x?', ['25°', '115°', '125°', '295°'], '115°'),
 M('Which shape has exactly one pair of parallel sides?', ['square', 'rectangle', 'trapezium', 'rhombus'], 'trapezium'),
 M('Which triangle has three equal sides?', ['scalene', 'isosceles', 'equilateral', 'right-angled'], 'equilateral'),
 M('How many lines of symmetry does a square have?', ['1', '2', '4', '8'], '4'),
 M('Point A is at (3, 5). Which number tells you how far across it is?', ['3', '5', '8', '2'], '3', 'In coordinates (x, y), the first number is how far across.'),
 M('The point (2, 4) is moved 3 squares right. Where is it now?', ['(5, 4)', '(2, 7)', '(−1, 4)', '(5, 7)'], '(5, 4)'),
 TF('A rectangle has four right angles.', True),
 TF('A pentagon has six sides.', False, 'A pentagon has five sides; a hexagon has six.'),
 TF('A cube has 6 faces, 12 edges and 8 vertices.', True),
 F('A shape with 8 sides is called an ____.', ['octagon']),
 MT('Match each 3D shape to its number of faces.', [['cube', '6'], ['square-based pyramid', '5'], ['triangular prism', '5 (2 triangles, 3 rectangles)'], ['tetrahedron', '4']]),
 C('Sort these angles.', {'Acute (less than 90°)': ['30°', '75°', '89°'], 'Obtuse (between 90° and 180°)': ['95°', '150°', '170°']}),
 S('What do we call a turn of 360°?', 'full turn', 'whole turn', 'complete turn', 'one full turn'),
]
# ---------- Unit 7: Statistics and probability ----------
U7 = [
 M('Which word best describes the chance of rolling a 7 on a normal 1–6 dice?', ['impossible', 'unlikely', 'even chance', 'certain'], 'impossible'),
 M('A bag has 5 red and 5 blue counters. The chance of picking red is…', ['impossible', 'unlikely', 'even chance', 'certain'], 'even chance'),
 M('The numbers 3, 5, 5, 7, 10. What is the mode?', ['3', '5', '7', '10'], '5', 'The mode is the value that appears most often.'),
 M('The numbers 2, 4, 6, 8, 10. What is the median?', ['4', '5', '6', '8'], '6'),
 M('The numbers 4, 9, 2, 15. What is the range?', ['11', '13', '15', '30'], '13', 'Range = largest − smallest = 15 − 2 = 13.'),
 M('Which graph is best for showing how a plant grows over 6 weeks?', ['pictogram', 'line graph', 'Venn diagram', 'tally chart'], 'line graph'),
 TF('In a Venn diagram, a number in the overlap belongs to both sets.', True),
 TF('If something is certain, it will always happen.', True),
 N('In a tally chart, a class has |||| |||| ||| for “blue”. How many children chose blue?', 13),
 N('Find the mean of 4, 6, 8 and 10.', 7),
 O('Order from least likely to most likely.', ['picking a green ball from a bag of red balls', 'rolling a 6 on a dice', 'getting heads when flipping a coin', 'the sun rising tomorrow']),
 C('Sort these events.', {'Certain': ['a week has 7 days', 'tomorrow comes after today'], 'Impossible': ['a dog flies to the moon unaided', 'rolling 0 on a 1–6 dice']}),
 E('Describe what a bar chart of favourite fruits could tell you. Give two things.', 'Which fruit is the most popular and which is the least popular; how many children chose each fruit and the difference between two fruits.', 2),
]

EX1 = [
 M('What is the value of the 4 in 245,310?', ['4', '400', '4,000', '40,000'], '40,000'),
 N('Work out 236 × 7.', 1652),
 N('Work out 384 ÷ 6.', 64),
 M('Which fraction is equivalent to 3/5?', ['6/10', '5/3', '3/10', '9/10'], '6/10'),
 F('0.7 = ____ %', ['70']),
 M('What is 10% of 350?', ['3.5', '35', '350', '3,500'], '35'),
 N('A rectangle is 11 cm long and 6 cm wide. What is its perimeter in cm?', 34, unit='cm'),
 N('A rectangle is 11 cm long and 6 cm wide. What is its area in cm²?', 66, unit='cm²'),
 M('An angle of 175° is…', ['acute', 'right', 'obtuse', 'reflex'], 'obtuse'),
 N('Find the range of 12, 7, 19, 3, 8.', 16),
 TF('−6 °C is colder than −2 °C.', True),
 O('Order from smallest to largest.', ['0.08', '0.4', '0.45', '0.5']),
 N('A school trip costs $14 per child. How much does it cost for 26 children (in dollars)?', 364),
 E('Explain why 2/3 of 30 is bigger than 3/5 of 30.', '2/3 of 30 = 20 and 3/5 of 30 = 18, and 20 is bigger than 18.', 2),
]

build(5, 'maths', 'm5', [
 ('place', 'Place value, ordering and rounding', U1),
 ('seq', 'Counting, sequences and negative numbers', U2),
 ('muldiv', 'Multiplication and division', U3),
 ('frac', 'Fractions, decimals and percentages', U4),
 ('measure', 'Measure, time, area and perimeter', U5),
 ('shape', 'Shapes, angles and position', U6),
 ('stats', 'Statistics and probability', U7),
], [('ex1', 'Stage 5 Practice Test 1', 45, EX1)])
