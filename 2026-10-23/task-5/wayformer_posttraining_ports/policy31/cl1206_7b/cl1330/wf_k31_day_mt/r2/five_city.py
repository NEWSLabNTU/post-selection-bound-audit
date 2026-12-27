"""PC, fixture only. Index SHA checked before decoding and each mock shard pinned."""
import sys, json, io, math, hashlib, platform
from pathlib import Path
from types import SimpleNamespace as Rec
import numpy as np
import scipy
D = Path(__file__).resolve().parent
C = D.parents[1]
T = C.parents[3]
U = T/'cl436_womd_reader_implementation/k31_cl1027/wf/nuplan_apply_pc'
sys.path[:0] = [str(C),str(U)]
from wf_k31_day_mt.r2 import adapter as a, inpass
if not __debug__:
    raise RuntimeError('assertions required')
assert a.digest((U/'pairs241.py').read_bytes())=='573e56dccec937ae0e1d9477383739f45d454650b132c04940e0ea6a57da6c57'
import pairs241
PINS = ('0e14c1adc9b313dac1b563465e5158f9eaba348cfe62fdf2c6b5eb0a079be27f',
        'd36a189c87a7ceaa3cc84ed981c057e723ae872b62185bef0a0f97081b2fb9c4',
        'c6d54d2cea56a760c624dd94ac6b975fc0ad5167d0cec1d60657270aef497c5c')
def fixture():
    ledgers, predictions, locked, pairs = {}, {}, {}, {}
    for s, pin in zip(a.day.SYSTEMS, PINS):
        d = C/'split/pc22/check01/home'/('s%d'%s)
        raw = (d/'INDEX.json').read_bytes()
        assert a.digest(raw)==pin
        windows = json.loads(raw)['windows']
        assert len(windows)==101 and sum(len(w['actions']) for w in windows)==10952
        ledgers[s] = Rec(sha256=pin,windows=windows)
        data = predictions[s] = []
        meta, native, menus, selected, active, on, band, offsets = [], [], [], [], [], [], [], []
        offset = 0
        for j,w in enumerate(windows):
            k = w['key']
            assert k['recording_id'].startswith('SYNTH_ONLY_')
            payload = (d/(w['window_id']+'.npz')).read_bytes()
            assert a.digest(payload)==w['shard_sha256']
            with np.load(io.BytesIO(payload),allow_pickle=False) as m:
                y,p,top = [m[t] for t in ('trajectory','probability','top1')]
            data.append((y,p,top))
            native.append(y[0,top[0],:30,:2].astype(float))
            L = len(w['candidate_ids'])
            meta.append(dict(key=json.dumps([k['recording_id'],k['anchor_us'],k['center_id']]),
                             day=w['vehicle_day'],recording=k['recording_id'],excess=L,
                             vehicle='v%d'%(j%7),date='d%d'%(j//7),city=a.day.CITIES[j%5]))
            idx = [i for i,r in enumerate(w['actions']) if r['kind']=='R']
            active.append(bool(L and j%3!=1))
            selected.append(idx[-1] if idx else -1)
            menus.append(idx if active[-1] else [])
            band.append(0 if L else -1)
            on.append(bool(L and j%4))
            offsets.append(offset if on[-1] else -1)
            offset += len(idx)
        def pick(ids):
            return dict(selected=ids,shortfall=0,requested=len(ids),available=len(ids))
        match = dict(system=pick([i for i,v in enumerate(active) if v]),recording_match_available=True,
             recordings={m['recording']:pick([i] if active[i] else []) for i,m in enumerate(meta)})
        native = np.array(native)
        cm = native - 0.125
        out = cm.copy()
        for j in np.flatnonzero(active):
            y,p,top = data[j]
            r = selected[j]
            out[j] += y[r,top[r],:30,:2] - native[j]
        step = np.arange(len(meta))[:,None,None]*np.ones_like(cm)*0.0001
        nu = cm - np.where(np.array(active)[:,None,None],step,0.)
        private = dict(S0=native,C_med=cm,S=dict(acted=active,ungated_row=selected,output=out),
                       A_S=dict(acted=active,menus=menus),cells=dict(L_band=band),
                       W_N6=match,W_S=match,N6=dict(acted=active,output=nu,ungated_step=step),
                       M1=dict(output=nu.copy()),M2=dict(output=cm.copy()),N6_1se=None)
        disp = dict(acted=active,n6_acted=active,s_output=out,n6_output=nu,rows=np.where(active,selected,-1))
        pairs[s] = (private,disp)
        locked[s] = {}
        for policy,kind in [('P_del','del'),('G_direct','swap')]:
            actions = Rec(kind=kind,g=np.array(on),o=np.array(on,dtype=np.int64),
                          row=np.array(offsets if kind=='swap' else [-1]*101,dtype=np.int64))
            locked[s][policy]=dict(actions=actions,system=s,keys=[r['key'] for r in meta],
                                   ledger_sha=pin,seal_sha=a.digest(a.enc(['mock',s,policy])))
    return dict(rows=meta,schema='wf-apply-metadata-proposal-2'),ledgers,predictions,locked,pairs

def refused(fn):
    try:fn()
    except ValueError:return
    raise AssertionError('expected rejection')

def run():
    meta,ledgers,preds,refs,pairs = fixture()
    packages, stored = {}, {}
    def write(binding,pair,obj):
        assert pair[0] not in packages and not stored
        packages[pair[0]]=obj
        return a.digest(a.enc(['mock',pair]))
    def commit(binding,pins,blob,day_sha):
        assert day_sha == a.digest(blob)
        assert tuple(packages)==a.day.SYSTEMS and not stored
        stored.update(blob=blob,pin=a.digest(blob))
        return a.digest(a.enc([pins,stored['pin']]))
    ctx=pairs241.Pairs(meta,ledgers,'synthetic',refs,2.4881979157507845,a,write,commit)
    for s,pair in pairs.items():
        ctx.stage_pair((s,ledgers[s].sha256),*pair)
    ctx.finish_staging(tuple(ctx.pins))
    refused(lambda:ctx.finish_staging(tuple(ctx.pins)))
    blob,pin=stored['blob'],stored['pin']
    refused(lambda:inpass.Sink(blob+b' ',pin,packages))
    sink=inpass.Sink(blob,pin,packages)
    for i,m in enumerate(meta['rows']):
        sink.push(m['key'],{s:y[i] for s,y in preds.items()},np.full((30,2),i*0.001),True)
    result=sink.finish()
    refused(sink.finish)
    tables=result['tables']
    assert len(tables)==16 and all(tuple(v)==('20261006','20261007','20261008','average') for v in tables.values())
    assert len(result['bundles'])==1 and result['theta_references']['theta4']==[0.,2.4881979157507845]
    assert all(x['status']=='defined' for v in tables.values() for x in v.values())
    assert tables['N6-C-med']['average']['day']['usable']
    # PC22 has one recording per vehicle-day and one window per recording.
    for s in a.day.SYSTEMS:
        pack=json.loads(blob)['systems'][str(s)]
        rows=pack['windows']
        assert len({r['vehicle_day'] for r in rows})==len(rows)==101
        assert sum(bool(r['L']) for r in rows)==100
        labs=sink.losses[s]
        def check(name,values):
            assert math.isclose(math.fsum(values)/101,tables[name][str(s)]['point'],rel_tol=1e-12,abs_tol=1e-10)
        check('S-N6',[labs[r['key']]['N6']-labs[r['key']][r['arms']['S']] for r in rows])
        check('theta2',[math.fsum(x['a:%d'%i] for i in range(1,32))/31-x['a:1']
                        for j,x in enumerate(labs.values()) if j%4 and j!=100])
        check('theta3',[math.fsum(x['a:%d'%i] for i in range(32,32+r['L']))/r['L']-x['a:32']
                        for j,r in enumerate(rows) if j%4 and r['L'] for x in [labs[r['key']]]])
    refused(lambda:a.prepare(meta,ctx.stages,3.1852250056378315))
    for L,b in [(0,-1),(19,0),(20,1),(44,1),(45,2)]:
        assert b==(-1 if not L else int(L>19)+int(L>44))
    changed=list(ctx.stages)
    changed[0]=(*changed[0][:-1],{})
    b=a.prepare(meta,changed,2.4881979157507845)
    assert all('p_del' not in r and 'g_direct' not in r for r in json.loads(b)['systems']['20261006']['windows'])
    losses=sink.losses
    losses[20261007][meta['rows'][0]['key']]['M2']=float('nan')
    bad=a.analyze(b,a.digest(b),losses)['tables']
    for name in a.pa.THETA:
        assert all(bad[name][k]['status']=='unavailable' for k in ('20261006','average'))
        assert bad[name]['20261007']==tables[name]['20261007']
    assert bad['M2-C-med']['average']['status']=='integrity_error'
    assert bad['S-N6']==tables['S-N6']
    print(json.dumps(dict(synthetic_only=True,python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,
        systems=3,windows_each=101,actions_each=10952,effects=16,cells=64,committed_day_sha=pin,
        table_digest=a.digest(a.enc(result)),replicates=a.day.REPLICATES,
        index=result['bundles'][0]['sha256'],staging_single=True,loss_sink_single=True,
        delta_locked=True,missing_references_NA=True,nonfinite_keeps_support=True,
        manual_points=['theta2','theta3','S-N6']),sort_keys=True))
if __name__=='__main__':run()
