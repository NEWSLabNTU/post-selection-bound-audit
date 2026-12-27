"""Review-only r4. Native velocity is separate from the last-two-valid-position feature."""
from dataclasses import dataclass
import numpy as np

@dataclass(frozen=True)
class Metadata:
    keys: tuple
    recording: tuple
    day: tuple
    city: tuple
    vehicle: tuple
    date: tuple
    excess: np.ndarray

def native(w):
    a,m=w.s0['obj_trajs'],w.s0['obj_trajs_mask']
    if (a.shape!=(32,21,39) or m.shape!=(32,21) or m.dtype!=np.bool_ or not bool(m[0,20])
        or w.slot_ids[0]!=w.key['center_id']):
        raise ValueError('anchor identity')
    v=float(np.hypot(*a[0,20,35:37].astype(np.float64)))
    if not np.isfinite(v):raise ValueError('missing native velocity')
    return v

def complete(meta,values,handoff_ctx):
    from actions import Batch
    v=np.asarray(values,dtype=np.float64)
    if v.shape!=(len(meta.keys),) or not np.isfinite(v).all():raise ValueError('velocity coverage')
    # Same verified window sequence and projection for each seed, no additional pass or file.
    if handoff_ctx.i==1:
        if handoff_ctx.v0 is not None:raise ValueError('duplicate initial velocity')
        v.setflags(write=False)
        handoff_ctx.v0=v
    elif handoff_ctx.i not in (2,3) or handoff_ctx.v0 is None or v.tobytes()!=handoff_ctx.v0.tobytes():
        raise ValueError('velocity identity')
    return Batch(meta.keys,meta.recording,meta.day,meta.city,meta.vehicle,meta.date,handoff_ctx.v0,meta.excess)
