"""MTR WOMD (241), CL1334. Supersedes staged_r4.py, staged_r3.py, staged_r2.py and staged.py (167e690a), all kept. Statistics, streams, order of reading,
denominators and resampling are unchanged. New: what a seed's process held only in memory is written by that
process, through the same private sink, as more records with their own digests:
  F_product     what the joint step needs (gate, W1..W4, their second computation, errors, item 12a results)
  F_statistics  the whole statistics table, passing or not, with the per-window gain of every registered arm
  C_product     the C series the paired step needs
  F_projection  supplement 02: projection and sign at site S7 (projection33), registered summaries only
  F_profile     supplement 02: item 12b, evaluation side (profile33), registered summaries only
  C_profile     reply 03: item 12b on arm C with the windows and tiers of F, and C minus F, summaries only
A record whose write fails is written once more under the name <arm>_2; both faults are noted in unrecorded and
change neither F nor C. If both fail, the record exists only in this process. For F_product that would cost the main
table of every seed in the later joint process: the parent must not end the process, and calls keep() with a sink on
a fresh private folder under the name F_product. A fault inside projection33 or profile33 is that record's own state.
Both take the trajectories they need from the label stream while it runs once, and hold them in memory only. If one of
them failed, what the stream left for it stays on out.held, in memory only. unfinished(out) names everything that
exists only in this process: while it is not empty, the parent must not end the process.
Reply 03: the F and C journals (version 2) hold no FDE per action, since known endpoints and three or more distances
give back the true endpoint. F_statistics holds one number per window instead, S_native_FDE_gain.
projection33.ready() comes before the first label: absent or changed registered files stop the seed with nothing read.
The parent stores handed(out) of each seed. restore() rebuilds a seed from that and its sealed records in a later
joint process, with the state of C as it was. No per-window placebo value, truth or error vector is written.
failed() ends one arm only: begin_exclusive for another arm may follow it.

Offline candidate for fit29. No data source, transport, launcher or release rights.

A bound parent owns a single seed's process and inputs. The private sink implements
begin_exclusive(seed, arm), write(bytes), seal_and_verify(digest). The last call
must sync, verify bytes on private storage and bind its receipt before returning
the digest. failed(seed,arm,class_name) keeps partial bytes and records the fault.
No source reads to recover an output. No output of this module is public.
"""
from hashlib import sha256
from math import fsum
from types import SimpleNamespace as NS
import json
import numpy as np

from fit29 import main, three_r3 as three, native, joint, dual, fitted24, cl244_core
from fit29.native import need, finite
import fields31, projection33, profile33

def wire(x):
    return (json.dumps(x, allow_nan=False, sort_keys=True, separators=(',',':'))+'\n').encode()

def pin(v):
    need(isinstance(v,str) and len(v)==64 and all(c in '0123456789abcdef' for c in v))
    return v

def loss(x,y):
    return 1000*np.linalg.norm(finite(x,(30,2))-y,axis=1).mean()

def fixed(z,i,a,m,y,train_c):
    # Compute private losses, never a second selection or fit.
    swaps=[j for j,t in enumerate(m.physical) if t[0]==2]
    k=int(z.fit.s_choice[i])
    act=bool(z.fit.acted['S|F0'][i])
    need((act and 0<=k<len(swaps)) or (not act and k==-1))
    index=swaps[k] if act else 0
    c=finite(z.fit.calibration[i],(30,2))
    q=finite(z.fit.n6_fixed[i],(30,2))
    x=a.Y[0]
    n6=x-c-q if z.fit.acted['N6|F0'][i] else x-c
    return [loss(x-c,y),loss(n6,y),loss(a.Y[index]-c,y),loss(x,y),loss(x-train_c,y)],index

class Journal:
    """One header, then a JSON row descriptor followed by contiguous LE float64 arrays."""
    def __init__(self,private,seed,arm,source,order,index,formal=None):
        self.out=private.begin_exclusive(seed,arm)
        self.digest=sha256()
        self.n=self.actions=self.orders=0
        self.sealed=False
        self.put(wire(dict(version=2,seed=seed,arm=arm,source=pin(source),
                           order=pin(order),index=pin(index),formal=pin(formal) if formal else None,
                           menu='fit29.native.menu(slots,outs)',unit='mm',dtype='<f8',
                           columns=['ADE','weighted64','min6','gain_ADE','gain_weighted64','gain_min6'],
                           order_columns=['ADE','gain_ADE'],order_slots='1..m',
                           fixed_columns=['C_eval','N6','S','S0','C_train'])))
    def put(self,b):
        need(not self.sealed and self.out.write(b)==len(b))
        self.digest.update(b)
    def row(self,m,a,y,order,cv_mm,selected=None,locked=None):
        b=native.losses(a,y)
        l=np.column_stack((b.J,b.weighted,b.minimum))
        self.last=b.last                # memory only, see endpoint_gain
        n=sum(s is not None for s in m.slots)-1
        o=1000*np.linalg.norm(finite(order,(n,30,2))-y,axis=2).mean(1)
        blocks=(np.column_stack((l,l[0]-l)),np.column_stack((o,b.J[0]-o)))
        self.put(wire(dict(sid=m.sid,ix=int(m.superset_index),slots=list(m.slots),outs=list(m.outs),
                           rows=len(l),order_rows=n,cv_mm=cv_mm,selected=selected,fixed=locked)))
        for v in blocks:
            need(np.isfinite(v).all())
            self.put(v.astype('<f8',copy=False).tobytes())
        self.n+=1
        self.actions+=len(l)
        self.orders+=n
        return np.array([b.J[0],b.weighted[0],b.minimum[0]],dtype=float)
    def close(self,expected):
        need(not self.sealed and (self.n,self.actions,self.orders)==tuple(expected))
        self.sealed=True
        token=self.digest.hexdigest()
        need(self.out.seal_and_verify(token)==token)
        return token

def record(private,seed,arm,head,arrays):
    """One JSON line, then the named arrays in that order, little-endian float64."""
    arrays={k:np.asarray(v,dtype=np.float64) for k,v in arrays.items()}
    out=private.begin_exclusive(seed,arm)
    digest=sha256()
    def put(b):
        need(out.write(b)==len(b))
        digest.update(b)
    put(wire(dict(head,version=1,seed=seed,arm=arm,arrays=[[k,list(v.shape)] for k,v in arrays.items()])))
    for v in arrays.values():
        put(v.astype('<f8',copy=False).tobytes())
    token=digest.hexdigest()
    need(out.seal_and_verify(token)==token)
    return token

def keep(out,private,arm,build):
    for name in (arm,arm+'_2'):
        try:
            out.receipts[name]=record(private,out.seed,name,*build())
            return
        except Exception as e:
            out.unrecorded[name]=type(e).__name__
            try:
                private.failed(out.seed,name,type(e).__name__)
            except Exception as fault:
                out.unrecorded[name]+=', then '+type(fault).__name__

def kept(receipts,arm):
    return next((name for name in (arm,arm+'_2') if name in receipts),None)

RATIO=[(m,p) for m in ('swap','native') for p in ('donor','sign','rot')]
def product_record(out,draws):
    g=out.product
    head=dict(source=out.receipts['F'],index=out.index,gate=fields31.gate(g.gate))
    if not g.gate['pass']:
        return head,dict(errors=out.errors)
    # Item 12a by the joint module's own function on the same draws. Only its result is written.
    f=g.placebo[0]
    head.update(eps=float(g.duals[2]),native27=fields31.plain(out.native27),executed=fields31.plain(out.executed),
                item_12a={'|'.join(k):fields31.ratio(joint.placebo(f[k],f[k[0],'true'],draws)) for k in RATIO})
    return head,dict(errors=out.errors,W1=g.W1,W2=g.W2,W3=g.W3,W4=g.W4,main=g.duals[0],second=g.duals[1])

def endpoint_gain(fit,ends):
    """Per window: FDE of S0 minus FDE of the input S chose, both uncorrected as in native27; 0 where S did not act."""
    gain=np.zeros(len(ends))
    for i,(s0,swaps) in enumerate(ends):
        if fit.acted['S|F0'][i]:
            gain[i]=s0-swaps[int(fit.s_choice[i])]
    return finite(gain,(len(fit.s_choice),))

def statistics_record(out,z,ends):
    head=dict(source=out.receipts['F'],index=out.index,gate=fields31.gate(out.product.gate),
              table=fields31.table(out.gate))
    if not out.product.gate['pass']:
        return head,{}
    t=z.fit.totals
    head.update(choices=fields31.plain(z.fit.per_fold),unit='mm',arms='total gain against the uncorrected S0, '
                'baseline = C-eval; S_choice = index among the replacements in menu order, -1 = none')
    more={}
    try:
        more['S_native_FDE_gain']=endpoint_gain(z.fit,ends)
        head['S_native_FDE_gain']='FDE of S0 minus FDE of the input S chose, uncorrected, mm; 0 where S did not act'
    except Exception as e:
        head['S_native_FDE_gain']='absent, '+type(e).__name__
    return head,dict({k:t[k] for k in t},S_choice=z.fit.s_choice,**more)

def supplement_record(out,doc,arm='F'):
    return dict(source=out.receipts[arm],formal=out.receipts['F'],index=out.index,document=doc),{}

def unfinished(out):
    """What exists only in this process. The parent ends the process only when this is empty."""
    arms=['F_product','F_statistics','F_projection','F_profile']+(['C_product','C_profile'] if 'C' in out.receipts else [])
    open_=[arm for arm in arms if kept(out.receipts,arm) is None]
    if out.held is not None:open_.append('held')
    return open_

def unpack(blob,token,seed,arm):
    need(sha256(blob).hexdigest()==pin(token))
    line,_,rest=blob.partition(b'\n')
    h=json.loads(line)
    need((h['version'],h['seed'],h['arm'])==(1,seed,arm))
    v={}
    for k,shape in h['arrays']:
        size=8*int(np.prod(shape))
        need(len(rest)>=size)
        v[k]=np.frombuffer(rest[:size],dtype='<f8').reshape(shape)
        rest=rest[size:]
    need(not rest)
    return h,v

def handed(out):
    """What the parent stores for the joint process: digests and states of one seed, no value of any result."""
    return dict(seed=out.seed,index=out.index,receipts=dict(out.receipts),failure=out.failure,
                record_error=out.record_error,unrecorded=dict(out.unrecorded),item12=out.item12)

def restore(state,read,index):
    """For a later joint process. read(arm) returns the bytes of one sealed record; nothing else is opened."""
    seed,receipts,failure=state['seed'],state['receipts'],state['failure']
    arm=kept(receipts,'F_product')
    need(arm and state['index']==index and not (failure and kept(receipts,'C_product')))
    h,v=unpack(read(arm),receipts[arm],seed,arm)
    need(h['index']==pin(index) and h['source']==receipts['F'])
    out=NS(seed=seed,index=index,receipts=dict(receipts),errors=v['errors'],gate=None,product=NS(gate=h['gate']),
           native27=None,executed=None,C=None,failure=failure,unrecorded=dict(state['unrecorded']),item_12a=None,
           item12=state['item12'],projection=None,profile=None,profile_C=None)
    if h['gate']['pass']:
        n=len(v['errors'])
        # Zero cells stand where the per-window placebo values were. combined() puts the stored results back.
        blank={k:np.zeros(n) for k in RATIO+[('swap','true'),('native','true')]}
        out.product=NS(gate=h['gate'],W1=v['W1'],W2=v['W2'],W3=v['W3'],W4=v['W4'],
                       duals=(v['main'],v['second'],h['eps']),placebo=(blank,))
        out.native27=fields31.back(h['native27']);out.executed=fields31.back(h['executed'])
        out.item_12a={tuple(k.split('|')):fields31.back(c) for k,c in h['item_12a'].items()}
    for part in ('F_statistics','F_projection','F_profile','C_profile'):
        # Beside the registered tables: one that cannot be opened is named and left out, the others go on.
        arm=kept(receipts,part)
        if arm:
            try:
                g,_=unpack(read(arm),receipts[arm],seed,arm)
                need(g['source']==receipts[part[0]] and g['index']==index)
                if part=='F_statistics':out.gate=fields31.back(g['table'])
                elif part=='C_profile':
                    need(g['formal']==receipts['F'])
                    out.profile_C=g['document']
                else:setattr(out,part[2:],g['document'])
            except Exception as e:
                out.unrecorded[arm]='not restored, '+type(e).__name__
    arm=kept(receipts,'C_product')
    if arm:
        # C stands beside F: a record of it that cannot be opened must not hold back the F tables.
        try:
            c,w=unpack(read(arm),receipts[arm],seed,arm)
            need(c['source']==receipts['C'] and c['formal']==receipts['F'])
            out.C=NS(locked=w['locked'],transfer=w['transfer'])
        except Exception as e:
            out.failure='C_product not restored, '+type(e).__name__
    elif 'C' in receipts:
        # C was read and its journal is sealed; only the series for the joint step are not there.
        out.failure='C_product '+state['unrecorded'].get('C_product_2','absent')
    return out

def stored_ratios(report,parts):
    for key,cell in report['ratio'].items():
        for s in cell['per']:
            if getattr(parts[s],'item_12a',None):
                cell['per'][s]=parts[s].item_12a[key]
        z=[c.get('point') for c in cell['per'].values()]
        cell['mean_of_ratios']=fsum(z)/len(z) if len(z)>=2 and None not in z else None

def seed_stage(seed,ids,origin,view,draws,cert,order_c,private,binding):
    """One process, one pass. Inputs follow feed29. No joint computation in this process.
    order_c is a once-only iterable of (sid, occupied neighbour IDs in slot order, O_CERT xy).
    binding is supplied by the authenticated parent, including ordered menu and index bundle.
    """
    ids=tuple(ids)
    n=len(ids)
    need(seed==view.seed==binding.seed and seed in three.SEEDS and view.model=='MTR')
    need(len(set(ids))==len(origin)==n==binding.counts[0])
    need(len(view.cuts)==2 and len(view.table)==2)
    need(view.table[0].shape==(9,) and view.table[1].shape==(10,30,2))
    core=projection33.ready()
    paths,bias,ends=projection33.Held(core),profile33.Held(profile33.window),[]
    jf=Journal(private,seed,'F',binding.F,binding.O,binding.index)
    fbase=[];speeds=[];cv_errors=[];receipts={}
    def formal():
        for m,raw,y,cv,o in view.stream:
            i=jf.n
            need(i<n and (m.sid,m.superset_index)==(ids[i],origin[i]))
            a=native.decode('MTR',m.slots,m.outs,m.physical,raw)
            y=finite(y,(30,2))
            v=loss(cv,y) if cv is not None else None
            fbase.append(jf.row(m,a,y,o,v))
            cv_errors.append(v)
            k=sum(s is not None for s in m.slots)-1
            speeds.append(main.features.history_columns(m.history,k+len(m.outs),len(m.outs))[0][4])
            ends.append((jf.last[0],jf.last[[j for j,t in enumerate(m.physical) if t[0]==2]]))
            paths.add(m,a,y)
            bias.add(a,y,m.history,speeds[-1])
            yield m,raw,y,cv,o
        receipts['F']=jf.close(binding.counts)
    # The full F iterator must finish before fit_seed in the original reader.
    try:
        z,err=three.one(main,'MTR',seed,ids,origin,view.cuts,view.table,draws,
                        formal(),view.independent,view.tolerance)
    except Exception as e:
        private.failed(seed,'F' if 'F' not in receipts else 'fit',type(e).__name__)
        raise
    need('F' in receipts and np.array_equal(np.asarray(fbase)[:,0],err))
    passed=z.gate['pass']
    out=NS(seed=seed,index=binding.index,receipts=receipts,errors=err,
           gate=z.stats if passed else z.archive,product=three.compact(z,n,view.tolerance[0]),
           native27=z.native27 if passed else None,executed=z.executed29 if passed else None,
           F_native=np.asarray(fbase),C=None,failure=None,record_error=None,unrecorded={},item12=None,
           projection=None,profile=None,profile_C=None,held=None)
    keep(out,private,'F_product',lambda:product_record(out,draws))
    keep(out,private,'F_statistics',lambda:statistics_record(out,z,ends))
    # Supplement 02 and reply 03. No statement from here to the C stream may end this seed.
    try:
        if passed:
            # The donors item 12a drew; their digest is taken here, apart from the analysis that uses them.
            out.item12=projection33.C.donor_sequence_sha256(ids,z.placebo[1])
            out.projection=projection33.seed(core,seed,ids,paths,z.placebo[1],out.item12)
        else:
            out.projection=projection33.not_run(seed,'usability_gate')
    except Exception as e:
        out.projection=projection33.not_run(seed,'unexpected_'+type(e).__name__,'call')
    try:
        out.profile=profile33.seed(seed,n,bias,draws)
    except Exception as e:
        out.profile=profile33.not_run(seed,'unexpected_'+type(e).__name__,'F')
    if (passed and out.projection['status']!='complete') or out.profile['status']!='complete':
        out.held=dict(paths=paths,bias=bias)
    paths=None
    keep(out,private,'F_projection',lambda:supplement_record(out,out.projection))
    keep(out,private,'F_profile',lambda:supplement_record(out,out.profile))
    if not passed or cert is None:
        return out
    beside_F=profile33.Held(lambda a,y,i:profile33.again(a,y,bias.rows[i]))
    try:
        need(cert.seed==seed and tuple(cert.ordered)==ids)
        jc=Journal(private,seed,'C',binding.C,binding.O_CERT,binding.index,receipts['F'])
        train=main.analysis_core.CorrectionTable(*view.table)(finite(speeds,(n,)))
        order_iter=iter(order_c)
        fixed_losses=[];cbase=[];transfer=[]
        for i,(m,raw) in enumerate(cert.stream):
            need(i<n and (m.sid,m.superset_index)==(ids[i],origin[i]))
            key,slots,outs,y=z.fixed_menu[i]
            need((key,slots,outs)==(m.sid,tuple(m.slots),tuple(m.outs)))
            sid,neighbors,O=next(order_iter)
            need(sid==key and tuple(neighbors)==tuple(s for s in slots[1:] if s is not None))
            a=native.decode('MTR',m.slots,m.outs,m.physical,raw)
            values,chosen=fixed(z,i,a,m,y,train[i])
            fixed_losses.append(values)
            # Same operation order as cl298.score_ext, private until all dispositions.
            transfer.append(float(cl244_core.corr_gain(a.Y[0]-y,train[i])))
            cbase.append(jc.row(m,a,y,O,cv_errors[i],chosen,values))
            beside_F.add(a,y,i)
        sentinel=object()
        need(next(order_iter,sentinel) is sentinel)
        locked=finite(fixed_losses,(n,5))
        w3=finite(transfer,(n,))
        base=finite(cbase,(n,3))
        receipts['C']=jc.close(binding.counts)
        out.C=NS(locked=locked,transfer=w3,native=base)
    except Exception as e:
        out.failure=type(e).__name__
        try:
            private.failed(seed,'C',out.failure)
        except Exception as fault:
            out.record_error=type(fault).__name__
    if out.C is not None:
        keep(out,private,'C_product',lambda:(dict(source=receipts['C'],formal=receipts['F'],index=out.index),
             dict(locked=out.C.locked,transfer=out.C.transfer)))
        try:
            out.profile_C=profile33.seed(seed,n,beside_F,draws,'C',bias.rows)
        except Exception as e:
            out.profile_C=profile33.not_run(seed,'unexpected_'+type(e).__name__)
        if out.profile_C['status']!='complete':
            out.held=dict(out.held or {},bias=bias,beside_F=beside_F)
        keep(out,private,'C_profile',lambda:supplement_record(out,out.profile_C,'C'))
    return out

def combined(parts,ids,draws,index):
    """Private aggregate phase. No labels, forecasts or training tables as inputs."""
    need(set(parts)==set(three.SEEDS))
    ids=tuple(ids)
    main.independent.compare_indices(draws,len(ids))
    products={};errors={};native27={};executed={};gates={};fail={}
    for s in three.SEEDS:
        x=parts[s]
        need(x.seed==s and x.index==pin(index) and pin(x.receipts['F']))
        products[s]=x.product
        errors[s]=x.errors
        gates[s]=x.gate
        if x.product.gate['pass']:
            native27[s]=x.native27;executed[s]=x.executed
        if x.failure:fail[s]=x.failure
    ok=tuple(s for s in three.SEEDS if products[s].gate['pass'])
    means=[fsum(errors[s])/len(ids) for s in ok]
    d=fsum(means)/len(ok)*.01 if len(ok)>=2 else None
    ref=20261007 if 20261007 in ok or not ok else min(ok)
    threshold=(ok,d,ref,fsum(errors[ref])/len(ids)*.01)
    report=joint.summarize(products,{s:ids for s in three.SEEDS},errors,draws)
    need(report['passers']==ok and report['Delta']==d and report['m']==(threshold[3] if ok else None))
    if any(getattr(parts[s],'item_12a',None) for s in ok):
        stored_ratios(report,parts)
    report['decomposition']=dual.summarize(products,report,draws,joint.band)
    report['native27']=native27
    report['gain24']=fitted24.after_joint(products,report,ids)
    report['gain24']=three.attach_executed(report,products,executed)
    return NS(internal=report,threshold=threshold,gates=gates,frozen_C={},certificate_failed=fail)

def beside(result,parts,ids):
    """Supplement 02 and reply 03, after combined(). Adds two documents; the registered results are not touched. Never
    raises an Exception. A record that is not there is named with its reason."""
    passers=result.internal['passers']
    def certificate(s):
        x=parts[s]
        why=('usability_gate' if s not in passers else 'C_failed_'+x.failure if x.failure and 'C' not in x.receipts else
             'C_not_run' if 'C' not in x.receipts else 'record_absent')
        return x.profile_C or profile33.not_run(s,why)
    def projection():
        return projection33.together({s:parts[s].projection for s in three.SEEDS},
            {s:parts[s].item12 for s in three.SEEDS},ids,passers)
    def profile():
        return profile33.together({s:parts[s].profile for s in three.SEEDS},{s:certificate(s) for s in three.SEEDS},passers)
    for name,build in (('projection',projection),('profile',profile)):
        try:
            doc=build()
            doc['records']={str(s):{k:v for k,v in parts[s].unrecorded.items() if name in k} for s in three.SEEDS}
        except Exception as e:
            doc=dict(status='failed',failure=dict(stage='beside',category='unexpected_'+type(e).__name__))
        setattr(result,name,doc)

def paired(result,parts,draws):
    """After F locks. Preserve all F passers, never form a smaller paired subset.
    Four endpoints only. Per-seed and joint bands use the unchanged shared scene draws.
    """
    ok,d,_,_=result.threshold
    need(not result.frozen_C and tuple(result.internal['passers'])==ok)
    if ok:main.independent.compare_indices(draws,len(parts[ok[0]].errors))
    series={};tables={}
    for s in ok:
        p=parts[s]
        if p.C is None:continue
        try:
            pin(p.receipts['C'])
            b,n,t,_,_=p.C.locked.T
            c={'W4':b-n,'W2':n-t,'W1':b-t,'W3':p.C.transfer}
            f={k:getattr(p.product,k) for k in c}
            need(np.allclose(c['W1'],c['W4']+c['W2'],rtol=0,atol=p.product.duals[2]))
            tables[s]=compare(f,c,draws,None)
            result.frozen_C[s]=np.column_stack((c['W4'],c['W2']))
            series[s]=f,c
        except Exception as e:
            result.certificate_failed[s]=type(e).__name__
    if len(ok)>=2 and set(series)==set(ok):
        try:
            fc=[{k:np.mean([series[s][i][k] for s in ok],axis=0)
                 for k in ('W4','W2','W1','W3')} for i in range(2)]
            tables['joint']=compare(*fc,draws,d)
        except Exception as e:
            tables['joint_failure']=type(e).__name__
    return tables

def compare(f,c,draws,d):
    out={}
    for k in ('W4','W2','W1','W3'):
        a,b,diff=[joint.band(x,draws) for x in (f[k],c[k],c[k]-f[k])]
        grades=None if d is None else (joint.state(*a,d),joint.state(*b,d))
        out[k]=dict(F=a,C=b,C_minus_F=diff,grades=grades)
    return out
