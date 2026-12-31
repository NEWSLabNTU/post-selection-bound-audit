"""Recheck just the prior F0-29 point and first draw. No deployment or reference re-fit.
r16 lines 112-114, 311: failed inverse => exact projection of residual directions.
Each same-weight bound must enclose the optimum, every free product =0, every
one-sided product <=0. One step wrongly rounded up, skipped restart, or changed
gap flag must fail. Old inverse-route outputs remain separate historical evidence.
"""
from pathlib import Path
from hashlib import sha256
import os,sys,tempfile
from fractions import Fraction as Q
from math import isqrt
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','BLIS_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS','OPENBLAS_MAIN_FREE','GOTOBLAS_MAIN_FREE'):
    os.environ[k]='1'
T=Path.cwd()
A=T/'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/fast30p/train30p/w6'
def raw(p,h):
    d=p.read_bytes()
    assert sha256(d).hexdigest()==h, p.name
    return d
def check_small(tag,name,tbl,manifest,tmp):
    overlay=A/tag
    dest=tmp/'t5'
    rev={n:h for n,s,h in [x.split('\t') for x in raw(overlay/'F029.tsv',manifest).decode().splitlines()[1:]]}
    allowed=set('choose_h kernels prepare_h wf29h wire29h book16 exact16 sample28c student28c reader_r2 primitives r9_input analysis_core cl243_core cl244_core cl245_core cl248_core cl253_core cl259_core blocks_29g intake_h ledger_fields_j packet_fields_j packet_j training_j fit_n_r3 supervise_p12_open weights_i meter_h reduced_h p12_bridge shared_target cl240_core ndp_m'.split())
    for path,h in {**tbl,**rev}.items():
        if path not in rev and Path(path).stem not in allowed:continue
        v=raw((overlay/'t5' if path in rev else T)/path,h)
        target=dest/path
        target.parent.mkdir(exist_ok=True,parents=True)
        with target.open('xb') as w:w.write(v)
    # Only the pinned original numerics for reevaluation, no site code.
    B=T/'cl1329_keyan11/primary_29a'
    prev=list(sys.path)
    sys.path[:0]=[str(B/'plane_29d_r2'),str(B/'block_29g'),str(B/'../mechanism_common_r16_synth_1228')]
    for path,h in tbl.items():
        if Path(path).stem in ('plane_29d','reduce_29g','blocks_29g','book16','exact16'):raw(T/path,h)
    before=set(sys.modules)
    import plane_29d as exact, blocks_29g as orig, reduce_29g as ref
    for n in ('plane_29d','reduce_29g','blocks_29g','book16','exact16'):
        assert n not in before
        sys.modules.pop(n,None)
    sys.path[:]=prev
    m=dest/'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n'
    sys.path[:0]=[str(m),str(m/'r3'),str(T/'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r2')]
    import link_n as link
    ctx=link.load(name)
    raw(T/'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/r2/toy_n_r2.py','ae2fabfb99c1cabb240aa1515cd33d85a8ca73780f14478a816b8a316d4be7ce')
    from toy_n_r2 import toy
    import fit_n_r3 as fit, bound30p as fast, parts_30p as parts, paired_h as ph, blocks_29g as blocks
    assert ctx.job.link.paired_h is ph and parts.kernel is fast
    check('worker-count', ph.TEAM_SIZE, 6)
    check('kernel-locally-staged',Path(fast.__file__).resolve()==dest/'cl1329_keyan11/primary_29a/p12_29h/bound30p.py',True)
    check('kernel',sha256(Path(fast.__file__).read_bytes()).hexdigest(),PIN)
    check('limit',fast.plane.LIMIT,Q(1,1000))
    f=ctx.job.f
    np=f.np
    proj,view=link.adapt(ctx,*toy(ctx))
    src=f.prepare(proj,view,name)
    bank=f.bank_for(src,'AB')
    pkt=next(fit.teacher(src,bank))
    rec,_=ctx.job.pkt.fold_records(src.cell,bank,pkt,0,0,f.draw29(),f.check)
    check('F0-29', pkt.x.shape, (10,29))
    groups={}
    for i,v in rec.items():
        r=v.row
        g=r.seed,'low' if r.speed<3 else 'high','on' if r.cg or r.nh else 'off'
        groups.setdefault(g,[]).append((src.cell.live.index(i),r))
    ids=ph.schedule(len(src.cell.keys))
    counts=tuple(int(x) for x in np.bincount(ids[0],minlength=len(src.cell.keys))[list(src.cell.live)])
    assert ids.shape==(2000,11)
    check('original-blocks',len(groups),1)
    for key,rows in groups.items():
        n=len(src.cell.live)
        old=orig._one(key,rows)
        fnew=blocks._one(key,rows)
        b=parts._unpack(parts._pack(fnew))
        assert (old.key,old.positions,old.v_upper)==(b.key,b.positions,b.v_upper)
        for a,z in [(old.b2,b.b2),(old.b3,b.b3)]:assert vars(a)==vars(z)
        print('F0-29 block',len(rows),'width',len(b.b2.keep),len(b.b3.keep),flush=True)
        check('original-width',(len(rows),len(b.b2.keep),len(b.b3.keep)),(2,4,4) if tag=='ND' else (2,3,5))
        wb=None
        for j,c in enumerate([(1,)*n,counts]):
            b2,b3,local=old.draw(c)
            check('point' if not j else 'draw1',local,((1,1),(0,1))[j])
            y=review(fast,exact,b,n,local,wb,(b2,b3))
            if j==0:wb=y.point_weights
        fast.clear_cache()

PIN='4b6a35de5948c7ac9323f05a3e93cc390c7331ce993b5fc394d1dee2a71043f2'
U=1<<160
LIMIT=Q(1,1000)
D=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_30a/work/variant/SOFTWARE.tsv'
N=T/'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/release/SOFTWARE.tsv'

def check(label,got,expected):
    print(label,'observed',got,'expected',expected,flush=True)
    if got!=expected: raise ValueError(label)

def tsv(p,h):
    return [l.split('\t') for l in raw(p,h).decode('utf-8-sig').splitlines()]

def independent(g,w,h,exact):
    # Only the integer unit h, not the residual or normalised directions,
    # is taken from the solver. Work on every unscaled original column.
    assert h>0 and h&(h-1)==0
    assert len(w)==len(g.columns) and all(u or v>=0 for u,v in zip(g.free,w))
    r=tuple(y-sum(a*b for a,b in zip(w,row)) for y,row in zip(g.y,zip(*g.columns)))
    assert all((v*h).denominator==1 for v in r)
    z=[]; alt=[]; hi=Q(0); low=Q(0); scale=h*U
    for m,x,y in zip(g.count,r[::2],r[1::2]):
        sq=x*x+y*y
        if not m or not sq:
            z.extend((Q(0),Q(0)))
            alt.extend((Q(0),Q(0)))
            continue
        grid=sq*scale**2
        k=isqrt(grid.numerator//grid.denominator)
        up=Q(k+(k*k<grid),scale)
        down=Q(k,scale)
        assert down**2<=sq<=up**2 and (up-Q(1,scale))**2<sq
        hi+=m*up
        low+=m*down
        z.extend(Q(int(v*U/up),U) for v in (x,y))
        alt.extend(v/exact.root(sq)[1] for v in (x,y))
    hi/=sum(g.count); low/=sum(g.count)
    assert all(x*x+y*y<=1 for x,y in zip(z[::2],z[1::2]))
    # Solve on original columns by rational row reduction, including
    # dependent rows, without calling the installed inverse or projection.
    col=g.columns
    def product(a,b):
        return sum((m*(x*u+y*v) for m,x,y,u,v in zip(
             g.count,a[::2],a[1::2],b[::2],b[1::2]) if m),Q(0))
    active=[j for j,f in enumerate(g.free) if f]
    while True:
        rows=[[product(col[j],col[k]) for k in active]+[product(col[j],z)] for j in active]
        pivots=[]
        for j in range(len(active)):
            i=len(pivots)
            pick=next((k for k in range(i,len(rows)) if rows[k][j]),None)
            if pick is None:continue
            rows[i],rows[pick]=rows[pick],rows[i]
            rows[i]=[v/rows[i][j] for v in rows[i]]
            for k,row in enumerate(rows):
                if i!=k and row[j]:
                    rows[k]=[v-row[j]*t for v,t in zip(row,rows[i])]
            pivots.append(active[j])
        assert all(not any(row) for row in rows[len(pivots):])
        adj=tuple(sum((row[-1]*col[k][i] for k,row in zip(pivots,rows)),Q(0))
                  if g.count[i//2] else Q(0) for i in range(len(z)))
        p=tuple(v-t for v,t in zip(z,adj))
        d=[product(c,p) for c in col]
        assert all(d[j]==0 for j in active)
        add=[j for j,v in enumerate(d) if not g.free[j] and v>0]
        if not add:break
        active.extend(add)
    length=exact.root(product(adj,adj))[1]
    assert length**2>=product(adj,adj)
    p=tuple(v/(1+length) for v in p)
    assert all(x*x+y*y<=1 for x,y in zip(p[::2],p[1::2]))
    assert all(product(p,c)==0 if f else product(p,c)<=0 for f,c in zip(g.free,col))
    val=max(Q(0),product(p,g.y)/sum(g.count))
    # Same weights, original plane's relative-root direction, forced second
    # route, to separate the direction's rounding from the route change.
    alt,_,_=exact.project(g,tuple(alt),tuple(g.free[i] for i in g.keep))
    altval=max(Q(0),g.inner(g.y,alt))
    assert all(g.inner(alt,c)==0 if f else g.inner(alt,c)<=0 for f,c in zip(g.free,col))
    assert all(x*x+y*y<=1 for x,y in zip(alt[::2],alt[1::2]))
    return hi,val,low,altval

def review(fast,exact,b,n,local,point,problems):
    # Observe only the four local Python functions during this single call.
    funcs=(fast.Draw.__init__.__code__,fast._fit.__code__,
           fast.Exact.certificate.__code__,fast._solve.__code__)
    rejected=[]; starts=[]; units=[]; solves=[]
    def observe(frame,event,arg):
        code=frame.f_code
        if code not in funcs:return None
        frame.f_trace_lines=False
        v=frame.f_locals
        if code is funcs[0] and event=='exception':
            rejected.append((arg[0].__name__,v.get('e')))
        elif code is funcs[1] and event=='call':
            starts.append((bool(v['donor']),tuple(map(float,v['start']))))
        elif code is funcs[2] and event=='return' and arg is not None:
            units.append((v['w'],v['h']))
        elif code is funcs[3] and event=='return' and arg is not None:
            solves.append((v['third'],tuple(v['attempts']),arg,tuple(starts),tuple(units)))
            starts.clear(); units.clear()
        return observe
    assert sys.gettrace() is None
    sys.settrace(observe)
    try:
        y,routes=fast._part(b,n,local,point)
    finally:
        sys.settrace(None)
    print('inverse failures (type, e with allowance)',[(t,None if e is None else float(e)) for t,e in rejected])
    check('reject-inverse',len(rejected),2)
    assert all((t=='LinAlgError' and e is None) or
               (t=='ArithmeticError' and e is not None and e>=Q(1,2)) for t,e in rejected)
    check('routes',routes,('orthogonal','orthogonal'))
    check('solve-order',tuple(x[0] for x in solves),(False,True))
    over=[]
    for index,(g,(third,attempts,ret,fit,record)) in enumerate(zip(problems,solves)):
        step=index+2
        hi,lo,best_w,path,eig=ret
        assert (path,eig)==('orthogonal',0)
        assert len(record)==len(attempts)
        evidence=[]
        for (value,lower,w),(rw,h) in zip(attempts,record):
            assert w==rw
            refhi,reflo,down,alt=independent(g,w,h,exact)
            assert value==refhi and lower==reflo and 0<=reflo<=refhi
            evidence.append((refhi,reflo,down,alt))
        print('step',step,'matched same-weight exact certificates',len(evidence),
              'of',len(attempts),'max relative-root direction delta mm',
              float(max(abs(p-q) for _,p,_,q in evidence)))
        first=evidence[0][0]-evidence[0][1]
        retry=first>LIMIT
        expected=[(False,(0.,)*len(g.keep))]
        if retry:expected.append((False,(1.,)*len(g.keep)))
        if third:
            i=g.names.index('W')
            assert attempts[-2][2]==tuple(Q(j==i) for j in range(len(g.names)))
            start=[0.]*len(g.keep)
            if any(g.columns[i]):
                k=i if i in g.keep else next(k for k in g.keep if g.columns[k]==g.columns[i])
                j=g.keep.index(k)
                start[j]=float(1/g.scales[j])
            expected.append((True,tuple(start)))
        check('actual-fit-starts',fit,tuple(expected))
        check('attempts',len(attempts),1+int(retry)+2*int(third))
        ub=min(x[0] for x in evidence)
        lb=max(x[1] for x in evidence)
        altlb=max(x[3] for x in evidence)
        min_floor=min(x[2] for x in evidence)
        assert hi==ub and hi==next(v for v,_,w in attempts if w==best_w)
        assert lo==Q(int(lb*U),U) and 0<=lb-lo<Q(1,U)
        assert lo<=lb<=ub and altlb<=ub
        check('no upper undercut or lower above feasible point',max(lo,lb,altlb)<=min_floor,True)
        assert y.point_weights[index]==best_w and (y.own,y.third)[index]==lo
        if ub-lo>LIMIT:over.append(step)
        print('initial gap mm',float(first),'retry',retry,'final gap mm',float(ub-lo),
              'over',ub-lo>LIMIT,'down-round mm',float(lb-lo),'max upper width mm',
              float(max(x[0]-x[2] for x in evidence)),flush=True)
        # Lower witnesses and feasible solutions independently bound the optimum.
        # Check both endpoint roundings and the original relative-root direction.
        check('initial >0.001 stable',
              (evidence[0][2]-evidence[0][1]>LIMIT,evidence[0][0]-evidence[0][3]>LIMIT),
              (retry,retry))
        check('final >0.001 stable',
              (min_floor-lb>LIMIT,ub-altlb>LIMIT,min_floor-altlb>LIMIT),
              (ub-lo>LIMIT,)*3)
    assert y.inherited==max(y.own,y.third) and y.route2 and not y.missing
    check('gap_over',y.gap_over,tuple(over))
    check('over_draw',fast.reduce.Draw((y,),3*sum(local)).counts['over_draw'],int(bool(over)))
    return y

if __name__=='__main__':
    assert __debug__
    tag=sys.argv[1]
    if tag=='ND':
        name='NDPNet'
        tbl={n:h for kind,mode,n,h in tsv(N,'c162c3c8447008a85d561a4fc1f5de10ae5012b6930e60db0b0fe94a87d2e5f0') if kind=='software'}
        manifest='b4ee317624cb313e5b2083d6da1787caabadc355d308312795dd072792308a36'
    else:
        assert tag=='DT2'
        name='DenseTNT'
        tbl={n:h for n,_,h in tsv(D,'083737f5c53df34dc06403efc97be9167caea2da98228ea11c593e26f9508162')}
        manifest='195a81b14dd35c30ebfa2f89c315dc493b375718ae857b3191b1a84b8aacca44'
    print(name,manifest,flush=True)
    with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent) as tmp:
        check_small(tag,name,tbl,manifest,Path(tmp))
    print('RESULT: PASS')
