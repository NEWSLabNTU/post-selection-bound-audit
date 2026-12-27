"""WF plan 245-253, R 163/165/318-322. In-memory restricted computation.
No file, authority, source discovery, transfer or label interface. Inputs have
to come from the approved same-stream handler and independently verified seal.
"""
from collections import defaultdict
from itertools import product
from math import fsum, isfinite
import hashlib
import json
from numbers import Real

SEEDS=(20261006,20261007,20261008)
FLAGS=('vehicle_seen_dev','vehicle_seen_training','date_seen_dev','same_city_date_seen_training')
FOUR=('J','H','N6-C-med','S-N6')
FIVE=FOUR+('C-med-S0',)
FIELDS=('key','recording','day','city','vehicle','date')
LEVELS=('tight','wide')
STATES=(False,True,None)

def need(condition):
    if not condition:
        raise ValueError('exposure identity or support mismatch')

def mean(z):
    return fsum(z)/len(z)

def canonical(obj):
    return (json.dumps(obj,ensure_ascii=True,allow_nan=False,separators=(',',':'),sort_keys=True)+'\n').encode()

def digest(data):
    return hashlib.sha256(data).hexdigest()

def hex64(s):
    return isinstance(s,str) and len(s)==64 and all(c in '0123456789abcdef' for c in s) and int(s,16)!=0

def validate(rows):
    days, recs, keys = {}, {}, set()
    for r in rows:
        need(all(isinstance(r[name],str) and r[name] for name in FIELDS))
        k, rec, day, city, veh, date = (r[name] for name in FIELDS)
        need(k not in keys and recs.setdefault(rec,day)==day)
        keys.add(k)
        fl, hits=r['flags'],r['hits']
        need(set(fl)==set(FLAGS) and set(hits)==set(LEVELS))
        need(all(v is None or type(v) is bool for v in [*fl.values(),*hits.values()]))
        need(hits['tight'] is not True or hits['wide'] is True)
        signature=(city,veh,date,tuple(fl[name] for name in FLAGS))
        need(days.setdefault(day,signature)==signature)
    need(keys)
    return keys,days

def stage(meta,day_flags,hit_states,*,source_sha,comparison_sha):
    """Use only verified same-batch projections. The caller seals the bytes BEFORE join."""
    need(hex64(source_sha) and hex64(comparison_sha))
    rows=[]
    for r in meta['rows']:
        y={name:r[name] for name in FIELDS}
        y['flags']=day_flags[(r['city'],r['day'])]
        y['hits']=hit_states[r['key']]
        rows.append(y)
    keys,days=validate(rows)
    need(keys==set(hit_states) and {(v[0],day) for day,v in days.items()}==set(day_flags))
    return canonical(dict(schema='wf-exposure-22',rows=rows,source_sha=source_sha,comparison_sha=comparison_sha))

def support(rows,indices,cities=False):
    def counts(ix):
        return dict(windows=len(ix),recordings=len({rows[i]['recording'] for i in ix}),
                    days=len({rows[i]['day'] for i in ix}),vehicles=len({rows[i]['vehicle'] for i in ix}),
                    dates=len({rows[i]['date'] for i in ix}))
    res=counts(indices)
    if cities:
        blocks=defaultdict(list)
        for i in indices:
            blocks[rows[i]['city']].append(i)
        res['cities']={k:counts(v) for k,v in sorted(blocks.items())}
    return res

def check_full(rows,full):
    need(tuple(full)==SEEDS)
    keys=tuple(r['key'] for r in rows)
    for s in SEEDS:
        p=full[s]
        need(p['n']==len(keys) and tuple(p['keys'])==keys)
        for k in FIVE:
            val,why=p['values'][k],p['reasons'][k]
            need(len(why)==len(val)==len(keys))
            missed=0
            for x,reason in zip(val,why):
                need(x is None or (isinstance(x,Real) and not isinstance(x,bool)))
                if x is not None and isfinite(x):
                    need(reason is None)
                else:
                    need(isinstance(reason,str) and reason)
                    missed+=1
            c=p['counts'][k]
            need((c['finite'],c['missing'])==(len(keys)-missed,missed))

def cell(value=None,state='ok',missing=0):
    return dict(mm=value,status=state,missing=missing)

def pool(parts):
    if all(c['status']=='ok' for c in parts):
        return cell(mean([c['mm'] for c in parts]))
    return cell(None,'suppressed' if any(c['status']=='suppressed' for c in parts) else 'NA')

def estimate(rows,full,indices,metrics,*,margin=False,threshold=True,systems=SEEDS):
    # Form fresh groups on the retained population. Unknown hits stay retained.
    pop=support(rows,indices,margin)
    gate=not threshold or (pop['windows']>=30 and pop['days']>=5)
    recs=defaultdict(lambda:defaultdict(list))
    for i in indices:
        recs[rows[i]['day']][rows[i]['recording']].append(i)
    active=systems
    systems={}
    for s in active:
        system=systems[str(s)]={}
        for m in metrics:
            if not indices or not gate:
                system[m]=cell(None,'suppressed' if indices else 'empty')
                continue
            z=full[s]['values'][m]
            missing=sum(full[s]['reasons'][m][i] is not None for i in indices)
            if missing:
                system[m]=cell(None,'required_loss_unavailable',missing)
                continue
            system[m]=cell(mean([mean([mean([float(z[i]) for i in members]) for members in day.values()])
                                 for day in recs.values()]))
    if active==SEEDS:
        systems['mean']={m:pool([systems[str(s)][m] for s in SEEDS]) for m in metrics}
    return dict(support=pop,display=bool(indices) and gate,points=systems)

def marginal(rows,full,indices):
    # R:50. Keep population coverage, independently form each finite cell, and use
    # the actual units contributing to this cell for its own difference.
    result=dict(support=support(rows,indices,True),points={})
    for s in SEEDS:
        system=result['points'][str(s)]={}
        for metric in FIVE:
            finite=[i for i in indices if full[s]['reasons'][metric][i] is None]
            sample=estimate(rows,full,finite,(metric,),margin=True,systems=(s,))
            q=sample['points'][str(s)][metric]
            q['support']=sample['support']
            q['missing']=len(indices)-len(finite)
            system[metric]=q
    result['points']['mean']={m:pool([result['points'][str(s)][m] for s in SEEDS]) for m in FIVE}
    return result

def difference(seen,unseen,unit,unavailable=False):
    out={}
    for s in map(str,SEEDS):
        out[s]={}
        for m in FIVE:
            a,b=seen['points'][s][m],unseen['points'][s][m]
            if unavailable:
                c=cell(None,'unavailable')
            elif 'suppressed' in [a['status'],b['status']]:
                c=cell(None,'suppressed')
            elif a['status']!='ok' or b['status']!='ok':
                c=cell(None,'empty')
            elif min(a['support'][unit],b['support'][unit])<2:
                c=cell(None,'single_unit')
            else:
                c=cell(b['mm']-a['mm'])
            out[s][m]=c
    out['mean']={m:pool([out[str(s)][m] for s in SEEDS]) for m in FIVE}
    return dict(points=out,unit=unit)

def summarize(blob,seal_sha,full):
    """Called after fullpass.finish with its projection. Never discard a bad join row."""
    need(hex64(seal_sha) and digest(blob)==seal_sha)
    spec=json.loads(blob)
    need(canonical(spec)==blob and spec['schema']=='wf-exposure-22')
    need(hex64(spec['source_sha']) and hex64(spec['comparison_sha']))
    rows=spec['rows']
    validate(rows)
    check_full(rows,full)
    all_i=list(range(len(rows)))
    out=dict(all_eligible=estimate(rows,full,all_i,FOUR,threshold=False),margins={},joint=[],exclusions={})
    for pos,key in enumerate(FLAGS):
        section={}
        for state,name in [(True,'seen'),(False,'unseen'),(None,'unknown')]:
            ix=[i for i,r in enumerate(rows) if r['flags'][key] is state]
            section[name]=support(rows,ix,True) if state is None else marginal(rows,full,ix)
        unit='vehicles' if pos<2 else 'dates'
        section['unseen_minus_seen']=difference(section['seen'],section['unseen'],unit,
                                                section['unknown']['windows']==len(rows))
        out['margins'][key]=section
    groups=defaultdict(list)
    for i,r in enumerate(rows):
        groups[tuple(r['flags'][k] for k in FLAGS)].append(i)
    for g in product(STATES,repeat=len(FLAGS)):
        out['joint'].append(dict(flags=dict(zip(FLAGS,g)),support=support(rows,groups[g])))
    for level in LEVELS:
        hit=[i for i,r in enumerate(rows) if r['hits'][level] is True]
        und=[i for i,r in enumerate(rows) if r['hits'][level] is None]
        keep=[i for i,r in enumerate(rows) if r['hits'][level] is not True]
        out['exclusions'][level]=dict(original=support(rows,all_i),hit=support(rows,hit),
              undetermined=support(rows,und),retained=estimate(rows,full,keep,FOUR))
    return out
