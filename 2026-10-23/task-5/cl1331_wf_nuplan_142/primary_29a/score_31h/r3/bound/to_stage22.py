"""Restricted pure adapter. No authority. Supply reviewed modules and authenticated
item 9 ordered rows, three system sequences in 06/07/08 order and comparison SHA.
Parent binds both returned digests, actual seal and approved roles before any join.
"""
import json,hashlib
def need(v):
    if not v:raise ValueError('WF item7 stage mismatch')
def H(b):return hashlib.sha256(b).hexdigest()
def stage(p,exposure22,*,exposure_bytes,attribute_bytes,roster,reference_rows,
          observed,meta,system_keys,comparison_sha):
    result=p.project(exposure_bytes,attribute_bytes,roster,reference_rows,observed,meta['rows'],system_keys)
    return _join(exposure22,result,exposure_bytes,meta,comparison_sha)
def _join(api,result,raw,meta,pin):
    day_flags={}; hit_states={}
    names=('vehicle_seen_dev','vehicle_seen_training','date_seen_dev','same_city_date_seen_training')
    need(len(meta['rows'])==len(result['rows'])==result['qualified'])
    for m,r in zip(meta['rows'],result['rows']):
        need(m['key']==r['key'] and r['key'] not in hit_states)
        d=(m['city'],m['day'])
        f={n:r[n] for n in names}
        need(day_flags.setdefault(d,f)==f)
        hit_states[r['key']]={t:r[t] for t in ('tight','wide')}
    blob=api.stage(meta,day_flags,hit_states,source_sha=H(raw),comparison_sha=pin)
    verify(raw,meta,blob,pin)
    return blob,dict(source_sha=H(raw),comparison_sha=pin,stage_sha=H(blob),
                     **{k:v for k,v in result.items() if k!='rows'})
def verify(raw,meta,blob,pin):
    # Reverse each staged JSON tuple directly to the CL999E identifier; do not
    # use the projection table or derive false from absence outside its universe.
    src=json.loads(raw)
    table={tuple(x['day']):x for x in src['daily_flags']}
    need(len(table)==len(src['daily_flags']))
    obj=json.loads(blob)
    need(obj['schema']=='wf-exposure-22' and obj['source_sha']==H(raw) and obj['comparison_sha']==pin)
    need(len(obj['rows'])==len(meta['rows']))
    for m,v in zip(meta['rows'],obj['rows']):
        for n in ('key','recording','city','day','vehicle','date'):need(m[n]==v[n])
        rec,t,who=json.loads(v['key'])
        need(rec==m['recording'] and type(t) is int and who=='ego')
        old='%s|%d|ego'%(rec,t)
        f=table[(m['city'],m['day'])]
        need(set(v['flags'])==set(f)-{'day'} and all(v['flags'][k] is f[k] for k in v['flags']))
        for tier in ('tight','wide'):
            a=old in src[tier+'_hit_keys']
            b=old in src[tier+'_undetermined_keys']
            need(not(a and b) and v['hits'][tier] is (None if b else a))
    return True
def check_sealed(raw,meta,blob,*,authenticated_stage_sha,authenticated_comparison_sha):
    need(H(raw)=='9d2ff9bd7b8f09fb79576e3ed1960c003c0a9d2987a2c5c9ab927908cb1f3ec6')
    need(H(blob)==authenticated_stage_sha)
    return verify(raw,meta,blob,authenticated_comparison_sha)
