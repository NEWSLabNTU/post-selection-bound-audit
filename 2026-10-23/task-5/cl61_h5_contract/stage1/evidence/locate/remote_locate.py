"""CL62 read-only localisation of the 273 signature mismatches (stdin to python -B -I -S -; REF prepended).
Opens only: the batch-6 full 0.h5, its provenance.jsonl, and the batch-6 sample 0.h5 (item 4). Read mode only,
no UniTraj/SDK import, no server write.  Signature = verify_full_h5.signature applied to the values
BaseDataset.__getitem__ yields: bytes datasets -> str, others -> array with the dataset's dtype and shape."""
import collections
import json
import os
import subprocess
import sys
import time

P = '/mnt/disk1/thsxw/unitraj_av2_v1'
FULL = P + '/data/h5/train-s02-batch-0006-autobot-full/0.h5'
PROV = P + '/data/h5/train-s02-batch-0006-autobot-full/provenance.jsonl'
SAMPLE = P + '/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-0006/autobot_sample/0.h5'


def emit(kind, **kw):
    sys.stdout.write(json.dumps({'kind': kind, 't_ns': time.time_ns(), **kw}, default=str) + '\n')
    sys.stdout.flush()


emit('nvidia_smi', stdout=subprocess.run(['nvidia-smi'], capture_output=True, text=True).stdout)
sys.path.append(P + '/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages')
import numpy as np
import h5py


def st(path):
    s = os.stat(path)
    return [s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns]


def signature(group):
    out = {}
    for key in group.keys():
        ds = group[key]
        out[key] = ['str', None] if ds.dtype.type == np.bytes_ else [ds.dtype.str, list(ds.shape)]
    return out


def text(ds):
    v = ds[()]
    return v.decode('utf-8') if isinstance(v, bytes) else str(v)


def small_value(ds):
    v = ds[()]
    a = np.asarray(v)
    if ds.dtype.type == np.bytes_:
        return v.decode('utf-8')
    return a.tolist() if a.size <= 32 else {'size': int(a.size)}


emit('versions', numpy=np.__version__, h5py=h5py.__version__)
before = {p: st(p) for p in (FULL, PROV, SAMPLE)}
ref_keys = set(REF)
with h5py.File(FULL, 'r') as handle:
    names = list(handle.keys())
    per_scene = collections.Counter()
    mismatches = []
    for name in names:
        group = handle[name]
        sid = text(group['scenario_id'])
        per_scene[sid] += 1
        sig = signature(group)
        if sig != REF:
            diffs = [{'key': k, 'reference': REF.get(k), 'actual': sig.get(k),
                      'actual_value': small_value(group[k]) if k in group else None}
                     for k in sorted(ref_keys | set(sig)) if REF.get(k) != sig.get(k)]
            mismatches.append({'group': name, 'scenario_id': sid, 'center_objects_id': text(group['center_objects_id']),
                               'diffs': diffs})
emit('full', groups=len(names), mismatch_count=len(mismatches), per_scene=dict(per_scene))
prov = {}
with open(PROV, encoding='utf-8') as handle:
    for line in handle:
        row = json.loads(line)
        prov[row['group_name']] = row
for m in mismatches:
    p = prov.get(m['group'])
    m['provenance'] = {'n_valid_slots': p['n_valid_slots'], 'slot0': p['slot_object_ids'][0],
                       'pair_matches': (p['scenario_id'], p['center_objects_id']) == (m['scenario_id'], m['center_objects_id'])} if p else None
emit('mismatches', rows=mismatches)
with h5py.File(SAMPLE, 'r') as handle:
    names = list(handle.keys())
    same = sum(signature(handle[n]) == REF for n in names)
    others = [{'group': n, 'signature': signature(handle[n])} for n in names if signature(handle[n]) != REF][:5]
emit('sample', groups=len(names), signature_equals_reference=same, first_others=others)
after = {p: st(p) for p in (FULL, PROV, SAMPLE)}
emit('file_stat_unchanged', before=before, after=after, unchanged=before == after)
emit('done')
