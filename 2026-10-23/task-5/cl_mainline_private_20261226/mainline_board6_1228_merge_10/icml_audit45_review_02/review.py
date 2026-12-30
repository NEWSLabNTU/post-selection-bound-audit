from pathlib import Path
from hashlib import sha256
from math import hypot,sqrt,isclose
from fractions import Fraction as F
from itertools import product
from statistics import median
import sys
base=Path(__file__).resolve().parent
p=base.parents[2]
print('Stdlib',sys.version,'no input beyond the named documents and program text, no experiment re-execution')
def check(tag,a,b):
    print(tag,'observed',a,'expected',b)
    if a!=b:raise ValueError(tag)
def eq(tag,a,b):
    print(tag,'observed',a,'expected',b)
    if not isclose(a,b,abs_tol=1e-9,rel_tol=1e-13):raise ValueError(tag)
def source(r,sha=None):
    by=(p/r).read_bytes()
    h=sha256(by).hexdigest()
    if sha is not None:check(r,h,sha)
    else:print('additional reference',r,h)
    return ['']+by.decode('utf-8-sig').splitlines()
J,R,T=[source(*x) for x in [["cl_mainline_private_20261226\\cl_dg_1227\\JUDGEMENT_ICML_AUDIT_S45_20261228.md","22e254c621e1d859548594531954c477006b362ddae7e1aa5cafa9b0b4bc1d24"],["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\icml_audit45_review_01\\ICML_AUDIT_AND_NOVELTY_S45_r2.md","f3bc7cc123084832dfc678bb786f4cb484c2aaf55b3af7c05b8144cd863a0931"],["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\MAINLINE_BOARD_6_20261228_r7_4.md","456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2"]]]
r,s=["cl1329_keyan11\\deep_1225\\sec4\\deliv\\DELIV_SEC4_20261226_r4.md","cl_mainline_operations_20261222\\CALIBRATION_COSINE_REVIEW_20261222_r2.md"]
A=source(r)
L=source(s)
asserted=A[next(i for i,a in enumerate(A) if a.startswith('C60 | sha |'))].split(' | ')[3]
C=source("cl1329_keyan11\\deep_1225\\sec4\\deep_sec4_01.py",asserted)
for line in J:
    if ' | line | ' in line:
        code,kind,name,n,syntax=line.split(' | ')
        pool={str(v[0]):a for v,a in zip([["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\icml_audit45_review_01\\ICML_AUDIT_AND_NOVELTY_S45_r2.md","f3bc7cc123084832dfc678bb786f4cb484c2aaf55b3af7c05b8144cd863a0931"],["cl_mainline_private_20261226\\mainline_board6_1228_merge_10\\MAINLINE_BOARD_6_20261228_r7_4.md","456a1af2a49cb2598ba682e4417f3534cc8206c8b3c8ef4418b0425f80ffd7a2"]],[R,T])}
        pool[r]=A
        pool[s]=L
        check(code+' quoted string in source line '+n,syntax.split('"')[1] in pool[name[3:]][int(n)],True)
for n,sub in [(51,"'N6|F0'"),(51,"'CG|F0'"),(390,'c_oof ='),(398,'S[m] - G[TEN[c_oof[f]]][m]'),(511,'need(use'),(577,'smean(seeds'),(587,"oof(G, G['S|F0']"),(589,"'oof'), d, U"),(591,'D.draw_means'),(616,"band(Tb, pos[m, sup, 'oof'])")]:
    check('source code '+str(n)+' '+sub,sub in C[n],True)
def row(i):return [s.strip() for s in T[i].split('|')[1:-1]]
check('AutoBot all / replaceable simultaneous fixed-rule comparison',row(174)[2:4],['0.689 [−1.566, 2.943]','0.811 [−1.854, 3.477]'])
check('old memo wrote the upper endpoint from other support','+0.689 [−1.566, 3.477]' in R[46],True)
check('all 4 point minima positive',[F(row(n)[2].split()[0])>0 for n in range(173,177)],[True]*4)
check('simultaneous positive lower ends for these 4 full-window minima',[row(n)[0] for n in range(173,177) if F(row(n)[2].split('[')[1].split(',')[0].replace('−','-'))>0],['Wayformer'])
check('controls','−3.739 [−5.182, −2.301]' in T[38],True)
check('fixed choice',row(205)[-1],'都是 CG')
check('reported cross-fold sensitivity',row(204)[-1],'−80.09 [−96.32, −65.31]')
G=F(row(118)[5].split()[0]);H=F(row(85)[4]);B=F(row(87)[4].split()[0]);S=F(row(117)[5].split()[0])
check('displayed S-CG point',S-G,-F('80.09'))
check('margin G-H, displayed precision',G-H,F('31.58'))
print('displayed point operands in mm',float(G),float(H),float(B),float(S))
print('Synthetic finite worlds. No empirical estimates.')
# Same marginal actions and outcomes for the tested policies, different relationship to an observable X.
# For given X, geometric median on the line x=4 gives optimum L1 in y. Menus include no change.
def dist(u,v):return hypot(u[0]-v[0],u[1]-v[1])
def avg(x):return sum(x)/len(x)
for a in (1.5,3):
    for signal in ('already known','candidate reveals'):
        worlds=[(x,x if signal=='already known' else e,w) for x,e,w in product((-1,1),repeat=3)]
        loss=[]
        for x,s,w in worlds:
            u=(4,a*s);q=(4,0);zero=(0,0)
            A=[zero,(4,3*s)];D=[zero,(4,3*w)]
            d=min(A,key=lambda k:dist(q,k))
            t=min(D,key=lambda k:dist(q,k))
            q0=(4,median([a*j for i,j,_ in worlds if x==i]))
            q1=(4,median([a*j for i,j,_ in worlds if (x,s)==(i,j)]))
            loss.append((dist(u,q),dist(u,d),dist(u,t),dist(u,q0),dist(u,q1),min(dist(u,k) for k in A)))
        q,s,d,l0,l1,la=map(avg,zip(*loss))
        key=str(a)+' '+signal
        print('loss (q, S, donor, unrestricted cheap, unrestricted rich, best allowed menu)',key,q,s,d,l0,l1,la)
        check(key+' (S vs q, S vs donor, value of information)',(q-s,d-s,l0-l1),(2*a-3,a,0 if signal=='already known' else a))
        check(key+' decomposition for losses',q-s,(q-l0)+(l0-l1)-(la-l1)-(s-la))
# Calibration sensitivity. One frame replicated, arbitrary achievable outputs. Fixed action scorer not assumed.
# An exact menu winner under P has residual vector +/- (native risk - H) times unit translation.
r=250.;u=(r,0);g,h,b=map(float,(G,H,B))
for t in [10.,31.58,40.]:
    cx=(r*r+t*t-(r-b)**2)/(2*r)
    c=(cx,sqrt(t*t-cx*cx))
    for e in [1,-1]:
        m=[(0,0),(r-e*(r-h)*cx/t,-e*(r-h)*c[1]/t)]
        native=min(dist(u,k) for k in m)
        cal=min(dist(u,(k[0]+c[0],k[1]+c[1])) for k in m)
        print('constructed t, sign, B, H, CG(P), H_C, gap',t,e,r-dist(c,u),r-native,g,dist(c,u)-cal,cal-(r-g))
        eq('same B',r-dist(c,u),b)
        eq('same H',r-native,h)
        eq('attains one endpoint',cal-(r-g),g-h-e*t)
print('Approximate dual K={0}, u=3, v=1, z=0.')
check('(R, aim + epsilon, output distance)',(3-abs(3-1),0+3,abs(1)),(1,3,1))
print('RESULT: PASS')