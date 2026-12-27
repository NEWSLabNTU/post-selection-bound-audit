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
    rec=unpack(handed,buffers,passes,roster,prefix,eps)
    rows=checked_rows(rec,passes,own,f,{} if fold_counts is None else fold_counts)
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
        return dict(scope=scope,passers=[],fallback=fb,stationary=None,donor=None)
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
        middle_high=extra,donor=donor(rows,own,draws,eps,primary,passes))


def _verify_column(rows,delta,expected):
    need(not delta.flags.writeable and digest(delta.tobytes())==expected,'column-pin')
    # This second route is only an equality witness; it cannot feed the appendix.
    need(np.array_equal(delta,mean_seed([inc[S]-inc[G] for inc,on,t,j in rows])),'column-order')
