"""Offline candidate for fit29. No data source, transport, launcher or release rights.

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
        self.put(wire(dict(version=1,seed=seed,arm=arm,source=pin(source),
                           order=pin(order),index=pin(index),formal=pin(formal) if formal else None,
                           menu='fit29.native.menu(slots,outs)',unit='mm',dtype='<f8',
                           columns=['ADE','weighted64','min6','FDE','gain_ADE','gain_weighted64','gain_min6','gain_FDE'],
                           order_columns=['ADE','gain_ADE'],order_slots='1..m',
                           fixed_columns=['C_eval','N6','S','S0','C_train'])))
    def put(self,b):
        need(not self.sealed and self.out.write(b)==len(b))
        self.digest.update(b)
    def row(self,m,a,y,order,cv_mm,selected=None,locked=None):
        b=native.losses(a,y)
        l=np.column_stack((b.J,b.weighted,b.minimum,b.last))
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
        return np.array([b.J[0],b.weighted[0],b.minimum[0],b.last[0]],dtype=float)
    def close(self,expected):
        need(not self.sealed and (self.n,self.actions,self.orders)==tuple(expected))
        self.sealed=True
        token=self.digest.hexdigest()
        need(self.out.seal_and_verify(token)==token)
        return token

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
           F_native=np.asarray(fbase),C=None,failure=None,record_error=None)
    if not passed or cert is None:
        return out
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
        sentinel=object()
        need(next(order_iter,sentinel) is sentinel)
        locked=finite(fixed_losses,(n,5))
        w3=finite(transfer,(n,))
        base=finite(cbase,(n,4))
        receipts['C']=jc.close(binding.counts)
        out.C=NS(locked=locked,transfer=w3,native=base)
    except Exception as e:
        out.failure=type(e).__name__
        try:
            private.failed(seed,'C',out.failure)
        except Exception as fault:
            out.record_error=type(fault).__name__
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
    report['decomposition']=dual.summarize(products,report,draws,joint.band)
    report['native27']=native27
    report['gain24']=fitted24.after_joint(products,report,ids)
    report['gain24']=three.attach_executed(report,products,executed)
    return NS(internal=report,threshold=threshold,gates=gates,frozen_C={},certificate_failed=fail)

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
