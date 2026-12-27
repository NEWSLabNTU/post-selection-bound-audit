"""WF nuPlan §4 only, in-process after the primary, choice and original supplement.
Use immutable same-pass inputs. No storage, opener, RNG, export or deployment.
The caller authenticates masks, coordinates, seed order and primary receipts.
"""
import itertools
import math
import numpy as np

SEEDS = (20261006, 20261007, 20261008)
PAIRS = tuple(itertools.combinations(SEEDS, 2))
GROUPS = ('low', 'middle', 'high', 'undefined', 'not_replaceable')
METHODS = ('equal_count', 'fixed')
TOL = 1e-9


def need(ok, field):
    if not ok:
        raise ValueError(field)


def name(s, t):
    return str(s)+'->'+str(t)


def same(x, y):
    return math.isfinite(x) and math.isfinite(y) and abs(x-y) <= TOL


def mean(x):
    return math.fsum(d.value for d in x.rows)/len(x.rows) if x.rows else None


def ratio(a, b):
    return a/b if b else None


def matches(a, b):
    if a is None or b is None:
        return a is None and b is None
    return math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-12)


def capture(row, w, pred, y):
    """P is S0 native Top-1, not the winner or a calibrated trajectory. Units m."""
    t, p, top = pred
    need(t.ndim == 4 and t.shape[0] == len(w['actions']) and t.shape[1] == 6 and
         t.shape[2] >= 30 and t.shape[3] >= 2, 'trajectory shape')
    need(np.shape(p) == t.shape[:2] and np.shape(top) == (len(t),) and
         top[0] == np.argmax(p[0]), 'native Top1')
    return row['key'], w['window_id'], t[0, top[0], :30, :2], y


def fixed(c):
    return 0 if c < .755 else 1 if c < .987 else 2


def partition(valid, rep, ids, cos):
    # No undefined entry goes into the rank population. No clipping or ADE surrogate.
    ranked = sorted(cos, key=lambda i: (cos[i], ids[i].encode('utf8')))
    equal = np.full(len(valid), -1, dtype=np.int8)
    equal[valid & ~rep] = 4
    equal[rep] = 3
    cuts = equal.copy()
    n, rem = divmod(len(ranked), 3)
    start = 0
    for j in range(3):
        stop = start+n+int(j < rem)
        for i in ranked[start:stop]:
            equal[i] = j
            cuts[i] = fixed(cos[i])
        start = stop
    return dict(equal_count=equal, fixed=cuts)


def _raw(meta, windows, losses, native, seeds, i):
    data, target = [], None
    for s in seeds:
        v = native[s][i]
        if v is None:
            return None, 'missing native Top1 or target'
        key, wid, P, y = v
        need(key == meta[i]['key'] == losses[s][i][0] and
             wid == windows[s][i]['window_id'] == losses[s][i][1], 'native window identity')
        P, y = np.asarray(P, dtype=np.float64), np.asarray(y, dtype=np.float64)
        need(P.shape == y.shape == (30,2), 'common 30-frame mask')
        if not (np.isfinite(P).all() and np.isfinite(y).all()):
            return None, 'nonfinite native Top1 or target'
        need(target is None or np.array_equal(target,y), 'different targets')
        target = y
        e = P-y
        # Check same-pass identity against the raw S0 ADE, never use ADE for cosine.
        ade = float(1000.*np.linalg.norm(e,axis=1).sum()/30.)
        need(same(ade,losses[s][i][2]), 'native S0 mismatch')
        data.append(e.reshape(60))
    a,b = data
    na,nb = np.linalg.norm(a),np.linalg.norm(b)
    if na == 0 or nb == 0:
        if (na == 0 and a.any()) or (nb == 0 and b.any()):
            return None, 'norm underflow'
        return None, None
    c = float(np.dot(a,b)/(na*nb))
    if not math.isfinite(c) or abs(c) > 1+1e-12:
        return None, 'nonfinite or invalid cosine'
    return c, None


def _restore(dailies, actual):
    """Reconstruct on every day as well as in aggregate, without pooling conditional rows."""
    out = []
    for x in dailies:
        need(x.counts == actual.counts and len(x.rows) == len(actual.rows), 'daily support')
    for i, r in enumerate(actual.rows):
        pieces = [x.rows[i] for x in dailies]
        key = (r.city,r.identity,r.vehicle,r.date)
        need(all((p.city,p.identity,p.vehicle,p.date)==key for p in pieces), 'daily order')
        z = math.fsum(p.value for p in pieces)
        if not same(z,r.value):
            raise ArithmeticError('daily amount mismatch')
        out.append(z)
    if not same(math.fsum(mean(d) for d in dailies), mean(actual)):
        raise ArithmeticError('total amount mismatch')
    return tuple(out)


class Batch:
    def __init__(self, meta, valid, windows, native, v2_rows, bands):
        oldmeta, oldmask, oldwin, losses, gain, H, missing = v2_rows
        n = len(meta)
        valid = np.asarray(valid)
        need(oldmeta is meta and oldwin is windows and valid.shape == (n,) and valid.dtype.kind == 'b'
             and np.array_equal(oldmask, valid), 'v2 roster or mask')
        need(set(native)==set(SEEDS)==set(windows) and tuple(bands.day.SYSTEMS)==SEEDS and
             all(len(native[s]) == len(windows[s]) == n for s in SEEDS), 'seed order or size')
        ids = [w['window_id'] for w in windows[SEEDS[0]]]
        need(len(set(ids))==n and all([w['window_id'] for w in windows[s]]==ids for s in SEEDS),
             'common window order')
        rep = valid & np.array([m['excess']>0 for m in meta], dtype=bool)
        all_days = bands.daily(meta, np.ones(n), valid)
        self.spent = False
        self.bands, self.series, self.jobs = bands, [], []
        self.frozen_groups = {}
        self.amounts = {k:{} for k in METHODS}
        self.out = dict(label=bands.LABEL, units='mm', full_support=all_days.counts,
                        methods={k:dict(directions={},T={}) for k in METHODS})
        for s,t in PAIRS:
            why = 'no support' if not valid.any() else 'missing v2 direction' if missing[s] or missing[t] else None
            c = {}
            if not why:
                try:
                    with np.errstate(over='raise', invalid='raise', divide='raise'):
                        for i in np.flatnonzero(rep):
                            val,why = _raw(meta,windows,losses,native,(s,t),i)
                            if why:
                                break
                            if val is not None:
                                c[i]=val
                except ArithmeticError:
                    why = 'nonfinite cosine operation'
            both = ((s,t),(t,s))
            if why:
                for mode in METHODS:
                    for a,b in both:
                        self.out['methods'][mode]['directions'][name(a,b)] = dict(reason=why)
                continue
            for mode,groups in partition(valid,rep,ids,c).items():
                need(np.array_equal(groups>=0,valid), 'bin membership')
                self.frozen_groups.setdefault((s,t),{})[mode] = groups
                for a,b in both:
                    try:
                        self._one(meta,valid,rep,all_days,groups,c,mode,a,b,gain[a,b],H[b])
                    except ArithmeticError as ex:
                        self.out['methods'][mode]['directions'][name(a,b)] = dict(reason=str(ex))

    def _one(self,meta,valid,rep,all_days,groups,c,mode,s,t,g,h):
        daily = self.bands.daily
        need(np.all(g[valid] <= h[valid]) and np.all(h[valid] >= 0) and
             not np.any(g[valid & ~rep]) and not np.any(h[valid & ~rep]), 'G or H support')
        G,H = daily(meta,g,valid),daily(meta,h,valid)
        need(G.counts==H.counts==all_days.counts and not G.reason and not H.reason, 'direction support')
        cells, sums, jobs = {}, [], []
        for k,label in enumerate(GROUPS):
            mask = groups==k
            inside = [c[i] for i in np.flatnonzero(mask)] if k < 3 else []
            D,B = daily(meta,g,mask),daily(meta,h,mask)
            m = daily(meta,mask.astype(np.float64),valid)
            b = daily(meta,np.where(mask,g,0.),valid)
            a = daily(meta,np.where(mask,h,0.),valid)
            sums.append((m,b,a))
            need(D.counts == B.counts, 'conditional support')
            cell = cells[label] = dict(support=D.counts, cosine_range=[min(inside),max(inside)] if inside else None,
                m=mean(m), missed_mm=mean(a)-mean(b), conditional={}, full={})
            for dest, field, num, den, required in (
                ('conditional','G',D,None,None), ('conditional','H',B,None,None),
                ('conditional','ratio',D,B,None), ('full','b',b,None,all_days),
                ('full','h',a,None,all_days), ('full','q',a,H,all_days), ('full','r',b,a,all_days)):
                jobs.append((cell[dest],field,num,den,required))
        mass, gday, hday = (_restore(z, full) for z,full in zip(zip(*sums),(all_days,G,H)))
        n = len(mass)
        if not same(math.fsum(x['m'] for x in cells.values()),1.):
            raise ArithmeticError('mass mismatch')
        amt, opp = math.fsum(gday)/n, math.fsum(hday)/n
        self.out['methods'][mode]['directions'][name(s,t)] = dict(
            groups=cells, G_mm=amt, H_mm=opp, ratio=ratio(amt,opp),
            ratio_reason=None if opp else 'zero target H', restored=True)
        self.amounts[mode][s,t] = (gday,hday)
        self.jobs.extend(jobs)
        self.series.extend(num for _,_,num,den,_ in jobs if num.rows and (den is None or mean(den)>0))

    def finish(self,bindings,v2_result):
        need(not self.spent, 'spent')
        self.spent = True
        need(v2_result['counts']['valid']==self.out['full_support']['windows'], 'v2 support')
        for mode, amounts in self.amounts.items():
            result = self.out['methods'][mode]
            good = {}
            for (s,t),(g,h) in amounts.items():
                d = name(s,t)
                cell = result['directions'][d]
                ref = v2_result['directions'][d]
                need('reason' not in ref, 'v2 missing direction')
                if not (same(cell['G_mm'],ref['mean_mm']) and same(cell['H_mm'],ref['H_target_mm'])
                        and matches(cell['ratio'],ref['ratio'])):
                    result['directions'][d] = dict(reason='v2 aggregate mismatch')
                else:
                    good[s,t] = (g,h)
            for t in SEEDS:
                inbound = [good[s,t] for s in SEEDS if s!=t and (s,t) in good]
                if len(inbound)!=2:
                    result['T'][str(t)] = dict(point=None,reason='missing incoming direction')
                    continue
                (g,h),(u,v) = inbound
                need(len(g)==len(u)==len(h)==len(v)==self.out['full_support']['days'], 'T support')
                if not all(same(x,y) for x,y in zip(h,v)):
                    result['T'][str(t)] = dict(point=None,reason='H reconstruction mismatch')
                    continue
                D = math.fsum(math.fsum(z)/2 for z in zip(g,u))/len(g)
                B = math.fsum(h)/len(h)
                T = ratio(D,B)
                if not matches(T, v2_result['T'][str(t)]['point']):
                    result['T'][str(t)] = dict(point=None,reason='v2 T mismatch')
                    continue
                result['T'][str(t)] = dict(point=T,D_mm=D,B_mm=B,restored=True,
                    reason=None if B else 'zero target H',support=self.out['full_support'])
        for dest,field,num,den,required in self.jobs:
            dest[field] = self.bands.effect(num,bindings,den,required=required)
        self.jobs.clear()
        self.amounts.clear()
        self.series.clear()
        return self.out


def prepare(meta,valid,windows,native,v2_rows,bands):
    return Batch(meta,valid,windows,native,v2_rows,bands)
