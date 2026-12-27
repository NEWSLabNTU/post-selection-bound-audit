"""Read-only functions. Bind CL1306 reader and audited AFTER_COMPLETION externally.
No additions to the running CL1286 pair. A missing witness remains missing."""
import numpy as np
from collections import Counter
def need(b):
    if not b:raise ValueError('not accepted')
def receive06(audit,diagnostics,old,comparison,receipts):
    f,c=receipts
    for arm,z in zip(('F','C'),(f,c)):
        need(z.original_exit==0 and z.original_readback and z.role==arm and z.seed==20261006)
        need(z.precision=='highest' and z.rows==3150786 and z.windows==5858)
    need(f.environment==c.environment and f.environment and f.device_uuid==c.device_uuid)
    need(f.action_order and f.action_order==c.action_order and f.input_identity==c.input_identity)
    need(f.receipt_pins==c.bound_formal_pins and len(f.receipt_pins)==4)
    a=audit(diagnostics,old,comparison)
    whole=a['all_windows'];need(whole['windows']==5858 and whole['actions']==3150786)
    need(len(old)==32 and comparison['sample_then']['actions']==21357)
    keys=('winner','ordered','all64')
    counts={k:whole[k][3] for k in keys}
    classes=Counter(v['class_of_hit'] for v in a['available_detail'])
    need(sum(classes.values())==counts['all64'])
    for k,col in zip(keys[:2],('winner_mm','six_mm')):
        got=sum(v[col]>1 for v in a['available_detail'])
        need(got+sum(v['unaccounted'] for v in a['missing_detail'] if v['scope']==k)==counts[k])
    return dict(original=a,over_mm=counts,by_matched_id=classes,scientific_disposition='REVIEW',
                release=False)
def union_witness_for_future_windows(f,c):
    """Optional diagnostic for a later, separately authorized pair inside the same stream."""
    a,b=(np.asarray(z['traj'],dtype=np.float64) for z in (f,c))
    n=len(a);r=np.arange(n)
    need(a.shape==b.shape==(n,64,30,2) and np.isfinite(a).all() and np.isfinite(b).all())
    for k in ('a_type','o_slot','i_index'):need(np.array_equal(f[k],c[k]))
    winner=np.abs(a[r,f['top1']]-b[r,c['top1']]).max((1,2))
    ordered=np.abs(a[r[:,None],f['kept_ids']]-b[r[:,None],c['kept_ids']]).max((1,2,3))
    same=np.abs(a-b).max((1,2,3))
    for j in np.flatnonzero((winner>.001)|(ordered>.001)|(same>.001)):
        yield int(j),tuple(float(x[j])*1000 for x in (winner,ordered,same))
