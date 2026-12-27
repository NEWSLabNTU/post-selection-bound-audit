"""Deterministic file identities and exclusive creation for Stage A artifacts."""
import contextlib
import hashlib
import json
import os
from pathlib import Path

import numpy as np


def digest(data):
    return hashlib.sha256(data).hexdigest()


def file_sha(path):
    with open(path, 'rb') as handle:
        value = hashlib.sha256()
        for block in iter(lambda: handle.read(1 << 20), b''):
            value.update(block)
        return value.hexdigest()


def canonical(value):
    return json.dumps(value, ensure_ascii=False, allow_nan=False, sort_keys=True,
                      separators=(',', ':')).encode('utf-8')


def array_sha(values):
    h = hashlib.sha256()
    for key, value in sorted(values.items()):
        value = np.asarray(value)
        if value.dtype.hasobject:
            raise ValueError(f'object array refused: {key}')
        h.update(canonical((key, value.dtype.str, value.shape)) + b'\n')
        h.update(value.tobytes(order='C'))
    return h.hexdigest()


def json_new(path, value):
    with Path(path).open('xb') as handle:
        handle.write(canonical(value) + b'\n')
        handle.flush()
        os.fsync(handle.fileno())


def json_read(path):
    with Path(path).open('rb') as handle:
        return json.load(handle)


def json_verified(path, expected):
    data = Path(path).read_bytes()
    if digest(data) != expected:
        raise ValueError(f'JSON digest differs: {path}')
    return json.loads(data)


@contextlib.contextmanager
def json_rows_new(path):
    with Path(path).open('xb') as handle:
        def write(value):
            handle.write(canonical(value) + b'\n')
        yield write
        handle.flush()
        os.fsync(handle.fileno())


def npz_new(path, arrays):
    with Path(path).open('xb') as handle:
        np.savez(handle, **arrays)
        handle.flush()
        os.fsync(handle.fileno())


def npz_read(path, expected):
    # Decode the same bytes that were checked, even if the path changes concurrently.
    import io
    data = Path(path).read_bytes()
    if digest(data) != expected:
        raise ValueError(f'shard hash differs: {path}')
    with np.load(io.BytesIO(data), allow_pickle=False) as data_file:
        return {name: data_file[name] for name in data_file.files}
