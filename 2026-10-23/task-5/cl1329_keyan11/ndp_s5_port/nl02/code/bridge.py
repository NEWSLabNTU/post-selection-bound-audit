"""PC-only binding adapter for a future authenticated site. No grant, real root or CLI.
A site supplies the verified package, Linux isolation, pid/CPU binding and a restricted sink.
No ledger caller or input is constructed by import or by the PC fixture.
"""
from contextlib import contextmanager,ExitStack
from pathlib import Path
from hashlib import sha256
from first_bucket import need
import s5_buckets_pc as buckets

class _Forward:
    def __init__(self,raw,group,stage):
        self._raw,self._group,self._stage=raw,group,stage
    def __getattr__(self,name):return getattr(self._raw,name)

class _Group(_Forward):
    def independent_records(self,pin,seed):
        self._stage(self._group,'reference',seed)
        return self._raw.independent_records(pin,seed)
    def source_matches(self,pin,seed,target,kind):
        ok=self._raw.source_matches(pin,seed,target,kind)
        if ok is True:self._stage(self._group,'seed',seed)
        return ok

class _Main(_Forward):
    def joint(self,*args,**kw):
        self._stage(self._group,'joint',None)
        return self._raw.joint(*args,**kw)

def staged_inputs(main,runtime):
    # Local to one group. Directed checks on the original Series stay unchanged.
    g,stage=runtime.group,runtime.bound.host.stage
    return _Main(main,g,stage),_Group(runtime,g,stage)

class Provider:
    def __init__(self,site_binding):
        self.binding=site_binding
    def preflight(self,t,j,cpu):
        # No scientific files before the authenticated parent replies 'open'.
        bundle=self.binding.verify_worker(t,j,cpu)
        need(bundle.context==t.context and bundle.cpu==cpu and bundle.single_thread_cpu_only() is True)
        return Domain(t,j,cpu,bundle)

class Domain:
    scope='E9'
    def __init__(self,t,j,cpu,bundle):
        from retained107 import engine as e
        from retained107.binding5 import SOURCE
        self.engine,self.bundle,self.context,self.cpu,self.j=e,bundle,t.context,cpu,j
        self.ticket=t
        self.main,self.boundary=bundle.main,bundle.boundary
        need(bundle.source_sha==SOURCE and sha256(bundle.source_bytes).hexdigest()==SOURCE)
        import json
        pins=self.pins=json.loads(bundle.source_bytes)
        need(pins['scope']=='E9' and pins['model']=='NDPNet')
        need(tuple(pins['ledgers'])==tuple(map(str,e.SEEDS)))
        need(self.main.code()==bundle.reader_code)
        need(self.main.r.cl298_core.rss_check.__globals__['RSS_LIMIT_GB']*2**30==t.worker_bytes)
        need(self.main.r.fit.__globals__['cl298_core'] is self.main.r.cl298_core)
        self.fixed=dict(pins['support'],model='NDPNet',scope='E9',review_only=False,
                        source=SOURCE,clearance=t.context,ledgers=pins['ledgers'],
                        code=bundle.reader_code,training_status=pins['training_status'])
        self.configs={}
        for g in buckets.partition(e)[j]:
            plan=dict(e.SPEC,group=list(g))
            h=self.main.identity(plan)
            cfg=dict(self.fixed,plant=plan,scientific_approval=h,positive_control=h)
            self.configs[self.main.identity(cfg)]=cfg
        if j==1:need(next(iter(self.configs))==t.first_pin)
        self.active=False
    def peak_bytes(self):return self.bundle.peak_bytes()
    @contextmanager
    def bound(self):
        from retained107.binding5 import Bound
        from retained107 import independent5
        cfg=next(iter(self.configs.values()))
        root=Path(self.pins['derived_241'])
        landed=root/'LANDED_CL1169.json'
        paths=[landed]+[Path(cfg[k]) for k in ('native','cache','features')]
        for seed,b in cfg['ledgers'].items():
            paths.extend((root/b['manifest'],root/('ndpnet_'+seed+'.bin')))
        need(len(set(paths))==10 and self.bundle.isolate_exactly(tuple(paths)) is True)
        need(sha256(landed.read_bytes()).hexdigest()==self.pins['landed_sha256'])
        with ExitStack() as stack:
            ordered,dbs=self.main.bind(cfg,stack)
            need(self.main.identity(cfg)==next(iter(self.configs)))
            need(independent5.reconstruct is not self.main.prepare and independent5.fit_view is not self.main.r.fit)
            self.files={}
            self.index={}
            for s,(db,meta) in dbs.items():
                need(db.path==root/('ndpnet_'+str(s)+'.bin'))
                self.files[s]=stack.enter_context(db.path.open('rb'))
                self.index[s]=db.index
            self.active=True
            try:
                self.stage(None,'plants',None)
                yield Bound(self.main,self.boundary,ordered,dbs,cfg,self,self.ticket.eps)
            finally:
                self.active=False
                self.files.clear()
    def bound_e9(self,cfg,dbs,ordered,limits,eps):
        return self.active and self.verify(self.main.identity(cfg),cfg) and self.ticket.eps==eps and not limits['T1'] and not limits['V']
    def independent_block(self,pin,seed,w,offset,n):
        need(self.active and pin in self.configs)
        a,b,_,h=self.index[seed][w]
        need((offset,n)==(2933*a,2933*b))
        f=self.files[seed]
        f.seek(offset)
        return f.read(n) # retained107.Group checks digest, ordinal, key order and winner
    def verify(self,pin,cfg):
        return self.active and pin in self.configs and self.configs[pin]==cfg and self.main.identity(cfg)==pin
    def verified_evidence(self,pin,cfg,stage):
        return stage=='plan' and self.verify(pin,cfg)
    def audited_inputs(self,pin):
        cfg=self.configs[pin]
        need(self.verify(pin,cfg))
        return dict(config=pin,authorization=self.context,scope='E9',source=cfg['source'],
                    reader=cfg['code'],ledger_refs=cfg['ledgers'],shared_support=cfg['order_sha'],
                    bound_folds=cfg['folds'],training_status=cfg['training_status'],plan=cfg['positive_control'],
                    readback_verified=True,isolation_verified=True,source_kind='synthetic_only',
                    independent_domain=True,no_truth_handle=True)
    def mark(self,g,stage,seed):
        self.stage(g,stage,seed)
        self.bundle.mark(self.j,g,stage,seed)
    def stage_private(self,rows,summary,proof):
        need(self.active and self.j==0 and proof.faults() and proof.cv_both())
        return self.bundle.stage_private(rows,summary,proof)
