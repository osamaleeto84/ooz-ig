import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from qlib import *
B = [
 M('Plants make their own food by…', ['photosynthesis', 'digestion', 'evaporation', 'pollination'], 'photosynthesis'), M('Plants take in which gas for photosynthesis?', ['carbon dioxide', 'oxygen', 'nitrogen', 'hydrogen'], 'carbon dioxide'),
 M('Pollination is when pollen moves…', ['to the stigma', 'to the roots', 'into the soil', 'into the leaf'], 'to the stigma'), M('Which carries pollen between flowers?', ['insects such as bees', 'rocks', 'roots', 'stones'], 'insects such as bees'),
 MT('Match the flower part to its job.', [['petal', 'attracts insects'], ['stamen', 'makes pollen'], ['stigma', 'catches pollen'], ['ovary', 'contains ovules that become seeds']]),
 M('Which is a way seeds are dispersed?', ['by wind', 'by magnets', 'by electricity', 'by sound'], 'by wind'), O('Order the flowering-plant life cycle.', ['germination', 'growth', 'pollination', 'fertilisation', 'seed dispersal']),
 M('Which part of a plant is the male part?', ['stamen', 'stigma', 'ovary', 'sepal'], 'stamen'), TF('Fruits often contain seeds.', True),
 M('Burrs that stick to fur are dispersed by…', ['animals', 'water', 'wind', 'explosion'], 'animals'),
]
Ch = [
 M('Salt in water is an example of…', ['dissolving', 'melting', 'freezing', 'burning'], 'dissolving'), M('A substance that dissolves is…', ['soluble', 'insoluble', 'opaque', 'magnetic'], 'soluble'),
 M('Which is insoluble in water?', ['sand', 'sugar', 'salt', 'coffee powder'], 'sand'), M('How can you separate sand from water?', ['filtering', 'dissolving', 'magnets', 'freezing only'], 'filtering'),
 M('How can you get salt back from salty water?', ['evaporate the water', 'filter it', 'use a magnet', 'shake it'], 'evaporate the water'),
 M('How can you separate iron filings from sand?', ['magnet', 'sieve', 'filter paper', 'evaporation'], 'magnet'), M('Sugar dissolves faster in…', ['hot water while stirring', 'cold water left still', 'oil', 'ice'], 'hot water while stirring'),
 M('A solution is…', ['a solute dissolved in a solvent', 'a solid only', 'a gas only', 'an insoluble mixture'], 'a solute dissolved in a solvent'),
 C('Sort the substances.', {'Soluble in water': ['salt', 'sugar', 'instant coffee'], 'Insoluble in water': ['sand', 'chalk', 'pebbles']}), TF('Dissolving is a reversible change.', True),
]
P = [
 M('A ray of light hitting a mirror is…', ['reflected', 'absorbed completely', 'turned into sound', 'stopped forever'], 'reflected'),
 M('The angle of incidence equals the angle of…', ['reflection', 'refraction', 'gravity', 'friction'], 'reflection'), M('Light bending as it passes from air into water is…', ['refraction', 'reflection', 'evaporation', 'vibration'], 'refraction'),
 M('A straw in water looks bent because of…', ['refraction', 'reflection', 'magnetism', 'shadows'], 'refraction'), M('White light can be split into colours by a…', ['prism', 'mirror', 'magnet', 'ruler'], 'prism'),
 M('Which colour of the rainbow comes first?', ['red', 'violet', 'green', 'blue'], 'red'), M('Which surface reflects light best?', ['a shiny mirror', 'black cloth', 'wood', 'carpet'], 'a shiny mirror'),
 TF('A periscope uses mirrors to let you see over objects.', True),
]
ES = [
 M('How long does the Earth take to orbit the Sun?', ['about 365 days', '24 hours', '28 days', '7 days'], 'about 365 days'), M('How long does the Moon take to orbit the Earth?', ['about 28 days', '1 day', '365 days', '1 hour'], 'about 28 days'),
 M('Day and night are caused by…', ['the Earth spinning on its axis', 'the Sun moving round the Earth', 'clouds', 'the Moon blocking the Sun'], 'the Earth spinning on its axis'),
 M('Seasons happen because…', ['the Earth’s axis is tilted', 'the Earth gets closer to the Moon', 'the Sun switches off', 'clouds block the Sun'], 'the Earth’s axis is tilted'),
 M('Which planet is closest to the Sun?', ['Mercury', 'Venus', 'Earth', 'Mars'], 'Mercury'), O('Order the planets from the Sun.', ['Mercury', 'Venus', 'Earth', 'Mars']),
 M('The Moon shines because…', ['it reflects sunlight', 'it makes its own light', 'it is on fire', 'it is made of lamps'], 'it reflects sunlight'),
]
W = [
 M('A hypothesis is…', ['a testable idea that explains something', 'a final answer', 'a table', 'a type of graph'], 'a testable idea that explains something'),
 M('Which variable is kept the same in a fair test?', ['control variable', 'independent variable', 'dependent variable', 'random variable'], 'control variable'),
 M('Which graph suits continuous data such as temperature over time?', ['line graph', 'bar chart', 'pictogram', 'tally only'], 'line graph'),
 E('Plan an investigation into whether water temperature affects how fast sugar dissolves.', 'Change water temperature; keep the volume of water, amount of sugar and stirring the same; time how long sugar takes to dissolve; repeat and compare.', 4),
]
build(5, 'science', 'sc5', [('bio', 'Plants: photosynthesis and reproduction', B), ('chem', 'Dissolving and separating', Ch), ('phys', 'Light: reflection and refraction', P), ('earth', 'Earth, Moon and the Solar System', ES), ('tws', 'Working scientifically', W)],
 [('ex1', 'Stage 5 Practice Test', 45, [M('Plants make food by…', ['photosynthesis', 'respiration only', 'digestion', 'dissolving'], 'photosynthesis'), M('Separate salt from salty water by…', ['evaporation', 'filtering', 'magnet', 'sieving'], 'evaporation'), M('Bent straw in water is due to…', ['refraction', 'reflection', 'absorption', 'shadow'], 'refraction'), M('Earth orbits the Sun in about…', ['365 days', '28 days', '24 hours', '7 days'], '365 days'), M('Sand in water is…', ['insoluble', 'soluble', 'a solution', 'a gas'], 'insoluble'), M('Male part of a flower?', ['stamen', 'stigma', 'ovary', 'petal'], 'stamen'), TF('The Moon makes its own light.', False, 'It reflects sunlight.'), E('Explain why we have day and night.', 'The Earth spins on its axis once every 24 hours; the side facing the Sun has day and the side facing away has night.', 2)])])
