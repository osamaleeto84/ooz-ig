import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from qlib import *
B = [
 M('Which organ pumps blood?', ['heart', 'lungs', 'stomach', 'brain'], 'heart'), M('Which organ controls the body?', ['brain', 'liver', 'kidney', 'skin'], 'brain'),
 M('Where does digestion of food mostly happen?', ['stomach and intestines', 'lungs', 'heart', 'bones'], 'stomach and intestines'), M('The lungs help us to…', ['breathe', 'digest', 'think', 'move'], 'breathe'),
 MT('Match the organ to its job.', [['heart', 'pumps blood'], ['lungs', 'take in oxygen'], ['stomach', 'breaks down food'], ['brain', 'controls the body']]),
 M('Which teeth cut food?', ['incisors', 'molars', 'canines', 'wisdom teeth only'], 'incisors'), M('Which teeth grind food?', ['molars', 'incisors', 'canines', 'milk teeth only'], 'molars'),
 M('A drug that is a medicine…', ['can help us when used correctly', 'is always safe in any amount', 'is the same as food', 'is never needed'], 'can help us when used correctly'),
 M('A key is used to…', ['identify living things', 'open a habitat', 'measure force', 'make food'], 'identify living things'),
 M('Which question could split a spider from an ant in a key?', ['Does it have 8 legs?', 'Is it alive?', 'Does it eat?', 'Is it small?'], 'Does it have 8 legs?'),
 C('Sort the animals.', {'Insects (6 legs)': ['ant', 'beetle', 'bee'], 'Arachnids (8 legs)': ['spider', 'scorpion', 'tick']}),
 TF('Smoking damages the lungs.', True), M('What could harm a habitat?', ['pollution', 'planting trees', 'cleaning rivers', 'nature reserves'], 'pollution'),
]
Ch = [
 M('Melting is when…', ['a solid turns to a liquid', 'a liquid turns to a gas', 'a gas turns to a liquid', 'a liquid turns to a solid'], 'a solid turns to a liquid'),
 M('Condensation is when…', ['a gas turns to a liquid', 'a solid melts', 'a liquid freezes', 'a solid burns'], 'a gas turns to a liquid'),
 M('Water boils at…', ['100 °C', '0 °C', '50 °C', '37 °C'], '100 °C'), M('Water freezes at…', ['0 °C', '100 °C', '10 °C', '−50 °C'], '0 °C'),
 M('Evaporation happens faster when it is…', ['warm and windy', 'cold and still', 'dark', 'raining'], 'warm and windy'), O('Order the water cycle.', ['evaporation', 'condensation', 'precipitation', 'collection']),
 M('Water droplets on a cold window come from…', ['condensation', 'evaporation', 'melting', 'freezing'], 'condensation'), TF('When ice melts its mass stays the same.', True),
 C('Sort the changes.', {'Heating causes': ['melting', 'evaporation', 'boiling'], 'Cooling causes': ['freezing', 'condensation', 'solidifying']}),
]
P = [
 M('A complete circuit needs…', ['a cell, wires and a component in a closed loop', 'only a bulb', 'a broken wire', 'only a switch'], 'a cell, wires and a component in a closed loop'),
 M('Which material is an electrical conductor?', ['copper', 'plastic', 'rubber', 'wood'], 'copper'), M('Which is an insulator?', ['plastic', 'iron', 'copper', 'aluminium'], 'plastic'),
 M('What does a switch do?', ['opens or closes a circuit', 'makes electricity', 'stores light', 'measures current'], 'opens or closes a circuit'),
 M('Adding more cells to a circuit makes a bulb…', ['brighter', 'dimmer', 'go out', 'change colour'], 'brighter'),
 M('Sound travels to our ears through…', ['vibrations in the air', 'light', 'magnets', 'electricity'], 'vibrations in the air'), M('A tighter or shorter guitar string makes a…', ['higher pitch', 'lower pitch', 'quieter sound only', 'no sound'], 'higher pitch'),
 M('Sound cannot travel through…', ['a vacuum (space)', 'water', 'air', 'wood'], 'a vacuum (space)'), M('Volume is how…', ['loud or quiet a sound is', 'high or low a sound is', 'fast light moves', 'heavy an object is'], 'loud or quiet a sound is'),
 TF('Plastic covers wires to keep us safe.', True),
]
ES = [
 M('The Earth is made of a crust, a mantle and a…', ['core', 'cloud', 'shell', 'moon'], 'core'), M('Volcanoes erupt…', ['molten rock (magma)', 'water only', 'sand only', 'ice'], 'molten rock (magma)'),
 M('Earthquakes happen when…', ['plates in the crust move', 'it rains heavily', 'the Moon is full', 'the wind blows'], 'plates in the crust move'),
 M('Which layer of the Earth do we live on?', ['crust', 'mantle', 'outer core', 'inner core'], 'crust'), TF('The Earth’s core is very hot.', True),
]
W = [
 M('Which is a variable you measure (dependent)?', ['time for ice to melt', 'type of container you choose', 'the room you work in', 'your name'], 'time for ice to melt'),
 M('A bar chart is best when the thing you change is…', ['in categories (e.g. materials)', 'continuous (e.g. time)', 'a sentence', 'a photo'], 'in categories (e.g. materials)'),
 M('An anomalous result is…', ['one that does not fit the pattern', 'the best result', 'the first result', 'a prediction'], 'one that does not fit the pattern'),
 E('Explain how you would find out which material is the best electrical conductor.', 'Put each material in the gap of a simple circuit, keep everything else the same and see if (or how brightly) the bulb lights.', 3),
]
build(4, 'science', 'sc4', [('bio', 'Human body and classification', B), ('chem', 'Changes of state and the water cycle', Ch), ('phys', 'Electricity and sound', P), ('earth', 'Structure of the Earth', ES), ('tws', 'Working scientifically', W)],
 [('ex1', 'Stage 4 Practice Test', 40, [M('Which organ takes in oxygen?', ['lungs', 'heart', 'brain', 'stomach'], 'lungs'), M('Condensation is…', ['gas to liquid', 'liquid to gas', 'solid to liquid', 'liquid to solid'], 'gas to liquid'), M('Conductor?', ['steel', 'plastic', 'glass', 'rubber'], 'steel'), M('Water boils at…', ['100 °C', '0 °C', '37 °C', '212 °C'], '100 °C'), M('Shorter string gives a…', ['higher pitch', 'lower pitch', 'louder sound only', 'no sound'], 'higher pitch'), M('Earthquakes are caused by…', ['moving plates', 'rain', 'the Sun', 'wind'], 'moving plates'), TF('Sound travels through space.', False, 'Space is a vacuum, so sound cannot travel.'), E('Explain why puddles disappear on a sunny day.', 'The water evaporates: heat from the Sun turns the liquid water into water vapour.', 2)])])
