"""WF 7b eight-arm scalar callbacks. Supplement only after primary and choice receipts. Pure scalar callbacks on the original Registered stream.
No storage, authority, source, resampling or independent join. The parent authenticates
the original packages and owns staging, fault isolation and post-seal analysis.
"""
import numpy as np

SEEDS = (20261006, 20261007, 20261008)
ARMS = ('C-med', 'N6', 'n6u', 'S', 'M1', 'M2', 'CG(F0)', 'CG_S')
METRICS = ('top1_ade_mm', 'pw_ade_mm', 'min6_ade_mm', 'top1_fde_mm')


def need(test):
    if not test:
        raise ValueError('eight-arm identity or coverage')


def readonly(x):
    x.setflags(write=False)
    return x


def empty(r):
    return np.full(r, np.nan), float('nan'), np.full((len(ARMS),len(METRICS)), np.nan), np.full(r+1, np.nan)


def derive(a, i, nr, pred, y):
    """Return R calibrated ADE (mm), native SSE (mm squared), arm losses (mm),
    and ephemeral native [S0,*R] FDE (mm). Do not infer gates from losses."""
    y = np.asarray(y, dtype=np.float64)
    need(y.shape == (30,2))
    # fullpass.all_metrics already checked the action axis and first argmax.
    traj, probs, top = pred
    top = np.asarray(top)
    n = len(top)
    start = n - nr
    native, cm = a['S0'][i], a['C_med'][i]
    on = bool(a['S']['acted'][i])
    j = int(a['S']['ungated_row'][i]) if on else 0
    need((not on or start <= j < n) and (not nr or start == 32))
    # Avoid copying every trajectory. Use the original physical row indices.
    raw = np.asarray(traj[np.arange(n), top, :30, :2], dtype=np.float64)
    need(raw.shape == (n,30,2) and np.array_equal(native, raw[0]))
    need(np.array_equal(a['S']['output'][i], cm + (raw[j]-native) if on else cm, equal_nan=True))
    # ref22/actions.py:119-122,164-185. Only code 4 permits a step.
    code = a['n6_pool_code'][i]
    need(code in (0,1,2,3,4) and (code==0)==(nr==0))
    step = np.asarray(a['N6']['ungated_step'][i], dtype=np.float64)
    n6_on = bool(a['N6']['acted'][i])
    need(step.shape==(30,2) and n6_on==bool(a['M1']['acted'][i]))
    if code!=4:
        need(not n6_on and np.all(step==0.0))
    n6u = cm-step if code==4 else cm
    chosen = np.stack((cm, a['N6']['output'][i], n6u, a['S']['output'][i],
                       *(a[k]['output'][i] for k in ARMS[4:])))
    need(chosen.shape == (len(ARMS),30,2))
    need(np.array_equal(chosen[1], n6u if n6_on else cm, equal_nan=True))
    for row,name in ((4,'M1'),(5,'M2')):
        if not a[name]['acted'][i]:
            need(np.array_equal(chosen[row],cm,equal_nan=True))
    ids = np.array([0,0,0,j]+[0]*len(ARMS[4:]))
    p = np.asarray(probs[ids], dtype=np.float64)
    need(np.isfinite(p).all() and (p>=0).all() and (p.sum(1)>0).all())
    with np.errstate(invalid='ignore', over='ignore'):
        c6 = cm + (np.asarray(traj[0,:,:30,:2],dtype=np.float64) - native)
        s6 = cm + (np.asarray(traj[j,:,:30,:2],dtype=np.float64) - native) if on else c6
        u6 = c6-step if code==4 else c6
        shifted = np.stack((c6, u6 if n6_on else c6, u6, s6,
                            *(c6+(v-cm) for v in chosen[4:])))
        # Retain the exact original top trajectory even under floating-point cancellation.
        shifted[np.arange(len(ARMS)),top[ids]] = chosen
        d = np.linalg.norm(shifted - y, axis=-1)
        ade = 1000.0*d.sum(-1)/30
        topd = np.linalg.norm(chosen-y, axis=-1)
        arms = np.column_stack((1000.0*topd.sum(-1)/30, (ade*p).sum(1)/p.sum(1),
                                ade.min(1), 1000.0*topd[:,-1]))
        # Preserve r2/inpass.py operation order. Empty menu means no R entries.
        r_c = 1000.0*np.linalg.norm(cm + (raw[start:] - native) - y, axis=-1).sum(-1)/30
        sse_mm2 = float(np.square((native-y)*1000.0).sum(dtype=np.float64))
        end = np.concatenate((raw[:1,-1], raw[start:,-1]))
        fde = 1000.0*np.linalg.norm(end-y[-1], axis=-1)
    if on:
        need(np.array_equal(arms[3,0],r_c[j-start],equal_nan=True))
    return r_c, sse_mm2, arms, fde


class Six:
    """After primary and choice completion, supply retained full_actions and s3 arguments in original order.
    take(seed,i,key,m,r_c_mm,s0_sse_mm2,arms_mm,why) gets original m and scalar arrays.
    oracle(seed,i,key,fde_mm,why) gets temporary [S0,*R] only. Never persist this vector.
    Nonfinite scalar cells retain their positions. A window-level reason invalidates
    the original row, while a new field error is reported separately to the parent.
    """
    def __init__(self, packages, take, oracle):
        need(tuple(packages)==SEEDS and callable(take) and callable(oracle))
        self.packages, self.take, self.oracle = packages, take, oracle
        rows = packages[SEEDS[0]]['metadata']['rows']
        self.keys = tuple(r['key'] for r in rows)
        self.nr = tuple(31*int(r['excess']) for r in rows)
        need(len(self.keys)>0 and len(set(self.keys))==len(self.keys))
        for s,p in packages.items():
            need(p['system']==s and p['metadata']['rows']==rows and len(p['windows'])==len(rows))
        self.i, self.blocked = 0, False
        self.pending = {}
        self.count = {s:dict(windows=0,actions=0,replacements=0,missing=0,nonfinite=0) for s in SEEDS}

    def actions(self,s,i,key,m,why):
        need(not self.blocked and self.i==i<len(self.keys) and self.keys[i]==key)
        need(len(self.pending)<3 and s==SEEDS[len(self.pending)])
        w = self.packages[s]['windows'][i]
        need(m.shape==(len(w['actions']),3) and m.dtype==np.float64 and not m.flags.writeable)
        need(31*len(w['candidate_ids'])==self.nr[i] and w['window_id']==self.packages[s]['private']['window_id'][i])
        self.pending[s] = (m,why)

    def window(self,*,key,predictions_by_seed,target_xy,mask30,mask_accepted,reason,system_reasons):
        i = self.i
        need(not self.blocked and i<len(self.keys) and key==self.keys[i] and tuple(self.pending)==SEEDS)
        self.blocked = True
        nr = self.nr[i]
        if mask_accepted:
            y = np.asarray(target_xy,dtype=np.float64)
            bits = np.asarray(mask30)
            need(bits.shape==(30,) and (bits==1).all() and y.shape==(30,2))
        for s,(m,why) in self.pending.items():
            need(system_reasons[s]==why and (why is not None or (mask_accepted and reason is None)))
            if why is None:
                pred = predictions_by_seed[s]
                need(len(pred[2])==len(m))
                rc,sse_mm2,arms,fde = derive(self.packages[s]['private'], i, nr, pred, y)
            else:
                rc,sse_mm2,arms,fde = empty(nr)
            c = self.count[s]
            c['windows'] += 1
            c['actions'] += len(m)
            c['replacements'] += nr
            c['missing'] += int(why is not None)
            c['nonfinite'] += int(why is None and not all(np.isfinite(v).all() for v in (m,rc,sse_mm2,arms,fde)))
            self.take(s,i,key,m,readonly(rc),sse_mm2,readonly(arms),why)
            self.oracle(s,i,key,readonly(fde),why)
        self.pending.clear()
        self.i += 1
        self.blocked = False

    def finish(self):
        need(not self.blocked and self.i==len(self.keys) and not self.pending)
        self.blocked = True
        return {s:dict(c) for s,c in self.count.items()}
