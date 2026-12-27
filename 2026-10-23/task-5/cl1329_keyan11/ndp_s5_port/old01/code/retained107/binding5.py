"""Interface for an already verified E9 host. No file access, authorizer, launcher or fallback."""
from .engine import Series,SPEC,SEEDS
from .fixed19 import check
from source5 import records

ADAPTERS={
    20261006:'0c6702b56b373afb6a42fcba80d0589b51cd4a829e26aabb23ca614fcd6966d9',
    20261007:'c223049d6e3d4b65e7d7f80e6c7ef39296cc2f45853df21f36a3022c085cddf2',
    20261008:'c223049d6e3d4b65e7d7f80e6c7ef39296cc2f45853df21f36a3022c085cddf2'}
SOURCE='3434af1b7fb0572edf21a7d8cb5d95fbe7ad44f2c9559b52953ee400e2325e36'
LIMITS=dict(build='unknown',actual_precision='unknown',scope='same seed, ledger and window only',
            adapters=ADAPTERS,V=False,T1=False)

class Bound:
    def __init__(self,main,boundary,ordered,dbs,cfg,host,eps):
        # Host validates the full tree, authority and original main.bind result before use.
        self.host=host
        check(host.scope==cfg['scope']=='E9' and cfg['model']=='NDPNet' and cfg['source']==SOURCE)
        check(tuple(dbs)==SEEDS and len(ordered)==5858 and sum(m['actions'] for m in ordered)==3299254)
        check(sum(bool(m['outside']) for m in ordered)==3247)
        check(main.identity([[m['id'],m['index_number'],m['lexical']] for m in ordered])==cfg['order_sha'])
        check(cfg['code']==main.code() and cfg['training_status']=={str(s):'pending_control' for s in SEEDS})
        for s,(db,b) in dbs.items():
            check(db.seed==s and db.name=='NDPNet' and cfg['ledgers'][str(s)]==b and 'calibration' not in b)
            check(db.checkpoint==b['checkpoint'])
        check(host.bound_e9(cfg,dbs,ordered,LIMITS,eps) is True)
        self.fixed={k:v for k,v in cfg.items() if k not in ('plant','scientific_approval','positive_control')}
        self.series=Series(main,boundary,ordered,dbs,eps=eps)

    def advance(self):
        s=self.series
        check(len(s.results)<len(s.plan) and not s.failed)
        g=s.plan[len(s.results)]
        plan=dict(SPEC,group=list(g))
        digest=s.main.identity(plan)
        config=dict(self.fixed,plant=plan,positive_control=digest,scientific_approval=digest)
        runtime=Group(self,g,s.main.identity(config))
        result=s.next(runtime,config)
        check(runtime.seen==list(SEEDS) and all(not y.y for y in runtime.targets.values()))
        return result

class Group:
    scope='E9'
    def __init__(self,bound,g,pin):
        self.bound,self.group,self.pin=bound,g,pin
        self.targets,self.seen={},[]
    def verify(self,pin,cfg):
        return (pin==self.pin==self.bound.series.main.identity(cfg) and
                self.bound.host.verify(pin,cfg) is True)
    def verified_evidence(self,pin,cfg,stage):
        return self.bound.host.verified_evidence(pin,cfg,stage)
    def audited_inputs(self,pin):
        check(self.pin==pin)
        return self.bound.host.audited_inputs(pin)
    def mark(self,stage,seed):
        self.bound.host.mark(self.group,stage,seed)
    def bind_synthetic(self,pin,seed,target):
        check(pin==self.pin and seed==SEEDS[len(self.targets)] and target.seed==seed and target.synthetic is True)
        check(len(target.y)==5858)
        self.targets[seed]=target
        return True
    def source_matches(self,pin,seed,target,kind):
        return (pin==self.pin and kind=='synthetic_only' and target is self.targets[seed]
                and len(target.y)==5858)
    def independent_records(self,pin,seed):
        check(self.pin==pin and seed==SEEDS[len(self.seen)])
        self.seen.append(seed)
        db=self.bound.series.dbs[seed][0]
        for m in self.bound.series.ordered:
            w=m['id']
            first,n,_,digest=db.index[w]
            check(n==m['actions'])
            block=self.bound.host.independent_block(pin,seed,w,2933*first,2933*n)
            yield m,records(block,m,first,digest)
