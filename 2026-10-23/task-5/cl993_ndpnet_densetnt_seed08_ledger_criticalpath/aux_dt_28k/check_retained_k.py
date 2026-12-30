"""Only new scalar adapter boundaries; no consumer replay or real read."""
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
import fixture_k as f
import retained_k as saved


def toy(seed,curve=False):
    d=f.fixture(seed,curve)
    scenes=[]
    for n,sid in enumerate(f.ids):
        w=d.x.base.windows[n]
        choice=([f.seeds.index(seed)+1,0] if n<5 else None)
        scenes.append(dict(id=sid,slots=[999]+list(w.slots),outside=list(w.outside),
                           fold=n%5,index=1+n,winner=choice,abstain=n==5))
    p=dict(seed=seed,model='DenseTNT',gate={'pass':True},binding='mock:binding',fold_sha='mock:fold',
           census=[['mock:filtered',False]]+[[sid,True] for sid in f.ids],
           scenes=scenes,ordered_ids_sha256=f.C.ids_digest(list(f.ids)),
           bootstrap={'seed':f.C.MATRIX_SEED,'shape':list(f.matrix.shape),'sha':f.draws.matrix_digest(f.matrix)})
    return d,p


def attach(d,p):
    return saved.attach(f.api,p,d.x.ledger,d.x.base.source,d.originals,
                        f.matrix,f.refs,d.x.assignment)


def fresh():
    return toy(f.seeds[0])


d,p=fresh()
p['scenes'][0].pop('winner')
f.reject('absent original',lambda:attach(d,p),'missing_choice')
d,p=fresh()
p['scenes'][0]['winner']=[2,0]
f.reject('replacement by another choice',lambda:attach(d,p),'source_winner')
d,p=fresh()
p['scenes'][:2]=p['scenes'][1::-1]
f.reject('census order',lambda:attach(d,p),'final_order')
d,p=fresh()
p['bootstrap']['sha']='other'
f.reject('resampling changed',lambda:attach(d,p),'matrix')
d,p=fresh()
p['scenes'][0]['slots'][2]=777
f.reject('wrong physical object',lambda:attach(d,p),'physical')
d,p=toy(f.seeds[0],True)
b=attach(d,p)
f.check('exclude ego but preserve index and U32',
        (b.x.base.windows[0].pos,b.x.base.windows[0].slots[0],
         b.x.base.windows[0].original is d.originals[0]),(1,100,True))
batch=[]
for s in f.seeds:
    d,p=toy(s)
    b=attach(d,p)
    f.check('explicit choice with physical IDs '+str(s),b.winners==tuple(d.winners),True)
    batch.append(b)


def direct(batch,**kw):
    return saved.directed_inputs(f.api,batch,**kw)


f.reject('no fallback from absence',lambda:direct(batch),'pair_source')
held=object()
f.reject('exclusive inputs',lambda:direct(batch,retained=held,first_pair=f.wr,m_mm=0.5),'pair_source')
d,p=fresh()
p['scenes'][1]['fold']=4
different=[attach(d,p)]+batch[1:]
f.reject('one changed fold',lambda:direct(different,retained=held),'pair_cohort')
pairs,winners=direct(batch,first_pair=f.wr,m_mm=0.5)
f.check('projection pairs',tuple(pairs),f.C.PAIRS)
for key in f.C.PAIRS:
    packet=pairs[key]['cl168']
    f.check('minimal columns '+str(key),all(set(r)=={'scenario_id','g_st','g_ts'}
            for r in packet['rows']) and tuple(r['scenario_id'] for r in packet['rows'])==f.ids,True)
    f.check('six directions prefix '+str(key),all(
        len(packet['series'][d][k])==2000 for d in ('st','ts') for k in ('transfer','Hbar')),True)
again,choices=direct(batch,retained=pairs)
f.check('reuse by identity',(again is pairs,choices==winners),(True,True))
f.locked()
