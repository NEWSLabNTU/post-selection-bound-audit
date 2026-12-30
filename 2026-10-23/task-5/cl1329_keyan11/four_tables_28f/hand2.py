"""28F fresh T2 fixtures. No input files or external calls."""
import numpy as np
from table2 import Reference, Seed, Row, draw_pin

NAMES=('AutoBot','NDPNet','Wayformer')
K=('a','b','c','d','e')
F=(0,1,2,3,4)
G=((True,False,True),(True,True,True),(False,True,True))
# (native error, R gains). A distinct third seed at AutoBot/a.
RAW=(
    ((10,(4,-2)),(20,(6,0,-2,2)),(30,(-2,0,-1)),(8,(1,)),(9,())),
    ((18,(8,-1,0,4)),(12,(3,-3)),(40,(4,5,2)),(9,()),(7,(1,))),
    ((7,(1,0,-2)),(14,(6,-3,1)),(21,(2,3,1)),(6,(2,)),(7,(2,))),
)
DRAWS=((0,0,0,3,4),(2,2,2,2,2),(0,1,2,2,3),(1,1,1,0,0),(4,3,1,0,2))
def sample(i,j,k):
    e,g=RAW[i][k]
    if not G[i][j]:return (60, (50,)*len(g))
    if (i,j,k)==(0,2,0):return 10,(0,6)
    return e,g

def fixture():
    gates=dict(zip(NAMES,G))
    legal={m:tuple(tuple(('out','in'+str(t)) for t in range(len(g))) for e,g in RAW[i])
           for i,m in enumerate(NAMES)}
    flags={m:tuple(bool(g) for e,g in RAW[i]) for i,m in enumerate(NAMES)}
    ref=Reference(K,F,gates,legal,flags,K[:3])
    M=np.asarray(DRAWS,dtype='<i8')
    pin=draw_pin(M)
    batches={}
    for i,m in enumerate(NAMES):
        seeds=[]
        for j,seed in enumerate(('20261006','20261007','20261008')):
            rows=[]
            for k in range(len(K)):
                e,g=sample(i,j,k)
                rows.append(Row(K[k],F[k],flags[m][k],legal[m][k],e,tuple(e-x for x in g)))
            if (i,j)!=(1,0):rows.reverse()
            seeds.append(Seed(m,seed,G[i][j],tuple(rows),pin if i==1 else None))
        batches[m]=tuple(seeds)
    return ref,batches,M,pin
