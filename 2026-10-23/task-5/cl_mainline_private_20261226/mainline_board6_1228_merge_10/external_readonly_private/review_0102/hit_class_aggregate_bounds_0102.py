"""Discussion only. Inputs: previously reported aggregate Markdown tables and hand examples.
No raw scores, trajectory arrays, targets, fitting, resampling, remote access or mutation.
Rows are 1-based, columns use split('|') with the leading empty field in these tables.
"""
from decimal import Decimal as D
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from math import sqrt
ROOT = Path(__file__).resolve().parents[1]
FILES = {
    "483": "choice_pair_0101/AUTOBOT_WOMD_OUT_IN_SPLIT.md",
    "485": "WITHHELD_INPUTS/record_015",
    "507": "review_0102/AutoBot_private/AUTOBOT_WOMD_METHOD_LEVEL.md",
    "508": "review_0102/AutoBot_private/AUTOBOT_WOMD_HIT_COMPOSITION_r2.md",
    "509": "WITHHELD_INPUTS/record_v2_74a457e41a238aeaeecf37d9",
    "550": "review_2133/DELIVERY_CC_SUPP02_SUPP03_SUPP04_20270101_PRIVATE.md",
    "551": "review_2133/DELIVERY_CC_SUPP05_20270101_PRIVATE.md",
    "552": "choice_pair_0101/AUTOBOT_WOMD_OUT_IN_SPLIT_SUPPLEMENT.md",
    "553": "WITHHELD_INPUTS/record_v2_2569d669c16f53c461f6a84a"
}
tables = {int(k): (ROOT / p).read_text(encoding="utf-8-sig").splitlines() for k,p in FILES.items()}

def num(doc, line, col=5):
    return D(tables[doc][line-1].split('|')[col].strip().split()[0].replace('−','-'))

def point(name, rows, within, all_gain, exact_pair, col_only, neither, uniform, best_row, best_pair):
    # E is over all windows at original weights. Every contribution has S-inactive windows set to 0.
    # p* = best replacement, clipped to zero for best_pair only.
    # Non-pair match, uniform dropping p*: lower bound = E[miss*(g-A)].
    # K >= rows, best_pair >= g_p*, exact_pair includes exactly E[hit*(g_p* - A)].
    lo = all_gain-exact_pair
    hi = lo+(best_pair-uniform-exact_pair)/(rows-1)
    # Row missed, uniform dropping the row containing p*. The best row need not contain p*.
    row_diff = col_only+neither
    upper = row_diff+(best_row-uniform)/(rows-1)
    print(f"{name} m={rows} four_within={within} total={all_gain} exact={exact_pair} pair_lb={lo:.6f} pair_ub={hi:.6f} row_raw={row_diff:.6f} row_ub={upper:.6f}")

print("Published point inputs, no new interval. Unit mm. Rounded inputs stay rounded.")
point("AutoBot/WOMD/native",14,num(508,113,3),num(508,115,2),num(508,109,2),
      num(552,511),num(552,515),num(483,285,4),num(552,484),num(552,482))
point("NDPNet/WOMD/native",31,num(509,281),num(553,101),num(553,69),
      num(553,85),num(553,93),num(485,12),num(553,59),num(553,57))
for menu,t,a,u,w in [("native",249,47,184,70),("calibrated",230,32,167,31)]:
    point("Wayformer/nuPlan/"+menu,31,num(551,w),num(550,t,8),num(550,t-4,8),
          num(550,t-2,8),num(550,t-1,8),num(550,a),num(550,u),num(550,u+3))
f=lambda i:num(507,i,2)
print(f"AutoBot speed2 A-D seeds={f(36)},{f(129)},{f(222)} combined={f(315)} share08={f(222)/(f(36)+f(129)+f(222)):.6f} D_pooled_minus_loo={f(212)-f(213)} A_pooled_minus_loo={f(217)-f(218)}")
print("Hand examples only. No study observations follow.")
# True return matrix ((1/5,-5,-5),(-5,1/10,0)). A score shift of +2 cannot make -5 win.
# Independent mean-zero unit-variance additive noises. Last action has reflected distribution.
z = [(F(-1,2),F(4,5)),(F(2),F(1,5))]
p = [F(0) for _ in range(3)]
for (x,px),(y,py),(v,pv) in product(z,repeat=3):
    values=[F(1,5)+x,F(1,10)+y,-v]
    p[values.index(max(values))]+=px*py*pv
print(f"Equal variance, nonexchangeable p(best,better_neither,worse_neither)={tuple(map(float,p))} W={float((p[1]-p[2])/20):.6f}")
# Unit vectors, two futures measured from the origin. Competitor set includes no action.
actions=[(1,0),(0,1),(0,-1),(0,1),(0,-1),(-1,0)]
means=[0.]*6
w=total=0.
for future,prob in [(1,.6),(-1,.4)]:
    gains=[1-sqrt((future-x)**2+y**2) for x,y in actions]
    means=[a+prob*b for a,b in zip(means,gains)]
    best=gains.index(max(gains))
    def cls(j):
        return (j//3==best//3,j%3==best%3)
    peers=[g for j,g in enumerate(gains) if cls(j)==cls(0)]
    w+=prob*(gains[0]-sum(peers)/len(peers))
    total+=prob*(gains[0]-sum(gains)/len(gains))
print(f"Bayes-optimal equal steps E(g)={tuple(round(x,6) for x in means)} S-A={total:.6f} W={w:.6f} composition={total-w:.6f}")
s=[10,11,14]
print(f"Uniform among eligible two-flank peers, gain equals length. Only 11 qualifies. Raw={s[1]-(s[0]+s[2])/2:.6f}, centered=0.")
