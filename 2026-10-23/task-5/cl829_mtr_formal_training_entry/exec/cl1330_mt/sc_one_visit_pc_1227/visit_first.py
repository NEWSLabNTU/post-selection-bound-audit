"""Loaded after pinned_math and source_cg, within the memory-only stage."""
import base64
ST,AC,PR='F_statistics','F_acted','F_product'
PLAIN='C|F0'
def u64(b):return base64.b64encode(b).decode('ascii')
def raw64(s):return base64.b64decode(s,validate=True)
def verified(pack):
    b=raw64(pack['bytes'])
    check(P.digest(b)==pack['pin'],'member-pin')
    return b
def role(rec,key):
    k=rec[key]['name']
    check(k==key or re.fullmatch(key+r'_(?:[2-9]|[1-9][0-9]+)',k),'version')
    return k
def part(rec,key,cols,n):
    z=rec[key]
    b=verified(z)
    h,x=P.decode(b,role(rec,key),z['pin'],rec['seed'],cols,n)
    check(h['gate']['pass'] is True and h['index']==rec['index'] and h['source']==rec['formal'],'member-batch')
    return h,x,b
def rows_of(job,arms,lead,prefix=None):
    rows=[]
    n=job['n']
    check(tuple(r['seed'] for r in job['items'])==SEEDS,'seed-order')
    for rec in job['items']:
        seed=rec['seed']
        h,t,b=part(rec,ST,('baseline',*arms),n)
        j,a,_=part(rec,AC,('replaceable',*arms),n)
        check(h['gate']==j['gate'] and h['unit']=='mm' and j['order_sha256']==job['order']
              and rec['index']==job['index'],'gate-order')
        if lead:
            p,w,_=part(rec,PR,('W2',),n)
            check(h['gate']==p['gate'] and p['eps']==job['tol'],'gate-eps')
            r=h['table']['resampling']
            check(r['indices_sha256']==prefix and r['replicates']==2000 and r['scenarios']==n,'registered-prefix')
            check(np.array_equal(w['W2'],t[S]-t[N]),'W2-columns')
        own=P.bit(a['replaceable'],n)
        check(not rows or np.array_equal(own,rows[0].own),'own-mask')
        flags={}
        for name in arms:
            on=flags[name]=P.bit(a[name],n)
            check(not (on&~own).any() and np.array_equal(t[name][~on],t['baseline'][~on]),'closed')
            check(j['counts'][name]==dict(acted=int(on.sum()),abstained=int((own&~on).sum()),
                                            not_replaceable=int((~own).sum())),'flags')
        if PLAIN in flags:check(np.array_equal(flags[PLAIN],own),'C-mask')
        if 'M1' in flags:check(np.array_equal(flags['M1'],flags[N]),'M1-mask')
        rows.append(SimpleNamespace(t=t,seed=seed,own=own,acted=flags,stat=b,
                                    h=h,w=w['W2'] if lead else None))
    return rows

def paired(M,U,top,sub):
    x=np.mean(np.stack(top),axis=0)-np.mean(np.stack(sub),axis=0)
    z=np.where(U,x,np.nan)
    check(int(U.sum())>4 and np.isfinite(x).all(),'pair-support')
    draws=D.draw_means(M,z)[:,0]
    return dict(point=float(np.nanmean(z)),ordinary95=D.strict_band(draws)),draws

def first(job):
    n=job['n']
    check(4<n<=32768 and job['tol']==1e-7,'registration')
    M=registered(n)
    prefix=P.matrix_proof(M,n)
    rows=rows_of(job,(S,N,PLAIN,G),True,prefix)
    primary=verified(job['main'])
    bits=anchor(rows,M,primary)
    actual=[r.t['CG|F0'] for r in rows]
    source=[]
    for r,rec,sub in zip(rows,job['items'],actual):
        # Compare the actual right-hand operand, including every sign bit.
        check(sub.dtype==np.dtype('<f8') and sub.shape==(n,),'operand')
        sub.flags.writeable=False
        pos,size,pin=source_cg(r.stat,rec[ST]['pin'],r.seed,rec[ST]['name'],job['index'],
                               rec['formal'],n,sub.tobytes())
        closed=r.own&~r.acted[G]
        nclosed=int(closed.sum())
        distinguishes=bool(np.any(r.t[PLAIN][closed]!=r.t['baseline'][closed]))
        source.append(dict(seed=r.seed,offset=pos,length=size,operand=pin,cg_closed=nclosed,
                           identity='first-acceptance+closed' if distinguishes else 'first-acceptance-only'))
    allw=np.ones(n,bool)
    top=[r.t[S] for r in rows]
    cg,y=paired(M,allw,top,actual)
    control,z=paired(M,allw,top,[r.t[N] for r in rows])
    check(cg['ordinary95'] is not None and control['ordinary95'] is not None,'pair-band')
    ref=list(map(float.fromhex,bits[-1]))
    check(all(math.isfinite(v) and abs(v-a)<=job['tol'] for v,a in
              zip([control['point'],*control['ordinary95']],ref)),'same-route-W2')
    result=dict(support='all',contrast='S|F0-CG|F0',n=n,unit='mm',**cg,
                verified_W2_cells=12,same_route_W2=True,source=source)
    reuse=dict(cg=cg,control=control,cg_draws=u64(y.astype('<f8').tobytes()),
               control_draws=u64(z.astype('<f8').tobytes()),prefix=prefix,
               stream=P.digest(memoryview(M).cast('B')))
    return result,reuse
