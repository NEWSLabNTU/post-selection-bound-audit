"""Private PC adapter. Call only after primary commitment, with the already
aligned same-pass arrays. No opener, scorer, re-selection, side effect or grant.
Share the original draws across existing series. Pair the CG rows separately.
"""
from collections import Counter, defaultdict
from math import fsum, isfinite, sqrt
import numpy as np
from scipy.stats import t
from ..r2 import day_bands as day, postlabel_analysis as pa, stat_inference as stat

SEEDS = day.SYSTEMS
LABEL = '补充分析，非登记终点'


def need(ok):
    if not ok:
        raise day.IntegrityError('supplement input mismatch')


def allocate(series):
    return day.allocate(series, stat)


def check_bundle(days, bindings):
    sig = day.signature(days)
    entry = bindings[sig]
    need(entry.signature == sig)
    sizes = Counter(c for c, _ in sig)
    bundle = entry.bundle
    need(bundle.seed == day.SEED and bundle.replicates == day.REPLICATES)
    need(bundle.cities == tuple(sorted(sizes, key=str.encode)) and set(bundle.indices) == set(sizes))
    for c, n in sizes.items():
        a = bundle.indices[c]
        need(a.shape == (day.REPLICATES, n) and a.dtype == np.int32)
    return bundle


def unavailable(reason):
    return dict(usable=False, reasons=[reason])


def absent(reason):
    return dict(label=LABEL, point=None, day=unavailable(reason), cluster=unavailable(reason))


def cluster(days, B, D, point):
    if point is None:
        return unavailable('undefined point')
    veh = [r.vehicle for r in days]
    dates = [r.date for r in days]
    if not all(veh + dates):
        return unavailable('missing vehicle or date')
    df = min(len(set(veh)), len(set(dates))) - 1
    if df < 1:
        return unavailable('fewer than two vehicles or dates')
    residual = (D - point*B) / B.mean()
    parts = [pa.cluster_component(residual, g) for g in (veh, dates, day.signature(days))]
    if any(v is None or not isfinite(v) or v < 0 for v in parts):
        return unavailable('invalid corrected component')
    var = parts[0]+parts[1]-parts[2]
    out = dict(df=df, components=parts, fallback=var <= 0)
    if var <= 0:
        var = max(parts)
    if var <= 0:
        return dict(**out, **unavailable('maximum corrected component nonpositive'))
    width = float(t.ppf(.99375, df))*sqrt(var)
    return dict(**out, usable=True, reasons=[], low=point-width, high=point+width, se=sqrt(var))


def effect(days, bindings, base=None):
    """days is a Day sequence for D, base for B (None means 1)."""
    if not days:
        return absent('no evaluable days')
    days = day.validated(days)
    if base is not None:
        base = day.validated(base)
        need(day.signature(days) == day.signature(base))
        need(all((d.vehicle,d.date) == (b.vehicle,b.date) for d,b in zip(days,base)))
    bundle = check_bundle(days, bindings)
    B = np.ones(len(days)) if base is None else np.array([r.value for r in base], float)
    D = np.array([r.value for r in days], float)
    data = [dict(city=r.city, vehicle_day=r.identity, B=float(b), D=r.value) for r,b in zip(days,B)]
    # The frozen reducer records invalid resamples and rejects the entire band.
    with np.errstate(invalid="ignore", divide="ignore"):
        raw = stat.analyze_effect(data, expected_cities=day.CITIES, replicates=day.REPLICATES,
                              seed=day.SEED, bundle=bundle)
    point = float(raw['theta_hat']) if isfinite(raw['theta_hat']) else None
    band = {k:raw[k] for k in ('usable','reasons','n_days','invalid_bootstrap_replicates')}
    band['index_sha256'] = bundle.sha256
    if raw['usable']:
        band.update(low=raw['ci_low'], high=raw['ci_high'], se=raw['se'])
    return dict(label=LABEL, point=point, day=band, cluster=cluster(days,B,D,point))


def failure(e):
    tb = e.__traceback__
    while tb.tb_next:
        tb = tb.tb_next
    return dict(status='未得（出错跳过）', error=type(e).__name__,
                at=[tb.tb_frame.f_code.co_name,tb.tb_lineno])


def flags(x,n):
    a = np.asarray(x)
    need(a.shape == (n,) and a.dtype.kind == 'b')
    return a


class Population:
    def __init__(self, meta, valid):
        self.n = len(meta)
        self.valid = flags(valid,self.n)
        need(len(set(r['key'] for r in meta)) == self.n)
        self.byday = defaultdict(list)
        ids, recs = {}, {}
        self.empty = np.array([r['excess']==0 for r in meta],bool)
        for i,r in enumerate(meta):
            k = (r['city'],r['day'],r['vehicle'],r['date'])
            need(k[0] in day.CITIES and k[1] and r['recording'])
            need(ids.setdefault(k[1],(k,r['recording'])) == (k,r['recording']))
            need(recs.setdefault(r['recording'],k)==k)
            if self.valid[i]:
                self.byday[k].append(i)
        self.counts = dict(all_windows=self.n, valid=int(self.valid.sum()),
                           valid_days=len(self.byday), no_valid_days=len(ids)-len(self.byday))

    def vector(self,x,mask,zero=False):
        a = np.asarray(x,dtype=np.float64)
        need(a.shape == (self.n,) and np.isfinite(a[mask]).all() and (a[mask]>=0).all())
        if zero:
            need((a[mask & self.empty]==0).all())
        return a

    def daily(self,x,mask):
        rows = []
        for key,ix in self.byday.items():
            vals = [float(x[i]) for i in ix if mask[i]]
            if vals:
                rows.append(day.Day(*key,fsum(vals)/len(vals)))
        return day.validated(rows)


def daily_mean(rows):
    return fsum(d.value for d in rows)/len(rows) if rows else None


def safe_effect(days, bindings, base=None):
    try:
        return effect(days,bindings,base)
    except Exception as exc:
        return dict(**absent('effect integrity or calculation failure'),error_info=failure(exc))


def mean3(series):
    return day.shared_mean([series[str(s)] for s in SEEDS])


def donor_day(pop,src,s,kind,v0,entry):
    row=src[s]
    pool=flags(row['pool'],pop.n)
    bad = row.get('nonfinite_v0')
    if v0 is not None:
        speed=np.asarray(v0,dtype=float)
        need(speed.shape==(pop.n,) and not (pool & ~np.isfinite(speed)).any())
        count=int((~np.isfinite(speed)).sum())
        need(bad is None or count==bad)
        bad=count
    need(type(bad) is not bool and isinstance(bad,(int,np.integer)) and 0<=bad<=int((~pool).sum()))
    count_days=sum(bool(pool[ix].any()) for ix in pop.byday.values())
    entry['counts']=dict(true_windows=pop.n,true_days=len(pop.byday),true_recordings=len(pop.byday),
        with_pool=int(pool.sum()),without_pool=int((~pool).sum()),nonfinite_v0=int(bad),
        pool_recordings=count_days,pool_days=count_days,days_without_pool=len(pop.byday)-count_days)
    x,y=row[kind]
    B=pop.daily(pop.vector(x,pop.valid,kind=='H'),pop.valid)
    entry['H_mm']=daily_mean(B)
    values=pop.vector(y,pool,kind=='H')
    need(np.isnan(values[~pool]).all())
    D=pop.daily(values,pool)
    if len(B)!=len(D):
        entry['reason']='day without donor'
        return B,None
    need(day.signature(B)==day.signature(D))
    return B,D


def b_day(pop,src,s,m,name):
    row=src[s][m]
    if name=='H':
        v=pop.vector(row['H'],pop.valid,True)
    else:
        lo,hi=pa.CONTRASTS[name]
        v=pop.vector(row[lo],pop.valid)-pop.vector(row[hi],pop.valid)
    return pop.daily(v,pop.valid)


class Batch:
    def __init__(self,pop,a,b,v0):
        self.spent=False
        self.series=[]
        self.result=dict(label=LABEL,counts=pop.counts,a={},b={})
        self.plans=[]
        self.cg_plans=[]
        for kind in ('H','H_nat'):
            cells=self.result['a'][kind]={}
            B,D={},{}
            for s in SEEDS:
                key=str(s)
                entry=cells[key]=dict(label=LABEL,H_mm=None,H_prime_mm=None)
                try:
                    B[key],D[key]=donor_day(pop,a,s,kind,v0,entry)
                except Exception as exc:
                    entry['error_info']=failure(exc)
                    B[key]=D[key]=None
            B['daily_mean'],D['daily_mean']=mean3(B),mean3(D)
            cells['daily_mean']=dict(label=LABEL,counts=pop.counts,H_mm=daily_mean(B['daily_mean']))
            for k,base in B.items():
                prime=D[k]
                entry=cells[k]
                entry['H_prime_mm']=daily_mean(prime)
                if not base or not prime:
                    why=entry.get('reason','missing required seed or day')
                    entry.update(ratio=absent(why),H_minus_H_prime_mm=absent(why))
                    continue
                delta=[day.Day(i.city,i.identity,i.vehicle,i.date,i.value-j.value)
                       for i,j in zip(base,prime)]
                self.plans.append((entry,'ratio',prime,base))
                self.plans.append((entry,'H_minus_H_prime_mm',delta,None))
        # Absolute errors use the same full roster and day weights as differences.
        # Top-1 CG differences already come from the registered join.
        self.result['eight_arm_mm']={}
        for metric in ('top1','pw','min6','fde'):
            summary=self.result['eight_arm_mm'][metric]={}
            for arm in ('C-med','N6','n6u','S','M1','M2','CG(F0)','CG_S'):
                rows={}
                for s in SEEDS:
                    try:
                        x=pop.vector(b[s][metric][arm],pop.valid)
                        rows[str(s)]=pop.daily(x,pop.valid)
                    except (KeyError,TypeError,day.IntegrityError):
                        rows[str(s)]=None
                rows['daily_mean']=mean3(rows)
                summary[arm]={k:daily_mean(v) for k,v in rows.items()}
        for metric in ('pw','min6','fde'):
            cells=self.result['b'][metric]={}
            for name in ('N6-C-med','S-N6','H',*pa.CG_ROWS):
                group=cells[name]={}
                plans=self.cg_plans if name in pa.CG_ROWS else self.plans
                rows={}
                for s in SEEDS:
                    try:
                        rows[str(s)]=b_day(pop,b,s,metric,name)
                    except Exception as exc:
                        group[str(s)]=dict(**absent('missing or invalid full-support quantity'),
                                            error_info=failure(exc))
                        rows[str(s)]=None
                rows['daily_mean']=mean3(rows)
                for k,values in rows.items():
                    if values:
                        plans.append((group,k,values,None))
                    elif k not in group:
                        group[k]=absent('no evaluable days or missing required seed')
        self.series=[plan[2] for plan in self.plans]

    def finish(self,bindings):
        need(not self.spent)
        self.spent=True
        for entry,key,values,base in self.plans:
            entry[key]=safe_effect(values,bindings,base)
        cg=day.allocate((p[2] for p in self.cg_plans),stat,cg=True)
        for entry,key,values,base in self.cg_plans:
            entry[key]=safe_effect(values,cg,base)
        self.cg_plans.clear()
        for cells in self.result['a'].values():
            pts=[cells[str(s)]['ratio']['point'] for s in SEEDS]
            cells['mean_of_ratios']=dict(label=LABEL,point=None if None in pts else fsum(pts)/3,
                                         reason='undefined seed ratio' if None in pts else None)
        self.plans.clear()
        self.series=[]
        return self.result


def prepare(meta,valid,a,b,*,coverage=None,v0=None):
    """meta must already be the qualified full roster in registered window order.
    valid is the eligibility flag, never a post-score intersection. Bind coverage
    to Registered.finish()['coverage'] and v0 to the original speed vector.
    """
    pop=Population(meta,valid)
    need(pop.valid.all())
    pop.counts.update(recordings=len(pop.byday),no_valid_days=None)
    if coverage is not None:
        z=coverage['totals']
        need(z['qualified']==pop.n and z['active_days']==len(pop.byday))
        need(z['active_days']+z['no_eval_days']==z['requested'])
        need(z['replaceable']==int((~pop.empty).sum()))
        pop.counts.update(no_valid_days=int(z['no_eval_days']),requested=int(z['requested']))
    return Batch(pop,a,b,v0)
