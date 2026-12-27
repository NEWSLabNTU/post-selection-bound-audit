"""CL173 shared constants and helpers (label converter: scoring output -> system slice -> frozen label table)."""
import hashlib
import io
import json
import os

import numpy as np

from .contract import K
SYSTEMS = (20261006, 20261007, 20261008)
METRICS = ('top1', 'pw', 'min6')
ARRAYS = ('D', 'Gdel', 'JS0', 'switch')
A_S0, A_DEL, A_REP = 0, 1, 2

SLICE_FORMAT = 'cl173-label-slice-v1'
TABLE_FORMAT = 'cl162-label-table-v1'                      # frozen cl162/labels.py FORMAT
SYNTHETIC_MARKER = 'CL162-SYNTHETIC-LABELS-NOT-DERIVED-FROM-ANY-LEDGER'   # frozen cl162/labels.py
REAL_MARKER = 'CL173-REAL-DEV-LABELS-FROM-SCORING-OUTPUTS'  # must equal v1.1 cl162/labels.py REAL_MARKER
STORE_FORMAT = 'cl169_wayformer_policy31_v1'
BINDING_FILES = ('index_oi.npy', 'eval_windows.csv', 'windows_index.csv', 'x_oi.npy', 'x_o.npy')  # frozen labels.py


class ConvertError(RuntimeError):
    """Any inconsistency: the conversion stops and writes nothing usable."""


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 22), b''):
            h.update(chunk)
    return h.hexdigest()


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def npy_bytes(arr):
    """Exactly the bytes np.save writes for arr (used to bind slice arrays to sub-arrays of an assembled table)."""
    b = io.BytesIO()
    np.save(b, np.ascontiguousarray(arr), allow_pickle=False)
    return b.getvalue()


def feature_binding(feat_dir):
    """Same mapping as frozen cl162.labels.feature_binding (file name -> MANIFEST SHA)."""
    with open(os.path.join(feat_dir, 'MANIFEST.json'), encoding='utf-8') as f:
        man = json.load(f)
    return {name: man[name]['sha256'] for name in BINDING_FILES}


def dump_json(path, obj):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(obj, f, indent=1, sort_keys=True, allow_nan=False)


def is_sha(s):
    return isinstance(s, str) and len(s) == 64 and all(c in '0123456789abcdef' for c in s)
