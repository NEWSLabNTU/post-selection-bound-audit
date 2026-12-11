"""Pack one bound MTR training product with CL465 whole-field LZF and verify it."""

import hashlib
import json
import pickle
import shutil
import time
from pathlib import Path

import h5py
import numpy as np


def file_sha(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(4 * 2**20), b''):
            h.update(chunk)
    return h.hexdigest()


def facts(path):
    size = path.stat().st_size
    return {'bytes': size, 'sha256': file_sha(path)}


def put(path, value):
    with path.open('x', encoding='utf-8') as out:
        json.dump(value, out, indent=2, sort_keys=True)
        out.write('\n')


def keys(manifest):
    data = pickle.loads(manifest.read_bytes())
    if not isinstance(data, dict) or not data or any(Path(item['h5_path']).name != '0.h5' for item in data.values()):
        raise ValueError('Unexpected existing training manifest')
    return list(data)


def attrs(src, dest):
    for name, value in src.attrs.items():
        dest.attrs[name] = value


def payload(ds):
    if ds.dtype.hasobject:
        raise ValueError('Variable-length fields require a new digest convention')
    return np.asarray(ds[()], dtype=ds.dtype).reshape(ds.shape)


def record(group, dest=None):
    h = hashlib.sha256()
    for name in sorted(group):
        src = group[name]
        value = payload(src)
        h.update(json.dumps([name, src.dtype.str, src.shape, value.nbytes], separators=(',', ':')).encode('ascii') + b'\n')
        h.update(value.tobytes(order='C'))
        if dest is not None:
            cfg = {'compression': 'lzf', 'chunks': src.shape} if src.shape else {}
            attrs(src, dest.create_dataset(name, data=value, dtype=src.dtype, **cfg))
        elif src.shape and (src.compression != 'lzf' or src.chunks != src.shape):
            raise ValueError('Packed field does not use one whole-array LZF chunk')
    return h.hexdigest()


def pack(raw, target):
    raw, target = Path(raw), Path(target)
    if not h5py.h5z.filter_avail(h5py.h5z.FILTER_LZF) or not target.parent.is_dir():
        raise ValueError('Missing LZF or target parent')
    order = keys(raw / 'file_list.pkl')
    raw_bytes = (raw / '0.h5').stat().st_size
    if shutil.disk_usage(target.parent).free < raw_bytes + 150_000_000_000:
        raise ValueError('Free space cannot accommodate the bound product and reserve')
    start = time.monotonic()
    target.mkdir(mode=0o700)
    proof = target / 'record_digests.jsonl'
    with h5py.File(raw / '0.h5', 'r') as src, h5py.File(target / '0.h5', 'x') as dst, proof.open('x', encoding='utf-8') as out:
        if set(src) != set(order):
            raise ValueError('Raw HDF5 keys diverge from the bound training manifest')
        attrs(src, dst)
        for key in order:
            src_row = src[key]
            dst_row = dst.create_group(key)
            attrs(src_row, dst_row)
            out.write(json.dumps({'record_key': key, 'sha256': record(src_row, dst_row)}, sort_keys=True) + '\n')
    written_seconds = time.monotonic() - start
    with h5py.File(target / '0.h5', 'r') as packed, proof.open(encoding='utf-8') as check:
        if set(packed) != set(order):
            raise ValueError('Packed HDF5 keys diverge from the bound training manifest')
        for key, line in zip(order, check, strict=True):
            observed = json.loads(line)
            if observed != {'record_key': key, 'sha256': record(packed[key])}:
                raise ValueError('Packed row digest differs from the raw training input')
    with (target / 'file_list.pkl').open('xb') as out:
        out.write((raw / 'file_list.pkl').read_bytes())
    result = {'records': len(order), 'raw_h5_bytes': raw_bytes, 'wall_seconds': time.monotonic() - start,
              'write_seconds': written_seconds, 'files': {name: facts(target / name) for name in
              ('0.h5', 'file_list.pkl', 'record_digests.jsonl')}}
    result['verified_wall_seconds'] = time.monotonic() - start
    result['raw_to_lzf_ratio'] = raw_bytes / result['files']['0.h5']['bytes']
    put(target / 'pack_receipt.json', result)
    return result
