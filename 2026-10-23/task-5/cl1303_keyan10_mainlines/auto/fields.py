"""T5 CL1303. This boundary belongs inside the custodian, subject to a separate grant.
No files, transport, live keys or standalone launcher. Never return a view of the full blob.
"""
import numpy as np
from .pair import need

DECISION=tuple('cmed.p%d_%s'%(p,f) for p in (3,10) for f in ('cuts','occupied','median'))+tuple(
    a+'.'+f for a in ('n6','s') for f in ('mu','safe_sd','keep','ybar','beta','tau'))+(
    'n6.V','n6.layer_occupied','n6.b_mm','n6.kappa','s.lam')
CHECK=tuple(a+'.ref_n6_'+f for a in ('m1','m2') for f in ('row','grid','tau'))+tuple(
    'n6_1se.'+f for f in ('defined','m','reason','se_mm','tau','grid','row'))+(
    'pdiff.n_updates','n6.grid','n6.row','n6.tau')
def validated_projection(m,blob,want,expected_identity):
    a,z,layout=m.HO.load(blob,want)
    need(z==expected_identity and z['mode']=='real' and z['system'] in (20261006,20261007,20261008))
    need(set(layout)==set(m.HO.FIELDS)==set(a) and set(CHECK)<=set(a))
    m.HO.validate_binding_values(a)
    for name in DECISION+('s.alpha','n6.alpha','pdiff.mean','pdiff.sd'):
        v=a[name]
        if name.endswith('.tau'):
            need(np.isfinite(v).all() or np.isposinf(v).all())
        else:need(np.isfinite(v).all())
    out={k:np.array(a[k],order='C',copy=True) for k in DECISION}
    for v in out.values():v.setflags(write=False)
    return out
