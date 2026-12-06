import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from qlib import *
B = [
 M('What does a seed need to start growing (germinate)?', ['water and warmth', 'darkness only', 'salt', 'sugar'], 'water and warmth'), O('Put the plant life cycle in order.', ['seed', 'seedling', 'adult plant', 'flower']),
 M('Where do fish live?', ['in water', 'in trees', 'in deserts', 'underground only'], 'in water'), M('A habitat is…', ['the place where an animal or plant lives', 'a kind of food', 'a type of weather', 'a baby animal'], 'the place where an animal or plant lives'),
 M('Which animal is suited to a cold habitat?', ['polar bear', 'camel', 'parrot', 'lizard'], 'polar bear'), M('Why do camels have wide feet?', ['to walk on sand', 'to swim', 'to climb trees', 'to dig holes'], 'to walk on sand'),
 M('What do we call animals that eat only plants?', ['herbivores', 'carnivores', 'omnivores', 'producers'], 'herbivores'), M('A lion eats meat. It is a…', ['carnivore', 'herbivore', 'plant', 'producer'], 'carnivore'),
 MT('Match the young to the adult.', [['puppy', 'dog'], ['calf', 'cow'], ['chick', 'hen'], ['caterpillar', 'butterfly']]), M('Which helps keep our bodies healthy?', ['exercise', 'staying up all night', 'only eating sweets', 'never washing'], 'exercise'),
 TF('Our heart pumps blood around our body.', True), M('Which part of the body protects the brain?', ['skull', 'ribs', 'knee', 'elbow'], 'skull'),
 C('Sort the animals.', {'Herbivore': ['rabbit', 'cow', 'giraffe'], 'Carnivore': ['shark', 'lion', 'eagle']}),
]
Ch = [
 M('Which material is waterproof?', ['plastic', 'paper', 'cotton', 'card'], 'plastic'), M('Which material is magnetic?', ['iron', 'wood', 'plastic', 'glass'], 'iron'),
 M('Which material can be squashed?', ['sponge', 'stone', 'glass', 'steel'], 'sponge'), M('Which object is made from a natural material?', ['wooden table', 'plastic bottle', 'nylon bag', 'glass jar'], 'wooden table'),
 M('Which change can be reversed?', ['melting chocolate', 'baking a cake', 'burning paper', 'cooking an egg'], 'melting chocolate'), M('What happens to chocolate when it is heated?', ['it melts', 'it freezes', 'it becomes metal', 'it disappears'], 'it melts'),
 M('Why are saucepans made of metal?', ['metal lets heat through and does not melt easily', 'metal is soft', 'metal is see-through', 'metal is light like paper'], 'metal lets heat through and does not melt easily'),
 C('Sort the materials.', {'Natural': ['wool', 'cotton', 'stone'], 'Made by people': ['plastic', 'glass', 'nylon']}), TF('Bending a straw changes its shape.', True),
]
P = [
 M('What makes a toy car speed up?', ['a bigger push', 'no push', 'painting it', 'making it colder'], 'a bigger push'), M('What happens to a moving ball when it hits a wall?', ['it changes direction', 'it disappears', 'it gets heavier', 'it melts'], 'it changes direction'),
 M('A ball rolls further on…', ['a smooth floor', 'thick carpet', 'grass', 'sand'], 'a smooth floor'), M('Which object will a magnet pick up?', ['a paper clip', 'a rubber', 'a pencil', 'a leaf'], 'a paper clip'),
 M('Electricity can be dangerous. Which is safe?', ['using a battery torch', 'putting fingers in a socket', 'touching wires with wet hands', 'pulling a plug by the cable'], 'using a battery torch'),
 M('Which uses electricity?', ['a television', 'a book', 'a ball', 'a spoon'], 'a television'), M('A shadow forms when…', ['an object blocks light', 'light passes through glass', 'it is dark everywhere', 'water is spilled'], 'an object blocks light'),
 M('Sounds are made when objects…', ['vibrate', 'freeze', 'melt', 'shine'], 'vibrate'), TF('Magnets can attract some metals.', True),
]
ES = [
 M('Which is a natural source of water?', ['a river', 'a tap', 'a bottle', 'a bath'], 'a river'), M('Soil is made from broken rock and…', ['rotted plants and animals', 'plastic', 'glass', 'metal'], 'rotted plants and animals'),
 M('The Earth turns once every…', ['day', 'year', 'week', 'hour'], 'day'), M('When it is day where you live, the other side of the Earth has…', ['night', 'day', 'noon', 'sunset everywhere'], 'night'),
 O('Put the seasons in order starting from spring.', ['spring', 'summer', 'autumn', 'winter']), M('Which weather tool shows the temperature?', ['thermometer', 'ruler', 'clock', 'scale'], 'thermometer'),
]
W = [
 M('In a fair test we change…', ['only one thing', 'everything', 'nothing', 'two things at once'], 'only one thing'), M('Which tool measures time?', ['stopwatch', 'ruler', 'thermometer', 'jug'], 'stopwatch'),
 M('A prediction is…', ['what you think will happen', 'what happened', 'a measurement', 'a drawing'], 'what you think will happen'),
 E('You want to know which ball rolls furthest. Describe one thing you would keep the same.', 'Keep the same ramp height (or same push / same floor) for every ball.', 2),
]
build(2, 'science', 'sc2', [('bio', 'Plants, animals and habitats', B), ('chem', 'Materials and changes', Ch), ('phys', 'Forces, magnets, electricity, light and sound', P), ('earth', 'Earth and the seasons', ES), ('tws', 'Working scientifically', W)],
 [('ex1', 'Stage 2 Practice Test', 30, [M('A herbivore eats…', ['plants', 'meat', 'both', 'rocks'], 'plants'), M('Which is magnetic?', ['iron nail', 'wooden spoon', 'plastic cup', 'paper'], 'iron nail'), M('Reversible change?', ['freezing water', 'burning wood', 'baking bread', 'frying an egg'], 'freezing water'), M('Shadows form when…', ['light is blocked', 'light is bright', 'it rains', 'it is windy'], 'light is blocked'), M('The Earth spins once a…', ['day', 'year', 'month', 'week'], 'day'), M('In a fair test we change…', ['one thing', 'two things', 'all things', 'nothing'], 'one thing'), TF('Sounds are made by vibrations.', True), E('Explain why polar bears have thick fur.', 'Thick fur keeps them warm in their cold habitat.', 2)])])
