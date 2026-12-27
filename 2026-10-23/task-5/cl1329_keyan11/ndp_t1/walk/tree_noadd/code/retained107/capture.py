"""Static E9 derivative, preserving original fit and scoring. No global patch."""
import numpy as np
from types import SimpleNamespace

class _Design:
    # Pinned score_ext indexes X only at Ridge(X[m],...) and predict(X[idx]).
    # First fit is outer 0, inner 1. Return the original ndarray slice unchanged.
    def __init__(self,x):
        self.x=x
        self.first=None
    def __getitem__(self,index):
        value=self.x[index]
        if self.first is None:
            if index.dtype!=np.bool_ or index.shape!=(len(self.x),):
                raise ValueError('unexpected first fit selector')
            self.first=index.copy()
        return value

def fit(r,D,rows, actions, targets, speeds, design, train, reference):
    cl259_core, cl298_core, cl243_core = r.cl259_core, r.cl298_core, r.cl243_core
    Grid, scenario_agg, CorrectionTable = r.Grid, r.scenario_agg, r.CorrectionTable
    folds = np.array([r["fold"] for r in rows])
    lengths = np.array([len(r["outside"]) for r in rows])
    ids = [r["id"] for r in rows]
    idx=np.arange(len(ids))
    dev=SimpleNamespace(n=len(ids),day=idx,rec=idx,v0=np.asarray(speeds),fold=folds,L=lengths,
                        repl=lengths>=1,window_id=ids,superset_index=np.array([r["index"] for r in rows]))
    y0 = np.stack([a["Y"][0] for a in actions])
    acts = {i: a for i, a in enumerate(actions) if lengths[i]}
    donor = cl259_core.first_donor(cl243_core.stratum_p3(dev.v0), dev.day, dev.v0, ids, dev.repl)
    # PC-only local function namespace. The frozen module, call arguments and result are untouched.
    from types import FunctionType
    from .fixed19 import check,same
    from .independent5 import ALPHA,STEPS
    check(tuple(cl259_core.ALPHAS)==ALPHA and tuple(cl259_core.LAM8)==STEPS['S'])
    seen=set()
    def inspect(G,i):
        result=cl298_core.pass2_window(G,i)
        check(result[0]==i and i not in seen)
        seen.add(i)
        score,winner,realised=result[1]
        expected=reference['grid'][i].reshape(-1,3)
        check(np.array_equal(winner,expected[:,1]))
        same(score,expected[:,0])
        same(realised,expected[:,2])
        return result
    orig=cl298_core.score_ext
    observed=FunctionType(orig.__code__,dict(orig.__globals__,pass2_window=inspect),
                          orig.__name__,orig.__defaults__,orig.__closure__)
    observed.__kwdefaults__=orig.__kwdefaults__
    result = observed(dev, design, y0, y0-np.stack(targets), acts, donor, Grid, scenario_agg,
        lambda fold: folds != fold, _debug=D, strict_tables=True, workers=1, log=lambda _: None,
        external=CorrectionTable(*train) if train is not None else None, n6_1se_units=cl298_core.scenario_units)
    check(seen==set(acts))
    for outer in range(5):
        for ix,alpha in enumerate(ALPHA):
            f=D['fields']('N6',outer,alpha)
            expected=reference['inner6'][lengths>0,outer,ix]
            has=np.isfinite(expected[:,0])
            check(np.array_equal(has,f['has']))
            same(expected[has,0],f['ip'][has])
            check(np.array_equal(np.sign(expected[has,0]),np.sign(f['ip'][has])))
            same(expected[has,1],f['mk'][has])
    del reference['grid'],reference['inner6']
    return result
