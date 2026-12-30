"""Local, no labels. Reproduce arithmetic and test scientific interpretation with constructed inputs.
From T5: python -B -u cl_mainline_private_20261226\mainline_board6_1228_merge_10\icml_audit45_review_05\\audit_r2.py (use new output location).
"""
from fractions import Fraction as Q
from statistics import median,mean
from pathlib import Path
from hashlib import sha256
import re,sys,ast
root=Path(__file__).resolve().parent.parents[2]
inputs=["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md","cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md","cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md","cl_mainline_owner_20261225\\OWNER_SELECTOR_STANDARD_AND_NUPLAN_ORIGIN_2332_20261225.txt","cl_mainline_owner_20261227\\OWNER_REOPEN_SELECTOR_0017_20261229.txt","cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl298_core.py","cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl253_core.py","cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\native.py","cl_mainline_private_20261226\\cl_dg_1227\\supp04_sim_record_20261229.txt","cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\icml_audit45_review_04\\FUTURES_AND_CEILINGS.md","cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\MAINLINE_BOARD_6_20261228_r7_4.md","cl_mainline_consult_second_use_20261226\\exec\\QUESTION.md","cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\analysis_core.py","cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl245_core.py","cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl244_core.py","cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl259_core.py","cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl248_core.py","cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl243_core.py","cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl240_core.py"]
known={"cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\icml_audit45_review_04\\FUTURES_AND_CEILINGS.md":"1252e6b4f89ba71ee62ca798634e670993e9eefe235745d649d259a50ea29b35","cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\MAINLINE_BOARD_6_20261228_r7_4.md":"456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2","cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md":"437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e","cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md":"f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519","cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md":"7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752","cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md":"5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"}
print(sys.version, 'stdlib. No random draws. All examples synthetic and exact unless labelled.')
for i,p in enumerate(inputs):
    h=sha256((root/p).read_bytes()).hexdigest()
    print('REF',i,h,'expected',known.get(p,'local input identification only'))
    assert p not in known or h==known[p]
def lines(k): return (root/inputs[k]).read_text(encoding='utf-8-sig').splitlines()
num=0
def ck(k,value,ref):
    global num
    print(k,'observed',value,'expected',ref)
    assert value==ref,k
    num+=1
def fmt(a):return ', '.join(f'{float(x):+.7f}' for x in a)
def rows(t,n):return [x.strip() for x in t[n-1].strip('|').split('|')][1:]
def val(s):return Q(s.split()[0].removesuffix('（未交带）').replace('−','-'))
b=lines(11)
names=['NDPNet','Wayformer','AutoBot','DenseTNT','MTR']
idx=[0,1,2,4,5]
ck('board row order', [rows(b,114)[i].split()[0] for i in idx],names)
h=list(map(val,rows(b,85)))
d=[val(rows(b,123)[i]) for i in idx]
scale=[100*y/x for x,y in zip(h,d)]
print('WOMD, each own replaceable set, H and registered paired difference display rows; percent, signed')
for k,x,y,z in zip(names,h,d,scale):print(k,fmt((x,y,z)))
ck('max', (names[scale.index(max(scale))],round(float(max(scale)),1)), ('AutoBot',3.1))
ck('min', (names[scale.index(min(scale))],round(float(min(scale)),1)), ('DenseTNT',-121.1))
j=(root/r'cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_FUTURES_PAIRED_ARMS_20261229.md').read_text(encoding='utf-8-sig').splitlines()
v=[Q(l.split('|')[2].split()[0]) for l in j if re.match(r'^\| (原选择器 S|原直接修正 CG|多未来选择器|多未来直接修正) ',l)]
s,c,w,r=v
ck('6000 display W-CG W-R W-S R-CG interaction milliscale (not mm)',tuple(1000*x for x in [w-c,w-r,w-s,r-c,w-s-r+c]),(126,-130,181,256,-75))
sim=lines(9)
diff=[]
for start in (36,38,40,42,44,46,48,50):
    raw=sim[start-1]; di=ast.literal_eval(raw[raw.index('{'):raw.index('}')+1])
    s,c,w,r=[Q(str(di[k])) for k in ('S','CG','选','修')]
    l=sim[start]; comp=[Q(re.search(k+r' ([+-]\d+\.\d+)',l).group(1)) for k in ('旧','甲','乙','丙')]
    old,f1,f2,f3=comp
    print(raw[:raw.index('{')],'reported old,F1,F2,F3,interact =',fmt(comp+[f2-f3]),'arm W-CG',fmt([w-c]))
    ck('identity to independent display precision (2 x 0.0001)', abs(f1-old-f2+f3)<=Q(2,10000),True)
    ck('two arms vs paired display rows within 3 rounding halves', max(abs(x-y) for x,y in zip(comp,(s-c,w-r,w-s,r-c)))<=Q(15,100000),True)
    diff.append(f1)
print('max abs F1 difference between 90/24 and 180/8, unpaired displays',fmt([max(abs(x-y) for x,y in zip(diff[:4],diff[4:]))]))
# OOF calibration. Scalar embedding, P10/P3 same stratum. K=(a,b), f donor, g,h fitting. E=P-y; const X; lambda=1.
def fit(a,b,f,strict):
    E=list(map(Q,[a,b,f,0,0]))
    def R(k,B):return E[k]-median([x for i,x in enumerate(E) if i not in set(B)|{k}])
    K={0,1}; u=-R(2,K); p=-mean([R(k,K|({2} if strict else set())) for k in [3,4]])
    return u,p,u-p,-R(2,set())
for strict in [False,True]:
    ck('donor f=0 strict='+str(strict),fit(0,0,0,strict),(0,0,0,0))
    ck('donor f=2 strict='+str(strict),fit(0,0,2,strict),(-2,0 if strict else 1,-2 if strict else -3,-2))
    ck('change only K labels, u,p,eps stable vs Rout unsafe',fit(10,10,2,strict),(-2,0 if strict else 1,-2 if strict else -3,3))
# Geometric median downstream. Coordinates in mm for solver examples. Scalar embedded in 30 identical 2-D frames.
def loss(t,x):return mean(abs(z-x) for z in t)
def score(t,x):return loss(t,0)-loss(t,x)
def real(y,d,m):return abs(y-m)-abs(y-d)
def gap_bound(t,x):
    g=sum((x>z)-(x<z) for z in t)
    g=Q(((g>0)-(g<0))*max(0,abs(g)-t.count(x)),len(t))
    return max(g*(x-z) for z in t)
for t,m,g in [([4,1,1],1,1),([-2,1,1],1,Q(1,3)),([5,2,2],2,2)]:
    t=list(map(Q,t)); ck('property 41',(median(t),score(t,median(t))),(m,g))
ck('property 44',(real(0,Q(1,10),1),real(0,Q(1,10),Q(1,10))),(Q(9,10),0))
t=[Q(2)]*200;d=Q(1,2);x=1;y=Q(9,10)
ck('property 42 necessary test passes at nonoptimum',score(t,x)>=max(0,score(t,d)),True)
ck('score, gap certificate, real at x vs exact',(score(t,x),gap_bound(t,x),real(y,d,x),real(y,d,median(t))),(1,1,Q(-3,10),Q(7,10)))
t=[Q(1)]*100+[Q(3)]*100;d=Q(3,2)
ck('two solutions share optimality; action effect flips',[(score(t,x),gap_bound(t,x),real(1,d,x)) for x in [1,3]],[(1,0,Q(-1,2)),(1,0,Q(3,2))])
t=[Q(1)]*120+[Q(3)]*80
ck('Q exactly correct, realized positive possible', (score(t,3),real(3,3,1),mean(real(y,3,1) for y in t)),(Q(3,5),2,Q(-2,5)))
# Same center, same two actions; shape alone changes the choice.
t=[Q(-2)]*80+[Q(1)]*120
menu=(Q(2,5),Q(13,10))
ck('center at 1, Q scores vs point scores',([score(t,x) for x in menu],[score([median(t)],x) for x in menu]),([Q(2,25),Q(-1,10)],[Q(2,5),Q(7,10)]))
# Stronger joint example in another script. Exact checks of simple center collapse.
print('PASS',num,'checks')