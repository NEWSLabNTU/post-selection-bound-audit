#!/usr/bin/env bash
set -eu
CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 /home/thsxw/cl464/venv310/bin/python -I -B - <<'PY'
from pathlib import Path
from hashlib import sha256
from datetime import datetime
import json, math, sys, zipfile
import numpy as np

ROOT = Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6')
WORK = ROOT / 'seed_20261007'
ATTEMPT = WORK / 'certificate_r7_a01'
EXPECTED_FORMAL = 'e1ff1f4510f132a03680f6be09d0fa871a5b8409fe65965e43e478497bf14a59'
EXPECTED_CERTIFICATE = '31ff7d906425459b86066d69eba3ea4073b2f65aad1014603c9d5260076edaf3'
EXPECTED_DIFFERENCES = '90860d2e85ae1a317880c1d6974818588a5154d4e456f22a148057b68118249e'

def digest(p):
    h = sha256()
    with p.open('rb') as f:
        for part in iter(lambda: f.read(8 * 1024 * 1024), b''):
            h.update(part)
    return h.hexdigest()

def read(p):
    return json.loads(p.read_bytes())

def checked(p, expected):
    actual = digest(p)
    if actual != expected:
        raise ValueError('identity differs: ' + str(p))
    return dict(path=str(p), sha256=actual, bytes=p.stat().st_size)

def emit(kind, value):
    print('CL788_S07_INVESTIGATION', json.dumps(dict(kind=kind, value=value), sort_keys=True, allow_nan=False), flush=True)

# Bind the original receipt, difference stream and two indexes before reading rows.
packing_path = ATTEMPT / 'compare/RECEIPT.json'
packing = read(packing_path)
if (packing['formal_sha256'], packing['certificate_sha256'], packing['differences_sha256']) != (
        EXPECTED_FORMAL, EXPECTED_CERTIFICATE, EXPECTED_DIFFERENCES):
    raise ValueError('original comparison differs from observed stopped attempt')
identities = dict(packing=dict(path=str(packing_path), sha256=digest(packing_path)),
    differences=checked(packing_path.parent/'DIFFERENCES.jsonl', EXPECTED_DIFFERENCES),
    formal=checked(WORK/'formal/INDEX.json', EXPECTED_FORMAL),
    certificate=checked(ATTEMPT/'ledger/INDEX.json', EXPECTED_CERTIFICATE))
for name, expected in (
    ('cl471_wayformer_training/cl787_stage_a/wfledger/packing.py', '6be592d34b77bff88a830bab083bd6aec306feef8326541aceba4dbe92c58457'),
    ('cl788_wayformer_ledger_stage_b/code/packing_gate.py', '9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45')):
    identities[name] = checked(ROOT/'bundle'/name, expected)
emit('identities_verified_before_rows', identities)

count = 2563170
crossings = []
maximum_rows = []
flips = json.loads('[{"action": {"candidate": 18, "candidate_id": "bef799c60aef5f5a", "kind": "R", "object_id": "416f8b3b6dcd5b63", "slot": 22}, "certificate_margin": 2.2351741790771484e-07, "certificate_top1": 5, "differences_line": 269359, "e6_mm": 0.0009235284084200553, "e_mm": 130.33971703741759, "flip_reachable": true, "formal_margin": 1.4901161193847656e-08, "formal_top1": 1, "input_sha256": "70e622b27abb7c7b3f3d41458099c320d2b41c6cf2a56660dcfe6db8da2fa3fd", "max_probability_difference": 1.6391277313232422e-07, "max_xy_mm": 0.003015782985847835, "top1_flip": true, "window_id": "90dc858b2e2bc39d746365fadb3bd68eb914470358bb76f4f6ac2a039c0b2c33"}, {"action": {"candidate": 32, "candidate_id": "f7ff53b722695171", "kind": "R", "object_id": "60d389c71f195d43", "slot": 27}, "certificate_margin": 4.470348358154297e-07, "certificate_top1": 5, "differences_line": 1092393, "e6_mm": 0.0013321591164588101, "e_mm": 149.81136557571, "flip_reachable": true, "formal_margin": 5.960464477539063e-08, "formal_top1": 1, "input_sha256": "eefcc0e107f683eba14bcce7b6598326552a4d00ffe92f9446702cd6b918b9f2", "max_probability_difference": 2.682209014892578e-07, "max_xy_mm": 0.007629627358341049, "top1_flip": true, "window_id": "1683a614359adf51a7ad903f880f8b9eb64b74a099974b58cef5af7d9b291028"}, {"action": {"candidate": 54, "candidate_id": "abdcdf96c3e257ee", "kind": "R", "object_id": "e3caf05702975def", "slot": 6}, "certificate_margin": 0.0, "certificate_top1": 1, "differences_line": 1620495, "e6_mm": 0.0022943656787293514, "e_mm": 119.23933963374776, "flip_reachable": true, "formal_margin": 2.384185791015625e-07, "formal_top1": 5, "input_sha256": "132073577e92f7a94fe3aa823ead162217e55b385b3e856b3ea77aa18111d04a", "max_probability_difference": 2.086162567138672e-07, "max_xy_mm": 0.007648230561473042, "top1_flip": true, "window_id": "48ef30424bc506ea5f57086feb44e6472bf97d2487aeeb013ca35fcce52f880c"}, {"action": {"candidate": 98, "candidate_id": "e3793f91a91d544c", "kind": "R", "object_id": "7ac722a189525e82", "slot": 1}, "certificate_margin": 2.682209014892578e-07, "certificate_top1": 0, "differences_line": 2493821, "e6_mm": 0.0015246150761894174, "e_mm": 158.55370679502792, "flip_reachable": true, "formal_margin": 3.5762786865234375e-07, "formal_top1": 5, "input_sha256": "d0040d2ed589ad5397233ede09924ac940423d31183019ed52c5ea7c785331ba", "max_probability_difference": 3.2782554626464844e-07, "max_xy_mm": 0.0057629554612062366, "top1_flip": true, "window_id": "d409b33c56003ea875df03e99c0041855c6510a7e221433ec6573ddea045f911"}]')

# Read index metadata for identity alignment. Retain only interesting windows.
interesting = {r['window_id'] for r in crossings + flips + maximum_rows}
indexes = {}
headers = {}
for role, directory, expected in (
        ('formal', WORK/'formal', EXPECTED_FORMAL),
        ('certificate', ATTEMPT/'ledger', EXPECTED_CERTIFICATE)):
    index = read(directory/'INDEX.json')
    checked(directory/'HEADER.json', index['header_sha256'])
    headers[role] = read(directory/'HEADER.json')
    complete = read(directory/'COMPLETE.json')
    if (complete['ledger_sha256'], complete['windows'], complete['actions']) != (expected, 2915, count):
        raise ValueError('complete/index scope differs')
    if len(index['windows']) != 2915 or sum(len(r['actions']) for r in index['windows']) != count:
        raise ValueError('index count differs')
    indexes[role] = {r['window_id']:r for r in index['windows'] if r['window_id'] in interesting}
    identities[role+'_header'] = dict(path=str(directory/'HEADER.json'), sha256=index['header_sha256'])
    identities[role+'_complete'] = dict(path=str(directory/'COMPLETE.json'), sha256=digest(directory/'COMPLETE.json'))
    del index
for field in ('model','cache_sha256','code_sha256','K','slots','store'):
    if headers['formal'][field] != headers['certificate'][field]:
        raise ValueError('header identity differs: '+field)
if headers['formal']['packing'] != 'formal' or headers['certificate']['packing'] != 'certificate':
    raise ValueError('ledger roles differ')
for r in crossings + flips + maximum_rows:
    f, c = (indexes[role][r['window_id']] for role in ('formal','certificate'))
    positions = [i for i, action in enumerate(f['actions']) if action == r['action']]
    if len(positions) != 1:
        raise ValueError('interesting action is not unique')
    position, = positions
    if c['actions'][position] != r['action'] or f['input_sha256'][position] != c['input_sha256'][position] or f['input_sha256'][position] != r['input_sha256']:
        raise ValueError('interesting action input/order differs')
    r['action_index_zero_based'] = position
    r['window_key'] = f['key']
emit('headers_and_completes', dict(identities=identities, headers=headers))

# Select only the four flipped actions' stored rows, without loading unrelated
# action arrays. Hash shard bytes, then seek within .npy members of each NPZ.
def read_npy_row(archive, member, row_index):
    with archive.open(member+'.npy') as stream:
        version = np.lib.format.read_magic(stream)
        if version == (1,0):
            shape, fortran, dtype = np.lib.format.read_array_header_1_0(stream)
        elif version == (2,0):
            shape, fortran, dtype = np.lib.format.read_array_header_2_0(stream)
        else:
            raise ValueError('unsupported stored NPY version')
        if fortran or dtype.hasobject or not 0 <= row_index < shape[0]:
            raise ValueError('unsupported stored array layout')
        row_shape = shape[1:]
        elements = math.prod(row_shape)
        size = elements*dtype.itemsize
        stream.seek(row_index*size, 1)
        payload = stream.read(size)
        if len(payload) != size:
            raise ValueError('incomplete stored action row')
        return np.frombuffer(payload,dtype=dtype).reshape(row_shape).copy()

shard_refs = {}
for row in flips:
    wid = row['window_id']
    for role, directory in (('formal',WORK/'formal'),('certificate',ATTEMPT/'ledger')):
        key = (role,wid)
        if key not in shard_refs:
            shard_refs[key] = checked(directory/(wid+'.npz'), indexes[role][wid]['shard_sha256'])
    stored = {}
    for role in ('formal','certificate'):
        with zipfile.ZipFile(shard_refs[(role,wid)]['path']) as archive:
            stored[role] = {name:read_npy_row(archive,name,row['action_index_zero_based'])
                           for name in ('trajectory','probability','top1')}
        p, t = stored[role]['probability'], stored[role]['trajectory']
        top = int(stored[role]['top1'])
        if p.shape != (6,) or t.shape[0] != 6 or t.shape[1] < 30 or t.shape[2] != 5:
            raise ValueError('six-mode stored shape differs')
        if not np.isfinite(t).all() or not np.isfinite(p).all() or abs(float(p.astype(np.float64).sum())-1) > 1e-6 or top != int(p.argmax()):
            raise ValueError('flipped action stored integrity failed')
    f, c = stored['formal'], stored['certificate']
    ft, ct = (d['trajectory'][:,:30,:2].astype(np.float64) for d in (f,c))
    fp, cp = f['probability'].astype(np.float64), c['probability'].astype(np.float64)
    fi, ci = int(f['top1']), int(c['top1'])
    distances = 1000*np.hypot((ft-ct)[...,0],(ft-ct)[...,1])
    selected = ft[fi]-ct[ci]
    observed = dict(e_mm=float(1000*np.hypot(selected[:,0],selected[:,1]).mean()),
        e6_mm=float(distances.mean(axis=1).max()), max_xy_mm=float(distances.max()),
        formal_top1=fi, certificate_top1=ci,
        formal_margin=float(np.sort(fp)[-1]-np.sort(fp)[-2]),
        certificate_margin=float(np.sort(cp)[-1]-np.sort(cp)[-2]),
        max_probability_difference=float(np.abs(fp-cp).max()))
    for k,v in observed.items():
        if v != row[k]:
            raise ValueError('stored flip metric differs from original DIFFERENCES: '+k)
    mode_separation = {}
    for role, t in (('formal',ft),('certificate',ct)):
        delta = t[fi]-t[ci]
        mode_separation[role+'_selected_modes_mean_distance_mm'] = float((1000*np.hypot(delta[:,0],delta[:,1])).mean())
    emit('flipped_action_existing_outputs', dict(difference=row, recomputed=observed,
        probabilities=dict(formal=fp.tolist(),certificate=cp.tolist()),
        trajectories_first_30_m=dict(formal=ft.tolist(),certificate=ct.tolist()),
        same_index_mode_mean_mm=distances.mean(axis=1).tolist(),
        mode_separation=mode_separation,
        shard_refs={role:shard_refs[(role,wid)] for role in ('formal','certificate')}))
emit('finished',dict(at=datetime.now().astimezone().isoformat(timespec='milliseconds'),
    python=sys.version.split()[0],numpy=np.__version__,changed_original_files=False,
    loaded_actions_for_prediction_readback=len(flips),full_comparison_rerun=False))
PY
