"""Synthetic integration only. Does not import legacy decoder or read model material."""
import hashlib
from pathlib import Path
import sys

def check(label, obs, want):
    print(label, 'observed=', obs, 'expected=', want, flush=True)
    if obs != want:
        raise AssertionError(label)

D = Path(__file__).resolve().parent
T = D.parents[3]
root = T / 'cl1329_keyan11'
deps = (
    ('aux_28i/aux_i.py','b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d'),
    ('aux_28i_key/aux_i_key.py','125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd'),
    ('aux_nd_28j/cells_j.py','8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825'),
    ('aux_nd_28j/reuse_j.py','1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0'),
    ('aux_nd_28k/cell_k.py','3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea'),
    ('aux_nd_28k_pass/one_pass_k.py','fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c'))
for p,h in deps:
    check(p,hashlib.sha256((root/p).read_bytes()).hexdigest(),h)
sys.path[:0] = [str(D)] + [str((root/p).parent) for p,h in deps]
import ndp29l as nd
import aux_i_key as keyed
import one_pass_k as op
for p,h in deps:
    check('import '+p, Path(sys.modules[Path(p).stem].__file__).resolve(), root/p)
check('adapter',Path(nd.__file__).resolve(),D/'ndp29l.py')

BASE=frozenset('id fold F0-29.C_eval F0-29.S F0-29.N6 F0-29.W1 F0-29.W4 F0-29.W2'.split())
S,N='F0-29.S_abstain','F0-29.N6_abstain'
CG='F0-29.other_totals.CG|F0'
FULL=BASE|{S,N,CG,'nR','outside_length'}
TASKS=frozenset(('A25','A27'))
KEYS=('fern','ash','birch','reed')
SEEDS=('20261006','20261007','20261008')
GATES=(True,False,True)
def bind():
    a=keyed.Axis('NDPNet',KEYS,SEEDS,GATES,('m','p'),((0,1,2,3),(1,1,2,3)))
    return op.Bound('hand-made-29L',a)

class Size:
    def __init__(self,n):
        self.n=n
    def __len__(self):
        return self.n
    def __iter__(self):
        raise AssertionError('length only')

class Decoder:
    def __init__(self,fault):
        self.calls=[]
        self.rows=[0,0,0]
        self.fault=fault
    def stream(self,j,fields):
        order=(3,2,1,0) if j or self.fault=='order' else range(4)
        for i in order:
            self.rows[j]+=1
            k=KEYS[i]
            fold=int.from_bytes(hashlib.sha256(('womd-fold-v1|'+k).encode()).digest(),'big')%5
            b=40+i
            x=(0,0,80 if j==1 else 8,4)[i]
            y=(0,4,0,0)[i]
            f=dict(C_eval=b,S=b+x,N6=b+y,W1=x,W4=y,W2=x-y)
            if S in fields:
                f['S_abstain']=i==0
            if N in fields:
                f['N6_abstain']=i in (0,3)
            if CG in fields:
                f['other_totals']={'CG|F0':b+(0,2,3,1)[i],'CG|other':b+100}
            r={'id':k,'fold':fold,'F0-29':f}
            if j==0 and i==1:
                if self.fault=='key': r['id']='pine'
                if self.fault=='fold': r['fold']=(fold+1)%5
                if self.fault=='wrongW': f['W1']=f['W4']
                if self.fault=='wrongCG': f['other_totals'].pop('CG|F0')
                if self.fault=='sbit': f['S_abstain']=0
                if self.fault=='nbit': f.pop('N6_abstain')
            if 'nR' in fields:
                length=(0,1,3,5)[i]
                if self.fault=='elig' and (j,i)==(0,1): length=0
                if self.fault=='length' and (j,i)==(1,2): length=4
                r['outside']=Size(length)
                yield nd.Frame.measured(r,Size((0,2,6,10)[i]))
            else:
                yield nd.Frame(r)
    def __call__(self,fields):
        self.calls.append(fields)
        if len(self.calls)>1:
            raise AssertionError('reopen')
        return tuple((seed,not GATES[j] if self.fault=='gate' and j==1 else GATES[j],
                      self.stream(j,fields)) for j,seed in enumerate(SEEDS))

def run(fault='',held=FULL,expected=FULL):
    d=Decoder(fault)
    src=nd.source(bind(),held,d)
    result=op.reduce_once(op.Scope(bind(),TASKS,FULL),src,TASKS)
    check('decoder fields '+fault,[sorted(s) for s in d.calls],[] if not expected else [sorted(expected)])
    check('row visits '+fault,d.rows,[4,4,4] if expected else [0,0,0])
    return result

out=run()
a=out['A25']
check('records',a['sources'],('record','record'))
check('pieces',tuple(a[x]['point'] for x in ('B_S','D_I','O_k','S-k','D_A')),(1,1,0,2,2))
layers=out['A27']['layers']
check('support',tuple(t['n'] for t in layers),(1,1,1))
check('S-CG',tuple(t['S-CG']['point'] for t in layers),(-2,5,3))
for name,rates in [('S',(1,1,1)),('N6',(1,1,0))]:
    check('zero gain action '+name,tuple(t['rates'][name]['rate'] for t in layers),rates)
for bit,arm,other in [(N,'N6','S'),(S,'S','N6')]:
    partial=run('no '+arm,FULL-{bit},FULL-{bit})
    check('A25 missing '+arm,partial['A25']['missing'],(bit,))
    u=partial['A27']['layers'][1]
    check('partial '+arm,(u['W2']['point'],u['rates'][arm]['rate'],u['rates'][other]['rate']),(8,None,1))
only=run('no length',FULL-{'outside_length'},BASE|{S,N})
check('A25 alone',(only['A25']['S-k']['point'],only['A27']['missing']),(2,('outside_length',)))
empty=run('no base',FULL-{'fold'},frozenset())
check('both missing',tuple(empty[k]['missing'] for k in ('A25','A27')),(('fold',),('fold',)))
for change,want in [('key','bijection'),('order','primary-order'),('fold','fold'),
                    ('elig','nd-eligibility'),('length','nd-cross-seed'),('gate','pass'),
                    ('wrongW','nd-W'),('wrongCG','nd-CG'),('sbit','nd-S_abstain'),
                    ('nbit','nd-N6_abstain')]:
    got='accepted'
    try:
        run(change)
    except ValueError as err:
        got=str(err)
    check(change,got,want)
print('RESULT: PASS')
