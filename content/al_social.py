"""AS & A Level Business (9609 / IAL), Economics (9708 / IAL) and Accounting (9706 / IAL). Computed answers, original items."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from al_common import *

def NS(q, v, unit=None, explain=None, rel=0.005):
    v = v if isinstance(v, int) or v == int(v) else sf(v, 4)
    return N(q, v, tol=max(abs(v) * rel, 0.005), unit=unit, explain=explain)
DF = {5: [0.952, 0.907, 0.864, 0.823, 0.784], 10: [0.909, 0.826, 0.751, 0.683, 0.621], 8: [0.926, 0.857, 0.794, 0.735, 0.681], 12: [0.893, 0.797, 0.712, 0.636, 0.567]}

# ================= BUSINESS =================
def bz_fin(g):
    f = g.ri(0, 7)
    if f == 0: FC, P, VC = g.ri(10, 200) * 1000, g.ri(20, 90), None; VC = g.ri(5, P - 5); return N(f'Fixed costs ${FC:,}; price ${P}; variable cost ${VC} per unit. Find the break-even output (round up).', -(-FC // (P - VC)), unit='units')
    if f == 1: out_, be = g.ri(5, 50) * 100, None; be = g.ri(1, out_ // 100 - 1) * 100; return N(f'Output is {out_:,} units and break-even output is {be:,} units. Find the margin of safety.', out_ - be, unit='units')
    if f == 2: ca, inv, cl = g.ri(50, 300) * 1000, None, g.ri(30, 200) * 1000; inv = g.ri(5, ca // 2000) * 1000; return NS(f'Current assets ${ca:,} (including inventory ${inv:,}); current liabilities ${cl:,}. Find the acid test ratio, to 2 d.p.', round((ca - inv) / cl, 2))
    if f == 3: op, ce = g.ri(10, 200) * 1000, g.ri(200, 2000) * 1000; return NS(f'Operating profit ${op:,}; capital employed ${ce:,}. Find ROCE (%), to 1 d.p.', round(op / ce * 100, 1), '%')
    if f == 4: d, e = g.ri(50, 900) * 1000, g.ri(200, 2000) * 1000; return NS(f'Non-current liabilities ${d:,}; total equity ${e:,}. Find the gearing ratio (%) = NCL ÷ (NCL + equity), to 1 d.p.', round(d / (d + e) * 100, 1), '%')
    if f == 5:
        cost = g.ri(5, 50) * 10000; flows = [g.ri(1, 30) * 10000 for _ in range(5)]; cum, pb = 0, None
        for i, fl in enumerate(flows):
            if cum + fl >= cost: pb = i + (cost - cum) / fl; break
            cum += fl
        if pb is None: flows[-1] = cost; return bz_fin(g)
        return NS(f'An investment costs ${cost:,}. Net cash flows (years 1–5): {", ".join(f"${x:,}" for x in flows)}. Find the payback period (years), to 2 d.p.', round(pb, 2))
    if f == 6:
        cost, yrs = g.ri(5, 50) * 10000, 5; flows = [g.ri(2, 30) * 10000 for _ in range(yrs)]
        return NS(f'An investment costs ${cost:,} and returns {", ".join(f"${x:,}" for x in flows)} over 5 years. Find the ARR (%) = average annual profit ÷ initial cost, to 1 d.p.', round((sum(flows) - cost) / yrs / cost * 100, 1), '%')
    r = g.pick([5, 8, 10, 12]); cost = g.ri(5, 40) * 10000; flows = [g.ri(2, 15) * 10000 for _ in range(5)]
    return N(f'An investment costs ${cost:,}. Cash flows: {", ".join(f"${x:,}" for x in flows)}. Discount factors at {r}%: {", ".join(map(str, DF[r]))}. Find the NPV ($), to the nearest dollar.', round(sum(x * d for x, d in zip(flows, DF[r])) - cost), tol=1)
def bz_emv(g):
    p = round(g.ri(1, 9) / 10, 1); a, b, c_ = g.ri(10, 200) * 1000, g.ri(-100, 50) * 1000, g.ri(5, 100) * 1000
    return N(f'A decision costs ${c_:,}. Outcome A (probability {p}) earns ${a:,}; outcome B (probability {round(1 - p, 1)}) earns ${b:,}. Find the net EMV ($).', round(p * a + (1 - p) * b - c_), tol=1)
def bz_hr(g):
    f = g.ri(0, 2); staff = g.ri(50, 900)
    if f == 0: left = g.ri(1, staff // 4); return NS(f'{left} of {staff} employees left this year. Find labour turnover (%), to 1 d.p.', round(left / staff * 100, 1), '%')
    if f == 1: out_ = g.ri(1000, 50000); return NS(f'{staff} workers produce {out_:,} units. Find labour productivity (units per worker), to 1 d.p.', round(out_ / staff, 1))
    days, absn = g.ri(200, 260), None; absn = g.ri(1, 30); return NS(f'Each worker could work {days} days; on average {absn} days are lost to absence. Find the absenteeism rate (%), to 1 d.p.', round(absn / days * 100, 1), '%')
def bz_mkt(g):
    f = g.ri(0, 2)
    if f == 0: s, t_ = g.ri(1, 50) * 1000, g.ri(100, 900) * 1000; return NS(f'A firm sells ${s:,} in a market worth ${t_:,}. Find its market share (%), to 1 d.p.', round(s / t_ * 100, 1), '%')
    if f == 1: q1, q2, p1, p2 = g.ri(100, 900), None, g.ri(5, 50), None; q2 = q1 + g.ri(-80, 80); p2 = p1 + g.pick([-2, -1, 1, 2]); return NS(f'Price changes from ${p1} to ${p2} and sales change from {q1} to {q2}. Find PED, to 2 d.p.', round(((q2 - q1) / q1) / ((p2 - p1) / p1), 2), rel=0.01)
    a, b = g.ri(100, 900), g.ri(100, 900); return NS(f'Sales grew from ${a}k to ${b}k. Find the percentage change, to 1 d.p.', round((b - a) / a * 100, 1), '%')
BZ_AS = [('enterprise', 'taking risks to start and run a business'), ('social enterprise', 'a business with social objectives as well as profit'), ('added value', 'selling price minus the cost of bought-in materials'), ('opportunity cost', 'the next best alternative given up'), ('stakeholder', 'an individual or group affected by a business'),
 ('franchise', 'a licence to trade under another firm’s brand'), ('organic growth', 'growth from within the business'), ('merger', 'two businesses agreeing to join together'), ('SMART objectives', 'specific, measurable, achievable, realistic, time-bound'), ('autocratic leadership', 'the leader makes decisions alone'),
 ('democratic leadership', 'workers are involved in decisions'), ('Herzberg’s hygiene factors', 'factors that prevent dissatisfaction but do not motivate'), ('marketing mix', 'product, price, promotion, place (4Ps)'), ('product life cycle', 'introduction, growth, maturity, decline'), ('market segmentation', 'dividing a market into groups of similar consumers'),
 ('capacity utilisation', 'actual output as a percentage of maximum output'), ('just-in-time', 'holding minimal inventory and ordering as needed'), ('kaizen', 'continuous small improvements'), ('break-even', 'the output where total revenue equals total cost'), ('working capital', 'current assets minus current liabilities')]
BZ_A2 = [('SWOT analysis', 'strengths, weaknesses, opportunities and threats'), ('PEST analysis', 'political, economic, social and technological factors'), ('Ansoff matrix', 'growth options: market penetration, product development, market development, diversification'), ('Porter’s five forces', 'a model of competitive intensity in an industry'), ('Boston matrix', 'products classified by market share and market growth'),
 ('net present value', 'discounted cash inflows minus the initial cost'), ('payback period', 'time taken to recover the cost of an investment'), ('ROCE', 'operating profit ÷ capital employed × 100'), ('gearing', 'the proportion of capital from long-term debt'), ('acid test ratio', '(current assets − inventory) ÷ current liabilities'),
 ('expected monetary value', 'the weighted average of possible outcomes'), ('critical path', 'the sequence of activities that determines the minimum project duration'), ('corporate culture', 'the values and attitudes shared in an organisation'), ('change management', 'planning and implementing change in an organisation'), ('contingency planning', 'preparing for unexpected events')]
def business_as():
    g = R(681001); T = defs2(g, BZ_AS); t = lambda *w: [x for x in T if any(k in x.get('_k', x['q']) for k in w)]
    return [('enterprise', 'Business and its environment', t('enterprise', 'added value', 'opportunity', 'stakeholder', 'franchise', 'growth', 'merger', 'SMART')), ('people', 'People in organisations', t('leadership', 'Herzberg') + gen(g, [bz_hr], 80)),
            ('marketing', 'Marketing', t('mix', 'life cycle', 'segmentation') + gen(g, [bz_mkt], 90)), ('operations', 'Operations management', t('capacity', 'just-in-time', 'kaizen') + [NS(f'Output is {a:,} units; maximum capacity is {b:,}. Find capacity utilisation (%), to 1 d.p.', round(a / b * 100, 1), '%') for a, b in [(g.ri(100, 900) * 10, g.ri(91, 120) * 100) for _ in range(40)]]),
            ('finance', 'Finance and accounting', t('break-even', 'working') + gen(g, [bz_fin], 120))]
def business_a2():
    g = R(682001); T = defs2(g, BZ_A2); t = lambda *w: [x for x in T if any(k in x.get('_k', x['q']) for k in w)]
    return [('strategy', 'Strategic analysis', t('SWOT', 'PEST', 'Ansoff', 'Porter', 'Boston') + qa(g, [('Selling existing products in new markets is…', 'market development'), ('Selling new products in new markets is…', 'diversification'), ('Selling more existing products in existing markets is…', 'market penetration'), ('A product with high share in a low-growth market is a…', 'cash cow'), ('A product with low share in a high-growth market is a…', 'question mark (problem child)')])),
            ('investment', 'Investment appraisal', t('present value', 'payback') + [x for x in gen(g, [bz_fin], 300) if any(w in x['q'] for w in ['payback', 'ARR', 'NPV'])]),
            ('ratios', 'Finance and ratio analysis', t('ROCE', 'gearing', 'acid') + [x for x in gen(g, [bz_fin], 300) if any(w in x['q'] for w in ['ROCE', 'gearing', 'acid'])]),
            ('decisions', 'Decision trees and projects', t('expected', 'critical') + gen(g, [bz_emv], 60)), ('change', 'Culture, change and contingency planning', t('culture', 'change', 'contingency') + qa(g, [('Which culture type (Handy) is based on rules and roles?', 'role culture'), ('Which culture type centres on one powerful leader?', 'power culture'), ('Which culture type is built around projects and teams?', 'task culture'), ('What is a common reason staff resist change?', 'fear of the unknown or job loss'), ('What is crisis management?', 'responding to an unexpected event that threatens the business'), ('What does Kotter’s model start with?', 'creating a sense of urgency')]))]

# ================= ECONOMICS =================
def ec_el(g):
    f = g.ri(0, 3); pq, pp = g.ri(-40, 40), g.pick([-20, -10, -5, 5, 10, 20])
    if pq == 0: pq = 5
    if f == 0: return NS(f'Price changes by {pp}% and quantity demanded by {pq}%. Find PED.', pq / pp)
    if f == 1: return NS(f'Income rises by {abs(pp)}% and quantity demanded changes by {pq}%. Find YED.', pq / abs(pp))
    if f == 2: return NS(f'The price of good B rises by {abs(pp)}% and demand for good A changes by {pq}%. Find XED.', pq / abs(pp))
    return NS(f'Price rises by {abs(pp)}% and quantity supplied rises by {abs(pq)}%. Find PES.', abs(pq) / abs(pp))
def ec_mkt(g):
    a, b, c_, d = g.ri(50, 200), g.ri(1, 5), g.ri(-20, 20), g.ri(1, 5)
    # Qd = a − bP, Qs = c + dP
    P = (a - c_) / (b + d); Q = a - b * P
    return [NS(f'Qd = {a} − {b}P and Qs = {c_} + {d}P. Find the equilibrium price.'.replace('+ -', '− '), round(P, 2)), NS(f'Qd = {a} − {b}P and Qs = {c_} + {d}P. Find the equilibrium quantity.'.replace('+ -', '− '), round(Q, 2))]
def ec_macro(g):
    f = g.ri(0, 5)
    if f == 0: mps, mpt, mpm = round(g.ri(5, 30) / 100, 2), round(g.ri(5, 25) / 100, 2), round(g.ri(5, 25) / 100, 2); return NS(f'MPS = {mps}, MPT = {mpt}, MPM = {mpm}. Find the multiplier.', 1 / (mps + mpt + mpm), explain='k = 1 ÷ (MPS + MPT + MPM)')
    if f == 1: mpc = round(g.ri(50, 95) / 100, 2); inj = g.ri(1, 50) * 10; return NS(f'MPC = {mpc} in a closed economy with no government. Injections rise by ${inj}m. Find the final change in national income ($m).', inj / (1 - mpc), '$m')
    if f == 2: rr = g.pick([5, 8, 10, 12.5, 20, 25]); return NS(f'Banks keep a reserve ratio of {rr}%. Find the credit multiplier.', 100 / rr)
    if f == 3: a, b = g.ri(80, 120), g.ri(80, 120); return NS(f'The export price index is {a} and the import price index is {b}. Find the terms of trade, to 1 d.p.', round(a / b * 100, 1))
    if f == 4: n, r = g.ri(100, 900), g.ri(1, 15); return NS(f'Nominal GDP grows by {n // 10}% and inflation is {r}%. Approximately, find real GDP growth (%).', n // 10 - r, '%')
    g1, g2 = g.ri(100, 900), g.ri(100, 900); return NS(f'GDP rose from ${g1}bn to ${g2}bn. Find the growth rate (%), to 1 d.p.', round((g2 - g1) / g1 * 100, 1), '%')
def ec_firm(g):
    f = g.ri(0, 3); q, p = g.ri(10, 500), g.ri(5, 90); tc = g.ri(1, 40) * 100 + q * g.ri(1, p)
    if f == 0: return NS(f'A firm produces {q} units at a total cost of ${tc:,}. Find the average cost.', round(tc / q, 2))
    if f == 1: return N(f'A firm sells {q} units at ${p}; total cost is ${tc:,}. Find its profit ($).', q * p - tc)
    if f == 2: tc2 = tc + g.ri(1, 99); return N(f'Total cost rises from ${tc:,} to ${tc2:,} when output rises by one unit. Find marginal cost ($).', tc2 - tc)
    return M('A profit-maximising firm produces where…', ['MC = MR', 'AC = AR', 'MC = AC', 'TR is maximised'], 'MC = MR')
def ec_trade(g):
    a1, a2, b1, b2 = g.ri(2, 12), g.ri(2, 12), g.ri(2, 12), g.ri(2, 12)
    if a1 * b2 == a2 * b1: a1 += 1
    oa, ob = a2 / a1, b2 / b1
    return g.mc(f'Country A can make {a1} cars or {a2} tonnes of wheat; Country B {b1} cars or {b2} tonnes. Which country has the comparative advantage in cars?', 'Country A' if oa < ob else 'Country B', ['Country A', 'Country B', 'neither'], why=f'Opportunity cost of a car: A = {round(oa, 2)} wheat, B = {round(ob, 2)} wheat')
EC_AS = [('ceteris paribus', 'other things being equal'), ('normative statement', 'a statement based on value judgements'), ('positive statement', 'a statement that can be tested with evidence'), ('consumer surplus', 'the difference between what consumers are willing to pay and the price'), ('producer surplus', 'the difference between the price and the minimum producers accept'),
 ('price elasticity of supply', '% change in quantity supplied ÷ % change in price'), ('income elasticity of demand', '% change in quantity demanded ÷ % change in income'), ('inferior good', 'a good with negative YED'), ('complements', 'goods with negative XED'), ('substitutes', 'goods with positive XED'),
 ('maximum price', 'a legal price ceiling below equilibrium'), ('indirect tax', 'a tax on spending, such as VAT'), ('subsidy', 'a payment from government to producers to lower costs'), ('aggregate demand', 'C + I + G + (X − M)'), ('cost-push inflation', 'inflation caused by rising costs of production'),
 ('demand-pull inflation', 'inflation caused by excess aggregate demand'), ('balance of payments', 'a record of a country’s transactions with the rest of the world'), ('floating exchange rate', 'a rate set by market demand and supply'), ('devaluation', 'a deliberate fall in a fixed exchange rate'), ('protectionism', 'restricting imports to protect domestic industries')]
EC_A2 = [('marginal utility', 'the extra satisfaction from one more unit'), ('diseconomies of scale', 'rising average costs as a firm grows too large'), ('perfect competition', 'many firms selling identical products with no barriers to entry'), ('monopolistic competition', 'many firms selling differentiated products'), ('oligopoly', 'a market dominated by a few interdependent firms'),
 ('natural monopoly', 'an industry where one firm can supply at lowest cost'), ('allocative efficiency', 'where price equals marginal cost'), ('productive efficiency', 'producing at the lowest point of the AC curve'), ('marginal revenue product', 'the extra revenue from employing one more worker'), ('Gini coefficient', 'a measure of income inequality from 0 to 1'),
 ('Lorenz curve', 'a graph of cumulative income share against cumulative population'), ('multiplier', 'the ratio of the final change in income to the initial change in injections'), ('liquidity trap', 'when interest rate cuts fail to stimulate spending'), ('Phillips curve', 'the trade-off between inflation and unemployment'), ('comparative advantage', 'producing at a lower opportunity cost'),
 ('terms of trade', 'export price index ÷ import price index × 100'), ('Human Development Index', 'a measure of life expectancy, education and income'), ('quantity theory of money', 'MV = PT'), ('crowding out', 'government borrowing reducing private investment'), ('hysteresis', 'long-term unemployment reducing future productive capacity')]
def economics_as():
    g = R(691001); T = defs2(g, EC_AS); t = lambda *w: [x for x in T if any(k in x.get('_k', x['q']) for k in w)]
    return [('basic', 'Basic economic ideas', t('ceteris', 'normative', 'positive') + [NS(f'A country can make {a} units of X or {b} units of Y. What is the opportunity cost of 1 unit of X, in units of Y?', round(b / a, 2)) for a, b in [(g.ri(10, 90), g.ri(10, 90)) for _ in range(40)]] + [M(f'Is this positive or normative? “{x}”', ['positive', 'normative'], y) for x, y in [('Unemployment rose by 2% last year.', 'positive'), ('The government should cut taxes.', 'normative'), ('A higher price usually reduces quantity demanded.', 'positive'), ('Inequality is unfair.', 'normative'), ('Inflation is 3%.', 'positive'), ('Education should be free.', 'normative')]]), ('price', 'The price system and the micro economy', gen(g, [ec_el, ec_mkt], 160) + t('surplus', 'elasticity', 'inferior', 'complements', 'substitutes')),
            ('government', 'Government microeconomic intervention', t('maximum', 'indirect', 'subsidy') + [NS(f'A unit tax of ${tx} is imposed. Price rises from ${p} to ${p + i}. What share of the tax is paid by consumers (%)?', round(i / tx * 100, 1), '%') for tx, p in [(g.ri(2, 10), g.ri(10, 50)) for _ in range(30)] for i in [g.ri(1, tx - 1)]]),
            ('macro', 'The macroeconomy', t('aggregate', 'inflation', 'payments', 'exchange', 'devaluation', 'protectionism') + gen(g, [ec_macro], 100))]
def economics_a2():
    g = R(692001); T = defs2(g, EC_A2); t = lambda *w: [x for x in T if any(k in x.get('_k', x['q']) for k in w)]
    return [('firms', 'Costs, revenue and market structures', t('utility', 'diseconomies', 'competition', 'oligopoly', 'monopoly', 'efficiency') + gen(g, [ec_firm], 110)),
            ('labour', 'Labour market and inequality', t('revenue product', 'Gini', 'Lorenz') + [NS(f'Adding the {n}th worker raises output by {mp} units sold at ${p}. Find the MRP ($).', mp * p) for n, mp, p in [(g.ri(2, 20), g.ri(2, 50), g.ri(2, 30)) for _ in range(40)]]),
            ('macro2', 'Macroeconomic theory and policy', t('multiplier', 'liquidity', 'Phillips', 'quantity theory', 'crowding', 'hysteresis') + gen(g, [ec_macro], 120)),
            ('international', 'International economics and development', t('comparative', 'terms of trade', 'Human') + gen(g, [ec_trade], 60))]

# ================= ACCOUNTING =================
def ac_calc(g):
    f = g.ri(0, 8)
    if f == 0: d, p = g.ri(10, 200) * 1000, g.pick([2, 3, 4, 5]); return N(f'Trade receivables are ${d:,}. A provision for doubtful debts of {p}% is required. Find the provision ($).', d * p // 100)
    if f == 1: old, new = g.ri(1, 20) * 100, g.ri(1, 20) * 100; return N(f'The provision for doubtful debts changes from ${old:,} to ${new:,}. Find the amount charged to the income statement ($, negative = credit).', new - old)
    if f == 2: pa, pb, pr = g.ri(1, 9), g.ri(1, 9), g.ri(10, 200) * 1000; return NS(f'Partners A and B share profits {pa} : {pb}. Residual profit is ${pr:,}. Find A’s share ($).', round(pr * pa / (pa + pb), 2))
    if f == 3: cap, r = g.ri(10, 200) * 1000, g.pick([5, 6, 8, 10]); return N(f'A partner’s capital is ${cap:,}. Interest on capital is {r}%. Find the interest ($).', cap * r // 100)
    if f == 4: sh, dps = g.ri(100, 5000) * 1000, round(g.ri(1, 30) / 100, 2); return NS(f'A company has {sh:,} ordinary shares and pays a dividend of ${dps} per share. Find the total dividend ($).', sh * dps)
    if f == 5: s, cos = g.ri(100, 900) * 1000, None; cos = g.ri(40, 80) * s // 100; return NS(f'Revenue ${s:,}; cost of sales ${cos:,}. Find the gross margin (%), to 1 d.p.', round((s - cos) / s * 100, 1), '%')
    if f == 6: inv, cos = g.ri(10, 90) * 1000, g.ri(100, 900) * 1000; return NS(f'Average inventory ${inv:,}; cost of sales ${cos:,}. Find inventory turnover (days), using 365 days, to 1 d.p.', round(inv / cos * 365, 1), 'days')
    if f == 7: tr, cs = g.ri(10, 90) * 1000, g.ri(100, 900) * 1000; return NS(f'Trade receivables ${tr:,}; credit sales ${cs:,}. Find trade receivables turnover (days), 365-day year, to 1 d.p.', round(tr / cs * 365, 1), 'days')
    pat, sh = g.ri(10, 900) * 1000, g.ri(100, 5000) * 1000; return NS(f'Profit after tax ${pat:,}; {sh:,} ordinary shares. Find earnings per share ($), to 3 d.p.', round(pat / sh, 3))
def ac_cost(g):
    f = g.ri(0, 6)
    if f == 0: oh, hrs = g.ri(10, 500) * 1000, g.ri(1, 50) * 1000; return NS(f'Budgeted overheads ${oh:,}; budgeted machine hours {hrs:,}. Find the overhead absorption rate ($ per machine hour), to 2 d.p.', round(oh / hrs, 2))
    if f == 1: p, vc, q = g.ri(20, 90), None, g.ri(100, 5000); vc = g.ri(5, p - 5); return N(f'Selling price ${p}, variable cost ${vc} per unit, {q:,} units sold. Find the total contribution ($).', (p - vc) * q)
    if f == 2: p, vc = g.ri(20, 90), None; vc = g.ri(5, p - 5); return NS(f'Selling price ${p}; variable cost ${vc}. Find the contribution to sales ratio (%), to 1 d.p.', round((p - vc) / p * 100, 1), '%')
    if f == 3: sp, ap, aq = round(g.ri(100, 900) / 100, 2), round(g.ri(100, 900) / 100, 2), g.ri(100, 5000); return NS(f'Standard price ${sp} per kg; actual price ${ap} per kg; {aq:,} kg bought. Find the material price variance ($, positive = favourable).', round((sp - ap) * aq, 2))
    if f == 4: sq, aq, sp = g.ri(100, 5000), g.ri(100, 5000), round(g.ri(100, 900) / 100, 2); return NS(f'Standard quantity {sq:,} kg; actual quantity {aq:,} kg; standard price ${sp}. Find the material usage variance ($, positive = favourable).', round((sq - aq) * sp, 2))
    if f == 5: sr, ar, hrs = g.ri(8, 30), g.ri(8, 30), g.ri(100, 5000); return N(f'Standard rate ${sr}/hour; actual rate ${ar}/hour; {hrs:,} hours paid. Find the labour rate variance ($, positive = favourable).', (sr - ar) * hrs)
    o, r_, p = g.ri(5, 50) * 1000, g.ri(10, 90) * 1000, g.ri(10, 90) * 1000; return N(f'Opening cash ${o:,}; budgeted receipts ${r_:,}; budgeted payments ${p:,}. Find the closing cash balance ($).', o + r_ - p)
AC_AS = [('double entry', 'every transaction is recorded with equal debits and credits'), ('trial balance', 'a list of balances that checks arithmetical accuracy'), ('suspense account', 'a temporary account used when the trial balance does not agree'), ('control account', 'a summary account used to check the ledgers'), ('bank reconciliation', 'a statement explaining the difference between the cash book and bank statement'),
 ('accruals concept', 'income and expenses are matched to the period they relate to'), ('prudence', 'not overstating assets or profit'), ('going concern', 'the business will continue to trade'), ('provision for doubtful debts', 'an estimate of receivables that may not be paid'), ('depreciation', 'allocating the cost of a non-current asset over its useful life'),
 ('appropriation account', 'shows how partnership profit is shared'), ('goodwill', 'the value of a business above its net assets'), ('share premium', 'the amount received for shares above nominal value'), ('retained earnings', 'profits kept in the company'), ('current ratio', 'current assets ÷ current liabilities')]
AC_A2 = [('absorption costing', 'charging all production overheads to products'), ('marginal costing', 'charging only variable costs to products'), ('contribution', 'selling price minus variable cost'), ('standard costing', 'setting expected costs and comparing actual results'), ('variance', 'the difference between standard and actual'),
 ('budgetary control', 'comparing actual results with budgets to control a business'), ('flexible budget', 'a budget adjusted for the actual level of activity'), ('net present value', 'discounted cash inflows minus the initial investment'), ('statement of cash flows', 'shows cash from operating, investing and financing activities'), ('consolidated financial statements', 'financial statements of a group as a single entity'),
 ('non-controlling interest', 'the share of a subsidiary not owned by the parent'), ('IAS 2', 'the standard on inventories: lower of cost and net realisable value'), ('IAS 16', 'the standard on property, plant and equipment'), ('limiting factor', 'a scarce resource that restricts output'), ('break-even chart', 'a graph showing costs and revenue against output')]
def accounting_as():
    g = R(701001); T = defs2(g, AC_AS); t = lambda *w: [x for x in T if any(k in x.get('_k', x['q']) for k in w)]
    TR = [('Purchases on credit', 'Purchases', 'Trade payables'), ('Credit sales', 'Trade receivables', 'Revenue'), ('Depreciation charge', 'Depreciation expense', 'Accumulated depreciation'), ('Irrecoverable debt written off', 'Irrecoverable debts', 'Trade receivables'), ('Owner’s drawings in cash', 'Drawings', 'Cash'), ('Rent paid by bank', 'Rent', 'Bank'), ('Loan received into the bank', 'Bank', 'Loan'), ('Goods returned by a customer', 'Sales returns', 'Trade receivables')]
    acs = sorted({x[1] for x in TR} | {x[2] for x in TR})
    return [('records', 'Recording and verifying accounts', t('double', 'trial', 'suspense', 'control', 'reconciliation') + [g.mc(f'{a}. Which account is debited?', d, acs) for a, d, c_ in TR] + [g.mc(f'{a}. Which account is credited?', c_, acs) for a, d, c_ in TR]),
            ('principles', 'Accounting principles and adjustments', t('accruals', 'prudence', 'going', 'doubtful', 'depreciation') + [x for x in gen(g, [ac_calc], 300) if 'provision' in x['q']]),
            ('partnerships', 'Partnerships', t('appropriation', 'goodwill') + [x for x in gen(g, [ac_calc], 400) if 'artner' in x['q']]),
            ('companies', 'Limited companies', t('premium', 'retained') + [x for x in gen(g, [ac_calc], 400) if 'share' in x['q']]),
            ('analysis', 'Analysis and interpretation', t('current ratio') + [x for x in gen(g, [ac_calc], 400) if any(w in x['q'] for w in ['margin', 'turnover'])])]
def accounting_a2():
    g = R(702001); T = defs2(g, AC_A2); t = lambda *w: [x for x in T if any(k in x.get('_k', x['q']) for k in w)]
    return [('costing', 'Absorption and marginal costing', t('costing', 'contribution', 'limiting', 'break-even') + [x for x in gen(g, [ac_cost], 300) if any(w in x['q'] for w in ['absorption', 'contribution'])]),
            ('standard', 'Standard costing and variances', t('standard', 'variance') + [x for x in gen(g, [ac_cost], 400) if 'variance' in x['q']]),
            ('budgets', 'Budgeting and budgetary control', t('budget') + [x for x in gen(g, [ac_cost], 400) if 'cash' in x['q']]),
            ('investment', 'Investment appraisal', t('present value') + [x for x in gen(g, [bz_fin], 400) if any(w in x['q'] for w in ['NPV', 'payback', 'ARR'])]),
            ('reporting', 'Financial reporting', t('cash flows', 'consolidated', 'controlling', 'IAS') + [x for x in gen(g, [ac_calc], 300) if 'earnings per share' in x['q'] or 'dividend' in x['q']])]

if __name__ == '__main__':
    build(11, 'business', 'alz', business_as()); build(12, 'business', 'a2z', business_a2())
    build(11, 'economics', 'ale', economics_as()); build(12, 'economics', 'a2e', economics_a2())
    build(11, 'accounting', 'ala', accounting_as()); build(12, 'accounting', 'a2a', accounting_a2())
