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

count = flips_count = 0
cross_windows, flip_windows, overlap_windows = set(), set(), set()
crossings, flips, maximum_rows = [], [], []
maximum = -1.0
e_max = e6_max = 0.0
e_over = e6_over = 0
with (packing_path.parent/'DIFFERENCES.jsonl').open(encoding='utf-8') as stream:
    for line_number, line in enumerate(stream, 1):
        row = json.loads(line)
        for name in ('e_mm', 'e6_mm', 'max_xy_mm', 'formal_margin', 'certificate_margin', 'max_probability_difference'):
            if not math.isfinite(row[name]) or row[name] < 0:
                raise ValueError('invalid existing metric at line ' + str(line_number))
        count += 1
        selected = dict(differences_line=line_number, **row)
        x = row['max_xy_mm']
        e_max, e6_max = max(e_max, row['e_mm']), max(e6_max, row['e6_mm'])
        e_over += row['e_mm'] > 0.1
        e6_over += row['e6_mm'] > 0.1
        if x > maximum:
            maximum, maximum_rows = x, [selected]
        elif x == maximum:
            maximum_rows.append(selected)
        if x > 0.1:
            crossings.append(selected)
            cross_windows.add(row['window_id'])
        if row['top1_flip']:
            if not row['flip_reachable'] or row['formal_margin'] > 2*row['max_probability_difference']:
                raise ValueError('inconsistent flip in existing comparison')
            flips_count += 1
            flips.append(selected)
            flip_windows.add(row['window_id'])
            if x > 0.1:
                overlap_windows.add(row['window_id'])
if (count, flips_count, maximum) != (packing['actions'], packing['top1_flips'], packing['max_xy_mm']):
    raise ValueError('stream totals differ from original comparison receipt')
if count != 2563170 or flips_count != 4:
    raise ValueError('observed run scope differs')
emit('counts', dict(actions=count, coordinate_over_0_1_mm_actions=len(crossings),
    coordinate_over_0_1_mm_windows=len(cross_windows), maximum_mm=maximum, maximum_rows=maximum_rows,
    top1_flip_actions=flips_count, top1_flip_windows=len(flip_windows),
    flip_and_coordinate_over_actions=sum(r['max_xy_mm'] > 0.1 for r in flips),
    flip_and_coordinate_over_windows=len(overlap_windows),
    common_windows_even_if_different_action=len(flip_windows & cross_windows),
    e_max_mm=e_max, e6_max_mm=e6_max, e_over_0_1_mm_actions=e_over, e6_over_0_1_mm_actions=e6_over))
for row in crossings:
    emit('coordinate_over_0_1_mm_action', row)
for row in flips:
    emit('top1_flip_action', row)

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
        if p.shape != (6,) or t.shape[0] != 6 or t.shape[1] < 30 or t.shape[2] != 2:
            raise ValueError('six-mode stored shape differs')
        if not np.isfinite(t).all() or not np.isfinite(p).all() or abs(float(p.astype(np.float64).sum())-1) > 1e-6 or top != int(p.argmax()):
            raise ValueError('flipped action stored integrity failed')
    f, c = stored['formal'], stored['certificate']
    ft, ct = (d['trajectory'][:,:30,:2].astype(np.float64) for d in (f,c))
    fp, cp = f['probability'].astype(np.float64), c['probability'].astype(np.float64)
    fi, ci = int(f['top1']), int(c['top1'])
    distances = 1000*np.hypot((ft-ct)[...,0],(ft-ct)[...,1])
    selected = ft[fi]-ct[ci]
    observed = dict(e_mm=float((1000*np.hypot(selected[:,0],selected[:,1])).mean()),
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
