"""Synthetic only. Exercise old raw ADE and both real supplementary batch APIs."""
from pathlib import Path
from hashlib import sha256
import importlib.util
import json
import sys
import numpy as np
HERE = Path(__file__).resolve().parent
MT = HERE.parents[2]/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt'
sys.path[:0] = [str(HERE), str(MT.parent)]
from wf_k31_day_mt.secondary22 import secondary_r2 as sec
import transfer7b_r3 as tr
import join_r2 as adapter

def load():
    path = MT/'audit22/fullpass.py'
    assert sha256(path.read_bytes()).hexdigest()=='35461ddadad1ff9584cd2fac3a78b431abc15e6341e8965402d8a0577ea80b9b'
    spec = importlib.util.spec_from_file_location('wf_k31_day_mt.r2.fullpass',path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.all_metrics

def main():
    calc=load()
    rng=np.random.default_rng(95173)
    z,win,metrics=[],{s:[] for s in tr.SEEDS},{s:[] for s in tr.SEEDS}
    for j in range(60):
        i=j//2
        key=dict(recording_id='r%d'%i, anchor_us=j, center_id='ego')
        L=j%3
        z.append(dict(key=json.dumps([key['recording_id'],j,'ego']),recording=key['recording_id'],
                      day='d%d'%i,vehicle='v%d'%(i%6),city=sec.day.CITIES[i%5],date='t%d'%(i//6),excess=L))
        ids=['b','ç'][:L]
        slots=['ego']+['i%d'%o for o in range(31)]
        acts=[dict(kind=x,slot=o,candidate=k,object_id=slots[o] if o>=0 else None,
                   candidate_id=ids[k] if k>=0 else None)
              for x,o,k in [('S0',-1,-1)]+[('D',i,-1) for i in range(1,32)]
                   +[('R',i,k) for i in range(1,32) for k in range(L)]]
        wid=sha256(json.dumps(key,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        w=dict(window_id=wid,key=key,vehicle_day=z[-1]['day'],slot_ids=slots,candidate_ids=ids,actions=acts)
        y=rng.normal(size=(30,2))
        for s in tr.SEEDS:
            win[s].append(w)
            n=len(acts)
            t=rng.normal(size=(n,6,30,2)).astype('f4')
            p=rng.random((n,6))
            p/=p.sum(axis=1,keepdims=True)
            top=p.argmax(axis=1)
            m=calc((t,p,top),y,n)
            m.setflags(write=False)
            metrics[s].append(m)
    # Synthetic stand-ins for other supplement inputs, not donor analysis.
    a,b={},{}
    for s in tr.SEEDS:
        h=rng.random(len(z))
        h[::3]=0
        a[s]=dict(H=(h,h*.3),H_nat=(h+1,h+.6),pool=np.ones(len(z),bool),nonfinite_v0=0)
        b[s]={k:{'C-med':h+1,'N6':h+2,'S':h+3,'H':h} for k in ('pw','min6','fde')}
    cov=dict(totals=dict(qualified=60,replaceable=40,requested=243,active_days=30,no_eval_days=213))
    sc=dict(seed=20261007,reading='main',S0_top1_day_equal_mm=135.)
    q=sec.prepare(z,np.ones(len(z),bool),a,b,coverage=cov,v0=np.ones(len(z)))
    d=adapter.prepare(tr,sec,z,win,metrics,sc,cov)
    assert len(q.series)==52 and len(d.series)==54
    bindings=sec.allocate(q.series+d.series)
    assert len(bindings)==1
    base=q.finish(bindings)
    out=d.finish(bindings)
    pin=base['a']['H']['20261006']['ratio']['day']['index_sha256']
    assert base['counts']['no_valid_days']==out['counts']['no_valid_days']==213
    assert all(x['mean']['day']['index_sha256']==pin for x in out['directions'].values())
    assert all(x['split']['usable'] for x in out['directions'].values())
    assert not out['missing_directions']
    json.dumps(out,allow_nan=False)
    print('SYNTHETIC_ONLY PASS fullpass.all_metrics x 3 x 60, 30 active days, shared secondary_r2.allocate 52+54, 1 binding, true two-batch finish, shared pin',pin)
    # Independently reconstruct D and B using raw, never calibrated, Top1.
    TT=[]
    nums=[]
    dens=[]
    for s in tr.SEEDS:
        h=[]
        g=[]
        for i,r in enumerate(z):
            d={k:metrics[k][i][0,0]-metrics[k][i][32:,0] for k in tr.SEEDS}
            h.append(max(0., max(d[s],default=0.)))
            incoming=[]
            for src in tr.SEEDS:
                if src != s:
                    incoming.append(d[s][np.argmax(d[src])] if max(d[src],default=0.)>0 else 0.)
            g.append(sum(incoming)/2)
        def byday(array):
            return [sec.day.Day(r['city'],r['day'],r['vehicle'],r['date'],float((array[i]+array[i+1])/2))
                    for i,r in enumerate(z) if i%2==0]
        expected=sec.effect(byday(g),bindings,byday(h))
        assert expected==out['T'][str(s)] and expected['day']['index_sha256']==pin
        assert expected['day']['usable'] and expected['cluster']['usable']
        TT.append(expected['point'])
        nums.append(sum(g))
        dens.append(sum(h))
    assert abs(np.mean(TT)-out['T_mean']['point'])<1e-12
    assert abs(sum(nums)/sum(dens)-out['T_mean']['point'])>1e-7
    assert set(out['T_mean'])=={'point','label','reason'}
    print('PASS 3 T points and both bands identical to independent same-day D,B, arithmetic T mean distinct from pooled, no averaged endpoints')
    base=sec.day.validated(byday(h))
    assert tr._inbound(sec,base,[base,base[:-1]])[0] is None
    assert tr._inbound(sec,base,[base])[0] is None
    for s in tr.SEEDS:
        for i in range(len(z)):
            metrics[s][i]=metrics[s][i].copy()
    zero=tr.SEEDS[2]
    for m in metrics[zero]:
        m[32:,0]=m[0,0]
    depleted=adapter.prepare(tr,sec,z,win,metrics,sc,cov)
    result=depleted.finish(sec.allocate(depleted.series))
    assert result['T'][str(zero)]['point'] is None and result['T_mean']['point'] is None
    assert all(result['T'][str(s)]['point'] is not None for s in tr.SEEDS[:2])
    print('PASS missing day support, missing inbound, zero denominator preserve unrelated targets and omit T_mean')
    # Coverage mismatch is an integrity fault. A missing raw R is not abstention.
    bad=dict(totals=dict(cov['totals'],qualified=59))
    try:
        adapter.prepare(tr,sec,z,win,metrics,sc,bad)
    except ValueError as exc:
        assert str(exc)=='coverage'
    else:
        raise AssertionError
    metrics[20261006][1]=metrics[20261006][1].copy()
    metrics[20261006][1][32,0]=np.nan
    d=adapter.prepare(tr,sec,z,win,metrics,sc,cov)
    assert len(d.result['missing_directions'])==4
    assert d.result['counts']['valid']==60
    partial=d.finish(sec.allocate(d.series))
    assert partial['T_mean']['point'] is None and all(t['point'] is None for t in partial['T'].values())
    print('PASS coverage mismatch rejected and missing R did not shrink support or become abstention')
if __name__=='__main__':
    main()
