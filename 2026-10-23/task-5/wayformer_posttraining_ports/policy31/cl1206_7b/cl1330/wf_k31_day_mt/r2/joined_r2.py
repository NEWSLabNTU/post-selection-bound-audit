"""PC-only. Connect the pinned team #3 synthetic staging harness to the private day sink.
No operational reader. Use the PC22 synthetic predictions and generated coordinates.
"""
import hashlib, sys, json, math
from pathlib import Path
D=Path(__file__).resolve().parent
U=D.parents[5]/'cl436_womd_reader_implementation/k31_cl1027/wf/nuplan_apply_pc'
def sha(b):
    return hashlib.sha256(b).hexdigest()
for name,h in [('synthetic_pc','da73c48b2ff4bfc70f716b960e627136ec367c9c4fe66f86f90d7bca7c69757d'),
               ('pairs241','573e56dccec937ae0e1d9477383739f45d454650b132c04940e0ea6a57da6c57'),
               ('own_final','a6c7e78dbca0deb6e196ec4c9c063a926887f4c8ad0c410934a0b8d0a6b2ac4c')]:
    if sha((U/(name+'.py')).read_bytes())!=h:
        raise RuntimeError('team #3 fixture pin')
sys.path.insert(0,str(U))
import synthetic_pc as x
import numpy as np
sinkmod=x.load('wfday.inpass',D/'inpass.py','86ddd6213c4f736973a382b36d06c724a4a2f6d6fc6ed5af70d99a2425de9106')
packages,commitment={},{}
def write(binding,pair,package):
    pin=x.write(binding,pair,package)
    packages[pair[0]]=package
    return pin
def commit(binding,pins,blob,pin):
    group=x.commit(binding,pins,blob,pin)
    commitment.update(blob=blob,pin=pin,group=group)
    return group
locked=x.own.lock(x.metadata,x.ls,(x.load_window(x.H/'cache',r) for r in x.cache['windows']),x.models,x.C,x.fv)
store=x.Pairs(x.metadata,x.ls,x.ctx.permit['output_binding'],locked,x.own.DELTA_WF,x.adapter,write,commit)
def open_mock(token,binding):
    x.need(token==x.token and binding==store.binding,'staging binding')
    return store
reply=x.app.application(x.ctx,dict(project=x.p),x.NS(verified_first_success=x.mock_archive,open_private_staging=open_mock),x.token)
x.need(store.closed and reply['grant']==x.token and len(packages)==3,'no prelabel closure')
blob,pin=commitment['blob'],commitment['pin']
x.reject(lambda:sinkmod.Sink(blob+b' ',pin,packages))
sink=sinkmod.Sink(blob,pin,packages)
for i,r in enumerate(x.rows):
    predictions={s:y.read_predictions(y.windows[i]) for s,y in x.ls.items()}
    sink.push(r['key'],predictions,np.full((30,2),i/1000.),True)
result=sink.finish()
x.reject(sink.finish)
t=result['tables']
x.need(len(t)==16 and all(len(table)==4 for table in t.values()),'registered cells')
x.need(all(cell['point'] is not None and not cell['day']['usable']
           for table in t.values() for cell in table.values()),'four-city support')
s=x.SEEDS[0]
labs=sink.losses[s]
rows=sink.rows[s]
x.need(len({r['vehicle_day'] for r in rows})==101,'one mock day per window')
for name,key in [('theta2','p_del'),('theta3','g_direct')]:
    def d(r):
        pick=r[key]
        if pick is None:return 0.
        losses=labs[r['key']]
        menu=pick['menu' if name=='theta2' else 'same_slot_swaps']
        return math.fsum(losses[k] for k in menu)/len(menu)-losses[pick['action']]
    x.need(math.isclose(math.fsum(d(r) for r in rows)/101,t[name][str(s)]['point'],abs_tol=1e-10),'menu arithmetic')
x.need(all(t[k][str(x.SEEDS[-1])]['point']==0.0 for k in x.adapter.pa.THETA),'abstention')
# Verify independent missing-reference behavior without another join or bootstrap.
absent=x.adapter.member(x.rows,x.ls[s].windows,packages[s]['private'],{})
x.need(all(x.adapter.pa.daily(absent,{},k) is None for k in x.adapter.pa.THETA),'missing refs')
print(json.dumps(dict(synthetic_only=True,stage='r5.application+Pairs+Sink',systems=3,days_each=101,
    actions_each=10952,folded_cells=64,day_unavailable_missing_stratum=True,
    index_count=len(result['bundles']),day_sha=pin,table_sha=sha(x.encode(result)),
    missing_not_zero=True,known_abstention_zero=True,menu_arithmetic=True,
    stopped_on_changed_seal=True,no_second_finish=True),sort_keys=True))
