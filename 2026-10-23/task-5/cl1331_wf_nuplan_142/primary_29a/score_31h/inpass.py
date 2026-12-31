"""Private in-memory sink. Host owns the sealed group identity, unique join,
key and 30-mask guards, failure accounting, and all storage. No read API."""
import json
import numpy as np
from .adapter import analyze, day, digest, need, DELTA
from decimal import Decimal

CG = ('CG(F0)', 'CG_S')


def loss_map(row, i, a, ledger_row, predictions, target_xy, valid):
    """Consume the current authorized window only. Missing mask stays in situ."""
    need(ledger_row['window_id'] == row['window_id'])
    ids = set(row['arms'].values()).union(row['s_menu'], CG)
    for k, menu in [('p_del','menu'),('g_direct','same_slot_swaps')]:
        ref = row.get(k)
        if ref is not None:
            ids.update(ref[menu])
            if k == 'g_direct':
                ids.add(ref['deletion'])
    if not valid:
        return {k:float('nan') for k in ids}
    traj, prob, top = predictions
    n = len(ledger_row['actions'])
    need(traj.shape[:2] == prob.shape == (n,6) and traj.shape[2] >= 30)
    need(top.shape == (n,) and np.array_equal(top, np.argmax(prob.astype(np.float64),axis=1)))
    y = np.asarray(target_xy, dtype=np.float64)
    need(y.shape == (30,2))
    native, cm = a['S0'][i], a['C_med'][i]
    need(native.shape == cm.shape == (30,2))
    need(np.array_equal(native, traj[0,top[0],:30,:2].astype(np.float64)))
    sources = {'S0':native, 'C-med':cm, 'N6':a['N6']['output'][i],
               'M1':a['M1']['output'][i], 'M2':a['M2']['output'][i]}
    for arm in CG:
        sources[arm] = a[arm]['output'][i]
        need(sources[arm].shape == (30, 2))
    def trajectory(k):
        if k in sources:
            return sources[k]
        if k == 'n6u':
            return cm - a['N6']['ungated_step'][i]
        kind, pos = k.split(':')
        j = int(pos)
        need(0 < j < n and kind in ('a','b'))
        v = traj[j,top[j],:30,:2].astype(np.float64)
        if kind == 'a':
            return v
        need(ledger_row['actions'][j]['kind'] == 'R')
        # WF actions.py:196-198. Preserve the producer's order of operations.
        return cm + (v - native)
    need(np.array_equal(trajectory(row['arms']['S']), a['S']['output'][i], equal_nan=True))
    return {k:float(1000.0*np.linalg.norm(trajectory(k)-y, axis=-1).sum(axis=-1)/30) for k in ids}


class Sink:
    """Construct before opening. Push once per key, with all three systems.
    The host must authenticate the package pins (including private arrays)
    against the durable seal before construction. No storage or retry here."""
    def __init__(self, day_bytes, day_sha, packages):
        need(digest(day_bytes) == day_sha)
        doc = json.loads(day_bytes)
        need(doc['schema']=='wf31-day-v2' and Decimal(str(doc['delta_wf']))==DELTA)
        need(tuple(packages) == day.SYSTEMS)
        self.rows, self.losses = {}, {}
        for s,p in packages.items():
            d = doc['systems'][str(s)]
            need(s==p['system'] and d['ledger']==p['ledger_sha'])
            self.rows[s] = d['windows']
            need(len(self.rows[s])==len(p['windows']))
            self.losses[s] = {}
        self.blob, self.pin, self.packages = day_bytes, day_sha, packages
        self.n, self.next, self.spent = len(self.rows[day.SYSTEMS[0]]), 0, False

    def push(self, key, predictions_by_seed, target_xy, mask_accepted):
        need(not self.spent)
        self.spent = True
        i = self.next
        need(i < self.n and type(mask_accepted) in (bool,np.bool_))
        if mask_accepted:
            need(tuple(predictions_by_seed) == day.SYSTEMS)
        for s,p in self.packages.items():
            row = self.rows[s][i]
            need(row['key'] == key and key not in self.losses[s])
            self.losses[s][key] = loss_map(row,i,p['private'],p['windows'][i],
                predictions_by_seed[s] if mask_accepted else None,target_xy,mask_accepted)
        self.next += 1
        self.spent = False

    def finish(self):
        need(not self.spent)
        self.spent = True
        need(self.next == self.n)
        return analyze(self.blob, self.pin, self.losses)
