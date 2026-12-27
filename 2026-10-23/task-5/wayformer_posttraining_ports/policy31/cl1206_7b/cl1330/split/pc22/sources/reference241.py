"""Private candidate. No IO, launch, authorization or output channel.
Inputs must be bound by caller to the same authorized batch. Refuse all drift.
Use only the authenticated projection. Never use arbitrary fields from Task D.
"""
import json, hashlib, re
import numpy as np
from keys241 import parse, need, compare_sources
from split import sha

H=lambda raw: hashlib.sha256(raw).hexdigest()
# Historical administrative pins, not a release.
CL999C=('332ce77cf38500845624132fe1251fbfdbc921e83f6e0c2a20249b54abcd0721',
        '5446e1797a46957934186659670aeba45cef8e6c184bb8a1b9d6d3c8c8fc7346',
        'e0a2073f17297a5d72a81e958339a193eb91c24f172d611149514c51c9572494',243,4817)
GRID='abf3d93a7320a41f5b184f4ca9a0fd65dfada2c6473c6b21912bab5a592563ab'
FIELDS=('recording_id','actual_anchor_timestamp_us','start_token','start_timestamp_us')

def reference(census, key, files, *, origin=CL999C, independent_projection=None):
    receipt,identity,roster_sha,nrec,n=origin
    r=parse(files['receipt'],receipt)
    grid=parse(files['grid'],GRID)
    need(r['schema']=='cl999b-protected-build-receipt-v1' and r['mode']=='production'
         and r['coverage_identity_sha256']==identity==files['identity'].decode('ascii').strip()
         and r['list_sha256']==roster_sha and r['bytes_verdict']=='SAME'
         and r['input_manifest_recordings']==r['list_rows']==nrec
         and r['input_manifest_rows']==r['qualified']==r['safe_keys_rows']==n
         and r['list_recordings_without_anchors']==r['bit_differences']==r['partial_excluded']
         ==r['source_eligibility_failed']==0,'origin')
    c=parse(files['coverage'],r['coverage_receipt_sha256'])
    need(c==dict(expected_duplicates=0,observed_duplicates=0,expected_rows=n,observed_rows=n,
                 missing=0,unexpected=0,ordered_equal=True,recordings=nrec),'coverage')
    manifest=parse(files['manifest'],r['input_manifest_sha256'])['scenes']
    safe=parse(files['safe'],r['safe_keys_sha256'])
    need(H(files['sums'])==r['scene_sums_sha256'],'scene inventory')
    sums={}
    for line in files['sums'].decode('utf8').splitlines():
        digest,name=line.split('  ')
        need(name not in sums,'duplicate sum')
        sums[name]=sha(digest)
    raw=files['rows']
    body=parse(raw,H(raw))  # observed raw digest only. Trust comes from projection below.
    need(body['selection_rule']=='ALL_IN_LOCKED_ORDER' and body['source_task']=='task_B','source')
    rows=[{k:a[k] for k in FIELDS} for a in body['rows']]
    need(len(rows)==len(manifest)==len(safe)==n,'length')
    projection=[]
    seen=set()
    for a,m in zip(rows,manifest):
        rec,t,sid,start=(a[k] for k in FIELDS)
        k=key(rec,t,grid['converted_sdc_identity'])
        need(type(start) is int and start<t and re.fullmatch('[0-9a-f]+',sid)
             and sid not in seen and k==census.key(rec,t,'ego'),'identity')
        seen.add(sid)
        name='sd_nuplan_v1.1_'+sid+'.pkl'
        need((rec,t,sid,name,sums['scenarios/'+name])==
             (m['recording_id'],m['actual_anchor_timestamp_us'],m['scenario_id'],m['export_name'],m['sha256']),
             'manifest mapping')
        projection.append([k,sid,start])
    canon=json.dumps(projection,ensure_ascii=False,separators=(',',':')).encode('utf8')
    need(H(canon)==sha(identity),'independent projection')
    if independent_projection is not None:
        need(independent_projection==canon,'direct witness')
        canon=independent_projection
    signed=json.loads(canon)
    keys={v[0] for v in signed}
    need(len(keys)==n and len({a['recording_id'] for a in rows})==nrec,'unique')
    need(set(sums)=={'dataset_summary.pkl','dataset_mapping.pkl'}|
         {'scenarios/sd_nuplan_v1.1_'+s+'.pkl' for s in seen},'scene set')
    need(all(set(v)=={'key','qualified'} and v['qualified'] is True for v in safe)
         and {v['key'] for v in safe}==keys,'AutoBot')
    # The pinned producer retains only occurrences passing all 51 sampled ego checks.
    # Positions 21..50 are therefore each valid, independently of WF and AutoBot.
    score=range(grid['anchor_frame_index']+1,grid['eligibility_frames'])
    need(len(score)==grid['score_frames']==30,'grid')
    want=[dict(key=k,sid=sid,start=start,bits=[1 for _ in score]) for k,sid,start in signed]
    return want,rows,sums,dict(rows_bytes=raw,rows_sha=H(raw),safe_bytes=files['safe'],
                safe_sha=r['safe_keys_sha256'],identity_sha=identity)

def registered(eligibility,scene,sid):
    """R:341, independent of a writer's mask. Caller verifies scene bytes before decoding."""
    meta=scene['metadata']
    ts=np.rint(np.asarray(meta['ts'])*1000000)
    need(meta['scenario_id']==sid and meta['sdc_id']=='ego'
         and np.array_equal(ts,np.arange(81)*100000),'scene time')
    track=scene['tracks']['ego']
    v=np.asarray(track['state']['valid'])
    need(v.shape==(81,) and np.isin(v,[0,1]).all(),'validity')
    result=eligibility.ego_evaluation_eligibility(
        {'metadata':{'sdc_id':'ego'},'tracks':{'ego':{'type':track['type'],'state':{'valid':v[:51]}}}},
        ts[:51].astype(int).tolist())
    return result['future_scoring_mask'],result['eligible']

def finish(census,ref,got,roster,build):
    """got = unchanged build142.observed result with authenticated 241 root substitution.
    Caller persists the same private left/right and comparison schema as build142.audit.
    """
    want,rows,sums,kw=ref
    need(len({r['vehicle_day'] for r in roster})==len(roster)==243 and
         {r['recording_id'] for r in roster}=={r['recording_id'] for r in rows},'roster')
    checks=compare_sources(census,want,got,**kw)
    need(all(type(a['scene_bits']) is list and len(a['scene_bits'])==30 and
             all(type(b) is int and b in (0,1) for b in a['scene_bits']) for a in got),'scene mask')
    checks.update(unmatched_scene_count=len({a['start_token'] for a in rows}^{a['sid'] for a in got}),
                  scene_bit_differences=sum(x!=y for a in got for x,y in zip(a['bits'],a['scene_bits'])),
                  ineligible=sum(not a['eligible'] for a in got))
    city=census.coverage(roster,build,got)
    need(not any(checks[k] for k in ('unmatched_scene_count','scene_bit_differences','ineligible'))
         and not any(v['failed'] or v['partial'] for v in city.values()),'coverage or bit')
    return checks,city
