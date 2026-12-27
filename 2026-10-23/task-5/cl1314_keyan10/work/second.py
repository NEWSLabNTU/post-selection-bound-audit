from c14 import *
import ast
d=Y/'r3'
d.mkdir(exist_ok=False)
s=t(Y/'wf/later.py')
s=s[:s.index('    if unavailable')] + '''    source_missing=winners is None
    target_missing=target is None
    absent=source_missing or target_missing
    if absent:need(type(unavailable) is str and unavailable.strip())
    else:need(unavailable is None)
    known=set(ids)
    need(known==set(expected))
    errors=Counter({k:0 for k in CASES})
    bad=Counter({k:0 for k in CASES})
    src={};dst={}
    if not source_missing:
        for sid,w in winners:
            if sid not in known:errors['misbound']+=1
            src.setdefault(sid,[]).append(w)
    if not target_missing:
        for sid,grid in target:
            if sid not in known:errors['misbound']+=1
            dst.setdefault(sid,[]).append(tuple(grid))
    denom=0
    for sid in ids:
        ref=tuple(expected[sid])
        need(len(ref)==len(set(ref)))
        a=src.get(sid,[])
        b=dst.get(sid,[])
        if not source_missing and not a:errors['missing_record']+=1
        if not target_missing and not b:errors['missing_record']+=1
        errors['duplicate']+=max(len(a)-1,0)+max(len(b)-1,0)
        for grid in b:
            hits=Counter(grid)
            errors['duplicate']+=sum(x-1 for x in hits.values())
            errors['missing_key']+=len(set(ref)-set(hits))
            if set(hits)-set(ref) or (len(grid)==len(ref) and set(grid)==set(ref) and grid!=ref):
                errors['misbound']+=1
        acted=[w for w in a if w is not None]
        if not acted:continue
        denom+=1
        if len(a)>1:bad['duplicate']+=1
        if any(w not in ref or w[0]!=2 for w in acted):bad['misbound']+=1
        if target_missing:continue
        if not b:bad['missing_record']+=1
        elif len(b)>1 or any(b[0].count(w)>1 for w in acted):bad['duplicate']+=1
        elif any(w not in b[0] for w in acted):bad['missing_key']+=1
    status='stop' if any(errors.values()) or any(bad.values()) else ('unavailable' if absent else 'matched')
    return dict(status=status,reason=unavailable,structural=dict(errors),winner=dict(bad),
                source_missing=source_missing,target_missing=target_missing,
                denominator=None if source_missing else denom)

def retain_T(m,ordinary,seed,idx,eps):
    # Recompute from verified original scalar transfers, never a band or a ratio of endpoints.
    import numpy as np
    x,y,H=ordinary.original_components(seed)
    n=len(H)
    need(n==idx.shape[1]==len(x)==len(y))
    a,b,h=m.secondary.means(np.column_stack((x,y,H)),idx,eps)
    incoming=[m.secondary.ratio(v,h) for v in (a,b)]
    prefix=ordinary.verified_prefix(seed)
    need(len(prefix)==2)
    for stream,base in zip(incoming,prefix):
        need(np.shape(base)==(2000,) and np.allclose(stream[1:2001],base,rtol=0,atol=eps,equal_nan=True))
    return m.secondary.band((incoming[0]+incoming[1])/2,n)

def route(m,ordinary,seed,idx,eps,summary,joins,keeper):
    # Call on retained records after source authentication and before decide().
    need(seed in SEEDS and set(summary)==set(m.aux.SECOND))
    for mm in LEVELS:
        rows=[joins[s,seed,mm] for s in SEEDS if s!=seed]
        if any(x['status']=='stop' for x in rows):
            dependencies,source_fault=keeper.private.trace_all_fault_dependencies(joins)
            keeper.stop(dependencies,source_fault)
        need(len({x['target_missing'] for x in rows})==1)
        target_missing=rows[0]['target_missing']
        source_missing=any(x['source_missing'] for x in rows)
        z=summary['N2',mm]
        need(target_missing==('unavailable' in z))
        if target_missing and not source_missing:
            # Only an absent perturbed target. The original grid and both incoming winners still exist.
            need('T' not in z)
            z['T']=retain_T(m,ordinary,seed,idx,eps)
    return summary

''' +s[s.index('class Preserved'):]
s=s.replace("            if not matched:\n                need(all(row.get(k) is None for k in ('T','Tprime','S','Sprime')))","""            if not matched:
                need(row.get('Tprime') is None and row.get('Sprime') is None)
                incoming=[joins[s,t,mm] for s in SEEDS if s!=t]
                if any(g['source_missing'] for g in incoming):
                    need(row.get('T') is None and row.get('S') is None)
                else:
                    need(all(g['target_missing'] for g in incoming) and row.get('T') is not None)
                    need(row.get('R') is None and row.get('S') is None)""")
ast.parse(s,feature_version=9)
f=d/'later.py'
f.write_bytes(s.encode())
manifest=t(Y/'r2/READS.tsv').replace(h(Y/'wf/later.py')+'\tcl1314_keyan10/wf/later.py',h(f)+'\tcl1314_keyan10/r3/later.py')
assert h(f) in manifest
(d/'READS.tsv').write_bytes(manifest.encode())
print(h(d/'READS.tsv'),h(f))
