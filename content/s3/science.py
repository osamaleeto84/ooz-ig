import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from qlib import *
B = [
 MT('Match the plant part to its job.', [['roots', 'take in water and hold the plant'], ['stem', 'carries water and holds the plant up'], ['leaves', 'make food using light'], ['flower', 'makes seeds']]),
 M('What happens to a plant kept in the dark?', ['it becomes pale and weak', 'it grows faster', 'it turns blue', 'nothing'], 'it becomes pale and weak'),
 M('Which group has a backbone?', ['vertebrates', 'invertebrates', 'insects', 'worms'], 'vertebrates'), M('Which is an invertebrate?', ['spider', 'dog', 'eagle', 'shark'], 'spider'),
 C('Sort the animals.', {'Mammal': ['whale', 'bat', 'human'], 'Bird': ['penguin', 'owl', 'ostrich'], 'Reptile': ['snake', 'crocodile', 'tortoise']}),
 M('Which group of animals has scales and lays eggs on land?', ['reptiles', 'mammals', 'amphibians', 'birds'], 'reptiles'), M('A skeleton helps to…', ['support and protect the body', 'digest food', 'see', 'breathe only'], 'support and protect the body'),
 M('Muscles help us to…', ['move', 'see', 'taste', 'hear'], 'move'), M('Which food gives us the most energy quickly?', ['bread (carbohydrate)', 'water', 'salt', 'vitamins only'], 'bread (carbohydrate)'),
 M('Protein helps the body to…', ['grow and repair', 'stay cold', 'see in the dark', 'sleep'], 'grow and repair'), TF('Humans have an internal skeleton.', True),
 M('A food chain always starts with…', ['a plant (producer)', 'a lion', 'a human', 'a bird'], 'a plant (producer)'), O('Put the food chain in order.', ['grass', 'grasshopper', 'frog', 'snake']),
]
Ch = [
 M('Which is a solid?', ['ice', 'water', 'steam', 'air'], 'ice'), M('Which is a liquid?', ['milk', 'stone', 'wood', 'oxygen'], 'milk'), M('Which is a gas?', ['steam', 'sand', 'juice', 'butter'], 'steam'),
 M('A liquid takes the shape of…', ['its container', 'a cube always', 'nothing', 'a ball'], 'its container'), M('Sand pours like a liquid but is a…', ['solid', 'gas', 'liquid', 'vapour'], 'solid'),
 M('Which property makes rubber good for tyres?', ['it is flexible and grips', 'it is see-through', 'it is magnetic', 'it dissolves'], 'it is flexible and grips'),
 C('Sort by state.', {'Solid': ['rock', 'wood', 'coin'], 'Liquid': ['oil', 'water', 'vinegar'], 'Gas': ['air', 'steam', 'oxygen']}), TF('Gases spread out to fill any space.', True),
]
P = [
 M('Which force pulls objects towards the Earth?', ['gravity', 'friction', 'magnetism', 'push'], 'gravity'), M('Friction is a force that…', ['slows moving objects', 'speeds everything up', 'makes light', 'makes sound'], 'slows moving objects'),
 M('Which surface has the most friction?', ['sandpaper', 'ice', 'glass', 'polished floor'], 'sandpaper'), M('Forces are measured in…', ['newtons', 'metres', 'litres', 'degrees'], 'newtons'),
 M('What is used to measure force?', ['forcemeter', 'thermometer', 'ruler', 'clock'], 'forcemeter'), M('Light travels in…', ['straight lines', 'circles', 'zigzags only', 'curves only'], 'straight lines'),
 M('We see objects because light…', ['reflects off them into our eyes', 'comes out of our eyes', 'stops moving', 'is a sound'], 'reflects off them into our eyes'),
 M('Which material makes the darkest shadow?', ['wood (opaque)', 'clear glass', 'tissue paper', 'cling film'], 'wood (opaque)'), TF('Magnets have a north pole and a south pole.', True),
 M('Two north poles of magnets will…', ['repel (push apart)', 'attract', 'melt', 'stick forever'], 'repel (push apart)'),
]
ES = [
 M('The Sun appears to move across the sky because…', ['the Earth spins', 'the Sun orbits the Earth daily', 'clouds push it', 'the Moon pulls it'], 'the Earth spins'),
 M('The Sun rises in the…', ['east', 'west', 'north', 'south'], 'east'), M('Shadows are shortest at…', ['midday', 'sunrise', 'sunset', 'midnight'], 'midday'),
 M('Which type of rock is formed from cooled lava?', ['igneous', 'sedimentary', 'metamorphic', 'plastic'], 'igneous'), M('Fossils are usually found in…', ['sedimentary rock', 'igneous rock', 'lava', 'glass'], 'sedimentary rock'),
 M('Which soil drains water fastest?', ['sandy soil', 'clay soil', 'all the same', 'none'], 'sandy soil'),
]
W = [
 M('A conclusion is…', ['what you found out', 'your equipment list', 'a guess before you start', 'a drawing'], 'what you found out'), M('Repeating a test helps to…', ['make results more reliable', 'waste time', 'change the results', 'make it unfair'], 'make results more reliable'),
 M('Which is the best way to show how a plant’s height changes over time?', ['line graph', 'pie chart', 'a poem', 'a list of names'], 'line graph'),
 E('Plan a fair test to find which surface lets a toy car travel furthest.', 'Use the same car and same ramp height; change only the surface; measure distance with a ruler; repeat each test.', 3),
]
build(3, 'science', 'sc3', [('bio', 'Plants, animals and humans', B), ('chem', 'States of matter and materials', Ch), ('phys', 'Forces, magnets and light', P), ('earth', 'Earth, Sun and rocks', ES), ('tws', 'Working scientifically', W)],
 [('ex1', 'Stage 3 Practice Test', 35, [M('Which has a backbone?', ['frog', 'spider', 'worm', 'snail'], 'frog'), M('Steam is a…', ['gas', 'liquid', 'solid', 'metal'], 'gas'), M('Force that slows objects?', ['friction', 'gravity', 'light', 'sound'], 'friction'), M('Sun rises in the…', ['east', 'west', 'north', 'south'], 'east'), M('Food chains start with…', ['a producer', 'a predator', 'a human', 'a fungus'], 'a producer'), M('Forces are measured in…', ['newtons', 'grams', 'metres', 'seconds'], 'newtons'), TF('Light travels in straight lines.', True), E('Explain why shadows change during the day.', 'The Sun’s position in the sky changes as the Earth spins, so light hits objects at different angles.', 2)])])
