"""In-memory only, no authority. Trusted caller binds item 9, seed ordering,
roster22 and the parent seal before use. No read, signing or logging API.
All outputs including hashes stay within the approved protected process.
"""
import csv,hashlib,io,json
SOURCE='9d2ff9bd7b8f09fb79576e3ed1960c003c0a9d2987a2c5c9ab927908cb1f3ec6'
ATTR='c4add5b3d1ecf29cd94853b77865d154e1a2b8b1d451ab9d444fd6089e6aa430'
LIST='e0a2073f17297a5d72a81e958339a193eb91c24f172d611149514c51c9572494'
IDENT='5446e1797a46957934186659670aeba45cef8e6c184bb8a1b9d6d3c8c8fc7346'
DEV='8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df'
ASSEMBLER='e68a3968291d5767af42e81cb1131e8c9837b0b55deb74902d425d1d4e080a99'
PIPE='e951c6d7275befed28f0ac5007d6760c2ed7a7d46c69ab80010dba29cd6b6cfb'
FLAGS=('vehicle_seen_dev','vehicle_seen_training','date_seen_dev','same_city_date_seen_training')
TIERS=('tight','wide')
def need(x):
    if not x:raise ValueError('item7 binding hold')
def digest(b):return hashlib.sha256(b).hexdigest()
def wire(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
def unique(pairs):
    v=dict(pairs)
    need(len(v)==len(pairs))
    return v
def project(exposure_bytes,attribute_bytes,roster,reference_rows,observed,meta_rows,system_keys):
    # reference_rows from the authenticated reference241.reference second member.
    # observed is full compared writer output, not a subset selected by the caller.
    need(len(exposure_bytes)==69812 and digest(exposure_bytes)==SOURCE and digest(attribute_bytes)==ATTR)
    need(roster['list_sha256']==LIST and len(roster['recordings'])==243)
    exp=json.loads(exposure_bytes,object_pairs_hook=unique)
    need(exp['schema']=='cl999e-ho7b-exposure-v1' and exp['exclusion_list']=='m0' and exp['pipeline_sha256']==PIPE)
    pins=exp['inputs']
    need((pins['attributes_sha256'],pins['list_sha256'],pins['dev_registry_sha256'],pins['assembler_sha256'])==(ATTR,LIST,DEV,ASSEMBLER))
    tab=csv.DictReader(io.StringIO(attribute_bytes.decode('utf-8-sig'),newline=''))
    need(tab.fieldnames==['window_id','recording_id','vehicle_day','city'])
    signed=[]
    for a in reference_rows:
        rec,t=a['recording_id'],a['actual_anchor_timestamp_us']
        need(type(t) is int and type(rec) is str and rec and '|' not in rec)
        signed.append([wire([rec,t,'ego']).decode(),a['start_token'],a['start_timestamp_us']])
    need(len(signed)==4817 and digest(wire(signed))==IDENT)
    return _project(exp,tab,roster['recordings'],[v[0] for v in signed],observed,meta_rows,system_keys)

def _project(exp,tab,roster,keys,observed,meta,system_keys):
    recs={v['recording_id']:v for v in roster}
    days={(v['city'],v['vehicle_day']) for v in roster}
    need(len(recs)==len(days)==len(roster)==len({v['vehicle_day'] for v in roster}))
    flags={}
    for row in exp['daily_flags']:
        d=tuple(row['day'])
        need(d in days and d not in flags and set(row)==set(FLAGS)|{'day'})
        need(all(row[n] is None or type(row[n]) is bool for n in FLAGS))
        flags[d]={n:row[n] for n in FLAGS}
    need(set(flags)==days)
    cross={}; origin={}
    for r in tab:
        old=r['window_id']
        rec,ts,who=old.split('|')
        need(rec==r['recording_id'] and who=='ego' and str(int(ts))==ts and None not in r)
        v=recs[rec]
        need((r['city'],r['vehicle_day'])==(v['city'],v['vehicle_day']))
        key=wire([rec,int(ts),who]).decode()
        need(key not in cross)
        cross[key]=old
        origin[key]=v
    need(len(keys)==len(cross) and set(keys)==set(cross) and {v['recording_id'] for v in origin.values()}==set(recs))
    universe=set(cross.values())
    state={}
    for lvl in TIERS:
        h,u=[exp[lvl+'_'+k+'_keys'] for k in ('hit','undetermined')]
        hit,und=set(h),set(u)
        need(len(hit)==len(h) and len(und)==len(u) and not hit&und and hit|und<=universe)
        state[lvl]={k:(True if old in hit else None if old in und else False) for k,old in cross.items()}
        c=exp['coverage'][lvl]
        need(c['vehicle_days_total']==len(days) and c['windows']['total']==len(keys))
        for value,name in [(True,'verified_hit'),(False,'verified_no_hit'),(None,'undetermined')]:
            subset=[k for k in keys if state[lvl][k] is value]
            need(c['windows'][name]==len(subset) and c['vehicle_days_with'][name]==len({origin[k]['vehicle_day'] for k in subset}))
    need(all(state['wide'][k] is True for k in keys if state['tight'][k] is True))
    eligible=set(); seen=set()
    for o in observed:
        k=o['key']; bits=o['bits']
        need(k in cross and k not in seen and type(o['eligible']) is bool)
        seen.add(k)
        need(len(bits)==30 and all(type(x) is int and x in (0,1) for x in bits) and bits==o['scene_bits'])
        if o['eligible'] and all(bits):eligible.add(k)
    need(seen==set(keys))
    sequence=[v['key'] for v in meta]
    need(sequence and len(sequence)==len(eligible) and set(sequence)==eligible)
    need(len(system_keys)==3 and all(list(seq)==sequence for seq in system_keys))
    rows=[]
    for v in meta:
        k=v['key']; r=origin[k]
        need((v['recording'],v['day'],v['city'],v['vehicle'],v['date'])==
             tuple(r[n] for n in ('recording_id','vehicle_day','city','vehicle','date')))
        rows.append(dict(key=k,**flags[v['city'],v['day']],**{n:state[n][k] for n in TIERS}))
    return dict(rows=rows,source_sha256=SOURCE,attributes_sha256=ATTR,identity_sha256=IDENT,
                original=len(keys),qualified=len(rows),excluded=len(keys)-len(rows),
                original_keys_sha256=digest(wire(keys)),common_keys_sha256=digest(wire(sequence)),
                projection_sha256=digest(wire(rows)))
