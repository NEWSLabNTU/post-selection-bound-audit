"""Finite synthetic enumeration using rational realized gains and independent ranking by distances. No data reads."""
import math,sys,platform
from fractions import Fraction as F
import statistics as st
print('Python',sys.version,platform.system())
def mean(a):
    a=list(a); return F(sum(a),len(a))
def calc(j):
    J=201
    groups=[i for i in [-1,0,1] for _ in range(J)]
    speed=[1+i for i in groups]
    def neighbors(v):return [groups[k] for k in sorted(range(len(groups)),key=lambda k:(abs(v-speed[k]),k))[:j]]
    h=[x-st.median(neighbors(v)) for x,v in zip(groups,speed)]
    shapes={'R':[x-st.median(groups) for x in groups], 'E':[x-st.median(h) for x in h]}
    table=[]
    for v in [0,1,2]:
        local=neighbors(v)
        shapes['L']=[x-st.median(local) for x in local]
        m0,m1=4+st.median(groups),4+st.median(local)
        truth=(m1,0)
        menu=[(m1+1,0),(m1,F(4,5))]
        V={};I={};on=[]
        for i,center in enumerate([m0,m1]):
            for j0,r in shapes.items():
                key=j0+str(i)
                rsk=lambda a:math.fsum(math.dist(a,(center+x,0)) for x in r)/len(r)
                costs=[rsk(a) for a in menu]
                assert abs(costs[1]-costs[0])>1.e-6
                pick=min(range(2),key=costs.__getitem__)
                I[key]=pick
                on.append(int(rsk((0,0))>costs[pick]))
                V[key]=m1-[1,F(4,5)][pick]
                assert abs(math.dist(menu[pick],truth)-(m1-V[key]))<1.e-12
        print('speed',v,'m0 m1',m0,m1,'expected all gates one observed',on,'chosen 0 or 1',I,'rational realized gain',*(str(V[k]) for k in V))
        assert all(on)
        table.append(V)
    vv={k:mean(r[k] for r in table) for k in table[0]}
    for s in 'RE':
        for t in ['E','L'] if s=='R' else ['L']:
            a,b=vv[s+'0'],vv[s+'1']
            c,d=vv[t+'0'],vv[t+'1']
            x,y=b-a,d-c
            h,k=c-a,d-b
            g=y-x
            target=(F(-1,15),F(1,15),F(1,15),F(1,5),F(2,15)) if s=='R' else (F(1,15),F(1,15),0,0,0)
            print(s+t,'C0 C1 shape0 shape1 interaction expected',*target,'observed',x,y,h,k,g,'paths',x+k,h+y,'symmetric',(x+y)/2,(h+k)/2)
            assert (x,y,h,k,g)==target and g==k-h and d-a==x+k==h+y==x+h+g
            # What cancels when we use a direct forecast change as a reference?
            direct=[mean(r) for r in [[4+i-abs(i) for i in [-1,0,1]],[4+i for i in [-1,0,1]]]]
            excess=[direct[0]-a,direct[1]-b,direct[0]-c,direct[1]-d]
            print('direct gain changes by',direct[1]-direct[0],'interaction of excess realized loss expected',-g,'observed',excess[3]-excess[2]-excess[1]+excess[0])
            assert excess[3]-excess[2]-excess[1]+excess[0]==-g
    return vv
for j in [201,101]:
    print('J',j)
    print('mean',calc(j))
print('Reversal test uses 3 fixed groups with constant residuals and no within-group uncertainty. Both donor counts checked.')