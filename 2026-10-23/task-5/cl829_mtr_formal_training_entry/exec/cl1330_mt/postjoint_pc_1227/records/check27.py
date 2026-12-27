from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

import dataclasses as dc,inspect,math
from fractions import Fraction as Fr
from importlib.util import spec_from_file_location,module_from_spec
import numpy as np
say('PC SYNTHETIC ONLY; these inputs do not satisfy the older pre06 exercise.')
pins={'post27':'527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af',
      'held27':'c0e581eafe7404965722276309b9125f8b7bbc5b02aa4b150e4d43cc66052575'}
def load_code(name):
    path=home/(name+'.py')
    blob=path.read_bytes()
    ck(str(path),sha(blob),pins[name])
    m=module_from_spec(spec_from_file_location(name,str(path)))
    sys.modules[name]=m
    exec(compile(blob,str(path),'exec'),m.__dict__)
    return m
p=load_code('post27')
adm=load_code('held27')
def rejected(name,fn,code,exc=p.Stop):
    try:
        fn()
    except exc as e:
        ck('negative '+name,str(e),code)
    else:
        ck('negative '+name,'accepted',code)
def match(name,a,b):
    # Synthetic independent arithmetic to 12 decimal places. No tolerance substitution for real gates.
    ck(name,None if a is None else round(float(a),12),None if b is None else round(float(b),12))
def wire(h):
    return (json.dumps(h,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def enc(h,v):
    return wire(dict(h,arrays=[[k,list(x.shape)] for k,x in v.items()]))+b''.join(np.asarray(x,'<f8').tobytes() for x in v.values())

try:
    # Only strings created here go into the redactor.
    block=['item 12b, arm F, 20261006: 17 cells with four or fewer windows',
           'item 12b, arm C, 20261008: 1 cells with four or fewer windows',
           'projection, three seeds: point/primary/Kp',
           'projection, three seeds: companion/min6/legal_delete/sign/1/stay/window/donor',
           'joint interval TV_donor, defined in 923 of 1000 draws',
           'reading of the three seeds: values covered by the small-cell rule are suppressed',
           'MTR_F_SUPPLEMENT_PRIVATE.tsv: mean, 2 blank cells, TEST-DO-NOT-ECHO']
    log=''.join('HELD '+x+'\n' for x in block)+'COMPLETE, some values held back\n'
    a=dict(binding=adm.BIND,exit_rc=0,status=0,acceptance=2,out=log)
    allowed=(('profile','small_cell'),('projection','small_cell'),('projection_interval','undefined'),
             ('projection_reading','small_cell'),('supplement','executed_share_unavailable'))
    ck('admin-only',adm.project(**a),allowed)
    for k,val in [('out',log.replace('HELD ','ABSENT ',1)),('out',log.replace('point/primary/Kp','unknown')),
                  ('out',log.replace('COMPLETE, some values held back','REFUSED')),('acceptance',3),
                  ('exit_rc',1),('status',5),('binding',(*adm.BIND[:-1],'other'))]:
        rejected('admin '+k,lambda:adm.project(**{**a,k:val}),'admin_unclassified',adm.Hold)

    core=p.shared()
    ck('C216 expected path',Path(core.__file__),root/'cl1329_keyan11/b2_1226/pc_fallback_folds_1226/fallback.py')
    ck('C216 mtr_fallback compiled path',Path(core.mtr_fallback.__code__.co_filename),Path(core.__file__))
    ck('C216 expected bytes',sha(Path(core.__file__).read_bytes()),'409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046')
    say('NumPy',np.__version__,'Python',sys.version)
    # One repeated set of ten synthetic roles in each of the five scenario folds.
    ids=[]
    for fold in range(5):
        j=0
        while len(ids)<(fold+1)*10:
            j+=1
            k='PC-测试-'+str(fold)+'-'+str(j)
            if int.from_bytes(hashlib.sha256(b'womd-fold-v1|'+k.encode()).digest(),'big')%5==fold:
                ids.append(k)
    ids=tuple(ids)
    order=sha(json.dumps(ids,ensure_ascii=False,separators=(',',':')).encode('utf8'))
    F=np.repeat(np.arange(5),10)
    n=len(ids)
    kind=np.arange(n)%10
    own=kind!=9
    v=np.tile(np.array([0.,.01,.02,.03,.05,.05,.12,.45,1.,.015]),5)
    R=p.Roster(ids,order,sha(b'PC-test-index'),F,own,ids,v)
    ck('label-free signature',tuple(inspect.signature(p.partition).parameters),('roster',))
    ck('only permitted roster slots',tuple(x.name for x in dc.fields(R)),
       ('ids','order_sha256','index','folds','own','speed_ids','v0'))
    f,b,l,cuts,groups=p.partition(R)
    ck('independent folds',np.array_equal(f,F),True)
    ck('fold-specific Q30 ties',list(np.asarray(cuts)[:,2]),[.02]*5)
    ck('right cut lowest three',np.array_equal(groups['P10'],np.isin(kind,[0,1,9])),True)
    ck('fixed cut strictly below',np.array_equal(groups['near_stationary'],np.isin(kind,[0,1,2,3,9])),True)
    ck('full universe with non-swappable low',int((groups['P10']&~b).sum()),5)
    changed=v.copy();changed[:10]=50.
    other=p.partition(dc.replace(R,v0=changed))[3]
    ck('held-out speed cannot change training cuts',cuts[0],other[0])
    ck('other folds see that change',cuts[1]!=other[1],True)
    changed=v.copy();changed[~own]=85.
    ck('all non-swappable speeds excluded from training',p.partition(dc.replace(R,v0=changed))[3]==cuts,True)
    @dc.dataclass(frozen=True)
    class Invalid(p.Roster):
        loss: int=0
    rejected('gain input',lambda:p.partition(Invalid(**vars(R))),'roster-schema')
    rejected('duplicate window',lambda:p.partition(dc.replace(R,ids=(ids[1],*ids[1:]))),'order')
    rejected('speed order',lambda:p.partition(dc.replace(R,speed_ids=ids[::-1])),'order')
    rejected('outer fold',lambda:p.partition(dc.replace(R,folds=np.roll(F,1))),'fold')
    rejected('missing speed',lambda:p.partition(dc.replace(R,v0=None)),'vector')
    rejected('no train',lambda:p.partition(dc.replace(R,own=~np.ones(n,dtype=bool))),'no-training-support')

    seeds=(20261006,20261007,20261008)
    M=p.matrix(n)
    mt_ref=np.random.Generator(np.random.PCG64(20261115)).integers(0,n,(20000,n))
    ck('registered all positions',np.array_equal(M,mt_ref),True)
    prefix=sha(mt_ref[:2000].astype('<i8').tobytes())
    eps=1e-7  # fixture parameter solely, NOT an asserted release value
    til=lambda z:np.tile(np.array(z,dtype=float),5)
    C,G,S,D,N='C|F0','CG|F0','S|F0','Sdonor|F0','N6|F0'
    c,g,s,d,nn=[til(z) for z in ([2,4,-1,3,-2,1,2,-3,4,0],[0,-1,0,0,0,0,3,0,-2,0],
                  [1,0,3,-2,0,0,0,1,0,0],[2,-1,0,0,3,0,-4,0,1,0],[0,2,-2,4,-3,0,0,0,1,0])]
    on={C:own,G:np.isin(kind,[1,2,6,8]),S:np.isin(kind,[0,2,3,5,7]),
        D:np.isin(kind,[0,1,4,6,8]),N:np.isin(kind,[1,2,3,4,8])}
    CHECKS={str(fold):4 for fold in range(5)}
    def sample(passes=seeds,mode='three',mutation=None):
        handed={};buffers={};points=[]
        for j,seed in enumerate(seeds if mode=='three' else seeds[:1],1):
            Fpin=sha(('PC-%d'%seed).encode())
            baseline=10*j+kind.astype(float)
            act=dict(on,replaceable=own)
            t={k:baseline+j*x for k,x in zip((C,G,S,D,N),(c,g,s,d,nn))}
            t.update(baseline=baseline,S_choice=np.where(on[S],0,-1),Sdonor_choice=np.where(on[D],1,-1))
            prod={'W1':s*j,'W4':nn*j,'W2':(s-nn)*j}
            counts={k:dict(acted=int(m.sum()),abstained=int((own&~m).sum()),not_replaceable=5) for k,m in on.items()}
            gate={'pass':seed in passes}
            if seed in passes:
                points.append(t[S])
            else:
                t,prod,act={},{},{}
            fh=dict(version=1,seed=seed,source=Fpin,index=R.index,gate=gate)
            tab=dict(resampling=dict(scenarios=n,replicates=2000,indices_sha256=prefix))
            a=dict(F_statistics=(dict(fh,unit='mm',table=tab),t),
                   F_acted=(dict(fh,counts=counts,order_sha256=order),act),
                   F_product=(dict(fh,eps=eps,native27=dict(windows=n,empty_swap=5,abstain_nonempty=20,acted=25)),prod))
            if mutation and j==2:
                mutation(a)
            raw={}
            receipts={'F':Fpin}
            for role,(head,arr) in a.items():
                # Simulate one reissued member already accepted under its final version.
                if role==p.ST and j==3:
                    receipts[role]=sha(b'older')
                    role+='_2'
                raw[role]=enc(dict(head,arm=role),arr)
                receipts[role]=sha(raw[role])
            handed[seed]=dict(seed=seed,index=R.index,receipts=receipts)
            buffers[seed]=raw
        ref=None if not passes else dict(line='MTR-F',unit='mm',column='S_S0_mm',
               member='joint' if len(passes)>1 else str(passes[0]),
               raw=repr(float(np.mean(np.stack(points),axis=0).mean())))
        return dict(roster=R,handed=handed,buffers=buffers,passes=passes,draws=M,eps=eps,primary=ref,mode=mode,
                    fold_counts={seed:{G:CHECKS} for seed in passes})

    job=sample()
    z=p.analyse(**job)
    ck('joint three',z['scope'],'joint')
    ck('unwritten split',z['middle_high'],'split_not_specified')
    ck('same axis no mutation',np.array_equal(M,mt_ref) and not M.flags.writeable,True)
    ck('matched S',z['donor']['all']['independent_S'],'matched_original_point')
    ck('no invented reference',[(z['donor'][k][a]) for k,a in [('all','independent_Sdonor'),('own','independent_S'),('own','independent_Sdonor')]],['not_evidenced']*3)
    for key,expected in [('all',Fr(2,5)),('own',Fr(4,9))]:
        item=z['donor'][key]
        match(key+' hand donor',item['paired']['point'],expected)
        match(key+' own minus donor totals',item['S_mm']-item['Sdonor_mm'],expected)
    # Computed by direct indexing into each repeated scene, independent of frequency matrices.
    def independent(name,actual,x,mask):
        samples=mask[mt_ref]
        den=samples.sum(1)
        u=(x[mt_ref]*samples).sum(1)
        dist=np.divide(u,den,where=den>0,out=np.full(len(den),np.nan))
        ref=np.quantile(dist,[.025,.975]) if (den>0).all() else None
        ck(name+' n',actual['n'],int(mask.sum()))
        match(name+' point',actual['point'],np.mean(x[mask]) if mask.any() else None)
        ck(name+' band present',actual['A95'] is not None,ref is not None)
        if ref is not None:
            match(name+' lower',actual['A95'][0],ref[0])
            match(name+' upper',actual['A95'][1],ref[1])
        return dist
    allw=np.ones(n,bool)
    for key,m in [('all',allw),('own',own)]:
        independent(key+' donor',z['donor'][key]['paired'],2*(s-d),m)
        for lab,x in zip(p.TAGS,(~on[G]*s,~on[G]*(s-d),~on[G]*(s-nn),on[G]*(g-s),~on[G]*on[S]*(s-c))):
            independent(key+' '+lab,z['fallback']['table'][key][lab],2*x,m)
    ck('not the donor-fill contrast',z['donor']['all']['paired']['point']!=z['fallback']['table']['all']['minus_donor_fill']['point'],True)
    for j,seed in enumerate(seeds,1):
        detail=z['fallback']['table']['seeds'][str(seed)]
        ck('all closed and S in closed',detail['all'],dict(n=50,cg_closed=30,s_in_closed=20))
        ck('own closed and S in closed',detail['own'],dict(n=45,cg_closed=25,s_in_closed=20))
        for k in range(5):
            ck('fold '+str((seed,k)),detail['fold_totals'][str(k)],
               dict(n_O=5,n_U=4,sum_C_F0_O_mm=j,sum_C_F0_U_mm=3*j))
    for key,low in [('P10',np.isin(kind,[0,1,9])),('near_stationary',np.isin(kind,[0,1,2,3,9]))]:
        item=z['stationary'][key]
        dd=[]
        cont=[]
        for i,(label,m) in enumerate([('low',low),('rest',~low)]):
            a=item['groups'][label]
            for lab,x in zip(('C','CG','N6','S'),(c,g,nn,s)):
                independent(key+label+lab,a[lab],2*x,m)
            dd.append(independent(key+label+'D',a['D'+str(i)],2*(s-g),m))
            cont.append(a['contribution'])
            match(key+label+' contribution',cont[-1],2*(s-g)[m].sum()/n)
        match(key+' full',sum(cont),Fr(3,5))
        match(key+' paired I hand',item['I']['point'],Fr(22,21) if key=='P10' else Fr(6,5))
        direct=dd[0]-dd[1]
        bands=np.quantile(direct,[.025,.975]) if np.isfinite(direct).all() else (None,None)
        for j in range(2):
            match(key+' I band '+str(j),item['I']['A95'][j] if item['I']['A95'] else None,bands[j])
        independent(key+' R',item['R'],2*(s-np.where(low,0,g)),allw)
        match(key+' R hand',item['R']['point'],Fr(2,5))
        ck(key+' coverage',item['groups']['low']['S']['n']+item['groups']['rest']['S']['n'],n)
    # Isolated deterministic duplicate/pure draws, with no outside readings.
    m=np.array([True,True,False,False])
    dd=np.array([[1,1,3,3],[2,2,3,3],[1,1,1,3]],dtype=np.int64)
    Y=np.array([1.,-1.,8.,0.])[:,None]
    raw,den=p.reduction(dd,Y,(m,~m))
    ck('BBDD CCDD BBBD denominator',den.tolist(),[[2,2],[0,4],[3,1]])
    dist=p.ratio(raw[:,0,0],den[:,0])
    ck('repeated and empty',list(np.isnan(dist)),[False,True,False])
    ck('conditional denominator',dist[0],-1.)
    ck('empty draw leaves point',p.result(0.,dist,2),dict(point=0.,A95=None,n=2,missing='empty_draw'))
    ck('empty population',p.result(None,dist,0),dict(point=None,A95=None,n=0,missing='empty_support'))
    s0=np.zeros((1,3,6))
    s0[0,:,4]=[2,0,2];s0[0,0,3]=3;s0[0,2,5]=3
    b0=np.array([[2.,2.,4.]])
    ck('split point',tuple(float(a[0]) for a in p.validate_split(b0,s0,4,eps)),(1.,.75))
    bad=b0.copy();bad[0,0]=3
    rejected('wrong denominator',lambda:p.validate_split(bad,s0,4,eps),'draw-denominator')
    badsum=s0.copy();badsum[0,2,4]=4.
    rejected('conditional mean as contribution',lambda:p.validate_split(b0,badsum,4,eps),'contribution')
    badr=s0.copy();badr[0,2,5]=4.
    rejected('R changed',lambda:p.validate_split(b0,badr,4,eps),'weighted-R')
    rejected('no retreat',lambda:p.check_retreat(g,groups['P10'],g),'retreat')
    for subset in [seeds[:2],seeds[1:2],()]:
        run=p.analyse(**sample(subset))
        ck('roster '+str(subset),run['scope'],{2:'joint',1:'single_only',0:'no_passer'}[len(subset)])
        if subset:
            mult=sum(seeds.index(x)+1 for x in subset)/len(subset)
            match('subset paired point',run['donor']['all']['paired']['point'],mult/5)
        else:
            ck('no seed no table',run['donor'],None)
    one=p.analyse(**sample(seeds[:1],mode='pre06'))
    ck('one-record rehearsal interface only',(one['scope'],one['fallback']),('single_only',None))
    absent=p.analyse(**{**job,'primary':None})
    ck('missing reference left open',absent['donor']['all']['independent_S'],'not_evidenced')
    def altered(k,v):
        return p.analyse(**{**job,k:v})
    rejected('drop enrolled seed',lambda:altered('passes',seeds[:2]),'identity')
    rejected('pool seeds',lambda:altered('roster',dc.replace(R,ids=ids*3)),'order')
    rejected('swap roster',lambda:altered('passes',seeds[::-1]),'roster')
    rejected('original S point',lambda:altered('primary',dict(job['primary'],raw='-1.0')),'main-point')
    rejected('display or different column',lambda:altered('primary',dict(job['primary'],column='W1_mm')),'main-column')
    yc=M.copy();yc[-1,-1]=(int(yc[-1,-1])+1)%n
    rejected('last draw',lambda:altered('draws',yc),'matrix-order')
    wrong={**job['buffers'],seeds[0]:dict(job['buffers'][seeds[0]],F_product=b'different')}
    rejected('member digest',lambda:altered('buffers',wrong),'member-sha')
    wrong={**job['buffers'],seeds[2]:{**job['buffers'][seeds[2]],p.ST:b'old'}}
    rejected('old beside latest',lambda:altered('buffers',wrong),'final-version')
    wrongfold={seeds[0]:{G:{**CHECKS,'1':3}}}
    rejected('fold count',lambda:altered('fold_counts',wrongfold),'fold-counts')
    def swap(a):
        t=a[p.ST][1]; t[S],t[N]=t[N],t[S]
    # One field in exactly one member (fresh test receipts). For a full exchange,
    # pass the exchanged totals to the direct W2 witness, without editing the checker.
    def mutationcheck(nm,m,code):
        rejected(nm,lambda:p.analyse(**sample(mutation=m)),code)
    mutationcheck('W2 sign',lambda a:a[p.PR][1].update(W2=-a[p.PR][1]['W2']),'W2')
    mutationcheck('W1 reference',lambda a:a[p.PR][1].update(W1=a[p.PR][1]['W4']),'W1')
    mutationcheck('W4 reference',lambda a:a[p.PR][1].update(W4=a[p.PR][1]['W1']),'W4')
    mutationcheck('swap S and N6',swap,'closed')
    mutationcheck('wrong gate',lambda a:a[p.AC][0].update(gate={'pass':False}),'identity')
    mutationcheck('wrong F source',lambda a:a[p.ST][0].update(source='1'*64),'identity')
    mutationcheck('wrong prefix',lambda a:a[p.ST][0]['table']['resampling'].update(indices_sha256='1'*64),'prefix')
    mutationcheck('wrong order',lambda a:a[p.AC][0].update(order_sha256='1'*64),'unit-order')
    mutationcheck('no donor',lambda a:a[p.ST][1].pop(D),'missing-or-trailing')
    mutationcheck('no real bit',lambda a:a[p.AC][1].pop(G),'missing-or-trailing')
    mutationcheck('not same mask',lambda a:a[p.AC][1].update(replaceable=np.roll(own,1)),'mask')
    mutationcheck('donor ordinal',lambda a:a[p.ST][1].update(Sdonor_choice=np.zeros(n)),'choice')
    mutationcheck('gate proxy for true zero',lambda a:a[p.AC][1].update({G:g!=0}),'counts')
    mutationcheck('donor abstention total zero',lambda a:a[p.ST][1].update({D:np.where(on[D],a[p.ST][1][D],0.)}),'closed')
    mutationcheck('unapproved tolerance',lambda a:a[p.PR][0].update(eps=eps*2),'eps')
    ck('PRE06 original inputs exercised',False,False)
    say('Original two runs, independent speed, primary point and all real administrative classes remain unevidenced.')
    for name,h in pins.items():
        ck('after '+name,sha((home/(name+'.py')).read_bytes()),h)
    ck('kernel after',sha(Path(core.__file__).read_bytes()),p.PIN)
    ck('after',sha(src.read_bytes()),sys.argv[1])
    say('RESULT: PASS')
except BaseException:
    import traceback
    traceback.print_exc(file=out)
    raise
