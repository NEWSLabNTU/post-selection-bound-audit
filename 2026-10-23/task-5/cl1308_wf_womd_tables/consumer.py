"""Future restricted reader interface. No file access to training arrays or profiles."""
from io import BytesIO
import json
import numpy as np
from .private import identity, digest, MODULE, ADDENDUM, IDENTITY, RUN, WF
from .tables import need, SEEDS


def bound_table(raw, *, table_sha, seed, checkpoint_sha, terminal_sha, records_sha, eligible_fast_n):
    # The approved final reader supplies these from authenticated bindings outside the NPZ.
    need(seed in SEEDS and digest(raw)==table_sha)
    model = identity()['models'][str(seed)]
    need(model['checkpoint_sha256']==checkpoint_sha)
    expected = dict(model,run=RUN,source_run=WF,records_sha256=records_sha,terminal_sha256=terminal_sha,
                    module_sha256=MODULE,addendum_sha256=ADDENDUM,identity_sha256=IDENTITY,minimum_speed=0.5)
    with np.load(BytesIO(raw), allow_pickle=False) as z:
        need(len(z.files)==len(expected)+3 and set(z.files)==set(expected)|{'counts','cuts','values'})
        for k, v in expected.items():
            a=z[k]
            need(a.shape==() and type(a.item()) is type(v) and a.item()==v)
        c,q,m=z['counts'],z['cuts'],z['values']
    need(c.dtype==np.dtype('<i8') and c.shape==(10,) and (c>=5).all())
    need(type(eligible_fast_n) is int and sum(map(int,c))==eligible_fast_n<=48379)
    need(q.dtype==m.dtype==np.dtype('<f8') and q.shape==(9,) and m.shape==(10,30,2))
    need(np.isfinite(q).all() and np.isfinite(m).all() and np.all(np.diff(q)>=0) and q[0]>=.5)
    q.setflags(write=False)
    m.setflags(write=False)
    # Pass tuple only to native.fit_seed / analysis_core.CorrectionTable and independent.check_train.
    # At v0 < 0.5 they retain S0. At a cut, subtract the upper layer's signed median.
    return q,m


def direction_input(raw, *, profile_sha, passed, seed, checkpoint_sha, terminal_sha, records_sha):
    """Apply inside the authenticated per-seed process only. W:478-483."""
    need(passed is True and seed in SEEDS and digest(raw)==profile_sha)
    model=identity()['models'][str(seed)]
    need(model['checkpoint_sha256']==checkpoint_sha)
    z=json.loads(raw)
    need(z['binding']==dict(model,run=RUN,source_run=WF,records_sha256=records_sha,terminal_sha256=terminal_sha,
                             module_sha256=MODULE,addendum_sha256=ADDENDUM,identity_sha256=IDENTITY))
    need((z['axis'],z['units'],z['time'],z['weighting'])==('x','m','s','record'))
    cell=z['profile']['cells']['P3_2']
    n=cell['n']
    need(type(n) is int and n>=0)
    if n<=4:
        need(set(cell)=={'n'})
        return {'n':n}
    t=cell['top1']['3']['mean']
    need(np.isfinite(t))
    return {'n':n,'T_m':t}
