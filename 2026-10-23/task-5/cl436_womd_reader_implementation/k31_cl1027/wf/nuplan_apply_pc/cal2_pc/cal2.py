"""WF 7b calibration/cosine v1 §2. Restricted in-memory arithmetic only.

Call after primary and choice success. The enclosing host authenticates packages,
the original day SHA, primary receipt and the one six_r2 stream. No access,
storage, retries, resampling or publication. H_C and daily are transient.
"""
import hashlib
import json
import math
from collections import Counter, defaultdict
import numpy as np

SEEDS = (20261006, 20261007, 20261008)
BANDS = ('H_C','W1_over_H_C','off_H_C','on_H_C')
BASE = ('H_C','off_H_C','on_H_C','AM','W1')
EPS = 1e-9


class IdentityError(ValueError):
    pass


def need(ok):
    if not ok:
        raise IdentityError('WF section 2 identity or coverage')


def close(x,y):
    return math.isfinite(x) and math.isfinite(y) and abs(x-y)<=EPS


def mean(xs):
    return math.fsum(xs)/len(xs)


def order(k):
    return tuple(x.encode('utf8') for x in k)


def gate(p,w,r,i):
    """Use the sealed physical identity, even if several rows have the same loss."""
    a,d = p['private'],p['displacement']
    L = len(w['candidate_ids'])
    slots = [o for o,k in enumerate(w['slot_ids']) if o and k is not None]
    need(len(w['slot_ids'])==32 and (not L or slots==list(range(1,32))))
    need(len(w['actions'])==1+len(slots)+31*L and r['L']==L)
    for j,t in enumerate(w['actions']):
        expected = (('S0',-1,-1) if j==0 else ('D',slots[j-1],-1) if j<=len(slots)
                    else ('R',1+(j-32)//L,(j-32)%L))
        need((t['kind'],t['slot'],t['candidate'])==expected)
    flag = a['S']['acted'][i]
    need(isinstance(flag,(bool,np.bool_)))
    on = bool(flag)
    need(r['s_acted'] is on and d['acted'][i]==on and a['A_S']['acted'][i]==on)
    j = d['rows'][i]
    need(isinstance(j,(int,np.integer)) and not isinstance(j,(bool,np.bool_)))
    if on:
        need(L>0 and 32<=j<len(w['actions']) and a['S']['ungated_row'][i]==j)
        need(r['arms']['S']=='b:%d'%j)
        need(np.array_equal(a['A_S']['menus'][i],np.arange(32,32+31*L)))
        need(r['s_menu']==['b:%d'%k for k in range(32,32+31*L)])
    else:
        # A finite pre-threshold winner is not an executed action.
        need(j==-1 and r['arms']['S']=='C-med' and not r['s_menu'] and not len(a['A_S']['menus'][i]))
    need(np.array_equal(a['S']['output'][i],d['s_output'][i],equal_nan=True))
    if not on:
        need(np.array_equal(a['S']['output'][i],a['C_med'][i],equal_nan=True))
    return int(j)


class Cal2:
    def __init__(self, packages, day_bytes, day_sha):
        need(hashlib.sha256(day_bytes).hexdigest()==day_sha and tuple(packages)==SEEDS)
        doc=json.loads(day_bytes)
        need(doc['schema']=='wf31-day-v2' and set(doc['systems'])==set(map(str,SEEDS)))
        ref=packages[SEEDS[0]]
        rows=ref['metadata']['rows']
        self.keys=tuple(r['key'] for r in rows)
        n=len(rows)
        need(n and len(set(self.keys))==n and len(ref['windows'])==n)
        self.n=n
        self.meta=rows
        self.recs=defaultdict(list)
        byday=defaultdict(set)
        self.groups={}
        origins={}
        self.choices={s:[] for s in SEEDS}
        self.dims=[]
        for s,p in packages.items():
            ds=doc['systems'][str(s)]
            need(p['system']==s and ds['ledger']==p['ledger_sha'] and p['metadata']['rows']==rows)
            need(len(p['windows'])==len(ds['windows'])==n)
            for i,(w,r,meta) in enumerate(zip(p['windows'],ds['windows'],rows)):
                need(w['window_id']==r['window_id']==p['private']['window_id'][i])
                need(r['key']==self.keys[i] and w['vehicle_day']==r['vehicle_day']==meta['day'])
                need(all(r[k]==meta[k] for k in ('city','recording','vehicle','date')))
                need(r['L']==meta['excess'])
                if s==SEEDS[0]:
                    key=w['key']
                    need(json.loads(r['key'])==[key['recording_id'],key['anchor_us'],key['center_id']])
                    rec=r['recording']
                    day=(r['city'],r['vehicle_day'])
                    info=(r['vehicle'],r['date'])
                    need(key['recording_id']==rec and origins.setdefault(rec,day)==day)
                    need(self.groups.setdefault(day,info)==info)
                    self.recs[rec].append(i)
                    byday[day].add(rec)
                    self.dims.append((len(w['actions']),31*r['L']))
                else:
                    need(all(w[k]==ref['windows'][i][k] for k in
                             ('window_id','key','slot_ids','candidate_ids','actions')))
                self.choices[s].append(gate(p,w,r,i))
        self.days={k:sorted(byday[k]) for k in sorted(byday,key=order)}
        self.cursor=dict.fromkeys(SEEDS,0)
        self.x={s:{k:np.full(n,np.nan) for k in BASE} for s in SEEDS}
        self.fail={s:Counter() for s in SEEDS}
        self.spent=False

    def take(self,s,i,key,m,r_c_mm,s0_sse_mm2,arms_mm,why):
        """Direct six_r2.take. Only C, S and the calibrated R menu are required."""
        need(not self.spent and s in SEEDS and i==self.cursor[s]<self.n and key==self.keys[i])
        n,nr=self.dims[i]
        need(m.shape==(n,3) and r_c_mm.shape==(nr,) and arms_mm.shape==(6,4))
        need(r_c_mm.dtype==arms_mm.dtype==np.float64)
        self.cursor[s]+=1
        v,bad=self.x[s],self.fail[s]
        if why is not None:
            bad['invalid_window']+=1
            return
        j=self.choices[s][i]
        c,z=float(arms_mm[0,0]),float(arms_mm[3,0])
        if not math.isfinite(c):
            bad['nonfinite_C']+=1
            return
        if j<0:
            v['AM'][i]=0.
        # Missing unchosen R can invalidate H even when the registered W1 is valid.
        if math.isfinite(z) and (j<0 or math.isfinite(r_c_mm[j-32])):
            if close(z,c if j<0 else float(r_c_mm[j-32])):
                v['W1'][i]=c-z
            else:
                bad['selected_mismatch']+=1
        else:
            bad['nonfinite_S_or_selected']+=1
        if not np.isfinite(r_c_mm).all():
            bad['nonfinite_R']+=1
            return
        best=c-float(r_c_mm.min()) if nr else None
        h=0. if best is None else max(0.,best)
        v['H_C'][i]=h
        v['off_H_C'][i]=h if j<0 else 0.
        v['on_H_C'][i]=h if j>=0 else 0.
        if j>=0:
            v['AM'][i]=best
        if math.isfinite(v['W1'][i]) and v['W1'][i]>v['AM'][i]+EPS:
            v['W1'][i]=np.nan
            bad['selected_bound']+=1

    def counts(self,mask):
        return dict(windows=int(mask.sum()),
                    recordings=sum(any(mask[i] for i in ix) for ix in self.recs.values()),
                    days=sum(any(mask[i] for rec in rr for i in self.recs[rec]) for rr in self.days.values()))

    def stage(self,registered,bands):
        need(not self.spent and self.n and all(v==self.n for v in self.cursor.values()))
        self.spent=True
        need(registered['coverage']['bits_checked']==30*self.n)
        anchor=registered['bands']['tables']['S-C-med']
        out=Stage(self,anchor,bands)
        self.x.clear()
        return out


class Stage:
    """All Daily objects, daily keys and H_C stay in the caller's private memory."""
    def __init__(self,src,anchor,bands):
        self.bands=bands
        self.H_C={s:src.x[s]['H_C'] for s in SEEDS}
        for v in self.H_C.values():
            v.setflags(write=False)
        self.counts={s:dict(src.fail[s]) for s in SEEDS}
        self.daily,self.points,self.issues,self.support,self.decomposition={},{},{},{},{}
        self.spent=False
        full=np.ones(src.n,bool)
        self.required=bands.daily(src.meta,np.ones(src.n),full)
        for s in (*SEEDS,'average'):
            cols=self.daily[s]={}
            vals=self.points[s]={}
            errors=self.issues[s]={}
            support=self.support[s]={}
            for name in BASE:
                if s=='average':
                    mask=np.logical_and.reduce([np.isfinite(src.x[u][name]) for u in SEEDS])
                    col=bands.merge3([self.daily[u][name] for u in SEEDS])
                else:
                    mask=np.isfinite(src.x[s][name])
                    col=bands.daily(src.meta,src.x[s][name],full)
                support[name]=src.counts(mask)
                if not mask.all():
                    why='no_support' if not mask.any() else 'missing_required'
                    col=bands.Daily((),support[name],why)
                if not col.reason:
                    need(len(col.rows)==len(src.days) and col.counts['windows']==src.n)
                    need(tuple((r.city,r.identity) for r in col.rows)==tuple(src.days))
                    if name=='W1':
                        row=anchor.get(str(s))
                        if not row or row.get('status')!='defined' or row.get('point') is None:
                            col=bands.Daily((),col.counts,'registered_W1_unavailable')
                        elif not close(mean([r.value for r in col.rows]),row['point']):
                            col=bands.Daily((),col.counts,'registered_W1_mismatch')
                if col.reason:
                    errors[name]=col.reason
                cols[name]=col
                vals[name]=None if col.reason else mean([r.value for r in col.rows])
            ratio='W1_over_H_C'
            cols[ratio]=(cols['W1'],cols['H_C'])
            support[ratio]=dict(numerator=support['W1'],denominator=support['H_C'])
            vals[ratio]=None
            h,w=vals['H_C'],vals['W1']
            if h is None or w is None:
                errors[ratio]='dependency'
            elif h==0:
                errors[ratio]='zero_denominator'
            else:
                vals[ratio]=math.fsum(r.value for r in cols['W1'].rows)/math.fsum(r.value for r in cols['H_C'].rows)
            self.decomposition[s]=None
            if any(vals[k] is None for k in BASE):
                errors['decomposition']='dependency'
                continue
            off,on,am=vals['off_H_C'],vals['on_H_C'],vals['AM']
            terms=(off,on-am,am-w)
            if not (close(off+on,h) and close(math.fsum(terms),h-w) and min(terms)>=-EPS):
                errors['decomposition']='numeric_mismatch'
                continue
            self.decomposition[s]=dict(missed=off,forced_loss=on-am,choice_gap=am-w,total=h-w)
        self.series=tuple(c[k] for c in self.daily.values() for k in BASE)

    def finish(self,bindings):
        need(not self.spent)
        self.spent=True
        effects={}
        for s,c in self.daily.items():
            effects[s]={}
            for k in (*BANDS,'AM'):
                D,B=c[k] if k=='W1_over_H_C' else (c[k],None)
                z=self.bands.effect(D,bindings,B,required=self.required,bands=k!='AM')
                x=self.points[s][k]
                if x is not None and (z.get('point') is None or not close(x,z['point'])):
                    self.issues[s][k]='effect_mismatch'
                    z=dict(point=None,reason='effect_mismatch')
                effects[s][k]=z
        return dict(label=self.bands.LABEL, effects=effects,points=self.points,
                    support=self.support,issues=self.issues,counts=self.counts,
                    decomposition=self.decomposition)
