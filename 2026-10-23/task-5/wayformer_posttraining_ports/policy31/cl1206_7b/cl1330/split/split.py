"""In-memory interface delta only. No I/O, permits, signatures or invocation.
The original custodian authenticates origin, stage chain and the digest of each
manifest independently. Dict values called 'sha' below are digests of raw bytes.
"""
import hashlib
import json
import re
from pathlib import PurePosixPath

SEEDS = (20261006, 20261007, 20261008)
PHASES = ('build','compare','project', *('s'+str(s) for s in SEEDS), 'apply')
PHASE_HOST = dict(zip(PHASES, (241,241,241,142,142,142,241)))


def need(ok):
    if not ok:
        raise ValueError('split identity mismatch')


def sha(x):
    need(type(x) is str and re.fullmatch('[0-9a-f]{64}',x))
    return x


def canonical_hash(x):
    return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True,
        separators=(',',':'),allow_nan=False).encode('utf8')).hexdigest()


def stage_link(stage, host, root_pin, receipt_pins, expected_prior):
    """Additional guard after verifying the original signed chain, before access.
    root_pin identifies a common two-host inventory, never a local pathname.
    receipt_pins are authenticated (phase, host, inventory, done digest) tuples.
    """
    need(stage in PHASES and host == PHASE_HOST[stage])
    prefix = PHASES[:PHASES.index(stage)]
    need(set(expected_prior)==set(prefix))
    pin = sha(root_pin)
    need(tuple(receipt_pins)==tuple((k,PHASE_HOST[k],pin,sha(expected_prior[k])) for k in prefix))


def converted241(static, scene_root, manifest, mapping, ordered_rows, observed_scenes):
    """Build writer arguments from authenticated existing assets, no converter.
    observed_scenes maps approved absolute scene paths to measured SHA-256s.
    The caller retains the roster, grid, origin, coverage and plan checks.
    """
    root=PurePosixPath(scene_root)
    need(root.is_absolute() and str(root)==scene_root and '..' not in root.parts)
    need(static['scenario_root']==scene_root and static['manifest_path_prefix']==scene_root+'/')
    need(mapping['path']==str(root/'dataset_mapping.pkl'))
    sha(mapping['sha256'])
    sha(manifest['sha256'])
    need(len(ordered_rows)==len(observed_scenes)>0)
    entries,actual,keys,seen=[],[],set(),set()
    for row in ordered_rows:
        sid=row['start_token']
        key=(row['recording_id'],row['actual_anchor_timestamp_us'])
        need(type(key[1]) is int and key[0] and key not in keys)
        need(re.fullmatch('[0-9a-f]+',sid) and sid not in seen)
        keys.add(key)
        seen.add(sid)
        name='sd_nuplan_v1.1_'+sid+'.pkl'
        path=str(root/'scenarios'/name)
        spec=dict(path=path,sha256=sha(observed_scenes[path]))
        need(row.get('scenario_id',sid)==sid and row.get('scene',spec)==spec)
        actual.append(dict(row,scenario_id=sid,scene=spec))
        entries.append(dict(recording_id=key[0],actual_anchor_timestamp_us=key[1],
                            scenario_id=sid,export_name=name,**spec))
    body=dict(batch_id=static['batch_id'],scenes=entries)
    # convert142.emit uses json's default separators, unlike phase.new.
    raw=(json.dumps(body,sort_keys=True,allow_nan=False)+'\n').encode('utf8')
    need(hashlib.sha256(raw).hexdigest()==manifest['sha256'])
    plan=dict(static,scene_manifest=manifest,dataset_mapping=mapping,expected_scene_count=len(actual))
    return plan,body,dict(rows=actual)


def phase_hash(doc):
    data=json.dumps(doc,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n'
    return hashlib.sha256(data.encode('utf8')).hexdigest()


def compare241(census, expected, built, autobot_keys):
    """Use within build142.audit, in addition to scene, coverage and eligibility gates.
    AutoBot input is its independently pinned projection of canonical eligible keys.
    No mask, DB path, scene, roster or key list goes into the comparison receipt here.
    """
    checks = census.compare(expected, built)
    need(checks['pass'] is True and checks['bits_checked']==30*len(built)>0)
    expected_keys = {row['key'] for row in expected}
    actual = list(autobot_keys)
    need(len(actual)==len(set(actual)) and set(actual)==expected_keys)
    return dict(checks,autobot_keys_checked=len(actual))


def device142(pin, observed, visible, minimum_free_mib):
    """Use measured instance values, never parent free memory or CUDA ordinal."""
    keys = ('host','physical_index','parent_uuid','mig_uuid','profile','driver','total_mib')
    need(all(observed[k]==pin[k] for k in keys))
    need(pin['host']=='arm-a100' and type(pin['physical_index']) is int and
         pin['physical_index']==0 and pin['profile']=='7g.40gb')
    need(pin['driver']=='570.124.06' and pin['mig_uuid']==visible==observed['cuda_uuid'])
    for key,prefix in [('parent_uuid','GPU-'),('mig_uuid','MIG-')]:
        need(re.fullmatch(prefix+r'[0-9a-fA-F]{8}(?:-[0-9a-fA-F]{4}){3}-[0-9a-fA-F]{12}',pin[key]))
    need(observed['visible_count']==1 and observed['cuda_index']==0)
    free=observed['free_mib']
    need(all(type(x) is int for x in (free,minimum_free_mib,pin['total_mib'])))
    need(0 < minimum_free_mib <= free <= pin['total_mib'])
    return visible


def cache_members(index, cache_sha):
    """Only cache INDEX and referenced history shards are research payload 241→142."""
    need((index['schema'],index['K'],index['slots'])==('cl787-history-v1',31,32))
    members={'cache/INDEX.json':sha(cache_sha)}
    need(index['windows'])
    for row in index['windows']:
        wid=sha(row['window_id'])
        name='cache/'+wid+'.npz'
        need(wid==canonical_hash(row['key']) and name not in members)
        members[name]=sha(row['shard_sha256'])
    return members


def ledger_members(seed, cache_index, cache_sha, header, index, complete, pins, sidecars):
    """142→241. pins bind raw transport files. sidecars contain decoded per-window rows.
    The receiver additionally uses recheck_seed/recheck04, including model and code identity.
    """
    need(seed in SEEDS)
    base='s'+str(seed)
    out={base+'/'+name+'.json':sha(pins[name]) for name in ('HEADER','INDEX','COMPLETE')}
    out[base+'.controls.json']=sha(pins['controls'])
    need(header['cache_sha256']==sha(cache_sha) and header['store']=='full')
    need(header['packing']=='formal' and header['batch_size']==128 and
         header['control_protocol']=='04r5-r1' and 'fixed_permutation_hold' not in header)
    need(header['controls_sha256']==pins['controls'] and index['header_sha256']==pins['HEADER'])
    rows=index['windows']
    need(len(rows)==len(cache_index['windows'])==len(sidecars)==len(pins['sidecars'])>0)
    n=0
    for w,r in zip(cache_index['windows'],rows):
        wid=sha(w['window_id'])
        need(wid==canonical_hash(w['key']) and r==sidecars[wid])
        need(all(w[k]==r[k] for k in ('key','window_id','slot_ids','candidate_ids','vehicle_day')))
        name=base+'/'+wid
        need(name+'.json' not in out)
        out[name+'.json']=sha(pins['sidecars'][wid])
        out[name+'.npz']=sha(r['shard_sha256'])
        n+=len(r['actions'])
    need(complete==dict(windows=len(rows),actions=n,ledger_sha256=pins['INDEX']))
    return out


def match_transfer(expected, measured_pairs, expected_manifest_sha):
    """Both sender and receiver hash every actual member. No glob or basename lookup."""
    pairs=list(measured_pairs)
    need(len(pairs)==len(expected) and dict(pairs)==expected)
    need(canonical_hash(expected)==sha(expected_manifest_sha))


def handoff_link(item13, inventory, stage, done, project, manifest, preceding):
    """Both ends derive the same administrative digest, with no remote absolute paths.
    Bind to signed delivery AND independent readback. No signature or authority here.
    """
    need(stage in PHASES[2:6])
    need(set(project)=={'cache_sha256','windows','actions','projection_sha256',
                        'common_sha256','comparison_sha256','preflight_sha256'})
    for k,v in project.items():
        if k.endswith('_sha256'):
            sha(v)
        else:
            need(type(v) is int and v>0)
    need(len(preceding)==PHASES.index(stage)-2)
    return canonical_hash(dict(item13=sha(item13),inventory=sha(inventory),stage=stage,
                               origin=PHASE_HOST[stage],target=142 if stage=='project' else 241,
                               done=sha(done),project=project,members=canonical_hash(manifest),
                               prior=[sha(h) for h in preceding]))


def project_pin(project, cache_index):
    """Only after recheck_projection and receipt verification on 241."""
    b=cache_index['bindings']
    need(sha(b['window_manifest_sha256'])==phase_hash([w['key'] for w in cache_index['windows']]))
    need(b['window_manifest_sha256']==project['common']['sha256'])
    need(len(cache_index['windows'])==project['windows']>0)
    return dict(cache_sha256=sha(project['cache_sha256']),windows=project['windows'],
                actions=project['actions'],projection_sha256=sha(b['projection_sha256']),
                common_sha256=sha(project['common']['sha256']),
                comparison_sha256=sha(project['comparison']['sha256']),
                preflight_sha256=sha(project['preflight']['sha256']))


def projection142(cache_index, cache_sha, pin, local_common, local_preflight):
    """Recreate common_windows and lock_controls from cache in an isolated target root.
    pin comes from the authenticated project receipt after 241 recheck_projection.
    local_common and local_preflight are new local Context.bound references.
    """
    b=cache_index['bindings']
    need(sha(b['projection_sha256'])==sha(pin['projection_sha256']))
    need(sha(cache_sha)==sha(pin['cache_sha256']))
    need(sha(b['window_manifest_sha256'])==sha(local_common['sha256'])==sha(pin['common_sha256']))
    need(sha(local_preflight['sha256'])==sha(pin['preflight_sha256']))
    need(len(cache_index['windows'])==pin['windows']>0 and pin['actions']>0)
    return dict(cache_sha256=cache_sha,windows=pin['windows'],actions=pin['actions'],
                common=local_common,preflight=local_preflight,
                comparison={'sha256':sha(pin['comparison_sha256'])})


def local_seed(seed, project, pins, remote, mig_uuid, local_refs):
    """Overlay local references only. Retain the signed remote result unchanged."""
    need(seed in SEEDS and remote['seed']==seed and remote['gpu']==mig_uuid)
    need(remote['common']['sha256']==project['common']['sha256'])
    need(remote['controls']['input_preflight']['sha256']==project['preflight']['sha256'])
    need(all(remote[k]==project[k] for k in ('cache_sha256','windows','actions')))
    result=dict(seed=seed,gpu=mig_uuid,model=remote['model'])
    for k in ('cache_sha256','common','windows','actions'):
        result[k]=project[k]
    for k,raw in [('index','INDEX'),('header','HEADER'),('completion','COMPLETE'),('controls','controls')]:
        ref=local_refs[k]
        need(sha(ref['sha256'])==sha(pins[raw])==sha(remote[k]['sha256']))
        result[k]=dict(ref)
    result['controls']['input_preflight']=project['preflight']
    return result
