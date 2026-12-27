"""Private PC candidate, WF plan 81-99, 177-179. No file or grant interface.
Construct before joining, then feed the original FullSink callback in place.
The custodian authenticates packages and join identity. No reselection or fit.
"""
from collections import Counter, defaultdict
import math
import numpy as np

POL=('P_del','G_direct','H_cv','H_cv_tau0','G_direct_forced')
R='R_swap'
SEEDS=(20261006,20261007,20261008)
EVENTS=('negative','below_minus_delta','above_delta')
DELTA=2.4881979157507845

def need(ok):
    if not ok:
        raise ValueError('P7 binding, identity or stream order mismatch')


def finite_mean(v):
    return fsum_mean(v) if len(v) and np.isfinite(v).all() else np.nan


def scalar(x):
    return float(x) if x is not None and math.isfinite(x) else None


def flags(x):
    return tuple(np.where(np.isfinite(x),f,np.nan)
                 for f in (x<0,x<-DELTA,x>DELTA))


class P7:
    def __init__(self,packages,adapter):
        need(tuple(packages)==SEEDS==adapter.day.SYSTEMS and float(adapter.DELTA)==DELTA)
        self.ad=adapter
        self.rows=rows=packages[SEEDS[0]]['metadata']['rows']
        self.n=n=len(rows)
        self.keys=tuple(r['key'] for r in rows)
        self.ids=tuple(packages[SEEDS[0]]['private']['window_id'])
        self.L=np.asarray([r['excess'] for r in rows],np.int64)
        self.repl=self.L>0
        self.all=np.ones(n,bool)
        self.speed=np.asarray(packages[SEEDS[0]]['private']['v0'])
        need(n and len(set(self.keys))==len(set(self.ids))==n and (self.L>=0).all()
             and self.speed.shape==(n,) and np.isfinite(self.speed).all())
        self.rec=defaultdict(list)
        self.days=defaultdict(set)
        self.groups={}
        recday={}
        for i,r in enumerate(rows):
            rec,day=r['recording'],r['day']
            need(recday.setdefault(rec,day)==day)
            group=(r['city'],r['vehicle'],r['date'])
            need(self.groups.setdefault(day,group)==group and group[0] in adapter.day.CITIES)
            self.rec[rec].append(i)
            self.days[day].add(rec)
        self.alpha=np.array([1./(len(self.days)*len(self.days[r['day']])*len(self.rec[r['recording']])) for r in rows])
        self.lengths=[]
        self.ref={}
        self.issues={s:Counter() for s in SEEDS}
        self.data={}
        self.next=0
        self.spent=False
        for s,p in packages.items():
            need(p['system']==s and p['metadata']['rows']==rows and len(p['windows'])==n
                 and tuple(p['private']['window_id'])==self.ids and np.array_equal(p['private']['v0'],self.speed))
            refs=p['private']['first_round']
            need(set(refs)==set(POL))
            for k,a in refs.items():
                on,score,tau=a['acted'],a['score'],a['tau']
                need(on.dtype==np.bool_ and all(a[t].shape==(n,) for t in ('acted','score','tau','slot','T','action_index')))
                need(a['action_index'].dtype==a['slot'].dtype==np.int64 and
                     not np.isnan(tau[self.repl]).any() and len(np.unique(tau[self.repl]))<=1)
                need(np.array_equal(on,self.repl & np.isfinite(score) & (score>tau)))
                need((a['action_index'][~on]==-1).all() and (a['slot'][~on]==0).all())
                if k.startswith('G_direct') or k=='P_del':
                    need(np.isfinite(score[self.repl]).all())
                if k in ('H_cv_tau0','G_direct_forced'):
                    origin='H_cv' if k=='H_cv_tau0' else 'G_direct'
                    b=refs[origin]
                    need(a['source']==b['source'] and a['source_grid']==b['source_grid']
                         and np.array_equal(score,b['score'],equal_nan=True) and np.array_equal(a['T'],b['T'])
                         and np.all(tau[self.repl]==(0. if k=='H_cv_tau0' else -np.inf)))
                    both=on & b['acted']
                    need(np.array_equal(a['action_index'][both],b['action_index'][both]))
            for i,w in enumerate(p['windows']):
                L=int(self.L[i])
                need(w['window_id']==self.ids[i] and len(w['candidate_ids'])==L)
                adapter.menu(w,L)
                if s==SEEDS[0]:self.lengths.append(len(w['actions']))
                need(self.lengths[i]==len(w['actions']))
                for k,a in refs.items():
                    if not a['acted'][i]: continue
                    o=int(a['slot'][i])
                    j=int(a['action_index'][i])
                    need(L>0 and 1<=o<=31)
                    if k=='P_del':need(j==o)
                    else:
                        c=a['candidate_index'][i]
                        need(0<=c<L and j==32+(o-1)*L+c)
            self.ref[s]=refs
            self.data[s]={k:np.zeros(n) for k in ('H','Hdel','W','S0')}
            for k in POL+(R,):
                self.data[s][k]={a:np.zeros(n) for a in ('U','pw','min6','Del','F','F_excess','Del_rand')+EVENTS}

    def __call__(self,s,i,key,m,why):
        need(not self.spent and self.next<3*self.n and
             (i,s)==(self.next//3,SEEDS[self.next%3]) and key==self.keys[i])
        self.spent=True
        need(m.dtype==np.float64 and m.shape==(self.lengths[i],3))
        v=self.data[s]
        if why is not None:
            self.issues[s][why]+=1
            m=np.full_like(m,np.nan)
        elif not np.isfinite(m).all():
            self.issues[s]['nonfinite_metric']+=1
        v['S0'][i]=m[0,0]
        L=int(self.L[i])
        if L:
            with np.errstate(invalid='ignore',over='ignore'):
                gain=m[0]-m
            gain[~np.isfinite(gain)]=np.nan
            d=gain[1:32,0]
            swaps=gain[32:]
            u=swaps[:,0]
            v['H'][i]=np.maximum(0.,np.max(u))
            v['W'][i]=np.maximum(0.,-np.min(u))
            v['Hdel'][i]=np.maximum(0.,np.max(d))
            random_del=finite_mean(d)
            r=v[R]
            for a,col in zip(('U','pw','min6'),swaps.T):
                r[a][i]=finite_mean(col)
            r['Del'][i]=random_del
            r['F'][i]=r['U'][i]-random_del
            # The exact within-slot expectation of centered gains is zero.
            for a,x in zip(EVENTS,flags(u)):r[a][i]=finite_mean(x)
            for k,a in self.ref[s].items():
                if not a['acted'][i]: continue
                j=int(a['action_index'][i])
                o=int(a['slot'][i])
                t=v[k]
                t['U'][i],t['pw'][i],t['min6'][i]=gain[j]
                t['Del'][i]=d[o-1]
                if k=='P_del':
                    t['Del_rand'][i]=random_del
                else:
                    t['F'][i]=gain[j,0]-d[o-1]
                    t['F_excess'][i]=gain[j,0]-finite_mean(u[(o-1)*L:o*L])
                for name,x in zip(EVENTS,flags(gain[j,0])): t[name][i]=float(x)
        self.next+=1
        self.spent=False
    
    def support(self,mask):
        indices=np.flatnonzero(mask)
        return dict(windows=len(indices),recordings=len({self.rows[i]['recording'] for i in indices}),
                    days=len({self.rows[i]['day'] for i in indices}))

    def daily(self,x,mask):
        # As in core.agg3. Preserve all selected positions and propagate a bad required value.
        rec={}
        for k,I in self.rec.items():
            vals=[x[i] for i in I if mask[i]]
            if vals:rec[k]=finite_mean(vals)
        result={}
        for d,recs in self.days.items():
            vals=[rec[k] for k in recs if k in rec]
            if vals:result[d]=finite_mean(vals)
        return result

    def band(self,d):
        # The original independent, B=1 day call. No shared contrast-family stream or cluster band.
        series=[self.ad.day.Day(self.groups[k][0],k,*self.groups[k][1:],x) for k,x in d.items()]
        return self.ad.day.call(series,self.ad.stat,theta=True)

    def policy(self,k,s,absent):
        v=self.data[s]
        a=v[k]
        U=a['U']
        h=v['Hdel' if k=='P_del' else 'H']
        on=None if k==R else self.ref[s][k]['acted']
        domains={'all':self.all,'replaceable':self.repl}
        if on is not None:domains['acted']=on
        stats={}
        supports={d:self.support(m) for d,m in domains.items()}
        paired={}
        def point(name,value,domain,reason='empty support',**kw):
            val=scalar(value)
            stats[name]=dict(domain=domain,value=val,reason=reason if val is None else None,**kw)
        def mean(name,x,domain='all',band=True,raw=False):
            mask=domains[domain]
            bad=int((mask & ~np.isfinite(x)).sum())
            days=self.daily(x,mask) if not raw else {}
            val=finite_mean(x[mask]) if raw else finite_mean(list(days.values()))
            point(name,val,domain,'nonfinite required' if bad else 'empty support',missing_windows=bad)
            if band:
                stats[name]['band']=self.band(days) if math.isfinite(val) else dict(usable=False,reasons=[stats[name]['reason']])
                if domain!='acted': paired[name]=days
            return days
        parts=('Del','F','Del_rand') if k=='P_del' else ('Del','F','F_excess')
        for d in ('all','replaceable'):
            base=d+'.'
            ud=mean(base+'U',U,d)
            if d=='all':all_days=ud
            if k!=R or d=='replaceable':
                hd=mean(base+'oracle',h,d)
                if d=='all':h_days=hd
                mean(base+'regret',h-U,d)
                nu,den=[stats[base+q]['value'] for q in ('U','oracle')]
                point(base+'realization',None if nu is None or not den else nu/den,d,
                      'zero denominator' if den==0 else 'empty support' if not ud else 'nonfinite required',
                      denominator=den,zero_denominator=int(den==0))
            for name in parts:mean(base+name,a[name],d)
        for name in ('pw','min6'):mean('secondary.'+name,a[name])
        for name in EVENTS:
            mean('event.'+name,a[name],band=False)
        if k!=R:
            mean('rate.raw',on,'all',False,True)
            mean('rate.day',on,band=False)
            for name in EVENTS:mean('acted.'+name,a[name],'acted',False,True)
            ordered=np.sort(U[on])
            for q in (0,.01,.05,.1,.5,.9):
                good=len(ordered) and np.isfinite(ordered).all()
                point('acted.'+('min' if q==0 else 'q%g'%q),
                      quantile7(ordered,q) if good else None,'acted',
                      'nonfinite required' if len(ordered) else 'empty support')
            if k in ('P_del','G_direct'):
                score=self.ref[s][k]['score']
                for name,x in [('prediction',score),('realized',U),('prediction_minus_realized',score-U)]:
                    mean('MSE.'+name,x,'acted')
            L,V=self.L,self.speed
            for name,m in [('L0',L==0),('L1-19',(L>=1)&(L<=19)),('L20-44',(L>=20)&(L<=44)),
                           ('L45+',L>=45),('stationary',V<.5),('low',(V>=.5)&(V<5)),('moving',V>=5)]:
                ct=self.support(m)
                visible=ct['windows']>=30 and ct['days']>=5
                supports[name]=dict(ct,shown=visible) if visible else dict(windows=ct['windows'],days=ct['days'],shown=False)
                if visible:
                    domains[name]=m
                    for label,x in [('S0',v['S0']),('H',v['H']),('W',v['W']),('U',U)]:
                        mean(name+'.'+label,x,name,False)
            if k in ('G_direct','H_cv'):
                need(h_days.keys()==all_days.keys())
                valid=[d for d in all_days if math.isfinite(h_days[d]) and math.isfinite(all_days[d])]
                missing=len(all_days)-len(valid)
                rho=spearman([h_days[d] for d in valid],[all_days[d] for d in valid]) if not missing else None
                point('B11.spearman',rho,'all','nonfinite required' if missing else 'constant or fewer than two days',
                      finite_days=len(valid),invalid_days=missing,no_evaluable_days=absent)
        finite=bool(np.isfinite(U).all())
        if finite:
            c=self.alpha*np.maximum(U,0.)
            order=sorted(range(self.n),key=lambda i:(-c[i],self.ids[i].encode()))
            total=math.fsum(c)
        else:total=None
        for q in (1,5,10):
            count=(q*self.n+99)//100
            point('concentration.top%d'%q,math.fsum(c[i] for i in order[:count])/total if total else None,
                  'all','zero denominator' if finite else 'nonfinite required',selected=count,
                  denominator=total,zero_denominator=int(total==0))
        for side,val in (loo_range(all_days) if finite else dict(min=None,max=None)).items():
            point('leave_one_day_out.'+side,val,'all','fewer than two days' if finite else 'nonfinite required')
        return dict(support=supports,statistics=stats),paired

    def finish(self,coverage=None):
        need(not self.spent and self.next==3*self.n)
        self.spent=True
        absent=None
        if coverage is not None:
            c=coverage['cities']
            need(sum(r['active_days'] for r in c.values())==len(self.days)
                 and sum(r['qualified'] for r in c.values())==self.n)
            absent=sum(int(r['no_eval_days']) for r in c.values())
        report=dict(scope='WF nuPlan P7 descriptive, original native S0',unit='mm for losses and gains',
                    delta_mm=DELTA,band_level=.9875,replicates=10000,seed=20261021,
                    no_evaluable_days=absent,systems=list(SEEDS),issues={str(s):dict(v) for s,v in self.issues.items()},
                    theta_source='separate locked four-parameter family',policies={})
        for k in POL+(R,):
            per,ds=zip(*(self.policy(k,s,absent) for s in SEEDS))
            avg={}
            for name,item in per[0]['statistics'].items():
                values=[r['statistics'][name]['value'] for r in per]
                missing=[s for s,x in zip(SEEDS,values) if x is None]
                row=dict(domain=item['domain'],value=None if missing else fsum_mean(values),missing_systems=missing)
                if name in ds[0]:
                    a,b,c=(d[name] for d in ds)
                    need(a.keys()==b.keys()==c.keys())
                    row['band']=dict(usable=False,reasons=['required system unavailable']) if missing else self.band(
                        {t:math.fsum([a[t],b[t],c[t]])/3 for t in a})
                avg[name]=row
            report['policies'][k]=dict(per_system=dict(zip(map(str,SEEDS),per)),mean_of_systems=avg,
                  oracle='Hdel' if k=='P_del' else 'H',diagnostic_only=k=='G_direct_forced',
                  average_of_acted='points only' if k!=R else 'not applicable')
        return report


# Frozen arithmetic from wayformer_posttraining_ports/policy31/variants_v12/core.py 7f4c7e0bcba4961109a8f559de6557499754ac41ce0e1112a12c9c315b51c38b
def fsum_mean(values):
    values = list(values)
    return math.fsum(values) / len(values)

def quantile7(sorted_s, p):
    """Hyndman-Fan type 7 on an ascending array (window-equal)."""
    n = len(sorted_s)
    if n == 1:
        return float(sorted_s[0])
    h = (n - 1) * p
    lo = int(math.floor(h))
    if lo >= n - 1:
        return float(sorted_s[-1])
    return float(sorted_s[lo] + (h - lo) * (sorted_s[lo + 1] - sorted_s[lo]))

# Frozen arithmetic from wayformer_posttraining_ports/policy31/cl1012_r1/report_r4.py 09c340c540cb5c76bd1adc90479bcc00042be2402197f62831739bc09a178b78
def loo_range(day_values):
    days = sorted(day_values)
    if len(days) < 2:
        return {'min': math.nan, 'max': math.nan}
    vals = [fsum_mean([day_values[d] for d in days if d != x]) for x in days]
    return {'min': min(vals), 'max': max(vals)}

def avg_ranks(x):
    x = np.asarray(x, dtype=np.float64)
    order = np.argsort(x, kind='mergesort')
    ranks = np.empty(len(x))
    i = 0
    while i < len(x):
        j = i
        while j + 1 < len(x) and x[order[j + 1]] == x[order[i]]:
            j += 1
        ranks[order[i:j + 1]] = (i + j) / 2.0 + 1.0
        i = j + 1
    return ranks

def spearman(x, y):
    """Spearman with average ranks; NA (NaN) with fewer than two points or a constant variable."""
    if len(x) < 2 or len(set(x)) < 2 or len(set(y)) < 2:
        return math.nan
    rx, ry = avg_ranks(x), avg_ranks(y)
    rx -= rx.mean(); ry -= ry.mean()
    den = math.sqrt(float(rx @ rx) * float(ry @ ry))
    return float(rx @ ry) / den if den > 0 else math.nan
