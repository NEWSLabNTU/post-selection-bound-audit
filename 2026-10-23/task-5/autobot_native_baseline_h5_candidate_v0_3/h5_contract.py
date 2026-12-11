"""H5-only bindings. No SDK imports, ledger operations or self-approval."""
import hashlib
import json
import os
from pathlib import Path

SCHEMA = 'autobot-native-baseline-h5-v1'
BASE_SHA = 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'
CONFIG_SHA = 'c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103'
UNITRAJ = '/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'
PYTHON = '/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
LIMIT_KEYS = ('h5_bytes', 'identity_bytes', 'checker_bytes', 'record_manifest_bytes',
              'publication_bytes', 'publication_reserved_bytes', 'runtime_reserved_bytes',
              'runtime_file_bytes', 'runtime_files', 'runtime_dirs', 'max_shards',
              'observer_copy_bytes', 'max_objects', 'max_targets_per_scene', 'parent_log_bytes',
              'worker_result_bytes', 'worker_timeout_seconds', 'allocation_quantum', 'artifact_margin')

class Rejected(RuntimeError): pass

def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()

def encoded(value):
    return (json.dumps(value, ensure_ascii=True, sort_keys=True, allow_nan=False,
                       separators=(',', ':')) + '\n').encode('ascii')

def binding(path):
    return {'path': str(Path(path).resolve()), 'sha256': sha(path)}

def plain_path(path):
    p = Path(path)
    if not p.is_absolute() or any(x.is_symlink() for x in (p, *p.parents)) or p != p.resolve():
        raise Rejected('absolute non-link canonical path required: ' + str(p))
    return p

def bound(b):
    if not isinstance(b, dict) or set(b) != {'path', 'sha256'}:
        raise Rejected('exact path/SHA binding required')
    p = plain_path(b['path'])
    if not p.is_file() or sha(p) != b['sha256']: raise Rejected('binding mismatch: ' + str(p))
    return p

def load(b): return json.loads(bound(b).read_text(encoding='utf-8'))

def verify_files(root, expected):
    root = Path(root).resolve()
    manifest = root / 'FILES.json'
    if sha(manifest) != expected: raise Rejected('package manifest SHA')
    files = json.loads(manifest.read_text(encoding='utf-8'))['files']
    for name, digest in files.items():
        p = root / name
        if Path(name).is_absolute() or '..' in Path(name).parts or sha(p) != digest:
            raise Rejected('package file changed: ' + name)
    return files

def validate_limits(limits, scenes):
    if set(limits) != set(LIMIT_KEYS): raise Rejected('exact frozen limit fields required')
    for k, v in limits.items():
        if type(v) is not int or v <= 0: raise Rejected('unbound/nonpositive limit: ' + k)
    if scenes > limits['max_shards']: raise Rejected('shard count ceiling')
    # Per-scene H5, sidecar and checker plus one recording manifest. Never bill
    # an aggregate estimate as a single file or apply the sizing margin twice.
    from reservation_semantics_v1 import reservation_for_logical_limit
    amounts = [limits['h5_bytes'], limits['identity_bytes'], limits['checker_bytes']] * scenes
    amounts += [limits['record_manifest_bytes']]
    if sum(amounts) > limits['publication_bytes']: raise Rejected('logical recording ceiling')
    sized = sum(reservation_for_logical_limit(logical_limit_bytes=n,
        allocation_quantum_bytes=limits['allocation_quantum'],
        artifact_margin_bytes=limits['artifact_margin']).reservation_bytes for n in amounts)
    sized += limits['allocation_quantum']  # publication root directory
    if sized > limits['publication_reserved_bytes']: raise Rejected('allocated publication ceiling')
    runtime = limits['runtime_files'] * reservation_for_logical_limit(
        logical_limit_bytes=limits['runtime_file_bytes'], allocation_quantum_bytes=limits['allocation_quantum'],
        artifact_margin_bytes=limits['artifact_margin']).reservation_bytes
    runtime += limits['runtime_dirs'] * limits['allocation_quantum']
    if runtime > limits['runtime_reserved_bytes']: raise Rejected('runtime slots not funded')

def validate_registry(registry, split, expected):
    if registry.get('schema') != 'approved-autobot-h5-inputs-v1' or registry.get('split') != split:
        raise Rejected('H5-specific registry schema/split')
    if registry.get('approved') is not True or not registry.get('source_approval_evidence'):
        raise Rejected('source registry approval required; not H5 execution approval')
    seen, recs, targets = set(), set(), 0
    for rec in registry['recordings']:
        rid = rec['recording_id']
        if not isinstance(rid, str) or not rid or rid in recs: raise Rejected('recording identity')
        recs.add(rid)
        if not rec['scenes']: raise Rejected('empty recording')
        for scene in rec['scenes']:
            key = (rid, scene['actual_anchor_timestamp_us'])
            ids = scene['target_ids']
            if type(key[1]) is not int or key in seen: raise Rejected('anchor identity duplicate/type')
            seen.add(key)
            if not ids or len(ids) != len(set(ids)) or any(type(x) is not str or not x for x in ids):
                raise Rejected('target identity multiset')
            if scene['recording_id'] != rid: raise Rejected('scene recording mismatch')
            if type(scene['scenario_id']) is not str or not scene['scenario_id']: raise Rejected('scenario identity')
            bound(scene['source'])
            anchor = scene['anchor']
            if (anchor['recording_id'] != rid or anchor['actual_anchor_timestamp_us'] != key[1]
                or anchor['start_token'] != scene['scenario_id']
                or json.loads(anchor['eligible_vehicle_track_ids_json']) != ids):
                raise Rejected('approved checker anchor/target binding')
            targets += len(ids)
    if {'scenes': len(seen), 'targets': targets, 'recordings': len(recs)} != expected:
        raise Rejected('complete split registry count mismatch')

def validate_candidate(plan, registry):
    if plan.get('schema') != SCHEMA or plan.get('model_scope') != ['autobot']:
        raise Rejected('fixed AutoBot scope required')
    if any(plan['permissions'].values()): raise Rejected('plan cannot self-authorize')
    split = plan['split']
    if split not in ('train', 'dev'): raise Rejected('split')
    expected = plan['expected'][split]
    if expected['scenes'] != (69149 if split == 'train' else 2915): raise Rejected('formal scene count')
    if split == 'train' and expected['targets'] != 705826: raise Rejected('formal train target count')
    if any(type(v) is not int or v <= 0 for v in expected.values()): raise Rejected('unbound expected counts')
    validate_registry(registry, split, expected)
    if sha(bound(plan['read_config'])) != CONFIG_SHA: raise Rejected('native config changed')
    if plan['native_root'] != UNITRAJ or plan['python'] != PYTHON: raise Rejected('native source/interpreter')
    roots = [plain_path(plan[k]) for k in ('publication_root', 'runtime_root', 'control_root')]
    if any(a == b or a in b.parents or b in a.parents for i,a in enumerate(roots) for b in roots[i+1:]):
        raise Rejected('publication/runtime/control scopes overlap')
    if any(p.exists() for p in roots): raise Rejected('new attempt paths must not exist')
    if any(not p.parent.is_dir() for p in roots): raise Rejected('pre-existing bound parent directories required')
    for rec in registry['recordings']: validate_limits(plan['limits'], len(rec['scenes']))
    for k in ('scheduler_config','inventory','native_bindings','a_targets','future_scope','future_obligations'):bound(plan[k])
    from future_obligations import validate_documents
    validate_documents(load(plan['future_scope']),load(plan['future_obligations']),
                       load(plan['scheduler_config']),plan,registry)
    native=load(plan['native_bindings'])
    if native['root']!=UNITRAJ:raise Rejected('native binding root')
    for item in native['files']:bound(item)
    control=plan['control']
    if set(control)!={'maximum_files','file_bytes','directory_allowance_bytes'} or any(type(v) is not int or v<=0 for v in control.values()):
        raise Rejected('unbound control envelope')
    if control['maximum_files']<len(registry['recordings'])*11+2:raise Rejected('parent control file slots incomplete')
    if control['file_bytes']<plan['limits']['parent_log_bytes']+plan['limits']['worker_result_bytes']:
        raise Rejected('parent raw log/result capacity not funded')
    if control['directory_allowance_bytes']<3*plan['limits']['allocation_quantum']:
        raise Rejected('attempt container directories not funded')
    if plan['sync_font_discovery'] is not None:bound(plan['sync_font_discovery'])

def validate_approval(plan_binding, manifest_sha, registry_binding, approval, plan):
    expected = {'plan_sha256': plan_binding['sha256'], 'manifest_sha256': manifest_sha,
                'registry_sha256': registry_binding['sha256'], 'model_scope': ['autobot'],
                'future_scope_sha256':plan['future_scope']['sha256'],
                'future_obligations_sha256':plan['future_obligations']['sha256'],
                'split': plan['split'], 'expected': plan['expected'][plan['split']],
                'roots': {k: plan[k] for k in ('publication_root','runtime_root','control_root')}}
    if approval.get('binding') != expected: raise Rejected('external approval full binding differs')
    if (approval.get('approved') is not True or approval.get('h5_build_authorized') is not True
        or approval.get('normal_own_runtime_close') is not True or not approval.get('user_evidence')):
        raise Rejected('independent execution/normal-close approval required')
    for k in ('training', 'wayformer', 'delete', 'retry', 'close_failed_held', 'close_legacy_held'):
        if approval.get(k) is not False: raise Rejected('forbidden permission: ' + k)

def dependency_boundary():
    # Not a configurable boolean. These known calls cannot be honestly declared
    # compatible with the unchanged C guard. A boundary decision is required.
    raise Rejected('DEPENDENCY_INTERFACE_UNRESOLVED: h5py -> platform._Processor.from_subprocess '
                   '-> check_output([uname,-p], stderr=DEVNULL, text=True) is outside C font-only policy; '
                   'filelock link callsite/source not present in retrieved set. No guard bypass implemented.')
