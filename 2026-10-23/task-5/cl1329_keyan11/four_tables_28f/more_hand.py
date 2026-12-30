"""28F second independent micro ledger. No files or RNG."""
import numpy as np
from table2 import Seed,Row,Reference,draw_pin
from extensions import Layer,Pool,Arm,ArmSeed

MODELS=('AutoBot','NDPNet','Wayformer')
SEEDS=('20261006','20261007','20261008')
GATES=((True,False,True),(True,True,True),(False,True,True))
SIZE=(0,14,15,31,32,44,45,64,65,66,67,68)
SPEED=(0,None,.5,4.999,.1,5.,.3,.1,.2,5.,.1,.1)
LEVEL=(0,0,4,8,0,9,0,0,0,9,0,0)
KEYS=tuple('micro'+str(i) for i in range(12))
FOLD=tuple(i%5 for i in range(12))
BASE=tuple(range(12))
DRAWS=(BASE,tuple(8 if k in (8,10,11) else k for k in BASE),
            tuple(11 if k in (8,10,11) else k for k in BASE))

def build():
    M=np.array(DRAWS,dtype='<i8')
    pin=draw_pin(M)
    pools={};leg={};own={};batches={};arms={}
    for a,m in enumerate(MODELS):
        items=[]
        for key,n in zip(KEYS,SIZE):
            all_ids=tuple('p'+str(h) for h in range(n))
            bound=14 if a==0 else 31
            left,right=all_ids[:bound],all_ids[bound:]
            menu=tuple((u,v) for u in left for v in right)
            items.append(Pool(key,'ego',all_ids,left,right,menu,bool(menu)))
        pools[m]=tuple(reversed(items))
        leg[m]=tuple(x.legal for x in items)
        own[m]=tuple(x.eligible for x in items)
        seeds=[];cols=[]
        for j,seed in enumerate(SEEDS):
            rows=[];rr=[]
            passed=GATES[a][j]
            for i,r in enumerate(items):
                gain=1 if i<6 else 2 if i<8 else 3
                rows.append(Row(r.key,FOLD[i],r.eligible,r.legal,10, (10-gain,)*len(r.legal)))
                # Contrasts on high-count windows. Middle impacts weights but is not an endpoint.
                c=((2,-1,4,6),(6,-1,4,2),(5,-1,5,5))[a][i-8] if i>=8 else 0
                n=(1,-3,1,1)[i-8] if i>=8 else 0
                if not passed:c,n=100,100
                b=12 if a!=2 else 1
                rr.append(Arm(r.key,FOLD[i],r.eligible,b,b-c,b-n))
            seeds.append(Seed(m,seed,passed,tuple(rows),pin if a==1 else None))
            cols.append(ArmSeed(m,seed,passed,'increment' if a==2 else 'total',tuple(reversed(rr))))
        batches[m]=tuple(seeds);arms[m]=tuple(cols)
    ref=Reference(KEYS,FOLD,dict(zip(MODELS,GATES)),leg,own,KEYS[4:])
    proof=tuple(Layer(k,'NDPNet',f,h) for k,f,h in zip(KEYS,FOLD,LEVEL))
    return ref,batches,M,pin,pools,dict(zip(KEYS,SPEED)),proof,arms
