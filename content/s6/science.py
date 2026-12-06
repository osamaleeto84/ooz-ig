import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from qlib import *
B = [
 M('Which part of a cell controls its activities?', ['nucleus', 'cell wall', 'cytoplasm', 'vacuole'], 'nucleus'), M('Which structure is found in plant cells but not animal cells?', ['cell wall', 'nucleus', 'cell membrane', 'cytoplasm'], 'cell wall'),
 M('Microorganisms are…', ['living things too small to see without a microscope', 'tiny rocks', 'types of plants only', 'always harmful'], 'living things too small to see without a microscope'),
 M('Which microorganism is used to make bread rise?', ['yeast', 'virus', 'algae', 'mould on fruit'], 'yeast'), M('Which can cause disease?', ['some bacteria and viruses', 'all yeast', 'water', 'vitamins'], 'some bacteria and viruses'),
 M('Which organ system includes the heart and blood vessels?', ['circulatory system', 'digestive system', 'skeletal system', 'nervous system'], 'circulatory system'),
 M('Oxygen enters the blood in the…', ['lungs', 'stomach', 'heart', 'kidneys'], 'lungs'), M('Which is a decomposer?', ['fungus', 'lion', 'grass', 'eagle'], 'fungus'),
 M('In the food chain grass → rabbit → fox, the fox is a…', ['secondary consumer (predator)', 'producer', 'primary consumer', 'decomposer'], 'secondary consumer (predator)'),
 M('If foxes disappeared, the number of rabbits would probably…', ['increase', 'decrease', 'stay exactly the same', 'become zero'], 'increase'),
 MT('Match the organ system to its job.', [['digestive', 'breaks down food'], ['respiratory', 'takes in oxygen'], ['circulatory', 'transports blood'], ['nervous', 'carries messages']]),
 TF('Antibiotics work against viruses.', False, 'Antibiotics treat bacterial infections, not viruses.'),
]
Ch = [
 M('Which shows a chemical (irreversible) change?', ['burning wood', 'melting ice', 'dissolving sugar', 'freezing juice'], 'burning wood'), M('Rusting needs iron, water and…', ['oxygen', 'sand', 'salt only', 'plastic'], 'oxygen'),
 M('Which is a sign of a chemical reaction?', ['a gas is given off and a new substance forms', 'shape changes only', 'it gets wet', 'it is cut'], 'a gas is given off and a new substance forms'),
 M('Vinegar and bicarbonate of soda produce…', ['carbon dioxide gas', 'oxygen only', 'salt water only', 'nothing'], 'carbon dioxide gas'), M('Which is an acid?', ['lemon juice', 'soap', 'baking soda', 'water'], 'lemon juice'),
 M('Indicators show whether a substance is…', ['acidic or alkaline', 'hot or cold', 'heavy or light', 'solid or gas'], 'acidic or alkaline'),
 C('Sort the changes.', {'Reversible': ['melting chocolate', 'dissolving salt', 'boiling water'], 'Irreversible': ['baking a cake', 'rusting', 'burning paper']}), TF('Burning needs fuel, heat and oxygen.', True),
]
P = [
 M('Speed is calculated by…', ['distance ÷ time', 'time ÷ distance', 'distance × time', 'mass ÷ volume'], 'distance ÷ time'), N('A car travels 120 km in 2 hours. What is its average speed in km/h?', 60, unit='km/h'),
 M('Air resistance acts…', ['against the direction of motion', 'in the direction of motion', 'only upwards', 'only on stationary objects'], 'against the direction of motion'),
 M('Why does a parachute slow a fall?', ['it increases air resistance', 'it reduces gravity', 'it adds weight', 'it pushes the ground'], 'it increases air resistance'),
 M('Balanced forces on a moving object make it…', ['keep moving at the same speed', 'speed up', 'stop instantly', 'change shape always'], 'keep moving at the same speed'),
 M('In a circuit diagram, this describes a cell:', ['a long and a short parallel line', 'a circle with a cross', 'a broken line', 'a zigzag'], 'a long and a short parallel line'),
 M('In a series circuit, if one bulb breaks…', ['all bulbs go out', 'the others get brighter', 'nothing changes', 'the cell recharges'], 'all bulbs go out'),
 M('Upthrust is the force that…', ['pushes up on objects in water', 'pulls objects down', 'slows cars on roads', 'attracts metals'], 'pushes up on objects in water'),
 M('Weight is measured in…', ['newtons', 'kilograms', 'litres', 'metres'], 'newtons'), TF('Mass and weight are the same thing.', False, 'Mass is the amount of matter (kg); weight is the pull of gravity (N).'),
]
ES = [
 M('Which is a renewable energy source?', ['solar', 'coal', 'oil', 'natural gas'], 'solar'), M('Burning fossil fuels releases…', ['carbon dioxide', 'only oxygen', 'water only', 'nothing'], 'carbon dioxide'),
 M('Which gas is linked to climate change?', ['carbon dioxide', 'helium', 'neon', 'argon'], 'carbon dioxide'), M('Which is a way to reduce climate change?', ['use public transport', 'burn more coal', 'cut down forests', 'leave lights on'], 'use public transport'),
 M('Tectonic plates move a few centimetres each…', ['year', 'second', 'minute', 'century only'], 'year'), M('Which planet is the largest in our Solar System?', ['Jupiter', 'Saturn', 'Earth', 'Neptune'], 'Jupiter'),
 C('Sort the energy sources.', {'Renewable': ['wind', 'solar', 'hydroelectric'], 'Non-renewable': ['coal', 'oil', 'natural gas']}),
]
W = [
 M('Why do scientists repeat measurements and calculate a mean?', ['to reduce the effect of errors', 'to make the work longer', 'to change the answer', 'to avoid drawing graphs'], 'to reduce the effect of errors'),
 M('A trend on a line graph that rises steadily shows…', ['as one variable increases, so does the other', 'no relationship', 'an error', 'a fair test'], 'as one variable increases, so does the other'),
 M('Which is a hazard when heating water?', ['scalding', 'magnetism', 'sound', 'light reflection'], 'scalding'),
 E('A student finds that bigger parachutes fall more slowly. Write a conclusion and one way to improve the investigation.', 'The larger the parachute area, the greater the air resistance and the slower it falls. Improve by repeating each drop three times and using the same mass and drop height.', 4),
]
build(6, 'science', 'sc6', [('bio', 'Cells, microorganisms and body systems', B), ('chem', 'Chemical reactions', Ch), ('phys', 'Forces, motion and circuits', P), ('earth', 'Earth, energy and space', ES), ('tws', 'Working scientifically', W)],
 [('ex1', 'Stage 6 Checkpoint-style Practice', 45, [M('Found only in plant cells?', ['cell wall', 'nucleus', 'membrane', 'cytoplasm'], 'cell wall'), M('Irreversible change?', ['cooking an egg', 'melting butter', 'freezing water', 'dissolving salt'], 'cooking an egg'), N('A runner covers 400 m in 80 s. Speed in m/s?', 5, unit='m/s'), M('Renewable source?', ['wind', 'coal', 'oil', 'gas'], 'wind'), M('Used to make bread rise?', ['yeast', 'virus', 'salt', 'sugar only'], 'yeast'), M('Weight is measured in…', ['newtons', 'kilograms', 'grams', 'litres'], 'newtons'), TF('A decomposer breaks down dead material.', True), E('Explain why a feather falls more slowly than a coin.', 'The feather has a large surface area compared with its weight, so air resistance slows it much more than the coin.', 3)])])
