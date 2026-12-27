"""Only fixture construction from chain.py. Real checks on replayed synthetic registration, no data access."""
from pathlib import Path
import hashlib,sys,json,runpy
T=Path(__file__).resolve().parents[1]
r=T/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/wf_k31_day_mt/a13_22/chain.py'
def checked(p,h):
    b=p.read_bytes()
    assert hashlib.sha256(b).hexdigest()==h
    return b
b=checked(r,'1293da6c0de0fe58c0d2ca83460c7365ab99a0b23d39341dd027d7d44c82889f')
pred=T/'cl1330_keyan10/wf/approval22/addenda/predictions22.py'
q=checked(pred,'cc9e3df254954e8965db1dffaa185e50ed16758c6ae0dd29e16066ea84be4e00')
P={}
exec(compile(q,str(pred),'exec'),P)
assert b.count(b'def check(z):')==1
ctx={'__file__':str(r),'__name__':'local_synthetic'}
exec(compile(b.split(b'def check(z):')[0],str(r),'exec'),ctx)
h=ctx['h']
z=h.finish(check_predictions=P['check'])
assert z['prediction_check']==P['check'](z)
assert z['prediction_check']['high_L']['hit'] is None and z['prediction_check']['within_25']['hit'] is None
assert all(type(z['prediction_check'][flag]['hit'])==bool for flag in ('recording_S_positive','recording_N6_below_S'))
assert set(h.main.processed.values())=={10952} and len(h.main.processed)==3
assert z['P7']['no_evaluable_days']==142 and len(z['exposure']['joint'])==81
assert set(z['P7']['policies'])==set(ctx['p7'].POL)|{ctx['p7'].R}
assert z['A13']['block_table']['status']=='ok'
assert z['S3']['status']=='S3_PRIVATE_ONLY' and z['S3']['site']['windows_aligned']
assert h.s3.count==101
assert len(z['A13']['theta'])==4
for name,t in z['A13']['theta'].items():
    for s in ctx['pk']:
        f=t[str(s)]
        assert f['total']['days']==101 and f['total']['empty_days']==142
        assert f['total']['status']=='ok' and f['trim_per_side']==5
        assert f['total']['point_mm']==z['bands']['tables'][name][str(s)]['point']
        assert len(f['influential'])==5
        assert f['strata']['block']['3']['status']=='empty'
        for cells in f['strata'].values():
            assert sum(val['days'] for val in cells.values())==101
            assert sum(val['split_days'] for val in cells.values())==243
        assert all(val['days'] for val in f['strata']['date_seen'].values())
ctx['x'].reject(h.finish)
print('SYNTHETIC PASS 3x101x10952 actions; 243 fixture days including 142 with no observations.')
print('A13 4 x 3 matched main values, 5 influential, 5 trimmed each side. P7 five policies plus exact R_swap. S3 101 inputs, windows aligned. Exposure 81 joint cells.')
print('Prediction check uses the actual unrounded function: two recording outcomes defined, two H/J outcomes unavailable. Re-entry rejected.')
print('No validation of actual source bindings, absence of a full L range or original-group validity by this example.')
