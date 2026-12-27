"""Restricted, future E9 only. No active runtime, permit, registry or data."""
from pathlib import Path
from hashlib import sha256
from contextlib import ExitStack
from time import monotonic_ns
import numpy as np
from .fixed19 import check, Capture, cross, reduce_cells, same
from .targets19 import Cache
from .capture19 import scoring
from .k6_method18 import DOSE,SCALE
from .k6_pairs18 import ANCHORS, Break, anchor, audit

PLAN='55a7608372c08aaafd3dfcb8ab2c4556d967dab8472f8a1381c1bdca521b1952'
def groups():
    raw=Path(__file__).with_name('GROUPS_CL1318.tsv').read_bytes()
    check(sha256(raw).hexdigest()==PLAN)
    g=[]
    for line in raw.decode().splitlines()[1:]:
        label,stream,j,a,k,b,z,_=line.split('\t')
        check(label=='.'.join((stream,j,a,k,b)) and z==stream+'.'+j+'.P0.0.0')
        g.append((int(j),a,int(k),int(b)))
    check(len(set(g))==len(g)==107)
    return sorted(g,key=lambda x:(x[0] or 20,x[3],x[1],x[2]))

def diagnose(results,seeds,view,amps,proof):
    support=tuple(seeds)
    def row(j,a,k,b,metric):
        return results[j,a,k,b]['cells'][support,view][metric]
    evidence={}
    for label,(metric,k) in ANCHORS.items():
        a=label[:2]
        z=[row(j,'P0',0,0,metric).U for j in range(1,20)]
        grid=[[row(j,a,i,0,metric) for j in range(1,4)] for i in range(1,5)]
        def after(j):
            data=results[j,a,k,1]['moves']
            return Break(row(j,a,k,1,metric),*(sum(data[s][f] for s in support)
                         for f in ('windows','moved','effective')))
        evidence[label]=anchor(label,z,grid,amps[a],[after(j) for j in range(1,20)],
                               row(0,a,k,0,metric),after(0))
    selected=all(results[0,'P2',4,0]['choices'][s,view]>0 for s in support)
    return dict(anchors=evidence,issues=audit(evidence,p2_selected=selected,**proof),release=False)

def one(key,main,ordered,inputs,pin,base,oracle,stamp=None):
    j,a,k,b=key
    products=[]; parts={}; xs={}; moves={}; choices={}
    for si,s in enumerate(main.SEEDS):
        db,meta=inputs[s]
        if stamp is not None:stamp("seed_start")
        target,moves[s]=db.source(si,j,a,k,b)
        tap=Capture(s,db.raw)
        p,parts[s]=scoring(main,tap,'DenseTNT',s,ordered,db,meta,target,False,stamp)
        check(not target.y and len(p['scenes'])==5858 and set(tap.fixed)==set(main.VIEWS))
        p.update(binding=pin,scope='E9')
        products.append(p)
        for v,policy in tap.fixed.items():
            check(policy.key[:2]==(s,v))
            if a=='P0':
                check((s,v) not in base)
                base[s,v]=policy
            xs[s,v]=cross(base[s,v],policy)
            choices[s,v]=policy.acted
            same(xs[s,v][:,0:2,0],[[r[v]['W4'],r[v]['W2']] for r in p['scenes']])
        # Existing independent reviewer must reconstruct fits and decisions in scope.
        if stamp is not None:stamp("cross")
        check(oracle.seed(key,s,ordered,db,meta,p,xs,moves[s],parts[s]) is True)
        if stamp is not None:stamp("independent")
        # Reuse identical physical action keys after an exact equality check.
        # Full per-mode metrics have passed both verifiers. joint needs every physical ADE.
        for i,r in enumerate(p['scenes']):
            if si:
                ref=products[0]['scenes'][i]['actions']
                check(r['actions']==ref)
                r['actions']=ref
            for field in ('mode_ade','minADE6','top1'):
                del r[field]
            r['action_ade']=np.asarray(r['action_ade'],dtype=np.float64)
    if stamp is not None:stamp('joint_start')
    summary=main.joint('DenseTNT',products,parts)
    passed=tuple(summary['passing'])
    check(passed==tuple(p['seed'] for p in products if p['gate']['pass']))
    if a=='P0': base['passing']=passed
    pooled=passed==base['passing'] and len(passed)>=2
    supports=[(s,) for s in main.SEEDS]+([passed] if pooled else [])
    cells={}
    for subset in supports:
        for v in main.VIEWS:
            agg=cells[subset,v]=reduce_cells([xs[s,v] for s in subset])
            if all(s in passed for s in subset):
                rep=summary if len(subset)>1 else summary['per_seed'][str(subset[0])]
                for metric,r in agg.items(): same(r.U,rep['views'][v][metric]['point'])
    check(oracle.joint(key,summary,cells) is True)
    if stamp is not None:stamp("joint_checked")
    return dict(cells=cells,passing=passed,choices=choices,moves=moves)

def report(main,results,inputs,oracle):
    check(list(results)==groups())
    cohorts={z['passing'] for z in results.values()}
    joint=len(cohorts)==1 and len(next(iter(cohorts)))>=2
    supports=[(s,) for s in main.SEEDS]+(list(cohorts) if joint else [])
    desc={s:db.desc for s,(db,_) in inputs.items()}
    proof=oracle.coverage()
    check(set(proof)=={'oracle_agrees','cv_both','faults_covered'})
    out={}
    for subset in supports:
        length=sum(desc[s]['mean'] for s in subset)/len(subset)
        amps={'P1':[x*31/60 for x in DOSE],'P2':[x*length for x in SCALE]}
        for v in main.VIEWS:
            out[subset,v]=diagnose(results,subset,v,amps,proof)
    return dict(diagnostics=out,groups=results,amplitude=desc,joint_support=joint,
                coverage=proof,release=False)

def consume241(reg,source,receiver,reading,observed,offers,leg_fds,cfg,runtime,main,oracle):
    # Mounted next to bridge.parent19. No real-outcome provider or T1 branch.
    from bridge import parent19,site18_pc,link18
    pin=main.identity(cfg)
    check(cfg['scope']==runtime.scope==reading['scope']=='E9' and cfg['model']=='DenseTNT')
    check(cfg['plant']['model']=='DenseTNT' and cfg['plant']['grid']==PLAN)
    check(cfg['scientific_approval']==main.identity(cfg['plant']))
    check(link18.ident(cfg)==pin==reading['configuration']==receiver['configuration'])
    check(cfg['train_sha']==receiver['refs'])
    check(sha256(Path(main.__file__).read_bytes()).hexdigest()==link18.MERGED)
    check(runtime.released(pin,cfg) and runtime.verify(pin,cfg) is True)
    check(runtime.verify_e9_modules_and_oracle(pin,oracle,PLAN) is True)
    from .orthogonal19 import Check
    oracle=Check(main,oracle)
    plan=groups()
    check(plan[0]==(1,'P0',0,0))
    start=monotonic_ns()
    parent=parent19.Parent(reg,source,receiver,reading,'241',offers,leg_fds)
    pipes=site18_pc.private_context('241','E9',source,receiver,reading,observed,parent,parent)
    link18.private_pair(reg,source,receiver,reading)
    link=link18.d.ReaderLink(reg,reading,cfg,main.adapter,receiver,observed,pipes)
    results={}
    with ExitStack() as stack:
        ordered,dbs=main.bind(cfg,stack,dense=link)
        check(main.identity(cfg)==pin)
        for s,(db,meta) in dbs.items():
            meta['calibration']=link.bound_table(main.r,cfg['train_sha'],'DenseTNT',s,db.checkpoint)
        parent.complete()
        check(link.tables==link.used==set(main.SEEDS) and link.private.order==list(main.SEEDS))
        inputs={}
        for s in main.SEEDS:
            # Synthetic reservation only, never read an outcome from the reservation.
            stack.enter_context(runtime.reserve(pin,s,'E9'))
            db,meta=dbs[s]
            inputs[s]=Cache(main,ordered,db,stack),meta
        ready=monotonic_ns()
        times=[]
        nested=[]
        def stamp(stage,start_ns=None,end_ns=None):
            if start_ns is None:
                times.append((stage,monotonic_ns()-ready))
            else:
                nested.append((stage,start_ns-ready,end_ns-ready))
        runtime.cache_ready(ready-start)
        for index,key in enumerate(plan):
            if key[1]=='P0': base={}
            results[key]=one(key,main,ordered,inputs,pin,base,oracle,stamp if index==0 else None)
            check(runtime.restricted_group_receipt(pin,key,results[key]) is True)
            if index==0:
                end=monotonic_ns()
                elapsed=(end-start)/1e9
                # No nonzero group before the authenticated budget decision.
                choice=runtime.confirm_signed_budget(pin,end-ready,PLAN)
                check(choice in ('stop','full107'))
                # Closed first-group clock only, never an input to the decision.
                times.append(('receipt_checked',end-ready))
                cuts=[0]+[ns for label,ns in times]
                check(cuts==sorted(cuts) and len(times)==18)
                check([k for k,_ in times]==["seed_start","score_both","controls","cross","independent"]*3+
                      ["joint_start","joint_checked","receipt_checked"])
                check([v[0] for v in nested]==["fit","refit","tap"]*6)
                # Children of score_both, not additional G intervals.
                for si in range(3):
                    lo=times[5*si][1]
                    hi=times[5*si+1][1]
                    for label,a,b in nested[6*si:6*si+6]:
                        check(lo<=a<=b<=hi)
                        lo=b
                check(len(runtime.original.write('first-stages',dict(pid=runtime.pid,
                    inside_score_ns=[(label,b-a) for label,a,b in nested],
                    decision=runtime.record,i_ns=ready-start,g_ns=end-ready,
                    spans_ns=[(label,ns-cuts[j]) for j,(label,ns) in enumerate(times)])))==64)
                runtime.checked()
                if choice=='stop': break
                check(runtime.authorized_remaining(pin,tuple(plan[1:])) is True)
        package=report(main,results,inputs,oracle) if len(results)==107 else dict(timing_only=True,release=False)
        check(runtime.accept_restricted_summary(pin,elapsed,package) is True)
        for s in main.SEEDS: runtime.accept(s,runtime.seed_receipt(pin,s,tuple(results)))
    return link.private.record('table-consumption-close',0,dict(plan=link.private.pin,seeds=link.private.order))
