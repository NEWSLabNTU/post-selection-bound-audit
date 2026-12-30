"""A24 uses the original null_core.window call boundary, plus independently
keyed replacement order from keys_of. No import of any research reader."""
import numpy as np
import aux_i as old
from aux_i_key import _same_id as same

need = old.need


def from_null(axis, batches, support_keys, support):
    """batches = [(seed, gate, [(window, keys_of, T_keys, T, e, record), ...]), ...].
    T_keys names replacement rows of the trajectory/error block after S0.
    All three arrays follow the original ledger, without deletion actions.
    record is the paired window() return. No record for native-only windows.
    """
    axis.validate()
    need(same(tuple(support_keys),axis.keys), 'support-order')
    batches = tuple(batches)
    need(same(tuple(s for s,p,rr in batches),axis.seeds), 'seed-order')
    menus, order = {}, {}
    for (s,p,rr), passed in zip(batches,axis.passed):
        need(type(p) is bool and p == passed, 'seed-pass')
        rr = tuple(rr)
        need(same(tuple(r[0] for r in rr),axis.keys), 'window-order')
        menus[s] = {}
        for key, actions, t_keys, T, e, rec in rr:
            actions = tuple(actions)
            need(same(actions,tuple(t_keys)) and same(actions,order.setdefault(key,actions)), 'R-order')
            need(all(isinstance(x,tuple) and len(x)==3 and x[0]=='R' for x in actions), 'R-only')
            n = len(actions)
            t = old.checked(T,(n+1,30,2),'f','T-m')
            need(t.dtype == np.float64,'T-m')
            err = old.checked(e,(n+1,),'iuf','e-mm').astype(float)
            gains = err[0] - err[1:]
            first = None
            if n:
                need(rec is not None and rec.get('actual') is not None, 'actual-required')
                need(rec['r']==err[0] and rec['m']==n, 'native-menu')
                j = rec['maxdisp']
                need(type(j) is int and 1 <= j <= n and rec['reps'][:2]==[0,j], 'maxdisp-row')
                first = actions[j-1]
                need(rec['actual']['maxdisp']==max(0.,float(gains[j-1])) and
                     rec['actual']['all']==max(0.,float(gains.max())), 'native-check')
            else:
                need(rec is None,'native-only')
            menus[s][key] = old.Menu(actions,t,gains,first)
    return old.a24(axis,menus,support=support)
