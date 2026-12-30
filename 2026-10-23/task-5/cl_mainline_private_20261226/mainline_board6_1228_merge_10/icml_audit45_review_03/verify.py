"""Internal audit. No evaluation examples, individual predictions, raw draws or model calls."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
from itertools import product
import re
root=Path(__file__).resolve().parent.parents[2]
sources=[["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_FOUR_TERM_SPLIT_20261228.md","634fbd30da3e8d238433f05f307fb7f4706b8f9a84c30aa133d5431329505403"],["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\icml_audit45_review_02\\ICML_AUDIT_AND_NOVELTY_S45_r3_3.md","9931fbabbc856534caa337156d52ebda16d49471eaa663842e28117581f9c35f"],["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\MAINLINE_BOARD_6_20261228_r7_4.md","456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2"],["cl_mainline_operations_20261222\\CALIBRATION_COSINE_REVIEW_20261222_r2.md","96a9d6190e283a2c40f25754f7b4f13901cf8ef7312abff088cdb0ca49ddc633"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md","7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"],["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md","5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"],["cl1329_keyan11\\deep_1225\\sec4\\deliv\\DELIV_SEC4_20261226_r4.md","d89388875b31763a09f91fcb7fbbe91cd49a1a4342097dab4fbf200faef2e013"],["cl1329_keyan11\\deep_1225\\sec4\\deep_sec4_01.py","e441bec0d7a96128c22b547147cb01e51491ba190ac3eb5081b2a6ecaf29d5e0"],["cl1329_keyan11\\deep_1225\\deep_02.py","72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"],["cl_mainline_board6_20261225\\MAINLINE_BOARD_6_20261226_r5.md","219ce4e0354e463863510de749b39f36405fb6e337ea385134a5a50d91468506"],["cl_mainline_private_20261226\\cl_dg_1227\\CLAIMS_JUDGEMENT_FOUR_TERM_SPLIT_20261228_2.txt","f06d757ac6b43ac26f1949776a8141de7c4027f96c608645be3531801ffb66be"]]
count=0
def check(tag,got,want):
    global count
    print(tag,'observed=',got,'expected=',want)
    if got!=want: raise ValueError(tag)
    count+=1
def dec(v): return round(float(v),8)
for i,(p,h) in enumerate(sources,1):
    check('C%02d'%i,sha256((root/p).read_bytes()).hexdigest(),h)
T=['']+(root/sources[2][0]).read_text('utf-8-sig').splitlines()
def row(n):return [x.strip() for x in T[n].split('|')[1:-1]]
def nums(s):return tuple(map(Q,re.findall(r'-?\d+(?:\.\d+)?',s.replace('−','-'))))
def cell(n,j):return nums(row(n)[j])
def qq(s):return tuple(map(Q,s.split()))
def pretty(v):return tuple(map(dec,v))
# Compare displayed cells to the cited review, and the expressly labelled original board.
check('support labels',(row(82)[4].startswith('DenseTNT'),row(114)[5].startswith('DenseTNT')),(True,True))
h=cell(85,4)[0]
g=cell(118,5)
c=cell(119,5)
s=cell(117,5)[0]
v=cell(91,4)
ra,rc=[tuple(map(Q,m)) for m in re.findall(r'(\d+\.\d+) 倍 \[(\d+\.\d+), (\d+\.\d+)\]',T[129])]
check('H CG C formalS',pretty((h,g[0],c[0],s)),(66.14,97.72,90.85,17.63))
check('ratio S replay',v,qq('.221 .188 .254'))
check('CG lower endpoint',g[1],Q('81.54'))
check('relative gap CG',pretty(a-1 for a in ra),(.477,.241,.736))
check('relative gap C',pretty(a-1 for a in rc),(.374,.135,.634))
check('relative replay gap',pretty(1-v[i] for i in (0,2,1)),(.779,.746,.812))
check('native menu lower comparison mm',pretty((g[0]-h,c[0]-h)),(31.58,24.71))
check('approx inputs agree at print precision',all(abs(a/h-b)<Q(1,1000) for a,b in [(g[0],ra[0]),(c[0],rc[0])]),True)
print('point only: replay, H-replay, CG-replay, CG-formal S, gap fraction from mm and from ratios',pretty((v[0]*h,(1-v[0])*h,g[0]-v[0]*h,g[0]-s,(g[0]-h)/(g[0]-h*v[0]),(ra[0]-1)/(ra[0]-v[0]))))
check('identity normalized',ra[0]-v[0],(ra[0]-1)+(1-v[0]))
check('formal vs replay gap not interchangeable',v[0]*h!=s,True)
gaps=[cell(118,j)[0]-cell(85,i)[0] for i,j in enumerate((1,2,3,5,6),1)]
print('own eligible only, in board order G-H',pretty(gaps))
check('positive G-H NDPNet,Wayformer,AutoBot,DenseTNT,MTR',tuple(t>0 for t in gaps),(False,False,False,True,False))
check('Wayformer all-window contrast',cell(162,2),qq('.983 .391 1.577'))
# Marginal quantile to count implication. Does not reconstruct any actual bootstrap rows.
n=20000
ix=Q(1,40)*(n-1)
bad=int(ix)+1
g0,a0=Q('81.5'),Q('1.24')
check('quantile position 0-based',ix,Q('499.975'))
check('conservative cutoffs',g[1]>g0 and ra[1]>a0,True)
check('minimum intersection count',n-2*bad,19000)
print('conditional on common draws, mm floor',g0*(1-1/a0),dec(g0*(1-1/a0)))
check('conservative mm bound',g0*(1-1/a0)>Q('15.7'),True)
w=ix-int(ix)
def lerp(x,y):return x*(1-w)+w*y
check('synthetic quantile counterexample (G,H)=(2,3)x500 or (1.02,1)x19500', (lerp(Q(2,3),Q('1.02'))>1,lerp(-1,Q('.02'))<0),(True,True))
# Exact risks over a finite uniform population, zero one-axis coordinates elsewhere.
def audit(y,cheap,menus,actions,q):
    n=len(y)
    rich=list(zip(cheap,menus))
    def risk(out):return Q(sum(abs(a-b) for a,b in zip(y,out)),n)
    def best(keys,restricted):
        total=0
        for key in set(keys):
            ids=[i for i in range(n) if keys[i]==key]
            choices=menus[ids[0]] if restricted else [y[i] for i in ids]
            total+=min(sum(abs(y[i]-a) for i in ids) for a in choices)
        return Q(total,n)
    rq,r0,r1,rm,rs,rh=risk(q),best(cheap,False),best(rich,False),best(rich,True),risk(actions),Q(sum(min(abs(b-a) for a in m) for b,m in zip(y,menus)),n)
    u,i,m,e,f=rq-r0,r0-r1,rm-r1,rs-rm,rm-rh
    ok=min(u,i,m,e,f)>=0 and rq-rs==u+i-m-e and rs-rh==e+f and m==rh-rq+u+i+f and m>=rh-rq and u+i>=rq-rs
    return ok,(rq,rs,rh),(r0,r1,rm),(u,i,m,e,f)
for tag,x,expect in [('predictable',[0,0,1,1],(2,0,1,2,0)),('independent',[0,1,0,1],(0,0,1,0,2))]:
    good,seen,ideal,terms=audit([1,1,5,5],x,[(0,6)]*4,[6]*4,[4]*4)
    check(tag+' r(q),r(S),rH, identities',(seen,good),((2,3,1),True))
    print(tag,'r0 r1 rA',ideal)
    check(tag+' U I M E F',terms,expect)
nworld=viol=0
for y in product((-2,0,1,5),repeat=4):
    for x in ((0,0,0,0),(0,0,1,1),(0,1,0,1),(0,1,2,3)):
        for ms in product(((0,-2),(0,3)),repeat=4):
            q=[2 if t%2==0 else -2 for t in x]
            s=[min(menu,key=lambda a:abs(a-z)) for z,menu in zip(q,ms)]
            nworld+=1
            viol+=int(not audit(y,x,ms,s,q)[0])
check('finite worlds count / exceptions',(nworld,viol),(16384,0))
u=(10,1);d=(1,-2)
def sign(v):return (v>0)-(v<0)
check('inner product, squared sums, ADE before/after, g',(sum(i*j for i,j in zip(u,d)),sum(i*i for i in u),sum((i-j)**2 for i,j in zip(u,d)),Q(sum(map(abs,u)),2),Q(sum(abs(i-j) for i,j in zip(u,d)),2),Q(sum(sign(i)*j for i,j in zip(u,d)),2)),(8,101,90,Q('5.5'),6,Q('-.5')))
check('overshoot u=1 d=3: g>0 yet harmful',(sign(1)*3,abs(1)-abs(1-3)),(3,-1))
check('one-axis D<=g with zero residual',sum(abs(i)-abs(i-j)>sign(i)*j for i,j in product(range(-10,11),repeat=2)),0)
print('PASS',count,'comparisons. Only published-internal rounded aggregates and synthetic populations.')
