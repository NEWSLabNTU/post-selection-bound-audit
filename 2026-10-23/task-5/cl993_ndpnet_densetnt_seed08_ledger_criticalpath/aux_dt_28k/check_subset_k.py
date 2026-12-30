"""28K. Join scalar toys to original CL168, then Step 1a, without an access issuer."""
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
import fixture_k as f
import subset_k as sub


def toy():
    return f.fixture(f.seeds[0])


parts={}
emitted=[]
def take(d,**delta):
    def source(q,r):
        return d.x,iter(d.groups),d.targets,0.5
    def commit(q,r,private,emit):
        if r.seed in parts: raise AssertionError('unexpected second commit')
        parts[r.seed]=private
        for j,p in enumerate(d.named):
            emit(j,dict(toy=True,arm=(p.method,p.index),s=r.seed))
        return 'mock:done'
    def beside(s,o):
        raise AssertionError('no matching window in this toy')
    def on_arm(j,ack):
        emitted.append((j,ack))
    request=dict(phase='T3',model='DenseTNT',seed=d.route.seed,
                 access=d.route.access,release='mock:release')
    request.update(delta)
    return sub.Receiver(source,f.wr,commit,beside)(request,d.route,on_arm)


d=toy()
f.reject('request mismatch',lambda:take(d,access='mock:other'),'request')
d=toy()
d.groups[2].members[0][1]['excluded_actions']=''
f.reject('missing exclusion',lambda:take(d),'order_control')
d=toy()
row=d.groups[2].members[1][2][0]
row[1]=('O:1',)+row[1][1:]
f.reject('wrong action type',lambda:take(d),'action_key')
d=toy()
a=d.groups[2].members[1][2][0][2][0]
a[1]=a[1][:3]+('wrong-id',)+a[1][4:]
f.reject('outgoing ID',lambda:take(d),'action_identity')
d=toy()
d.groups[2].members[1][2][0][2][1]['J_S0_mm']=20.
f.reject('baseline substitution',lambda:take(d),'origin_mm')
f.check('no early commit',(len(parts),len(emitted)),(0,0))

winners={}
for s in f.seeds:
    d=f.fixture(s)
    winners[s]=d.winners
    f.check('callback result',take(d),'mock:done')
    f.check('group receipts',emitted[-4:],
            [(j,dict(toy=True,arm=arm,s=s)) for j,arm in enumerate(f.sh.T3)])
    z=parts[s].summary['rows']
    f.check('own bases',tuple(z[('N2',i)]['metrics']['absdJ0']['point'] for i in '01'),(5.,10.))
    f.check('paired signs',tuple(z[('N2',i)]['metrics']['R']['point'] for i in '01'),(-0.5,1.))

batch=tuple(reversed(tuple(parts.values())))
pairs={}
for a,b in f.C.PAIRS:
    raw=f.wr.cl168_run(parts[a].main.ledger,parts[b].main.ledger,0.5,f.ids,f.matrix[:2000])
    pairs[a,b]={'cl168':raw}
def join(pairs_,winners_=winners):
    return sub.finish(f.api,batch,pairs=pairs_,winners=winners_)

first=f.C.PAIRS[0]
partial={k:v for k,v in pairs.items() if k!=first}
result=join(partial)
f.check('missing incoming pair',(result['step'],result['targets']),('pending',{}))
raw=pairs[first]['cl168']
bad=dict(pairs)
bad[first]=dict(cl168={k:v for k,v in raw.items() if k!='rows'})
f.reject('aggregates only',lambda:join(bad),'pair_inputs')
series=dict(raw['series'])
series['st']=dict(series['st'],transfer=series['st']['transfer'][:-1])
bad[first]=dict(cl168=dict(raw,series=series))
f.reject('truncated prefix',lambda:join(bad),'prefix')
out=join(pairs)
f.check('Step 1a via CL168',(out['step'],out['interpretations'],len(out['targets'])),
        ('received',False,3))
for s in f.seeds:
    cols=out['targets'][s]
    f.check('incoming ordinary and perturbed',
            (cols['T']['point'],cols['0.01']['Tprime']['point'],cols['0.1']['Tprime']['point']),
            (0.,0.,0.))
    f.check('adjusted signed effects',
            (cols['0.01']['Sprime']['point'],cols['0.1']['Sprime']['point'],cols['0.1']['S']['point']),
            (-0.5,1.,1.))
    f.check('same draw prefix',tuple(cols['0.01']['Sprime']['A98']),(-0.5,-0.5))
badwin=dict(winners)
seed=f.seeds[0]
badwin[seed]=[dict(winners[seed][0],positive_ties=2)]+winners[seed][1:]
stopped=join(pairs,badwin)
f.check('preserve original hold',(stopped['step'],stopped['means'],stopped['targets']),
        ('original_integrity_hold',{},{}))
f.locked()
