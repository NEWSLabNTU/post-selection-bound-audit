"""Post-closure projection in the original ordinary domain only. No I/O or access to a retention object.
Supply the verified PC binding, ordinary completion frame and three already authorized aggregate byte strings.
"""
import json,math
from custody30.channel import C,H,need
import exchange30 as X
import tables21
SYS=('20261006','20261007','20261008','average')
K=(2,3,5)
DELTA=3.1852250056378315

def num(x):
    need(type(x) in (int,float) and math.isfinite(x))
    return x
def interval(v):
    need(type(v['usable']) is bool)
    if not v['usable']:return None
    lo,hi=num(v['low']),num(v['high'])
    need(lo<=hi)
    return [lo,hi]
def contrast(v):
    need(set(v)==set(SYS))
    return {s:dict(point=num(v[s]['point']),day=interval(v[s]['day']),
                   cluster=interval(v[s]['cluster'])) for s in SYS}
def head(raw,digest,b):
    need(H(raw)==digest)
    m=json.loads(raw)
    need(m['mode']=='real' and m['config_sha256']==b.fields()['config_sha256'])
    need(m['windows']==4817 and m['replaceable_windows']==4081 and m['units']=='mm')
    need(m['band_label']=='nominal 98.75%' and m['delta_mm']==DELTA and m['prelabel_seal_manifest_sha256']==X.A.PRE)
    return m

def main_table(m):
    keys=[f'S_{k}-{base}' for base in ('N6','S') for k in K]
    need(set(m['main'])==set(keys))
    table={k:contrast(m['main'][k]) for k in keys}
    rows=[table[f'S_{k}-N6']['average'] for k in K]
    positive=[k for k,r in zip(K,rows) if r['point']>=DELTA and
              all(r[n] is not None and r[n][0]>0 for n in ('day','cluster'))]
    negative=all(r[n] is not None and r[n][1]<DELTA for r in rows for n in ('day','cluster'))
    need(not (positive and negative))
    return dict(mm=table,delta_mm=DELTA,positive_k=positive,
                primary='positive' if positive else 'negative' if negative else 'undetermined',
                S_comparison='descriptive after WOMD and heldout single-object results; no expansion decision')

def extra(raw,b,x,m):
    data=head(raw,x['descriptive'],b)
    if 'unavailable' in data:
        need(data['unavailable'] in ('missing_input','supplement_check_failed'))
        return dict(unavailable=data['unavailable'])
    reg=m['registered_reproduced']
    need(set(reg)=={'S-N6','N6-C-med'})
    for c in reg:contrast(reg[c])
    split=data['gain20_mm']
    need(set(split)==set(SYS[:-1]))
    q=tables21.q6(reg,split)
    need(C(q)==C(data['gain21_tables']))
    rows=data['contribution_mm']
    need(set(rows)==set(SYS))
    result={}
    for k in SYS:
        a,t,off=[num(rows[k][j]) for j in ('D_A','T_off','off_signed')]
        need(abs(off)<=t+1e-9 and abs(a+off-reg['S-N6'][k]['point'])<=1e-9)
        result[k]={'D_A':a,'T_off':t,'off_signed':off}
    return dict(gain21_tables=q,contribution_mm=result)

def vector(v,n=4):
    need(type(v) is list and len(v)==n)
    return [num(a) for a in v]
def effect(v):
    e,g=num(v['E']),num(v['G'])
    need(e==-g)
    z=dict(E=e,G=g)
    if 'E_interval' in v or 'G_interval' in v:
        l,h=vector(v['E_interval'],2)
        need(l<=h and vector(v['G_interval'],2)==[-h,-l])
        z.update(E_interval=[l,h],G_interval=[-h,-l])
    if 'usable' in v:
        need(type(v['usable']) is bool and v['usable']==('E_interval' in z))
        z['usable']=v['usable']
    return z
def bands(l):
    need(len(l)==4)
    return [{k:effect(row[k]) for k in ('day','cluster')} for row in l]
def paired(l):
    need(len(l)==4)
    return [effect(v) for v in l]
def groups(raw,b,x):
    need(H(raw)==x['scene'])
    d=json.loads(raw)
    cov=d['coverage']
    need(len(cov)==3 and sum(v['windows'] for v in cov)==4817)
    for v in cov:
        need(set(v)=={'windows','recordings','days'} and all(type(n) is int and 0<=n<=4817 for n in v.values()))
    out=dict(coverage=cov)
    if set(d)=={'coverage'}:return out
    need(b.disclosure=='A' and d['columns']==[20261006,20261007,20261008,'mean'])
    need(len(d['bins'])==3 and all(v['windows']>=30 and v['days']>=5 for v in cov))
    out.update(columns=d['columns'],units='mm',all=vector(d['all']),bins=[])
    for v in d['bins']:
        z=dict(p=num(v['p']),original_mass=num(v['original_mass']),paired=paired(v['paired']),
               primary=bands(v['primary']),contribution=vector(v['contribution']),
               original_weight_mean=vector(v['original_weight_mean']),
               conditional=vector(v['conditional']) if v['conditional'] is not None else None)
        for k,n in (('L',4),('speed',3)):
            if k in v:
                need(len(v[k])==n and all(k in a for a in d['bins']))
                z[k]=[num(t) if t is not None else None for t in v[k]]
        out['bins'].append(z)
    if 'high_low' in d:out['high_low']=paired(d['high_low'])
    if 'common_day' in d:out['common_day']=bands(d['common_day'])
    return out

def project(b,x,main_bytes,descriptive_bytes,scene_bytes):
    # Trusted receipt and completed desktop end belong to the caller, never taken from a result file.
    X.log_inputs(b,x)
    need(H(descriptive_bytes)==x['descriptive'] and H(scene_bytes)==x['scene'])
    m=head(main_bytes,x['main'],b)
    report=main_table(m)
    for k,fn,args in [('supplement',extra,(descriptive_bytes,b,x,m)),('scene',groups,(scene_bytes,b,x))]:
        try:report[k]=fn(*args)
        except (KeyError,TypeError,ValueError,RuntimeError,OverflowError):
            report[k]=None
            report.setdefault('incomplete',[]).append(k)
    return C(report)
