"""Counterfactual gate arithmetic on an identical menu. python -B -u gate.py.
All inputs specified here. One scalar coordinate along one axis, repeated as 30 frames. No statistical gate."""
from fractions import Fraction as F
from statistics import median
from itertools import chain
import sys
print('Python',sys.version)
def ave(q):return sum(q,F())/len(q)
def J(q,d):return ave([abs(u-d) for u in q])
def R(x):return x if isinstance(x,F) else F(str(x))
def check(name,local,ys,menu,expected):
    q=[[R(x)]*201 for x in local]
    pool=list(chain.from_iterable(q));b0=median(pool)
    horizon=[R(x) for x in menu]
    vec=[]
    print(name,'donors',len(pool),'median',b0,'actions',horizon,'tau=0')
    for t,u in zip(q,map(R,ys)):
        m=median(t)
        c=[m+(x-b0) for x in pool]
        Q,C,M,P=(min(horizon,key=lambda d:J(k,d)) for k in (t,c,[m],pool))
        sq=J(t,0)-J(t,Q);sp=J(pool,0)-J(pool,P)
        A=int(sq>0);Ap=int(sp>0)
        G=lambda d:abs(u)-abs(u-d)
        T=A*(G(C)-G(M));H=A*(G(Q)-G(C));K=A*(G(C)-G(P))
        gate=(A-Ap)*G(P);whole=A*G(Q)-Ap*G(P)
        assert H+K+gate==whole and T+H==A*(G(Q)-G(M))
        print('local m',m,'u',u,'Q C M P',Q,C,M,P,'scores',sq,sp,'masks',A,Ap,'G_Q G_P',G(Q),G(P),'T H K gate whole',T,H,K,gate,whole)
        vec.append((T,H,K,H+K,gate,whole))
    avg=list(map(ave,zip(*vec)))
    print('avg T,H,K,H+K,gate,whole observed',[str(x) for x in avg],'expected',[str(x) for x in expected])
    assert avg==expected
check('Ranking improves but using own gates reverses', [8,0,2],[5.2,2,2],[2,8],[0,0,F(2,15),F(2,15),F(-2,3),F(-8,15)])
check('All actions identical but applying the gate matters', [4,0,2],[4,-2,2],[2,8],[0,0,0,0,F(2,3),F(2,3)])
# Same winning action in the second example. Only the decision to activate changes the realized loss.
print('Exact identities verified. This is not fitted data.')
