def low_speed(rows,low,M,eps):
    n=len(low)
    masks=(low,~low,np.ones(n,dtype=bool))
    series=[]
    for inc,on,t,j in rows:
        r=np.where(low,0.,inc[G])
        check_retreat(r,low,inc[G])
        delta=inc[S]-inc[G]
        rv=inc[S]-r
        need(np.array_equal(rv,np.where(low,inc[S],delta)),'R-window')
        series.append(np.column_stack((inc[C],inc[G],inc[N],inc[S],delta,rv)))
    Y=np.mean(series,axis=0)
    # Lock the order of exactly the column of the per-window mean used below.
    Y.flags.writeable=False
    column=Y[:,4]
    column_pin=digest(column.tobytes())
    s,b=reduction(M,Y,masks)
    # Add the point as row zero to use the same identities and empty-group checks.
    q=np.stack([Y[m].sum(axis=0) for m in masks])
    count=np.array([m.sum() for m in masks])
    sums,mass=np.concatenate((q[None],s)),np.vstack((count,b))
    I,R=validate_split(mass,sums,n,eps)
    cols=('C','CG','N6','S')
    groups={}
    for i,where in enumerate(('low','rest')):
        z=ratio(sums[:,i],mass[:,i,None])
        u=int(count[i])
        arms={k:result(z[0,j] if u else None,z[1:,j],u) for j,k in enumerate((*cols,'D'+str(i)))}
        arms['contribution']=float(q[i,4]/n)
        groups[where]=arms
    return dict(groups=groups,full_D=float(q[2,4]/n),
                I=result(I[0] if count[:2].all() else None,I[1:],n if count[:2].all() else 0),
                R=result(R[0],R[1:],n)),column,column_pin

def analyse(*,roster,handed,buffers,passes,draws,eps,primary=None,fold_counts=None,mode='three'):
    """Review interface only. No loader or approval. No output except in-memory aggregates.
    Pre06 has one real rehearsal seed. Never fabricate two seed records for that interface."""
    expected={'three':SEEDS,'pre06':SEEDS[:1]}.get(mode)
    need(expected and tuple(handed)==tuple(buffers)==expected and
         tuple(s for s in expected if s in passes)==passes,'roster')
    part=partition(roster)
    f,own,layer,cuts,groups=part
    need(type(passes) is tuple and all(type(k) is int for k in passes),'passers')
    prefix=matrix_proof(draws,len(f))
    bind=segments.SameBatch(roster.order_sha256,roster.index,passes,cuts,segments.draw_signature(draws))
    need(primary is None,'ineligible-direct-row')
    # The three-seed fallback still needs donor increments and true gate/choice checks.
    # The pre06 mode only has speed reductions. Never project donor fields there.
    load,check=(unpack,checked_rows) if mode=='three' else (single_unpack,single_checked_rows)
    rec=load(handed,buffers,passes,roster,prefix,eps)
    rows=check(rec,passes,own,f,{} if fold_counts is None else fold_counts)
    fb=None
    if mode=='three':
        shared_core=shared()
        fb=shared_core.mtr_fallback(records={s:v[:2] for s,v in rec.items()},passers=passes,
             ids=roster.ids,folds=f,order_sha256=roster.order_sha256,index=roster.index,
             receipts={s:r['receipts']['F'] for s,r in handed.items()},draws=draws)
        check_fold_totals(fb,rows,passes,own,f)
    scope='joint' if len(passes)>1 else 'single_only' if passes else 'no_passer'
    if not passes:
        need(primary is None,'no-primary')
        return dict(scope=scope,passers=[],fallback=fb,stationary=None)
    stats={}
    for key,mask in groups.items():
        stats[key],col,witness=low_speed(rows,mask,draws,eps)
        if key=='P10':
            delta,expected=col,witness
    # Verify exact row order, not a moment, fitted model or group sum.
    _verify_column(rows,delta,expected)
    extra=segments.appendix(post=post,roster=roster,part=part,binding=bind,passers=passes,
             delta_mm=delta,draws=draws,old_p10=stats['P10'],eps=eps)
    return dict(scope=scope,passers=list(passes),unit='mm',fallback=fb,
        fold_counts_checked={str(s):sorted((fold_counts or {}).get(s,{})) for s in passes},
        stationary=stats,
        middle_high=extra)


def _verify_column(rows,delta,expected):
    need(not delta.flags.writeable and digest(delta.tobytes())==expected,'column-pin')
    # This second route is only an equality witness; it cannot feed the appendix.
    need(np.array_equal(delta,mean_seed([inc[S]-inc[G] for inc,on,t,j in rows])),'column-order')


# Source: post27.unpack and checked_rows, restricted to pre06 speed columns.
def single_unpack(handed,buffers,passes,roster,prefix,eps):
    """Use authenticated handed[seed]['receipts'] only, no folder enumeration."""
    n=len(roster.ids)
    arms=(C,G,S,N)
    total=('baseline',*arms,'S_choice')
    flags=(*arms,'replaceable')
    out={}
    for seed,state in handed.items():
        receipts=state['receipts']
        need(state['seed']==seed and state['index']==roster.index and pin(receipts['F']),'state')
        passed=seed in passes
        names=[latest(receipts,k) for k in (ST,AC,PR)]
        need(set(buffers[seed])==set(names),'final-version')
        items=[]
        for key,fields in zip(names,(total,flags,MAIN)):
            head,vals=decode(buffers[seed][key],key,receipts[key],seed,fields if passed else (),n)
            need(head['source']==receipts['F'] and head['index']==roster.index and
                 head['gate']['pass'] is passed,'identity')
            items.append((head,vals))
        (h,t),(j,v),(p,w)=items
        need(h['gate']==j['gate']==p['gate'],'gate')
        r=h['table']['resampling']
        need(r['indices_sha256']==prefix and r['scenarios']==n and r['replicates']==2000,'prefix')
        if passed:
            need(j['order_sha256']==roster.order_sha256 and h['unit']=='mm','unit-order')
            need(type(eps) in (float,int) and math.isfinite(eps) and eps>=0 and p['eps']==eps,'eps')
        out[seed]=tuple(items)
    return out

def single_checked_rows(records,passes,own,f,fold_counts):
    arms=(C,G,S,N)
    result=[]
    n=len(f)
    need(set(fold_counts)<=set(passes),'fold-count-roster')
    for seed in passes:
        (h,t),(j,v),(p,w)=records[seed]
        need(np.array_equal(bit(v['replaceable'],n),own),'mask')
        on={k:bit(v[k],n) for k in arms}
        need(np.array_equal(on[C],own),'plain-mask')
        base=t['baseline']
        inc={k:t[k]-base for k in arms}
        for k,b in on.items():
            need(not (b&~own).any() and np.array_equal(t[k][~b],base[~b]),'closed')
            need(j['counts'][k]==dict(acted=int(b.sum()),abstained=int((own&~b).sum()),
                                      not_replaceable=int((~own).sum())),'counts')
            need(np.isfinite(inc[k]).all(),'finite-increment')
        for col,k in (('S_choice',S),):
            i=t[col]
            need((i>=-1).all() and np.equal(i,np.floor(i)).all() and np.array_equal(i>=0,on[k]),'choice')
        # A second source for the S counts. No independent per-fold counter is assumed.
        native=p['native27']
        need(native['windows']==n and j['counts'][S]==dict(acted=native['acted'],
             abstained=native['abstain_nonempty'],not_replaceable=native['empty_swap']),'native-counts')
        for k,by_fold in fold_counts.get(seed,{}).items():
            need(k in arms and by_fold=={str(i):int(on[k][f==i].sum()) for i in range(5)},'fold-counts')
        # Exact first-read comparison in check_records42.product. Never use S-CG as W2.
        for k,ref in zip(MAIN,(inc[S],inc[N],t[S]-t[N])):
            need(np.array_equal(w[k],ref),k)
        need(np.allclose(w['W1'],w['W4']+w['W2'],rtol=0.,atol=p['eps']),'dual')
        agree(inc[S]-inc[N],w['W2'],'W2-increments',p['eps'])
        result.append((inc,on,t,j))
    return result

