"""Invented inputs only. Test the process boundary and real local evidence retention,
not the scientific equivalence run. No real registration directory or device."""
import os,sys,time,json,tempfile,hashlib
from pathlib import Path
from types import SimpleNamespace as NS
from contextlib import contextmanager
here=Path(__file__).resolve().parent
s=here.parent
p=s.parents[2]/'cl1330_keyan10'/'ndp'
sys.path[:0]=[str(here),str(s/'advance_pc'),str(s/'conditional_a02'/'code'),str(s),str(p)]
import parent as P
from first_bucket import P0
def sha(v):
    return hashlib.sha256(json.dumps(v,sort_keys=True).encode()).hexdigest()

class Local:
    scope='E9'
    def __init__(self,context,cpu,j):
        from retained107 import engine as e
        self.context=context;self.cpu=cpu;self.j=j
        self.e=e
        self.engine=NS(one=self.one,**{k:getattr(e,k) for k in
            ('groups','SPEC','SEEDS','VIEWS','DIRECTED','finish')})
    def peak_bytes(self):return 85
    @contextmanager
    def bound(self):
        e=self.e
        if self.j==0:
            from retained107 import mini as m
            self.m=m
            a=e.Series(m.M,m.B,m.ordered,m.dbs,eps=1e-6)
            a.plants={k:NS(desc=dict(mean=1.)) for k in e.SEEDS}
            self.actual_plants={k:e.Plants(m.M,m.ordered,m.dbs[k][0]) for k in e.SEEDS}
        else:
            a=NS(failed=False,base={},results={},evidence=NS(finished=False),plan=e.groups(),
                dbs=dict.fromkeys(e.SEEDS),main=NS(identity=sha),boundary=None,ordered=None,
                plants={k:NS(desc=dict(mean=1.)) for k in e.SEEDS},eps=1e-6)
        self.a=a
        yield NS(host=self,series=a,fixed=dict(scope='E9',model='NDPNet'))
    def one(self,main,boundary,group,cfg,ordered,dbs,plants,g,base,evidence,eps):
        from retained107.k6_method18 import Response
        if g==P0:time.sleep(.04) # exceed Windows monotonic clock resolution in the stand-in
        e=self.e;seeds=e.SEEDS
        assert self.j==g[0] and g not in self.a.results
        if self.j==0 and (g[1]=='P0' or g==e.DIRECTED):
            # Exercise the real j0 P0 and directed P2 including every positive/mutant pair.
            f=self.m.Fixture(g)
            row=e.one(main,boundary,f,f.cfg,ordered,dbs,self.actual_plants,g,base,evidence,eps)
            group.targets=f.targets
            group.seen=list(f.targets)
            return row
        # All other rows are explicit transport stand-ins, never scientific evidence.
        group.seen=list(seeds)
        group.targets={k:NS(y={}) for k in seeds}
        if g[1]=='P0':
            base.update(draw=self.j,passing=seeds)
            for k in seeds:
                for v in e.VIEWS:base[k,v]=NS(identity=(k,v,self.j))
        good=base['passing']
        cells={}
        for subset in [(k,) for k in seeds]+([good] if len(good)>1 else []):
            for v in e.VIEWS:
                cell=cells[subset,v]={}
                for which in ('W4','W2'):
                    w=self.a.results[(g[0],'P0',0,0)]['cells'][subset,v][which].U if g[1]!='P0' else 0.
                    cell[which]=Response(w,w,w,w,w,w)
        return dict(views=6,passing=good,eligible={k:k in good for k in seeds},
            matched_joint=len(good)>1,cells=cells,choices={(k,v):0 for k in seeds for v in e.VIEWS},
            moves={k:dict(windows=25,moved=0,effective=0) for k in seeds},
            retained={k:dict(seed=k,scope='transport only',first=dict.fromkeys(e.SPEC['controls'][:4]),
                    n=25,n_eligible=25,K1=None,K2=None,K7=None) for k in seeds})
    def stage_private(self,rows,result,proof):
        assert self.j==0 and proof is self.a.evidence and proof.faults() and proof.cv_both()
        assert tuple(rows)==tuple(self.e.groups()) and len(rows)==107
        assert result['proof']==dict(oracle_agrees=True,cv_both=True,faults_covered=True)
        assert tuple(proof.by_seed)==self.e.SEEDS and all(len(v)==7 for v in proof.by_seed.values())
        assert len(proof.detected)==3
        print('real j0 synthetic P0 + directed P2, 3 x 7 + 3 fault witnesses, two CV branches, local reduction',flush=True)
        return sha(('transport only',len(rows)))

class PC:
    def preflight(self,t,j,cpu):
        assert t.attempt=='PC_ONLY' and t.context=='artificial' and cpu in (0,1)
        return Local(t.context,cpu,j)
    def precheck(self,t,root,provider,pins):
        assert t.context=='artificial' and not list(root.iterdir())
        files=(s/'advance_pc'/'first_bucket.py',p/'s5_buckets_pc.py',s/'retained107'/'FILES.sha256')
        assert all(hashlib.sha256(file.read_bytes()).hexdigest()==pin for file,pin in zip(files,pins))
        return True
    def snapshot(self,live):
        return P.Snapshot(1000,(P.Claim('external',500,(('bank',250),)),),
               {pid:('anon'+str(pid),75) for pid in live.values()},(0,1),True,True,True,True,time.time_ns())
def test(stop):
    from retained107 import engine as e
    x=dict(e.SPEC,group=list(P0));h=sha(x)
    pin=sha(dict(model='NDPNet',scope='E9',plant=x,positive_control=h,scientific_approval=h))
    t=P.Ticket('artificial','PC_ONLY',(0,1),2,1e-6,200,1 if stop else 10**12,1300,
               time.time_ns()+10**14,10**10,10**14,pin)
    with tempfile.TemporaryDirectory(prefix='fixture-e9-') as d:
        root=Path(d)
        def read(n):return json.loads((root/(n+'.json')).read_bytes())
        try:seal=P.run(t,root,PC(),PC())
        except ValueError:
            if not stop or not (root/'decision.json').exists():raise
        assert read('used')['pid']==read('p0')['stage']['pid']==read('decision')['pid']==read('b01.exit')['pid']
        assert read('decision')['proceed'] is (not stop)
        if stop:
            assert read('b01.exit')['rc']==2 and len(read('stopped')['unstarted'])==19
            assert not list(root.glob('*.used.json')) and not (root/'closed.json').exists()
            print('PC timing rejection, j1 rc=2, 19 unopened, no reduction',flush=True)
        else:
            assert seal==read('closed')['private_sha'] and len(read('closed')['exits'])==20
            assert len(list(root.glob('*.used.json')))==19
            assert all(read('b%02d.exit'%j)['rc']==0 for j in range(20))
            assert not (root/'b01.used.json').exists()
            print('PC pass: j1 one use, 19 other bucket entries, 20 real exits rc=0, 107 keys (105 transport-only)',flush=True)

if __name__=='__main__':
    test(True)
    test(False)
