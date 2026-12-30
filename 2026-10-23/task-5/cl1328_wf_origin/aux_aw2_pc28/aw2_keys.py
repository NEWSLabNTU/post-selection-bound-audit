"""AW2. Closed paper cases, no I/O or numerical path. No model, draw, issuer or reader.
The paper codes name scenarios, windows, actions and abstract source bindings, never real rows.
Amplitude tokens transcribe the fixed labels, not floating-point tolerance tests.
"""
METHODS={'N1':('0.1','0.3','1.0','3.0'),'N1b':('0.1','0.3','1.0','3.0'),'N2':('0.01','0.1')}
SEEDS=('paper-A','paper-B','paper-C')
CASES=('complete','same_count_bad_order','wrong_amplitude','n2_missing_key')
def _frame(scene,window,k,n):
    slots=('paper-ego',)+tuple('paper-native-%02d'%i for i in range(1,k+1))+(None,)*(31-k)
    candidates=tuple('paper-away-%02d'%i for i in range(n))
    return (scene,window,slots,candidates)
# Filtered N1/N1b positions must not replace original ordinals; artificial IDs
# deliberately have a different ordering from their original scenario names.
SOURCE=(_frame('paper-a','paper-Z',2,0),_frame('paper-b','paper-Y',31,5),_frame('paper-c','paper-A',31,1))

def _toy_source(case):
    # Manufacture ordered row labels independently of the reconstruction below.
    facts=[]
    for seed in SEEDS:
        for method,index,amp in (
            ('N1',0,'0.1'),('N1b',0,'0.1'),('N2',0,'0.01'),('N2',1,'0.1'),
            ('N1',1,'0.3'),('N1b',1,'0.3'),('N1',2,'1.0'),('N1b',2,'1.0'),
            ('N1',3,'3.0'),('N1b',3,'3.0')):
            rows=[]
            for scene,w,slots,ids in SOURCE:
                own=[(i,x) for i,x in enumerate(slots) if i and x is not None]
                k,L=len(own),len(ids)
                if method=='N2':
                    keys=[dict(kind='S0',slot=-1,candidate=-1,object_id=None,candidate_id=None)]
                    keys.extend(dict(kind='D',slot=i,candidate=-1,object_id=x,candidate_id=None) for i,x in own)
                    keys.extend(dict(kind='R',slot=i,candidate=j,object_id=x,candidate_id=y)
                                for i,x in own for j,y in enumerate(ids))
                    angles=len(own)+len(ids)
                else:
                    if not ids:continue
                    keys=[i*L+j for i in range(k) for j in range(L)]
                    angles=len(keys) if method=='N1' else len(keys)*k
                count=len(keys)
                limits=[(i,i+len(keys[i:i+128])) for i in range(0,count,128)]
                rows.append(dict(window_id=w,keys=keys,occupancy=k,L=L,n_angles=angles,batches=limits))
            facts.append((seed,method,index,amp,rows))
    # Exactly one named change, always in the same single share of the otherwise complete set.
    if case=='same_count_bad_order':
        q=next(rows[0]['keys'] for s,m,a,_,rows in facts if (s,m,a)==('paper-A','N1b',0))
        q[127],q[128]=q[128],q[127]
    elif case=='wrong_amplitude':
        i=next(i for i,(s,m,a,_,_) in enumerate(facts) if (s,m,a)==('paper-B','N2',0))
        s,m,a,_,rows=facts[i]
        facts[i]=(s,m,a,'0.1',rows)
    elif case=='n2_missing_key':
        keys=next(rows[1]['keys'] for s,m,a,_,rows in facts if (s,m,a)==('paper-C','N2',1))
        keys.pop()
    return facts

def _physical(slots,candidates,k):
    # CL807 uses the original S0, then occupied deletions, then slot-major replacement.
    labels=[('S0',-1,-1)]+[('D',o,-1) for o in range(1,k+1)]
    for o in range(1,k+1):
        for i in range(len(candidates)):labels.append(('R',o,i))
    return [dict(kind=t,slot=o,candidate=i,object_id=slots[o] if o>=0 else None,
                 candidate_id=candidates[i] if i>=0 else None) for t,o,i in labels]

def _positions(m,q,k,L):
    # Draw positions only. No object substitution for N1/N1b and no numerical work.
    if m=='N1':return ((1+q//L,q),)
    if m=='N1b':return tuple((o,q*k+(o-1)) for o in range(1,k+1))
    raise ValueError('not a q method')

def paper_only(case):
    if type(case) is not str or case not in CASES:raise ValueError('closed cases')
    facts=_toy_source(case)
    target={(s,m,a) for s in SEEDS for m in METHODS for a in range(len(METHODS[m]))}
    seen=set()
    for s,m,a,amp,rows in facts:
        # No required order across shares or future reading batches.
        if (s,m,a) not in target or (s,m,a) in seen:return 'GROUP'
        seen.add((s,m,a))
        if amp!=METHODS[m][a]:return 'AMPLITUDE_INDEX'
        planned=[(i,w,slots,ids) for i,(_,w,slots,ids) in enumerate(SOURCE) if m=='N2' or ids]
        if [row['window_id'] for row in rows]!=[x[1] for x in planned]:return 'WINDOW_ORDER'
        for row,(ordinal,w,slots,ids) in zip(rows,planned):
            k=sum(x is not None for x in slots)-1
            L=len(ids)
            if row['occupancy']!=k or row['L']!=L:return 'DIMENSIONS'
            keys=row['keys']
            if m=='N2':
                actions=_physical(slots,ids,k)
                if len(keys)<len(actions):return 'N2_KEY_MISSING'
                if keys!=actions:return 'N2_ORDER_OR_PHYSICAL_ID'
                extent=k+L
            else:
                if len(keys)!=k*L:return 'Q_COUNT'
                extent=k*L if m=='N1' else k*L*k
                for expected,q in enumerate(keys):
                    if q!=expected:return 'Q_ORDER'
                    # Verify slot and flattened offset against the independent draw order.
                    if m=='N1':
                        group=next(o for o in range(1,k+1) if q<o*L)
                        alt=((group,expected),)
                    else:
                        alt=tuple(enumerate(range(expected*k,(expected+1)*k),1))
                    if _positions(m,q,k,L)!=alt:return 'MOVE_INDEX'
            if row['n_angles']!=extent:return 'ANGLES'
            if row['batches']!=[(i,min(i+128,len(keys))) for i in range(0,len(keys),128)]:return 'BATCH_ORDER'
    return 'PAPER_ONLY' if seen==target else 'GROUP'
