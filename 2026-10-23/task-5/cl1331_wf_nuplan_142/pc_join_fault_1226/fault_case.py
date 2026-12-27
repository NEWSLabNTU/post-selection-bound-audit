"""Upstream calibration handoff only. Isolated PC toys, no file-backed samples."""
import ast,copy,traceback
from contextlib import redirect_stdout,redirect_stderr
from hashlib import sha256
from pathlib import Path
from types import SimpleNamespace as NS
import numpy as np

HERE=Path(__file__).resolve().parent
BASE=HERE.parent/'pc_join_1226'
ROOT=HERE.parents[1]
W_PIN='3b8c06247ea918a4b2a39b55e54b4b22c2739f0912bd53708180c83e2c805f38'
F_PIN='f31412bae9f29530de54e846519559d107ea9637afdbb7de1535f0edb012083e'
T_PIN='089b33085ed84eb9187c08123c4d50d6f55fb2b828b1b3539a3c1599d549dbea'
OLD_DRAW='de27749be9110c2c35871e90654141a3673c8d50d0f9101b9ece5638e9028219'
MISSING=dict(status='unavailable',reason='upstream calibration failure')
class SyntheticCalibrationError(ArithmeticError):pass
FAULT=('SyntheticCalibrationError','_calibrated')

def setup():
    # Extract only the pinned, non-executable fixture definitions. Never call
    # the previous load(), exercise(), or its command/receipt writer.
    src=BASE/'synthetic_join.py'
    raw=src.read_bytes()
    pin='64ab709c68b3cb16c8658136149299813bfbe2008c8a006c9b6771f01bd1bd21'
    print('toy helpers observed',sha256(raw).hexdigest(),'expected',pin,flush=True)
    if sha256(raw).hexdigest()!=pin:raise AssertionError('toy helpers')
    root=ast.parse(raw)
    names={'sha','digest','eq','reject','near','module','enc','plane','window','fixture'}
    root.body=[a for a in root.body if isinstance(a,(ast.Import,ast.ImportFrom)) or
               (isinstance(a,ast.FunctionDef) and a.name in names)]
    env={}
    exec(compile(root,str(src),'exec'),env)
    globals().update({n:env[n] for n in names})
    raw=(BASE/'pins.tsv').read_bytes()
    eq('C84',sha(raw),'17790a126b6b19c1130f5c9a1063cf40268b504858b10f87f9b1d06829355019')
    pins={n:(ROOT/p[3:],h) for n,p,h in (r.split('\t') for r in raw.decode().splitlines())}
    for pkg in ('wf','wf.r2','wf.secondary22','wf.cosine22'):module(pkg)
    lib=NS()
    for n in ('wf.r2.day_bands','wf.r2.stat_inference','wf.r2.postlabel_analysis',
              'wf.secondary22.secondary_r2','wf.cosine22.bands','after','choice','post',
              'link','sections','joint','cal2','flow','core','join','six','daily3',
              'transfer_join','cosine_join'):
        setattr(lib,n.split('.')[-1],module(n,*pins[n]))
    wire=module('fault_wire',HERE/'join_pc.py',W_PIN)
    final=module('fault_final',HERE/'final_join.py',F_PIN)
    env.update(L=lib,S=wire.SEEDS,B=lib.bands)
    return lib,wire,final

def producer(tag):
    return module('fault_three_'+tag,HERE/'three_join.py',T_PIN)

def cleared(current):
    if current is not None:raise AssertionError('retained draw')
def independent(observed,reference):
    if observed!=reference:raise AssertionError('independent branch changed')

def case(fail):
    tag='fault' if fail else 'normal'
    print('BEGIN',tag,flush=True)
    m,cap,main,roster,data=fixture()
    T=producer(tag)
    trace=[]
    info=NS(raw=[0,0,0],posted=[0,0,0],passed=[0,0,0],windows=[0,0,0],
            faults=[],post_failure=0,original=sha256(),sent=sha256(),received=sha256(),
            first=None,primary=None)
    def finish():
        trace.append('primary')
        return main
    def commit(obj):
        trace.append('private')
        info.primary=digest(obj)
        return info.primary
    def verify(r):
        trace.append('verified')
        return r is info.primary and r==digest(main)
    def check(obj):
        trace.append('predictions')
        return obj is main
    def retain(op,packs,records,**kw):
        return dict(synthetic=True,count=len(records))
    def save(op,rows,**kw):
        # Keep just a digest of the two independent original menu families.
        info.menus=digest(tuple((r[0],r[1],r[2],r[3].tobytes(),r[4])
            for k,r in rows.items() if k[1] in ('swap','native')))
        z=rows[S[0],'calibrated']
        if fail:
            eq('v1 scalar service missing', (bool(np.isnan(z[3]).all()),z[4].count('failure')),(True,62))
        return {k:dict(synthetic=True,n=len(v[3]),summary=digest(v)) for k,v in rows.items()}
    orig_draw=T._draw
    orig_cal=T._calibrated
    def draw(si,rank,pool):
        if fail and info.faults and si==0:
            cleared(wire.tap.current)
            info.post_failure+=1
        d=orig_draw(si,rank,pool)
        info.raw[si]+=1
        info.original.update(d.tobytes())
        return d
    def calibrate(c,p,v,y,errors,d,box):
        if fail and not info.faults:
            current=wire.tap.current
            eq('first registered before exception',
               (current[:2],current[2] is d,current[3]==tuple(map(int,d)),len(box),info.raw.copy()),
               ((S[0],0),True,True,0,[1,0,0]))
            trace.append('old arithmetic')
            raise SyntheticCalibrationError('synthetic upstream first nonempty window')
        return orig_cal(c,p,v,y,errors,d,box)
    # Instrument just this ephemeral synthetic producer. The old script and the
    # pinned arithmetic, original new draw and gain functions are never edited.
    T._draw=draw
    T._calibrated=calibrate
    def run3(main,keep,core,*,tap):
        trace.append('draws')
        def drawn(s,i,d):
            tap.drawn(s,i,d)
            info.posted[S.index(s)]+=1
            info.sent.update(d.tobytes())
        def failed(s,i,d,fault):
            tap.failed(s,i,d,fault)
            cleared(tap.current)
            info.faults.append((s,int(i),fault))
            info.received.update(d.tobytes())
            trace.append('released')
        def window(s,i,c,v,ys,d,hp):
            tap.window(s,i,c,v,ys,d,hp)
            info.windows[S.index(s)]+=1
            if d is not None:
                info.passed[S.index(s)]+=1
                info.received.update(d.tobytes())
                if s==S[0] and i==0:info.first=tap.rows[s][0]
        a,b=T.run(main,keep,core,tap=NS(drawn=drawn,window=window,failed=failed))
        cleared(tap.current)
        info.row_counts=tuple(len(tap.rows[s]) for s in S)
        info.native=digest(tuple(tuple(arr.tobytes() for k in ('H','H_nat') for arr in a[s][k]) for s in S))
        info.good_cal=digest(tuple((b[s]['H_C'].tobytes(),b[s]['prime'][:,2].tobytes(),
                                   b[s]['valid'][:,2].tobytes(),b[s]['reason'][:,2].tobytes()) for s in S[1:]))
        if fail:
            z=b[S[0]]
            eq('v1 fault, H_C, prime, valid, reason',
               (z['fault'],int(np.isnan(z['H_C']).sum()),int(np.isnan(z['prime'][:,2]).sum()),
                int(z['valid'][:,2].sum()),int((z['reason'][:,2]==6).sum())),(FAULT,62,62,0,62))
        return a,b
    def flow(*args,**kw):
        out=L.flow.complete(*args,**kw)
        trace.append('prior returned')
        info.before=digest(out)
        return out
    def after(verified,a,b):
        trace.append('supplement')
        if fail:
            # Clone a selected record index. Alter only its row key, not the
            # window, winner, amount or input on the actual trajectory.
            z=copy.copy(wire.v2)
            z.selected=dict(z.selected)
            z.selected[S[0]]=list(z.selected[S[0]])
            k,*fields=z.selected[S[0]][1]
            z.selected[S[0]][1]=(k+'!',*fields)
            reject('wrong next key after fault',lambda:W.NativeRows(F,wire.rows,S[0],z,roster)[1],
                   W.Conflict,'selected order')
        return F.after_primary(verified,a,b)
    lib=NS(flow=NS(keys=L.flow.keys,complete=flow),cal2=L.cal2,
           three=NS(support=T.support,run=run3,COLUMNS=T.COLUMNS,REASONS=T.REASONS),
           transfer=L.transfer_join,cosine=L.cosine_join,bands=L.bands,
           final=NS(**{k:getattr(F,k) for k in ('Draw','forced_row','reduced','Native','PAIRS','bilateral')},
                    after_primary=after))
    wire=W.Batch(lib,roster,verify)
    h=NS(main=m,finish=finish,spent=True)
    prior,extra=wire.run(cap,h,prior=L.joint,post=L.post,daily3=L.daily3,
        means=NS(MENUS=('swap','native','calibrated'),save=save),day_bytes=data,day_sha=sha(data),
        key_sha=L.flow.keys(m.packages),open_means=None,link=L.link,sections=L.sections,
        six=L.six,ret=NS(save=retain),core=L.core,join=L.join,sec=L.bands.v2,scale=None,
        open_new=None,package_sha=sha(data),primary_sha=lambda r:r,adapter=L.bands.v2,
        choice=L.choice,commit=commit,predictions=NS(check=check),after_host=L.after)
    eq(tag+' confirmation',trace,['primary','private','verified','predictions','draws']+
       (['old arithmetic','released'] if fail else [])+['prior returned','supplement'])
    eq(tag+' primary retained',digest(main),info.primary)
    eq(tag+' prior retained',digest(prior),info.before)
    eq(tag+' spent',(vars(wire),len(cap.rows),len(cap.metrics)),({'spent':True},0,0))
    if fail:reject('spent after fault',lambda:wire.run(cap,h),W.Conflict,'already consumed')
    eq(tag+' actual draws',info.raw,[60]*3)
    eq(tag+' draw bytes',info.original.hexdigest(),OLD_DRAW)
    eq(tag+' owed registrations',info.posted,[1 if fail else 60,60,60])
    eq(tag+' closed draw bytes',info.received.hexdigest(),info.sent.hexdigest())
    eq(tag+' passed',info.passed,[0 if fail else 60,60,60])
    eq(tag+' all calibrated windows',info.windows,[0 if fail else 62,62,62])
    eq(tag+' usable rows',info.row_counts,(0 if fail else 62,62,62))
    eq(tag+' release and later valid pools',(info.faults,info.post_failure),
       ([(S[0],0,FAULT)],59) if fail else ([],0))
    cal=prior[1]['cal3']
    eq(tag+' fault in original result',cal['counts'][S[0]]['fault'],FAULT if fail else None)
    f=extra['forced']
    if fail:
        for s,why in ((S[0],'calculation failure'),('shared3','missing seed')):
            r=cal['effects'][s]['ratio']
            eq(str(s)+' original missing',(r['point'],r['reason']),(None,why))
            eq(str(s)+' dependent',f[s],MISSING)
    else:
        eq('non-fault first hand amount',info.first,(-125.,0.))
        for s,v in zip((*S,'shared3'),(11104.166666666666,8331.25,2760.4166666666665,7398.611111111111)):
            near(str(s)+' original forced amount',f[s]['AM_prime'],v)
    eq(tag+' bilateral coverage',(tuple(extra['bilateral']['pairs']),len(extra['bilateral']['shared3'])),(F.PAIRS,2))
    eq(tag+' both original menus present',
       [(prior[1]['means'][str(s)][k]['n']) for s in S for k in ('swap','native')],[62]*6)
    return dict(primary=info.primary,original_menus=info.native,menu_service=info.menus,
                healthy_calibration=info.good_cal,healthy_forced=digest(tuple(f[s] for s in S[1:])),
                transfer=digest(prior[1]['transfer']),bilateral=digest(extra['bilateral']))

def controls():
    # Independent single-field mutations. No second full flow, no donor calls.
    d=np.arange(20,dtype=np.int64)
    m=NS(n=1,rows={s:[dict(L=0)] for s in S})
    def after_failure():
        tap=W.Donors(F,m)
        tap.drawn(S[0],0,d)
        tap.failed(S[0],0,d,FAULT)
        return tap
    pending=W.Donors(F,m)
    x=d.copy()
    pending.drawn(S[0],0,x)
    reject('retained draw mutant',lambda:cleared(pending.current),AssertionError,'retained draw')
    x[0]=1
    reject('wrong donor on fault',lambda:pending.failed(S[0],0,x,FAULT),W.Conflict,'donor order')
    ok=after_failure()
    y=d.copy()
    ok.drawn(S[1],0,y)
    y[0]=1
    reject('wrong donor on next live seed',lambda:ok.window(S[1],0,None,(),np.zeros((20,30,2)),y,0.),
           W.Conflict,'donor order')
    # Exercise the same observer and original exception latch for the next
    # obligated seed. No real permissions or pre-existing data are involved.
    m.packages={S[1]:dict(private=dict(S0=[plane(0)],C_med=[plane(0)]))}
    m.data={S[1]:{'C-med':[0.]}}
    U=producer('control')
    for exc in (PermissionError,L.cal2.IdentityError):
        observer=U._Observer(m,S[1])
        observer.tap=after_failure()
        observer.tap.drawn(S[1],0,d)
        def denied(*args):raise exc('synthetic control')
        U._calibrated=denied
        w=W.Batch(NS(cal2=L.cal2),(),None)
        w.confirmed=True
        w.receipt=object()
        w.B=L.bands
        mem=NS(primary=w.receipt)
        def op(mem):observer.visit(0,plane(0),np.empty((0,30,2)),plane(0),None,d)
        reject('propagated '+exc.__name__,lambda:w.wrap('observer',op)(mem),exc,'synthetic control')
        eq('latched '+exc.__name__,(type(w.fatal) is exc,observer.fault is None),(True,True))
    reject('unconfirmed stub',lambda:W.sealed('synthetic',lambda _:False),PermissionError,'primary or scope')

def main():
    normal=case(False)
    fault=case(True)
    for k,expected in normal.items():eq('independent '+k,fault[k],expected)
    independent(fault,normal)
    reject('sibling erasure mutant',lambda:independent({**fault,'bilateral':None},normal),
           AssertionError,'independent branch changed')
    controls()
    print('PASS two scoped properties / synthetic PC only / no other run')
if __name__=='__main__':
    with (HERE/'records/fault_first.txt').open('x',encoding='utf8') as log,redirect_stdout(log),redirect_stderr(log):
        try:
            L,W,F=setup()
            S=W.SEEDS
            main()
        except Exception:
            traceback.print_exc()
            raise
