set -euo pipefail
nvidia-smi -L
date -Ins
umask 077
mkdir -m 700 /mnt/disk1/thsxw/cl722_supp04_20261129
cd /mnt/disk1/thsxw/cl722_supp04_20261129
cat > supp04_repack_20261129.py <<'CL722_REPACK_PY'
"""CL465 whole-field LZF repack with per-record proof and a contiguous loader subset."""

import hashlib
import json
import os
import pickle
import sys
import time
from contextlib import ExitStack
from pathlib import Path

import h5py
import numpy as np


SOURCE = Path('/mnt/disk1/thsxw/cl680_mtr_pilot/a/out')
SOURCE_SHA = '0f8c114949ac6245e3ba0dc0c8006e5c4afc2110ae4b3c5f7dd021e663a7b881'
MANIFEST_SHA = '9947dcbda1a44e3675345f0a8925d490a241664dace758979e68815c097f6fe7'
MAP = {'map_polylines', 'map_polylines_mask', 'map_polylines_center'}
ROOT = Path('/mnt/disk1/thsxw/cl722_supp04_20261129')
SUBSET = 1024


def sha(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(4 * 2**20), b''):
            digest.update(block)
    return digest.hexdigest()


def dataset_value(dataset):
    if dataset.dtype.hasobject:
        raise ValueError('Unexpected variable length dataset')
    return np.asarray(dataset[()], dtype=dataset.dtype).reshape(dataset.shape)


def field_digest(digest, name, value):
    prefix = json.dumps([name, value.dtype.str, value.shape, value.nbytes], ensure_ascii=True, separators=(',', ':'))
    digest.update(prefix.encode('ascii') + b'\n')
    digest.update(value.tobytes(order='C'))


def attrs(source, dest):
    for key, value in source.attrs.items():
        dest.attrs[key] = value


def prove(h5, records, selected):
    with h5py.File(h5, 'r') as current:
        if set(current) != set(selected):
            raise ValueError(f'Unexpected output keys in {h5.name}')
        for key in selected:
            fingerprint = hashlib.sha256()
            for name, ds in current[key].items():
                if ds.shape and (ds.compression != 'lzf' or ds.chunks != ds.shape):
                    raise ValueError('Output filter or chunk shape differs')
                field_digest(fingerprint, name, dataset_value(ds))
            if fingerprint.hexdigest() != records[key]:
                raise ValueError(f'Per-record field sizes/dtypes/bytes differ in {h5.name}')


def main():
    start = time.monotonic()
    if Path.cwd() != ROOT or not h5py.h5z.filter_avail(h5py.h5z.FILTER_LZF):
        raise ValueError('Incorrect work directory or no LZF support')
    if sha(SOURCE / '0.h5') != SOURCE_SHA or sha(SOURCE / 'file_list.pkl') != MANIFEST_SHA:
        raise ValueError('Original Stage A digests differ')
    print('SUPP04_INPUT_DIGESTS_PASS', flush=True)
    raw = (SOURCE / 'file_list.pkl').read_bytes()
    original = pickle.loads(raw)
    if len(original) != 15772 or any(Path(row['h5_path']).name != '0.h5' for row in original.values()):
        raise ValueError('Original batch manifest differs')
    keys = list(original)
    selected = set(keys[:SUBSET])
    outputs = {label: ROOT / label for label in ('lzf768', 'lzf256', 'sample1024')}
    for path in outputs.values():
        path.mkdir(mode=0o700)
    source_expected = {label: {} for label in ('lzf768', 'lzf256')}
    written = time.monotonic()
    cpu = time.process_time()
    with (ROOT / 'record_digests.jsonl').open('x', encoding='utf-8') as proof, ExitStack() as stack:
        src = stack.enter_context(h5py.File(SOURCE / '0.h5', 'r'))
        if set(src) != set(keys):
            raise ValueError('Original HDF and manifest keys differ')
        handles = {label: stack.enter_context(h5py.File(path / '0.h5', 'x')) for label, path in outputs.items()}
        for handle in handles.values():
            attrs(src, handle)
        for index, key in enumerate(keys, 1):
            group = src[key]
            active = {label: handle.create_group(key) for label, handle in handles.items()
                      if label != 'sample1024' or key in selected}
            for target in active.values():
                attrs(group, target)
            fingerprints = {label: hashlib.sha256() for label in source_expected}
            for name, old in group.items():
                value = dataset_value(old)
                sliced = value
                if name in MAP:
                    if value.shape[0] != 768:
                        raise ValueError(f'Map shape differs for field {name}')
                    sliced = value[:256]
                field_digest(fingerprints['lzf768'], name, value)
                field_digest(fingerprints['lzf256'], name, sliced)
                for label, target in active.items():
                    payload = sliced if label == 'lzf256' else value
                    compression = {'compression': 'lzf', 'chunks': payload.shape} if payload.shape else {}
                    attrs(old, target.create_dataset(name, data=payload, dtype=old.dtype, **compression))
            row = {label: fingerprint.hexdigest() for label, fingerprint in fingerprints.items()}
            for label, digest in row.items():
                source_expected[label][key] = digest
            proof.write(json.dumps({'record_key': key, **row}, sort_keys=True) + '\n')
            if index % 2000 == 0:
                print('SUPP04_REPACK_PROGRESS', index, round(time.monotonic() - written, 1), flush=True)
    repack_elapsed = time.monotonic() - written
    repack_cpu = time.process_time() - cpu
    spectra = {'lzf768': keys, 'lzf256': keys, 'sample1024': keys[:SUBSET]}
    for label, names in spectra.items():
        path = outputs[label]
        data = {k: original[k] for k in names} if label == 'sample1024' else None
        with (path / 'file_list.pkl').open('xb') as stream:
            stream.write(raw if data is None else pickle.dumps(data, protocol=4))
        base = 'lzf256' if label == 'lzf256' else 'lzf768'
        prove(path / '0.h5', source_expected[base], names)
        print('SUPP04_REPACK_VERIFIED', label, len(names), flush=True)
    result = {'method': 'CL465 whole field per sample chunk, LZF arrays, contiguous scalars',
              'records': len(keys), 'compression_workers': 1, 'affinity_cpus': len(os.sched_getaffinity(0)),
              'repack_seconds': repack_elapsed, 'repack_cpu_seconds': repack_cpu, 'files': {}}
    for label, path in outputs.items():
        result['files'][label] = {name: {'bytes': (path / name).stat().st_size, 'sha256': sha(path / name)}
                                  for name in ('0.h5', 'file_list.pkl')}
    result['digest_manifest_sha256'] = sha(ROOT / 'record_digests.jsonl')
    result['total_seconds'] = time.monotonic() - start
    with (ROOT / 'repack_result.json').open('x', encoding='utf-8') as stream:
        json.dump(result, stream, indent=2, sort_keys=True)
        stream.write('\n')
    print('SUPP04_REPACK_RESULT', json.dumps(result, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
CL722_REPACK_PY
printf '%s  %s\n' 7ac66782e348ee7759af2adef011c0dcaaa5e77a49b1a240b090a5aef13f8d3c supp04_repack_20261129.py | sha256sum -c -
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
timeout 2700s nice -n 15 ionice -c 2 -n 7 /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B supp04_repack_20261129.py
date -Ins
