"""E9 PC candidate. Split whole j draws only, preserve original group and reduction order.
No executable host, authorisation, I/O, trial counter or T1 path.
"""

def require(ok):
    if not ok:
        raise ValueError('S5 group boundary')

def partition(engine):
    plan=tuple(engine.groups())
    require(len(plan)==len(set(plan))==107 and engine.SPEC['entropy']==125705
            and engine.SPEC['scope']=='E9' and engine.SPEC['model']=='NDPNet')
    by={j:tuple(g for g in plan if g[0]==j) for j in (*range(1,20),0)}
    for j,block in by.items():
        require(len(block)==(7 if not j else 12 if j<=3 else 4))
        require(block[0]==(j,'P0',0,0) and all(g[1]!='P0' for g in block[1:]))
    require(tuple(g for b in by.values() for g in b)==plan and engine.DIRECTED in by[0])
    return by

def run_bucket(engine,series,j,make):
    """One fresh context per draw. make(g) supplies a new runtime and its matching configuration."""
    require(type(j) is int and 0<=j<=19)
    block=partition(engine)[j]
    s=series
    require(not s.failed and not s.base and not s.results and not s.evidence.finished
            and tuple(s.plan)==tuple(engine.groups()) and tuple(s.dbs)==engine.SEEDS)
    for g in block:
        s.failed=True
        f,cfg=make(g)
        require(f.scope==cfg['scope']=='E9' and f.group==g and cfg['model']=='NDPNet')
        r=engine.one(s.main,s.boundary,f,cfg,s.ordered,s.dbs,s.plants,g,s.base,s.evidence,s.eps)
        require(s.base['draw']==j and len(f.targets)==3 and all(not y.y for y in f.targets.values()))
        if hasattr(f,'seen'):
            require(f.seen==list(engine.SEEDS))
        require(r['views']==6 and tuple(r['retained'])==engine.SEEDS)
        s.results[g]=r
        s.failed=False
    require(tuple(s.results)==block and s.evidence.finished==(j==0))
    if j==0:
        require(s.evidence.cv_both() and s.evidence.faults())
    # The caller retains the real evidence object from j0 for the final reduction.
    return j,s.results,{seed:p.desc for seed,p in s.plants.items()}

def ordered(engine,packets,descriptions):
    by=partition(engine)
    rows={}
    received=set()
    for j,payload,desc in packets:
        require(type(j) is int and j in by and j not in received)
        require(tuple(payload)==by[j] and desc==descriptions)
        received.add(j)
        for g,r in payload.items():
            require(r['views']==6 and tuple(r['retained'])==engine.SEEDS)
            for seed,v in r['retained'].items():
                require(v['seed']==seed and set(v['first'])=={'S0','R_swap','H_cv_zero','H_cv'}
                        and set(v)=={'scope','seed','n','n_eligible','first','K1','K2','K7'})
            rows[g]=r
    require(received==set(by) and len(rows)==107)
    return {g:rows[g] for g in engine.groups()}

def reduce_buckets(engine,packets,j0):
    require(not j0.failed and tuple(j0.results)==partition(engine)[0])
    require(j0.evidence.cv_both() and j0.evidence.faults())
    rows=ordered(engine,packets,{s:p.desc for s,p in j0.plants.items()})
    require(all(rows[g] is r for g,r in j0.results.items()))
    return rows,engine.finish(rows,j0.plants,j0.evidence)
