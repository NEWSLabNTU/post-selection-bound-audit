"""Same M, same masks. Only the approved all-window native upper and two paired borrowed-arm rows."""
def native_h(rows,job,prefix):
    summary=json.loads(verified(job['stats']),object_pairs_hook=P.unique)
    check(summary['line']=='MTR-F' and summary['seeds']==list(SEEDS)
          and summary['beside_the_tables']['passers']==list(SEEDS)
          and summary['small_cells']=='n <= 4: n only','H-summary')
    per=[]
    for r,a in zip(rows,job['items']):
        table=summary['gates'][str(r.seed)]
        source=r.h['table']
        sampling=table['resampling']
        check(sampling==source['resampling'] and sampling['replicates']==2000
              and sampling['scenarios']==job['n'] and sampling['indices_sha256']==prefix,'H-draws')
        check(not a['held_h'] and table['H']==source['H'],'H-identity')
        x=table['H']
        check(x['n']==job['n'] and type(x['ci95']) is list and len(x['ci95'])==2
              and all(type(y) in (float,int) and math.isfinite(y) and y>=0 for y in [x['mean'],*x['ci95']])
              and x['ci95'][0]<=x['ci95'][1],'H-form')
        per.append(dict(seed=r.seed,mean=x['mean'],existing95=x['ci95']))
    return dict(support='all',basis='native_single_swap',unit='mm',seed=per,
                joint_mean=math.fsum(v['mean'] for v in per)/len(SEEDS),joint95=None)

def tail(job):
    n=job['n']
    # Reconstruct the identical deterministic index matrix as scratch in this child.
    R=job['reuse']
    M=registered(n)
    check(P.digest(memoryview(M).cast('B'))==R['stream'],'draw-reuse')
    seen={}
    for r in job['items']:
        sets=[]
        for a in (ST,AC):
            b=verified(r[a])
            h=json.loads(b[:b.index(b'\n')],object_pairs_hook=P.unique)
            sets.append({x[0] for x in h['arrays']})
        seen[r['seed']]=sets[0]&sets[1]
    arms=tuple(k for k in TEN if all(k in x for x in seen.values()))
    missing={k:[s for s,x in seen.items() if k not in x] for k in TEN if k not in arms}
    check({N,G,PLAIN}<=set(arms),'fixed-core')
    check(all('Sdonor|F0' in columns for columns in seen.values()),'donor-required')
    rows=rows_of(job,(S,*arms,'Sdonor|F0'),False)
    h=native_h(rows,job,R['prefix'])
    own=rows[0].own
    out={}
    allw=np.ones(n,bool)
    top=[r.t[S] for r in rows]
    for sup,u in [('all',allw),('own',own)]:
        size=int(u.sum())
        if size<=4:
            out[sup]={'n':size}
            continue
        counts=[]
        for r,rec in zip(rows,job['items']):
            counts.append(dict(seed=r.seed,acted={k:int((r.acted[k]&u).sum())
                       if k not in rec['restricted'] else None for k in (S,N,G)}))
        def mean(a):return float(np.nanmean(np.where(u,np.mean(np.stack(a),axis=0),np.nan)))
        levels={}
        for k in (S,*arms):
            inc=[r.t[k]-r.t['baseline'] for r in rows]
            check(all(np.isfinite(d).all() for d in inc),'increments')
            levels[k]=dict(native=mean([r.t[k] for r in rows]),increment=mean(inc))
        pairs={}
        cols=[]
        for k in arms:
            if sup=='all' and k in (G,N):
                label='cg' if k==G else 'control'
                v=R[label].copy()
                y=np.frombuffer(raw64(R[label+'_draws']),dtype='<f8')
                check(y.shape==(20000,) and np.isfinite(y).all(),'reused-distribution')
            else:v,y=paired(M,u,top,[r.t[k] for r in rows])
            pairs[k]=v
            cols.append(y)
        T=np.array([pairs[k]['point'] for k in arms])
        tb=np.column_stack(cols)
        check(np.isfinite(T).all(),'family-points')
        undef=int((~np.isfinite(tb).all(axis=1)).sum())
        if undef:
            check(all(x['ordinary95'] is None for x in pairs.values()),'same-support')
            q=None
            bands=[None]*len(arms)
        else:
            d=D.ding(T,tb)
            q,bands=d['q'],d['bands']
            check(math.isfinite(q) and np.isfinite(bands).all() and len(bands)==len(arms),'family')
        for k,z in zip(arms,bands):pairs[k]['simultaneous95']=z
        out[sup]=dict(n=size,arms=levels,counts=counts,comparison_order=list(arms),
                      coverage=0 if undef else len(arms),undefined_draws=undef,
                      critical=q,pairs=pairs)
    shares={k:out['all']['arms'][k]['native']/h['joint_mean'] if h['joint_mean'] else None for k in (S,N,G)}
    primary=verified(job['main'])
    raw=primary.decode('ascii').splitlines()
    header=raw[0].split('\t')
    check(header.count('S_S0_mm')==1 and header.index('S_S0_mm')==21,'S-column')
    ref=raw[-1].split('\t')
    column=dict(member=ref[1],line=ref[0],unit=ref[2],column='S_S0_mm',raw=ref[21])
    support_rows=[(None,None,r.t,None) for r in rows]
    donor=borrowed(support_rows,own,M,job['tol'],column,SEEDS)
    for key in ('all','own'):
        item=donor[key]
        check(item['paired']['n']==out[key]['n'],'borrowed-mass')
        if out[key]['n']<=4:donor[key]={'n':out[key]['n']}
    return dict(unit='mm',n_replaceable=int(own.sum()),missing=missing,by_support=out,
                H=h,native_share_all=shares,donor=donor),None
