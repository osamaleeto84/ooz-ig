"""Exam papers in the style of Cambridge Primary Checkpoint (Stage 6) and Progression Tests (Stages 3-5).
Questions are original; papers mix every unit like the real tests and add structured multi-part items."""
import random
from qlib import *

CP = {  # structured, multi-mark items in Checkpoint style (original)
 'maths': [
  E('(a) Write 3/8 as a decimal.  (b) Explain how you worked it out.', '(a) 0.375  (b) 3 ÷ 8 = 0.375, or 1/8 = 0.125 and 3 × 0.125 = 0.375.', 2),
  E('A rectangle has an area of 48 cm². Its length is 3 times its width. Find the length and the width. Show your working.', 'width × 3width = 48, so width² = 16, width = 4 cm, length = 12 cm.', 2),
  E('Hassan says, “When you multiply two numbers the answer is always bigger than both numbers.” Give an example to show he is wrong.', 'Any example with a number less than 1, e.g. 8 × 0.5 = 4, which is smaller than 8.', 1),
  E('The mean of four numbers is 9. Three of the numbers are 7, 12 and 5. Find the fourth number. Show your working.', '4 × 9 = 36; 36 − (7 + 12 + 5) = 12.', 2),
  E('A shop sells pens in packs of 6 for $4.20 and packs of 10 for $6.50. Which pack is better value? Show how you decide.', '6 pack: 4.20 ÷ 6 = $0.70 each. 10 pack: 6.50 ÷ 10 = $0.65 each, so the pack of 10 is better value.', 2),
  E('Explain why 1 is not a prime number.', 'A prime number has exactly two factors; 1 has only one factor (itself).', 1),
  E('Write a number between 2.3 and 2.4 that has three decimal places. Explain why your number is between them.', 'e.g. 2.354, because 2.300 < 2.354 < 2.400.', 1),
  E('The angles of a triangle are x, 2x and 3x. Find the size of each angle.', '6x = 180, so x = 30: the angles are 30°, 60° and 90°.', 2),
  E('A bag holds red and blue counters in the ratio 2 : 5. There are 35 counters. How many red counters must be added so that the ratio becomes 1 : 1?', 'Red 10, blue 25, so 15 red counters must be added.', 2),
  E('Point A is (−3, 2). It is reflected in the y-axis to point B, then translated 4 down to point C. Give the coordinates of B and C.', 'B (3, 2), C (3, −2).', 2),
  E('Lina thinks 0.45 is greater than 0.5 because 45 is greater than 5. Explain her mistake.', '0.5 = 0.50, which is 50 hundredths; 45 hundredths is less than 50 hundredths.', 1),
  E('Use the digits 3, 5, 7 and 8 once each to make the largest possible product of a 2-digit number and a 2-digit number. Show your answer.', '83 × 75 = 6,225 (the largest product).', 2),
 ],
 'science': [
  E('A student puts a plant on a sunny windowsill and an identical plant in a dark cupboard. (a) Predict what will happen after two weeks. (b) Explain your prediction.', '(a) The plant in the dark will be pale and weak; the other healthy. (b) Plants need light to make food by photosynthesis.', 2),
  E('Explain why a metal spoon in hot soup feels hot but a wooden spoon does not.', 'Metal is a good thermal conductor so heat travels to your hand; wood is a thermal insulator.', 2),
  E('Describe how you could get dry salt back from a mixture of salt, sand and water.', 'Filter to remove the sand, then evaporate the water from the salty solution (heat or leave in a warm place) so salt crystals remain.', 3),
  E('Rafi drops a ball from different heights and measures how high it bounces. Name (a) the independent variable, (b) the dependent variable and (c) one control variable.', '(a) drop height (b) bounce height (c) same ball / same surface.', 3),
  E('Explain why the Moon appears to change shape during a month.', 'The Moon orbits the Earth, so we see different amounts of its sunlit half.', 2),
  E('A circuit has one cell and two bulbs in series. A second cell is added. What happens to the bulbs? Explain why.', 'They get brighter because the extra cell pushes more current through the circuit.', 2),
  E('Give two ways a cactus is adapted to living in a desert.', 'Spines instead of leaves to reduce water loss; thick stem that stores water; long or wide roots.', 2),
  E('Explain why washing hands helps stop the spread of disease.', 'It removes microorganisms (germs) that could enter the body or pass to other people.', 2),
  E('A car travels 150 km in 3 hours. Calculate its average speed. Show your working and give the unit.', '150 ÷ 3 = 50 km/h.', 2),
  E('Explain why burning wood is an irreversible change.', 'New substances (ash, smoke, gases) are made and cannot be turned back into wood.', 2),
  E('Describe the water cycle using the words evaporation, condensation and precipitation.', 'Sun heats water so it evaporates; vapour cools and condenses into clouds; water falls as precipitation (rain) and collects again.', 3),
  E('Suggest why repeating a measurement three times makes results more reliable.', 'It helps spot anomalous results and an average reduces the effect of random errors.', 1),
 ],
 'english': [
  E('Rewrite this sentence in the passive voice: “The storm damaged the old bridge.”', 'The old bridge was damaged by the storm.', 1),
  E('Explain the effect of the phrase “the city held its breath” in a story about a football final.', 'Personification shows the whole city was tense and silent, waiting to see the result.', 2),
  E('Combine these sentences using a subordinating conjunction: “The path was icy. We walked carefully.”', 'Because the path was icy, we walked carefully.', 1),
  E('Write two sentences persuading pupils to join a reading club. Use one rhetorical question.', 'Why not discover a new world every week? Join the reading club on Thursdays and share great stories with friends.', 2),
  E('Punctuate correctly: where are you going asked mum', '“Where are you going?” asked Mum.', 2),
  E('Explain why a writer might use a one-word paragraph, such as “Silence.”', 'It stops the reader, emphasises the moment and builds tension or drama.', 2),
  E('Give one similarity and one difference between a diary entry and a newspaper report.', 'Both describe events; a diary is personal, first person and informal, while a report is third person and formal.', 2),
  E('Change this informal sentence into formal English: “Hey, we can’t make it to the meeting, sorry!”', 'Unfortunately, we are unable to attend the meeting. Please accept our apologies.', 2),
  E('Write a sentence that uses a semicolon correctly.', 'The rain fell all night; by morning the river had burst its banks.', 1),
  E('Explain the difference in meaning between “The girl’s books” and “The girls’ books”.', 'The first means books belonging to one girl; the second means books belonging to more than one girl.', 2),
  E('Describe a deserted beach in two sentences using one simile and one example of alliteration.', 'Waves whispered wearily against the shore. The empty sand stretched out like a forgotten page.', 2),
  E('A writer describes a character as “gripping the letter as if it might fly away”. What does this suggest about the character?', 'The character is anxious or desperate not to lose the letter; it is very important to them.', 2),
 ],
}

def igcse(subject, qs, r):
    units = {}
    for q in qs: units.setdefault(q['unit'], []).append(q)
    out = []
    for tier, size, mins, n in (('core', 30, 60, 3), ('ext', 40, 90, 3)):
        used = set()
        for s in range(n):
            picks = []
            per = max(2, size // len(units))
            for uid, items in units.items():
                pool = [q for q in items if (tier == 'ext' or q.get('tier') != 'ext') and q['id'] not in used] or [q for q in items if tier == 'ext' or q.get('tier') != 'ext']
                for q in r.sample(pool, min(per, len(pool))): picks.append(q); used.add(q['id'])
            r.shuffle(picks); picks = picks[:size]
            eq = [{k: v for k, v in q.items() if k not in ('id', 'unit')} for q in picks]
            title = f'{"Core" if tier == "core" else "Extended"} practice paper – Set {s + 1}'
            out.append((f'{tier}{s + 1}', title, mins, eq, {'tier': tier} if tier == 'ext' else {}))
    return out

def alevel(subject, stage, qs, r):
    """AS (stage 11) and A2 (stage 12): three sets of two balanced practice papers."""
    units = {}
    for q in qs: units.setdefault(q['unit'], []).append(q)
    lvl = 'AS' if stage == 11 else 'A Level'
    out, used = [], set()
    for s in range(3):
        for p in range(2):
            picks = []
            per = max(2, 30 // len(units))
            for uid, items in units.items():
                pool = [q for q in items if q['id'] not in used] or items
                for q in r.sample(pool, min(per, len(pool))): picks.append(q); used.add(q['id'])
            r.shuffle(picks); picks = picks[:30]
            eq = [{k: v for k, v in q.items() if k not in ('id', 'unit')} for q in picks]
            out.append((f'p{s + 1}{p + 1}', f'{lvl} practice paper {p + 1} – Set {s + 1}', 75, eq))
    return out

def papers(subject, stage, qs):
    """Return extra exams built from the bank: several balanced practice papers."""
    r = random.Random(stage * 31 + len(subject))
    if stage == 10: return igcse(subject, qs, r)
    if stage >= 11: return alevel(subject, stage, qs, r)
    units = {}
    for q in qs: units.setdefault(q['unit'], []).append(q)
    CHECKPOINT = {'maths', 'english', 'science', 'esl'}
    if stage in (6, 9) and subject in CHECKPOINT: n_sets, size, mins, label = 4, 36, 45, 'Checkpoint-style'
    elif stage in (6, 9): n_sets, size, mins, label = 3, 30, 40, ('End-of-Primary Practice' if stage == 6 else 'End-of-Lower-Secondary Practice')
    elif stage >= 3: n_sets, size, mins, label = 3, 30, 45, ('Progression Test-style' if subject in CHECKPOINT else 'Practice')
    else: n_sets, size, mins, label = 3, 20, 30, 'Practice Test'
    used = set(); out = []
    papers_per_set = 2 if stage >= 3 else 1
    names = {'maths': ['Paper 1 (non-calculator)', 'Paper 2 (calculator allowed)'], 'english': ['Paper 1 (non-fiction)', 'Paper 2 (fiction)'], 'esl': ['Paper 1 (Reading & Use of English)', 'Paper 2 (Writing & Vocabulary)']}.get(subject, ['Paper 1', 'Paper 2'])
    cp = list(CP.get(subject, [])) if stage == 6 else []
    for s in range(n_sets):
        for p in range(papers_per_set):
            picks = []
            per = max(1, size // len(units))
            for uid, items in units.items():
                pool = [q for q in items if q['id'] not in used] or items
                for q in r.sample(pool, min(per, len(pool))): picks.append(q); used.add(q['id'])
            picks = picks[:size]
            if cp: picks = picks[:size - 3] + [cp.pop(0) for _ in range(min(3, len(cp)))]
            if stage >= 3: title = f'{label} {names[p]} – Set {s + 1}'
            else: title = f'{label} {s + 2}'
            eq = [{k: v for k, v in q.items() if k not in ('id', 'unit')} for q in picks]
            out.append((f'p{s + 1}{p + 1}', title, mins, eq))
    return out
