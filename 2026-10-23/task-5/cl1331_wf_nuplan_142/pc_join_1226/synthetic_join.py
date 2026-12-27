"""One original-order toy batch. No old test module or production opener."""
from pathlib import Path
from types import SimpleNamespace as NS,ModuleType
from contextlib import redirect_stdout,redirect_stderr
from dataclasses import replace
from math import isclose,fsum
from hashlib import sha256
import copy,sys,json,traceback,pickle
import numpy as np

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
def sha(v):return sha256(v).hexdigest()
def digest(v):return sha(pickle.dumps(v,protocol=5))  # synthetic bytes, in RAM only
def eq(k,v,w):
    print(k,'observed',v,'expected',w,flush=True)
    if v!=w:raise AssertionError(k)
def near(k,v,w):
    print(k,'observed',v,'expected',w,'absolute tolerance 1e-9',flush=True)
    if not isclose(v,w,abs_tol=1e-9,rel_tol=0):raise AssertionError(k)
def reject(k,fn,kind,expected):
    try:fn()
    except kind as exc:
        eq(k,(type(exc).__name__,str(exc)),(kind.__name__,expected))
        return
    raise AssertionError(k+' did not reject')
def module(name,src=None,pin=None):
    m=ModuleType(name)
    sys.modules[name]=m
    parent,_,leaf=name.rpartition('.')
    if parent:setattr(sys.modules[parent],leaf,m)
    if src is None:m.__path__=[]
    else:
        raw=src.read_bytes()
        eq(name,sha(raw),pin)
        m.__file__=str(src)
        m.__package__=parent
        exec(compile(raw,str(src),'exec'),m.__dict__)
    return m
def load():
    raw=(HERE/'pins.tsv').read_bytes()
    eq('pinned imports',sha(raw),'17790a126b6b19c1130f5c9a1063cf40268b504858b10f87f9b1d06829355019')
    pins={n:(ROOT/p[3:].replace('\\','/'),h) for n,p,h in
          (l.split('\t') for l in raw.decode().splitlines())}
    for name in ('wf','wf.r2','wf.secondary22','wf.cosine22'):module(name)
    lib=NS()
    for name in ('wf.r2.day_bands','wf.r2.stat_inference','wf.r2.postlabel_analysis',
                 'wf.secondary22.secondary_r2','wf.cosine22.bands','after','choice','post',
                 'link','sections','joint','cal2','flow','core','join','six','daily3',
                 'three_join','transfer_join','cosine_join','final_join'):
        setattr(lib,name.split('.')[-1],module(name,*pins[name]))
    return lib,module('pcwire',HERE/'join_pc.py','a44187c54d678792514b9aa8e7c8dc1feba4e94e70b849764474b0e0c04d8554')
def enc(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def plane(x):return np.tile(np.array([x,0.],dtype=np.float64),(30,1))
def window(i):
    d=i if i<60 else 1
    rec='rec'+str(d)
    obj='ego'
    key=dict(recording_id=rec,center_id=obj,anchor_us=i+100)
    k=enc([rec,i+100,obj]).decode()
    wid=sha(enc(key))
    L=int(i!=3)
    slots=[obj]+['out'+str(j) for j in range(1,32)]
    ids=['in'] if L else []
    info=dict(key=k,recording=rec,day='day'+str(d),city=B.day.CITIES[d%5],
              date='date'+str(d),vehicle='vehicle'+str(d),excess=L)
    acts=[dict(kind='S0',slot=-1,candidate=-1,object_id=None,candidate_id=None)]
    acts.extend(dict(kind='D',slot=o,candidate=-1,object_id=slots[o],candidate_id=None)
                for o in range(1,32))
    acts.extend(dict(kind='R',slot=o,candidate=0,object_id=slots[o],candidate_id='in')
                for o in range(1,32) if L)
    w=dict(key=key,window_id=wid,vehicle_day=info['day'],slot_ids=slots,candidate_ids=ids,actions=acts)
    expected=(k,wid,rec,info['city'],info['day'],info['vehicle'],info['date'],
              tuple((o,'out'+str(o),'in') for o in range(1,32) if i!=3))
    return info,w,expected

def fixture():
    n=62
    meta,windows,roster=zip(*(window(i) for i in range(n)))
    meta=list(meta)
    totals=dict(qualified=n,active_days=60,requested=60,no_eval_days=0,replaceable=n-1)
    coverage=dict(totals=totals,bits_checked=30*n)
    m=NS(keys=[r['key'] for r in meta],n=n,next=n,complete=True,blocked=True,
         coverage=coverage,v0=np.array([1.]*60+[7.]*2),packages={},issues={},data={},rows={})
    doc=dict(schema='wf31-day-v2',systems={})
    cap=L.post.Capture(None)
    for i,r in enumerate(meta):
        cap.rows.append(dict(key=r['key'],mask_accepted=True,reason=None,mask30=np.ones(30,bool),
                     system_reasons=dict.fromkeys(S),predictions_by_seed={},target_xy=plane(0)))
    metrics={}
    anchors={}
    for pos,s in enumerate(S):
        v0=[4,3,1][pos]
        delta=([-4,2,2],[3,-3,1],[4,7,-1])[pos]
        priv=dict(window_id=tuple(w['window_id'] for w in windows),S0=[],C_med=[],
            S=dict(acted=[],output=[],ungated_row=[]),A_S=dict(acted=[],menus=[]),
            N6=dict(acted=[],ungated_step=[],output=[]),M1=dict(acted=[],output=[]),
            M2=dict(acted=[],output=[]),n6_pool_code=[])
        disp=dict(acted=[],rows=[],s_output=[])
        ds=m.rows[s]=[]
        m.issues[s]=[None]*n
        losses=m.data[s]={k:[] for k in ('C-med','S','N6','H')}
        for i,(r,w) in enumerate(zip(meta,windows)):
            u=(i+1)/8.
            Lc=r['excess']
            on=i%4!=3 and i!=61
            p=0. if i==5 else v0*u
            c=-2*u if i==0 else 0. if i==4 else p
            steps=list(delta)+[40]*28
            if i==1 and pos==0:steps[2]=steps[0]
            if i in (0,4):steps=[1,2]+[40]*29
            native=np.array([p]*32+[p+v*u for v in steps if Lc],np.float64)
            a=len(native)
            j=32+pos if on else -1
            chosen=c+native[j]-p if on else c
            rr=dict(key=r['key'],recording=r['recording'],city=r['city'],vehicle=r['vehicle'],
                    date=r['date'],vehicle_day=r['day'],window_id=w['window_id'],L=Lc,
                    s_acted=on,arms={'S':'b:%d'%j if on else 'C-med'},
                    s_menu=['b:%d'%z for z in range(32,a)] if on else [])
            ds.append(rr)
            priv['S0'].append(plane(p))
            priv['C_med'].append(plane(c))
            priv['S']['acted'].append(on)
            priv['S']['ungated_row'].append(j)
            priv['S']['output'].append(plane(chosen))
            priv['A_S']['acted'].append(on)
            priv['A_S']['menus'].append(np.arange(32,a) if on else np.array([],int))
            priv['n6_pool_code'].append(Lc)
            disp['acted'].append(on)
            disp['rows'].append(j)
            disp['s_output'].append(plane(chosen))
            for arm in ('N6','M1','M2'):
                priv[arm]['acted'].append(False)
                priv[arm]['output'].append(plane(c))
            priv['N6']['ungated_step'].append(plane(0))
            top=((np.arange(a)+pos+1)%6).astype(np.int16)
            prob=np.eye(6,dtype=np.float32)[top]
            t=np.zeros((a,6,30,2),np.float32)
            t[:,:,:,0]=10000.
            t[np.arange(a),top,:,0]=native[:,None]
            cap.rows[i]['predictions_by_seed'][s]=tuple(L.post.frozen(v) for v in (t,prob,top))
            ade=np.abs(native)*1000.
            metrics[i,s]=L.post.frozen(np.repeat(ade[:,None],3,axis=1))
            for k,v in zip(losses,(abs(c)*1000.,abs(chosen)*1000.,abs(c)*1000.,
                                    max(0.,ade[0]-ade[32:].min()) if Lc else 0.)):
                losses[k].append(v)
        for k in losses:losses[k]=np.asarray(losses[k])
        for k in ('S0','C_med'):priv[k]=np.stack(priv[k])
        for k in ('S','N6','M1','M2'):priv[k]['acted']=np.array(priv[k]['acted'],bool)
        ledger=sha(str(s).encode())
        m.packages[s]=dict(system=s,metadata={'rows':meta},windows=windows,ledger_sha=ledger,
                           private=priv,displacement=disp)
        doc['systems'][str(s)]=dict(ledger=ledger,windows=ds)
        x=losses['C-med']-losses['S']
        point=fsum((fsum((x[1],x[60],x[61]))/3 if d==1 else x[d]) for d in range(60))/60
        anchors[str(s)]=dict(status='defined',point=point)
    anchors['average']=dict(status='defined',point=fsum(v['point'] for v in anchors.values())/3)
    main=dict(coverage=coverage,bands={'tables':{'S-C-med':anchors}})
    for i,r in enumerate(meta):
        for s in S:cap.metrics.append((s,i,r['key'],metrics[i,s],None))
    return m,cap,main,roster,enc(doc)

def exercise():
    m,cap,main,roster,data=fixture()
    seq=[]
    private=NS()
    def finish():
        seq.append('primary')
        return main
    def commit(result):
        seq.append('private')
        private.digest=digest(result)
        return private.digest
    def verify(r):
        seq.append('verified')
        return r is private.digest and r==digest(main)
    def check(r):
        seq.append('predictions')
        return r is main
    # No real grant. The checks below alter exactly one synthetic fact.
    unused=[]
    reject('unconfirmed primary',lambda:L.after.complete(NS(finish=lambda:main),lambda r:None,
           NS(check=lambda r:unused.append(1))),RuntimeError,'unconfirmed primary delivery')
    reject('permission denied',lambda:W.sealed('stub',lambda r:False),PermissionError,'primary or scope')
    eq('no optional callback',unused,[])
    reject('roster reversed',lambda:W.check_order(roster,roster[::-1]),W.Conflict,'ordered common roster')
    changed=list(roster)
    changed[2]=(*roster[2][:-1],((1,'wrong','in'),*roster[2][-1][1:]))
    reject('outgoing ID',lambda:W.check_order(roster,tuple(changed)),W.Conflict,'ordered common roster')
    reject('one mask bit',lambda:W.check_mask(np.arange(62)!=3,62),W.Conflict,'common support')
    reject('changed donor index',lambda:W.check_draw(tuple(range(20)),(19,*range(1,20)),
           np.zeros((20,30,2))),W.Conflict,'donor order')
    reject('true row retained',lambda:W.check_draw(tuple(range(20)),tuple(range(20)),
           np.zeros((21,30,2))),W.Conflict,'pseudo only')
    h=NS(main=m,finish=finish,spent=True)
    bind=NS()
    F=L.final_join
    wire=W.Batch(NS(flow=None,cal2=L.cal2,three=None,transfer=L.transfer_join,
                    cosine=L.cosine_join,bands=B,final=None),roster,verify)
    before=sha256()
    after=sha256()
    stats=dict(draws=0,windows=0,wrong=0)
    examples={}
    def run3(main,keep,core,*,tap):
        seq.append('draws')
        def drawn(s,i,d):
            stats['draws']+=1
            before.update(d.tobytes())
            tap.drawn(s,i,d)
        def window(s,i,c,v,ys,draw,hp):
            stats['windows']+=1
            # Donors all have a positive native error along x. This tests the
            # actual pseudo directions, and cannot be inferred from H-prime.
            if draw is not None:
                if ys.shape!=(20,30,2) or not np.array_equal(ys,np.tile(
                        plane(c[0,0]-abs(c[0,0])),(20,1,1))):stats['wrong']+=1
            tap.window(s,i,c,v,ys,draw,hp)
            if draw is not None:after.update(draw.tobytes())
            if s==S[0] and i in (0,4,60,61):
                examples[i]=tap.rows[s][-1] if tap.rows[s] else 'missing'
        return L.three_join.run(main,keep,core,tap=NS(drawn=drawn,window=window))
    wire.lib.three=NS(COLUMNS=L.three_join.COLUMNS,REASONS=L.three_join.REASONS,
                      run=run3,support=L.three_join.support)
    # Primary storage, the older retention writers and access authority are
    # in-memory stubs. Never call a file service, read back a stream or re-score.
    def retain(op,packs,records,**kw):
        return dict(synthetic=True,count=len(records))
    def save(op,rows,**kw):
        return {k:dict(synthetic=True,n=len(v[3]),summary=digest(v)) for k,v in rows.items()}
    def observed_flow(*args,**kw):
        out=L.flow.complete(*args,**kw)
        bind.prior=out
        bind.old=digest(out)
        seq.append('old done')
        return out
    wire.lib.flow=NS(keys=L.flow.keys,complete=observed_flow)
    def observe_finish(verified,a,b):
        seq.append('new totals')
        eq('identity checked',verified,True)
        eq('no old capture fault',bind.prior[1]['capture'],{})
        eq('choice',bind.prior[0][1].get('results',{}).get('average',{}).get('status'),'ok')
        eq('old status',[(k,z.get('stage'),z.get('reason')) for k,z in bind.prior[1].items()
                         if isinstance(z,dict) and z.get('status')=='unavailable'],[])
        eq('old full support',bind.prior[1]['transfer']['counts']['valid'],62)
        eq('old scalar writers',(bind.prior[1]['retention']['count'],len(bind.prior[1]['means'])),(186,3))
        eq('original H-prime versus all negative and missing pool',examples,
           {0:(-125.,0.),4:(-625.,0.),60:(None,None),61:(0.,None)})
        eq('once per nonempty pool and true row excluded',stats,dict(draws=180,windows=186,wrong=0))
        eq('donor bytes',after.hexdigest(),before.hexdigest())
        oldbundle,pin=wire.ref
        sig=B.day.signature(wire.days)
        eq('one original binding',len(wire.bindings),1)
        eq('old day signature digest',sha(enc(sig)),sha(enc(sorted({(r[3],r[4]) for r in roster}))))
        eq('old day index SHA',bind.prior[1]['draws'][0]['index_sha256'],pin)
        def changed_indices():
            ii=dict(oldbundle.indices)
            city=oldbundle.cities[0]
            x=ii[city].copy()
            x[0,0]=(x[0,0]+1)%x.shape[1]
            ii[city]=x
            entry=replace(wire.bindings[sig],bundle=replace(oldbundle,indices=ii))
            return W.check_bundle(B,wire.days,{sig:entry},wire.ref)
        reject('equal-size index mutation',changed_indices,W.Conflict,'day identity')
        def misplaced():
            slot=copy.copy(wire.v2)
            slot.selected=dict(slot.selected)
            slot.selected[S[0]]=list(slot.selected[S[0]])
            slot.selected[S[0]][1]=slot.selected[S[0]][2]
            return W.NativeRows(F,wire.rows,S[0],slot,roster)[1]
        reject('shifted winner at equal length',misplaced,W.Conflict,'selected order')
        arm=W.NativeRows(F,wire.rows,S[0],wire.v2,roster)
        eq('tie resolved by original physical identity',arm[1].winner,(1,'out1','in'))
        eq('v2 positive tie seen',bind.prior[1]['transfer']['positive_tie_windows'][str(S[0])],1)
        eq('original abstentions',tuple(arm[i].winner for i in (0,3,4,5)),(None,)*4)
        eq('same-window hands',tuple(W.NativeRows(F,wire.rows,s,wire.v2,roster)[2].winner
             for s in S),tuple((j,'out'+str(j),'in') for j in (1,2,3)))
        f=F.after_primary(verified,a,b)
        eq('branch identities',('shared3' in f['forced'],'pairs' in f['bilateral']),(True,True))
        # Faults affect only new callbacks. Evaluate the actual sibling directly
        # on this batch's same pending inputs. Never invoke a prior producer.
        def bad():raise ArithmeticError('synthetic')
        for name,other in [('forced','bilateral'),('bilateral','forced')]:
            arms=dict(forced=a,bilateral=b)
            arms[name]=bad
            trial=F.after_primary(verified,arms['forced'],arms['bilateral'])
            eq(name+' arithmetic isolate',(trial[name],digest(trial[other])==digest(f[other]),digest(bind.prior)==bind.old),
               (dict(status='unavailable',error='ArithmeticError'),True,True))
        def denied():raise PermissionError('synthetic authority')
        reject('authority escapes final',lambda:F.after_primary(True,denied,lambda:unused.append(2)),
               PermissionError,'synthetic authority')
        eq('denied downstream',unused,[])
        eq('original paired indices unchanged',W.check_bundle(B,wire.days,wire.bindings,wire.ref)[1],pin)
        bind.pin=pin
        return f
    wire.lib.final=NS(**{k:getattr(F,k) for k in ('Draw','forced_row','reduced','Native','PAIRS','bilateral')},
                      after_primary=observe_finish)
    # Save only immutable digests before calls. Primary fixture and day bindings
    # are independent of the producer's copied return value.
    rows=tuple(cap.rows)
    metrics=tuple(cap.metrics)
    snapshot=lambda:digest((rows,metrics,m.packages))
    buf=snapshot()
    old,extra=wire.run(cap,h,prior=L.joint,post=L.post,daily3=L.daily3,
        means=NS(MENUS=('swap','native','calibrated'),save=save),day_bytes=data,day_sha=sha(data),
        key_sha=L.flow.keys(m.packages),open_means=None,link=L.link,sections=L.sections,
        six=L.six,ret=NS(save=retain),core=L.core,join=L.join,sec=B.v2,scale=None,
        open_new=None,package_sha=sha(data),primary_sha=lambda r:r,adapter=B.v2,
        choice=L.choice,commit=commit,predictions=NS(check=check),after_host=L.after)
    eq('sequence',seq,['primary','private','verified','predictions','draws','old done','new totals'])
    eq('old v2 v1 output unchanged',digest(old),bind.old)
    eq('main unchanged',digest(main),private.digest)
    eq('original buffers unchanged',snapshot(),buf)
    eq('only spent retained',(not cap.rows and not cap.metrics,vars(wire)),(True,{'spent':True}))
    reject('no second entry',lambda:wire.run(cap,h),W.Conflict,'already consumed')
    for s in (*S,'shared3'):
        f=extra['forced'][s]
        eq(str(s)+' supports',[f['support'][k]['windows'] for k in ('AM','AM_prime','H_prime')],[62,61,60])
        v=old[1]['cal3']['effects'][s]['ratio']
        near(str(s)+' closed plus open versus v1',f['closed_H']+f['open_H'],v['D_mean'])
        denominator=old[1]['cal2']['points']['average' if s=='shared3' else s]['AM']
        near(str(s)+' original denominator',f['ratio']*denominator,f['AM_prime'])
    dirs=old[1]['transfer']['directions']
    results=extra['bilateral']
    eq('same pairs',tuple(results['pairs']),F.PAIRS)
    for (s,t),pair in results['pairs'].items():
        R=fsum(dirs[str(a)+'->'+str(b)]['H_target_mm']-dirs[str(a)+'->'+str(b)]['mean_mm']
               for a,b in ((s,t),(t,s)))
        near(str((s,t))+' restored R',fsum(x['point'] for x in pair['amounts'].values()),R)
        for mode,cells in pair['groups'].items():
            for k,v in pair['amounts'].items():
                near(str((s,t))+mode+' '+k,fsum(q[k] for q in cells),v['point'])
    for k,v in results['shared3'].items():
        vals=[q['amounts'][k] for q in results['pairs'].values()]
        near('same day pooled '+k,v['point'],fsum(x['point'] for x in vals)/3)
        eq('paired day index '+k,all(x['day']['index_sha256']==bind.pin for x in (*vals,v)),True)
        eq('both registered bands '+k,all(x['day']['usable'] and x['cluster']['usable'] for x in (*vals,v)),True)
    print('PASS SYNTHETIC ONLY / SAME PROCESS / NO INPUT SERVICE')
if __name__=='__main__':
    with (HERE/'records/synthetic.txt').open('x',encoding='utf8') as f,redirect_stdout(f),redirect_stderr(f):
        try:
            L,W=load()
            B=L.bands
            S=W.SEEDS
            exercise()
        except Exception:
            traceback.print_exc()
            raise
