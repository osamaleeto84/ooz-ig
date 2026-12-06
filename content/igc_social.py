"""IGCSE Business Studies (0450), Economics (0455), Accounting (0452), Geography (0460). Computed answers, original items."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from igc_common import *

# ---------------- BUSINESS ----------------
BDEF = [('primary sector', 'extracting natural resources, e.g. farming and mining'), ('secondary sector', 'manufacturing and construction'), ('tertiary sector', 'providing services'), ('sole trader', 'a business owned by one person with unlimited liability'),
 ('partnership', 'a business owned by 2–20 people who share profits'), ('private limited company', 'a company whose shares cannot be sold to the general public'), ('public limited company', 'a company whose shares are traded on the stock exchange'), ('limited liability', 'owners can only lose the money they invested'),
 ('stakeholder', 'any person or group with an interest in a business'), ('motivation', 'the reasons that make people work well'), ('delegation', 'giving a subordinate authority to carry out a task'), ('span of control', 'the number of subordinates directly managed by one person'),
 ('market segmentation', 'dividing a market into groups of similar consumers'), ('marketing mix', 'product, price, place and promotion'), ('penetration pricing', 'setting a low price to gain market share'), ('price skimming', 'setting a high price for a new product, then lowering it'),
 ('job production', 'making a single, unique product'), ('batch production', 'making a set quantity of identical products at a time'), ('flow production', 'continuous production of large quantities'), ('lean production', 'reducing waste in the production process'),
 ('break-even point', 'the output where total revenue equals total costs'), ('fixed costs', 'costs that do not change with output'), ('variable costs', 'costs that change directly with output'), ('cash flow forecast', 'an estimate of future cash inflows and outflows'),
 ('working capital', 'current assets minus current liabilities'), ('economies of scale', 'falling average costs as a business grows'), ('multinational', 'a business with operations in more than one country'), ('ethical decision', 'a decision based on moral principles')]
MASLOW = ['physiological needs', 'safety needs', 'social needs', 'esteem needs', 'self-actualisation']
def biz_calc(g, k):
    out = []
    for i in range(k):
        f = i % 7
        if f == 0: FC, P, VC = g.ri(10, 90) * 100, g.ri(15, 60), None; VC = g.ri(5, P - 5); out.append(N(f'Fixed costs are ${FC:,}, price is ${P} and variable cost is ${VC} per unit. What is the break-even output (units, rounded up)?', -(-FC // (P - VC)), explain='FC ÷ (price − variable cost per unit)'))
        elif f == 1: q, p = g.ri(100, 2000), g.ri(2, 50); out.append(N(f'A business sells {q:,} units at ${p} each. What is its revenue ($)?', q * p))
        elif f == 2: r, c = g.ri(20, 90) * 1000, None; c = g.ri(10, r // 1000 - 5) * 1000; out.append(N(f'Revenue is ${r:,} and total costs are ${c:,}. What is the profit ($)?', r - c))
        elif f == 3: r, gp = g.ri(50, 200) * 1000, None; gp = g.ri(10, 45) * r // 100; out.append(N(f'Revenue is ${r:,} and gross profit is ${gp:,}. What is the gross profit margin (%), to 1 d.p.?', round(gp / r * 100, 1), tol=0.05, unit='%'))
        elif f == 4: o, inf, out_ = g.ri(1, 20) * 1000, g.ri(5, 30) * 1000, g.ri(5, 30) * 1000; out.append(N(f'Opening cash balance ${o:,}; cash in ${inf:,}; cash out ${out_:,}. What is the closing balance ($)?', o + inf - out_))
        elif f == 5: ca, cl = g.ri(20, 90) * 1000, g.ri(10, 60) * 1000; out.append(N(f'Current assets are ${ca:,} and current liabilities are ${cl:,}. What is the current ratio (to 2 d.p.)?', round(ca / cl, 2), tol=0.005))
        else: FC, VC, q = g.ri(5, 50) * 100, g.ri(2, 20), g.ri(100, 900); out.append(N(f'Fixed costs ${FC:,}, variable cost ${VC} per unit, output {q} units. What are total costs ($)?', FC + VC * q))
    return out
def business_units():
    g = R(500010); D = defs(g, BDEF); ds = lambda ws: [x for x in D if any(w in x['q'] for w in ws)]
    ACT = ds(['sector', 'sole trader', 'partnership', 'company', 'limited liability', 'stakeholder', 'economies', 'multinational']) + [M(f'Is {b} in the primary, secondary or tertiary sector?', ['primary', 'secondary', 'tertiary'], s) for b, s in [('a fishing company', 'primary'), ('a car factory', 'secondary'), ('a bank', 'tertiary'), ('a coal mine', 'primary'), ('a builder', 'secondary'), ('a hotel', 'tertiary'), ('a farm', 'primary'), ('a bakery making bread', 'secondary'), ('a hairdresser', 'tertiary')]]
    PEO = ds(['motivation', 'delegation', 'span']) + [O('Order Maslow’s hierarchy from the bottom.', MASLOW)] + [g.mc(f'Which level of Maslow’s hierarchy is met by {x}?', l, MASLOW) for x, l in [('a fair wage to buy food', 'physiological needs'), ('a permanent contract', 'safety needs'), ('working in a friendly team', 'social needs'), ('a promotion and recognition', 'esteem needs'), ('challenging, creative work', 'self-actualisation')]]
    MKT = ds(['segmentation', 'marketing mix', 'pricing', 'skimming']) + [g.mc(f'Which pricing method is this? {d}', m, ['penetration pricing', 'price skimming', 'competitive pricing', 'cost-plus pricing', 'promotional pricing']) for m, d in [('cost-plus pricing', 'Add a percentage to the cost of making the product.'), ('competitive pricing', 'Set a price similar to rivals.'), ('promotional pricing', 'Lower the price for a short time to boost sales.')]]
    OPS = ds(['production', 'lean']) + [g.mc(f'Which production method suits {p}?', m, ['job production', 'batch production', 'flow production']) for p, m in [('a wedding dress made to order', 'job production'), ('loaves of bread baked in trays', 'batch production'), ('soft drinks in cans', 'flow production'), ('a custom-built house', 'job production'), ('school uniforms in sizes', 'batch production'), ('cars on an assembly line', 'flow production')]]
    FIN = biz_calc(g, 260) + ds(['break-even', 'costs', 'cash flow', 'working capital'])
    EXT = ds(['ethical']) + [g.mc(f'What is a likely effect of {e} on a business?', r, ['higher costs of imported materials', 'more customers able to spend', 'lower demand for luxury goods', 'cheaper exports']) for e, r in [('a fall in the exchange rate (for imports)', 'higher costs of imported materials'), ('rising incomes', 'more customers able to spend'), ('a recession', 'lower demand for luxury goods')]]
    return [('activity', 'Understanding business activity', ACT), ('people', 'People in business', PEO), ('marketing', 'Marketing', MKT), ('operations', 'Operations management', OPS), ('finance', 'Financial information and decisions', FIN), ('external', 'External influences on business', EXT)]

# ---------------- ECONOMICS ----------------
EDEF = [('scarcity', 'unlimited wants but limited resources'), ('opportunity cost', 'the next best alternative given up'), ('factors of production', 'land, labour, capital and enterprise'), ('production possibility curve', 'shows the maximum output combinations of two goods'),
 ('demand', 'the willingness and ability to buy a product at a given price'), ('supply', 'the willingness and ability to sell a product at a given price'), ('equilibrium price', 'the price where demand equals supply'), ('price elasticity of demand', 'how responsive demand is to a change in price'),
 ('market failure', 'when the market leads to an inefficient allocation of resources'), ('merit good', 'a good that is under-consumed, such as education'), ('demerit good', 'a good that is over-consumed, such as cigarettes'), ('public good', 'non-excludable and non-rival, such as street lighting'),
 ('external cost', 'a cost to third parties not paid by the producer or consumer'), ('inflation', 'a sustained rise in the general price level'), ('deflation', 'a sustained fall in the general price level'), ('unemployment', 'people willing and able to work who cannot find a job'),
 ('GDP', 'the total value of output produced in a country'), ('fiscal policy', 'using government spending and taxation'), ('monetary policy', 'using interest rates and the money supply'), ('supply-side policy', 'measures to increase productive capacity'),
 ('progressive tax', 'a tax taking a higher percentage from higher incomes'), ('regressive tax', 'a tax taking a higher percentage from lower incomes'), ('tariff', 'a tax on imports'), ('quota', 'a limit on the quantity of imports'),
 ('exchange rate', 'the price of one currency in terms of another'), ('current account', 'records trade in goods and services and income flows'), ('specialisation', 'concentrating on producing particular goods'), ('monopoly', 'a single firm dominating a market')]
SHIFT = [('a rise in consumer incomes (normal good)', 'demand curve shifts right'), ('a successful advertising campaign', 'demand curve shifts right'), ('a rise in the price of a substitute', 'demand curve shifts right'), ('a fall in the price of a complement', 'demand curve shifts right'),
 ('a fall in consumer incomes (normal good)', 'demand curve shifts left'), ('a rise in the cost of raw materials', 'supply curve shifts left'), ('new technology lowering costs', 'supply curve shifts right'), ('a government subsidy to producers', 'supply curve shifts right'), ('a new indirect tax on producers', 'supply curve shifts left'), ('bad weather destroying crops', 'supply curve shifts left')]
def econ_calc(g, k):
    out = []
    for i in range(k):
        f = i % 6
        if f == 0:
            pc, qc = g.pick([5, 10, 20, 25]), g.pick([2, 5, 10, 20, 30, 40]); ped = round(qc / pc, 2)
            out.append(N(f'Price rises by {pc}% and quantity demanded falls by {qc}%. What is the PED (ignore the minus sign)?', ped, tol=0.01))
            out.append(M(f'Price rises by {pc}% and quantity demanded falls by {qc}%. Is demand elastic or inelastic?', ['elastic', 'inelastic', 'unit elastic'], 'elastic' if qc > pc else 'inelastic' if qc < pc else 'unit elastic'))
        elif f == 1: a, b = g.ri(100, 200), g.ri(100, 220); out.append(N(f'A price index rises from {a} to {b}. What is the rate of inflation (%), to 1 d.p.?', round((b - a) / a * 100, 1), tol=0.05, unit='%'))
        elif f == 2: lf, u = g.ri(10, 90) * 1000, None; u = g.ri(1, 15) * lf // 100; out.append(N(f'The labour force is {lf:,} and {u:,} people are unemployed. What is the unemployment rate (%), to 1 d.p.?', round(u / lf * 100, 1), tol=0.05, unit='%'))
        elif f == 3: r, amt = g.pick([1.25, 1.5, 0.8, 3.75, 50]), g.ri(10, 500); out.append(N(f'The exchange rate is $1 = {r} units of a foreign currency. How many units do you get for ${amt}?', num(amt * r, 2)))
        elif f == 4: inc, rate = g.ri(10, 90) * 1000, g.pick([10, 15, 20, 25]); out.append(N(f'Income of ${inc:,} is taxed at {rate}%. How much tax is paid ($)?', inc * rate // 100))
        else: x, y = g.ri(10, 50), g.ri(1, 9); out.append(N(f'Producing {y} more units of good X means {x} fewer units of good Y. What is the opportunity cost of one unit of X, in units of Y (to 2 d.p.)?', round(x / y, 2), tol=0.005))
    return out
def economics_units():
    g = R(500020); D = defs(g, EDEF); ds = lambda ws: [x for x in D if any(w in x['q'] for w in ws)]
    BAS = ds(['scarcity', 'opportunity', 'factors', 'possibility', 'specialisation']) + [x for x in econ_calc(g, 240) if 'opportunity' in x['q']]
    MKT = ds(['demand', 'supply', 'equilibrium', 'elasticity', 'market failure', 'merit', 'public good', 'external', 'monopoly']) + [g.mc(f'What happens when there is {c}?', e, list({x[1] for x in SHIFT})) for c, e in SHIFT] + [x for x in econ_calc(g, 300) if 'PED' in x['q'] or 'elastic' in x['q']]
    MAC = ds(['inflation', 'deflation', 'unemployment', 'GDP', 'fiscal', 'monetary', 'supply-side', 'tax']) + [x for x in econ_calc(g, 300) if any(w in x['q'] for w in ['inflation', 'unemploy', 'taxed'])]
    INT = ds(['tariff', 'quota', 'exchange rate', 'current account']) + [x for x in econ_calc(g, 300) if 'exchange rate' in x['q']] + tfs(g, [('A fall in a country’s exchange rate makes its exports cheaper abroad.', 'A fall in the exchange rate makes exports more expensive.'), ('Tariffs make imports more expensive.', 'Tariffs make imports cheaper.'), ('Free trade can increase consumer choice.', 'Free trade always reduces choice.')])
    return [('basic', 'The basic economic problem', BAS), ('allocation', 'Allocation of resources and markets', MKT), ('macro', 'Government and the macroeconomy', MAC), ('international', 'International trade and globalisation', INT)]

# ---------------- ACCOUNTING ----------------
ADEF = [('asset', 'a resource owned by a business'), ('liability', 'an amount owed by a business'), ('capital', 'the owner’s investment in the business'), ('drawings', 'money or goods taken out by the owner for personal use'), ('revenue expenditure', 'spending on day-to-day running costs'),
 ('capital expenditure', 'spending on buying or improving non-current assets'), ('trial balance', 'a list of ledger balances used to check arithmetical accuracy'), ('depreciation', 'the loss in value of a non-current asset over time'), ('accrued expense', 'an expense owing at the end of the period'), ('prepaid expense', 'an expense paid in advance'),
 ('bad debt', 'a debt that will not be paid'), ('going concern', 'the assumption that the business will continue to trade'), ('prudence', 'not overstating profits or assets'), ('matching (accruals) principle', 'matching revenue with the expenses of the same period'), ('consistency', 'using the same methods from year to year'),
 ('purchases journal', 'book of prime entry for credit purchases'), ('sales journal', 'book of prime entry for credit sales'), ('cash book', 'records cash and bank transactions'), ('petty cash book', 'records small cash payments'), ('bank reconciliation', 'explaining differences between the cash book and bank statement')]
TRANS = [('Bought goods for resale on credit from Ali', 'Purchases', 'Ali'), ('Sold goods on credit to Mia', 'Mia', 'Sales'), ('Paid rent by cheque', 'Rent', 'Bank'), ('Owner paid cash into the bank', 'Bank', 'Cash'), ('Bought a van by cheque', 'Motor vehicles', 'Bank'),
 ('Received cash from a credit customer, Mia', 'Cash', 'Mia'), ('Owner took cash for personal use', 'Drawings', 'Cash'), ('Paid wages in cash', 'Wages', 'Cash'), ('Owner invested cash in the business', 'Cash', 'Capital'), ('Returned goods to Ali (supplier)', 'Ali', 'Purchases returns')]
ACCTS = sorted({a for _, a, b in TRANS} | {b for _, a, b in TRANS})
def acc_calc(g, k):
    out = []
    for i in range(k):
        f = i % 7
        if f == 0: cost, res, yrs = g.ri(10, 90) * 1000, g.ri(0, 5) * 1000, g.ri(3, 8); out.append(N(f'A machine costs ${cost:,}, has a residual value of ${res:,} and a life of {yrs} years. Annual straight-line depreciation ($, to the nearest dollar)?', round((cost - res) / yrs)))
        elif f == 1: cost, rate = g.ri(10, 50) * 1000, g.pick([10, 20, 25]); out.append(N(f'A vehicle costing ${cost:,} is depreciated at {rate}% reducing balance. What is the depreciation charge in year 2 ($)?', round(cost * (1 - rate / 100) * rate / 100)))
        elif f == 2: s, cos = g.ri(50, 200) * 1000, None; cos = g.ri(30, 80) * s // 100; out.append(N(f'Sales are ${s:,} and cost of sales is ${cos:,}. What is the gross profit ($)?', s - cos))
        elif f == 3: os_, p, cs = g.ri(5, 30) * 1000, g.ri(30, 90) * 1000, g.ri(5, 30) * 1000; out.append(N(f'Opening inventory ${os_:,}, purchases ${p:,}, closing inventory ${cs:,}. What is the cost of sales ($)?', os_ + p - cs))
        elif f == 4: gp, exp = g.ri(30, 90) * 1000, g.ri(10, 60) * 1000; out.append(N(f'Gross profit is ${gp:,} and expenses are ${exp:,}. What is the profit for the year ($)? (negative = loss)', gp - exp))
        elif f == 5: a, l = g.ri(50, 200) * 1000, g.ri(10, 49) * 1000; out.append(N(f'Total assets are ${a:,} and total liabilities are ${l:,}. What is the capital ($)?', a - l, explain='Assets = Capital + Liabilities'))
        else: c, pr, dr = g.ri(20, 90) * 1000, g.ri(5, 30) * 1000, g.ri(1, 15) * 1000; out.append(N(f'Opening capital ${c:,}, profit ${pr:,}, drawings ${dr:,}. What is the closing capital ($)?', c + pr - dr))
    return out
def accounting_units():
    g = R(500030); D = defs(g, ADEF); ds = lambda ws: [x for x in D if any(w in x['q'] for w in ws)]
    FUN = ds(['asset', 'liability', 'capital', 'drawings', 'expenditure']) + [x for x in acc_calc(g, 200) if 'capital' in x['q']]
    NAMES = ['Ali', 'Mia', 'Omar', 'Zara', 'Leo', 'Noor', 'Sam', 'Hana']
    DBL2 = []
    for _ in range(80):
        n, a = g.pick(NAMES), g.ri(1, 99) * 50; f = g.ri(0, 3)
        if f == 0: DBL2.append(g.mc(f'Bought goods for resale on credit from {n}, ${a:,}. Which account is credited?', n, [n, 'Purchases', 'Sales', 'Bank', 'Cash']))
        elif f == 1: DBL2.append(g.mc(f'Sold goods on credit to {n}, ${a:,}. Which account is debited?', n, [n, 'Sales', 'Purchases', 'Bank', 'Cash']))
        elif f == 2: DBL2.append(g.mc(f'{n} (a credit customer) paid ${a:,} by cheque. Which account is credited?', n, [n, 'Bank', 'Sales', 'Cash', 'Capital']))
        else: DBL2.append(g.mc(f'Paid {n} (a supplier) ${a:,} by cheque. Which account is debited?', n, [n, 'Bank', 'Purchases', 'Cash', 'Drawings']))
    DBL = DBL2 + [g.mc(f'{t}. Which account is debited?', d, ACCTS) for t, d, c in TRANS] + [g.mc(f'{t}. Which account is credited?', c, ACCTS) for t, d, c in TRANS] + ds(['journal', 'cash book'])
    VER = ds(['trial balance', 'reconciliation']) + tfs(g, [('A trial balance does not reveal errors of omission.', 'A trial balance reveals every possible error.'), ('An error of commission posts to the wrong account of the same type.', 'Errors of commission always stop the trial balance agreeing.'), ('A suspense account can be opened when a trial balance does not agree.', 'A suspense account is a type of asset.')])
    PRI = ds(['going concern', 'prudence', 'matching', 'consistency'])
    PRO = ds(['depreciation', 'accrued', 'prepaid', 'bad debt']) + [x for x in acc_calc(g, 200) if 'depreciat' in x['q']]
    STM = [x for x in acc_calc(g, 260) if any(w in x['q'] for w in ['gross profit', 'cost of sales', 'profit for the year'])]
    ANA = [N(f'Gross profit is ${gp:,} on sales of ${s:,}. Gross margin (%), to 1 d.p.?', round(gp / s * 100, 1), tol=0.05) for gp, s in [(g.ri(10, 60) * 1000, g.ri(70, 200) * 1000) for _ in range(20)]] + [N(f'Current assets ${ca:,}, current liabilities ${cl:,}. Current ratio, to 2 d.p.?', round(ca / cl, 2), tol=0.005) for ca, cl in [(g.ri(20, 90) * 1000, g.ri(10, 60) * 1000) for _ in range(20)]]
    return [('fundamentals', 'The fundamentals of accounting', FUN), ('double', 'Sources, recording and double entry', DBL), ('verify', 'Verification of accounting records', VER), ('principles', 'Accounting principles', PRI), ('procedures', 'Accounting procedures', PRO), ('statements', 'Preparing financial statements', STM), ('analysis', 'Analysis and interpretation', ANA)]

# ---------------- GEOGRAPHY ----------------
GDEF = [('birth rate', 'live births per 1000 people per year'), ('death rate', 'deaths per 1000 people per year'), ('natural increase', 'birth rate minus death rate'), ('migration', 'the movement of people from one place to another'), ('urbanisation', 'an increasing proportion of people living in urban areas'),
 ('dependency ratio', 'the number of dependents compared with the working population'), ('settlement hierarchy', 'settlements ranked by size and services'), ('plate boundary', 'where two tectonic plates meet'), ('epicentre', 'the point on the surface directly above an earthquake’s focus'),
 ('weathering', 'the breakdown of rock in situ'), ('erosion', 'the wearing away and removal of material'), ('meander', 'a bend in a river'), ('ox-bow lake', 'a horseshoe-shaped lake formed from a cut-off meander'), ('delta', 'land formed from sediment deposited at a river mouth'),
 ('longshore drift', 'movement of sediment along a coast by waves'), ('spit', 'a ridge of sand extending from the coast into the sea'), ('tropical rainforest', 'a hot, wet ecosystem near the equator'), ('desertification', 'land becoming increasingly dry and unproductive'),
 ('HDI', 'a measure combining life expectancy, education and income'), ('globalisation', 'increasing connections between countries'), ('sustainable development', 'meeting present needs without harming future generations'), ('renewable energy', 'energy from sources that do not run out'), ('food shortage', 'not enough food to meet people’s needs')]
PLATES = [('constructive (divergent)', 'plates move apart and new crust forms'), ('destructive (convergent)', 'an oceanic plate is subducted beneath another plate'), ('conservative (transform)', 'plates slide past each other'), ('collision', 'two continental plates push together forming fold mountains')]
DTM = [('stage 1', 'high birth rate and high death rate'), ('stage 2', 'high birth rate and falling death rate'), ('stage 3', 'falling birth rate and low death rate'), ('stage 4', 'low birth rate and low death rate')]
CLIM = [('tropical rainforest', 'hot all year with high rainfall'), ('hot desert', 'very low rainfall and large daily temperature range'), ('Mediterranean', 'hot dry summers and mild wet winters'), ('polar', 'very cold with little precipitation')]
def geo_calc(g, k):
    out = []
    for i in range(k):
        f = i % 6
        if f == 0: b, d = g.ri(8, 45), g.ri(4, 20); out.append(N(f'The birth rate is {b} per 1000 and the death rate is {d} per 1000. What is the natural increase rate (%)?', num((b - d) / 10, 2), explain='(birth rate − death rate) ÷ 10'))
        elif f == 1: p, a = g.ri(5, 900) * 1000, g.ri(10, 900); out.append(N(f'A region has {p:,} people and an area of {a} km². Population density (people per km², nearest whole number)?', round(p / a)))
        elif f == 2: cm, sc = g.ri(2, 15), g.pick([25000, 50000]); out.append(N(f'On a 1:{sc:,} map, two places are {cm} cm apart. What is the real distance (km)?', num(cm * sc / 100000, 2), unit='km'))
        elif f == 3: h, dist = g.ri(20, 300), g.ri(1, 5) * 1000; out.append(N(f'The land rises {h} m over a horizontal distance of {dist:,} m. What is the gradient as 1 in x? Give x (nearest whole number).', round(dist / h)))
        elif f == 4: t = [g.ri(-5, 35) for _ in range(12)]; out.append(N(f'Monthly temperatures (°C): {", ".join(map(str, t))}. What is the annual temperature range?', max(t) - min(t), unit='°C'))
        else: r = [g.ri(0, 300) for _ in range(12)]; out.append(N(f'Monthly rainfall (mm): {", ".join(map(str, r))}. What is the total annual rainfall (mm)?', sum(r), unit='mm'))
    return out
def geography_units():
    g = R(500040); D = defs(g, GDEF); ds = lambda ws: [x for x in D if any(w in x['q'] for w in ws)]
    POP = ds(['birth', 'death', 'natural increase', 'migration', 'urbanisation', 'dependency', 'settlement']) + [g.mc(f'Which stage of the demographic transition model has {d}?', s, [x[0] for x in DTM]) for s, d in DTM] + [x for x in geo_calc(g, 260) if any(w in x['q'] for w in ['natural increase', 'density'])]
    NAT = ds(['plate', 'epicentre', 'weathering', 'erosion', 'meander', 'ox-bow', 'delta', 'longshore', 'spit', 'rainforest', 'desertification']) + [g.mc(f'At which type of plate boundary do {d}?', p, [x[0] for x in PLATES]) for p, d in PLATES] + [g.mc(f'Which climate has {d}?', c, [x[0] for x in CLIM]) for c, d in CLIM] + \
          tfs(g, [('Rivers erode, transport and deposit material.', 'Rivers never deposit sediment.'), ('Hard rock bands can form waterfalls.', 'Waterfalls form only in deserts.'), ('Tropical storms form over warm oceans.', 'Tropical storms form over cold land.'), ('The greenhouse effect traps heat in the atmosphere.', 'The greenhouse effect cools the planet.')])
    ECO = ds(['HDI', 'globalisation', 'sustainable', 'renewable', 'food shortage']) + [M(f'Is {e} a renewable or non-renewable energy source?', ['renewable', 'non-renewable'], t) for e, t in [('solar', 'renewable'), ('wind', 'renewable'), ('coal', 'non-renewable'), ('natural gas', 'non-renewable'), ('hydroelectric', 'renewable'), ('nuclear (uranium)', 'non-renewable'), ('geothermal', 'renewable'), ('oil', 'non-renewable')]]
    SKL = [x for x in geo_calc(g, 300) if any(w in x['q'] for w in ['map', 'gradient', 'temperature range', 'rainfall'])]
    return [('population', 'Population and settlement', POP), ('natural', 'The natural environment', NAT), ('economic', 'Economic development', ECO), ('skills', 'Geographical skills', SKL)]

if __name__ == '__main__':
    build(10, 'business', 'ibs', business_units())
    build(10, 'economics', 'iec', economics_units())
    build(10, 'accounting', 'iac', accounting_units())
    build(10, 'geography', 'igg', geography_units())
