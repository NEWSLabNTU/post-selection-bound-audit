"""Recreate only the third AutoBot S0 CSV from authenticated buffers."""

import ast
import csv
import hashlib
import io
from contextlib import contextmanager
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from autobot_p12 import S0_COLUMNS, _json, _shard_name, need


def symbols(root, name, sha, functions=(), constants=(), **environment):
    raw = (root / name).read_bytes()
    need(hashlib.sha256(raw).hexdigest() == sha, 's0_writer_source_digest')
    tree = ast.parse(raw, filename=name)
    included = {}
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name in functions:
            included[node.name] = node
        elif isinstance(node, ast.Assign) and len(node.targets) == 1 \
                and isinstance(node.targets[0], ast.Name) and node.targets[0].id in constants:
            included[node.targets[0].id] = node
    need(set(included) == set(functions) | set(constants), 's0_writer_source_symbols')
    module = ast.Module(body=list(included.values()), type_ignores=[])
    exec(compile(module, name, 'exec'), environment)
    return environment


def native_type(root):
    name = 'cl240_core.py'
    raw = (root / name).read_bytes()
    need(hashlib.sha256(raw).hexdigest() ==
         '00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40', 's0_writer_source_digest')
    for node in ast.parse(raw, filename=name).body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Tuple):
            names = tuple(n.id if isinstance(n, ast.Name) else None for n in node.targets[0].elts)
            if names == ('A_S0', 'A_DEL', 'A_REP'):
                return ast.literal_eval(node.value)[0]
    raise ValueError('s0_writer_native_symbol')


def bind_s0_writer(root):
    """Use only the named functions and literals from the frozen source; never import the old entry."""
    root = Path(root)
    core = symbols(root, 'cl244_core.py', '97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c',
                   functions=('s0_summary',), constants=('SCORE', 'FRAMES_123'), np=np)
    features = symbols(root, 'features.py', '3f5a04e2c8c6d16cb525d99a9da9b64a596d2dc4186195397d11decfde4346e3',
                       functions=('ledger_summary',), constants=('S0_NAMES',), s0_summary=core['s0_summary'])
    need(features['S0_NAMES'] == tuple(name for name, unit in S0_COLUMNS), 's0_writer_columns')
    target = object()

    def csv_bytes(axis, summaries):
        with io.StringIO(newline='') as text:
            @contextmanager
            def in_memory(path, mode, *, newline, encoding):
                need(path is target and mode == 'x' and newline == '' and encoding == 'utf-8',
                     's0_writer_output_binding')
                yield text

            # Invoke a fresh copy of the writer with this buffer as its sole output capability.
            write = type(adapter['write_csv'])(adapter['write_csv'].__code__,
                                               {'open': in_memory, 'csv': csv})
            write(target, ('scenario_id', *features['S0_NAMES']),
                  ((window, *row) for window, row in zip(axis, np.stack(summaries))))
            return text.getvalue().encode('utf-8')

    adapter = symbols(root, 'adapters.py', '3e3383f56c7bec8f6c9d7f9d8b02c2e69d5b063ec130808bd0b1107dc1b5e481',
                      functions=('s0_index', 'write_csv'), np=np, C=SimpleNamespace(A_S0=native_type(root)))
    return SimpleNamespace(index=adapter['s0_index'], summary=features['ledger_summary'], serialize=csv_bytes)


class RebuiltS0:
    def __init__(self, axis, indices, expected_sha, writer):
        self.axis = axis
        self.indices = indices
        self.expected = expected_sha
        self.writer = writer
        self.names = None
        self.summaries = []
        self.delivered = False

    def bind_index(self, raw):
        need(self.names is None, 's0_index_repeated')
        rows = _json(raw)
        need(tuple((r['scenario_id'], r['superset_index']) for r in rows) == tuple(zip(self.axis, self.indices)),
             's0_full_order')
        self.names = tuple(_shard_name(r['file']) for r in rows)
        need(len(set(self.names)) == len(self.axis), 's0_unique_shards')

    def shard(self, name, raw):
        at = len(self.summaries)
        need(self.names is not None and at < len(self.names) and name == self.names[at], 's0_shard_order')
        with np.load(io.BytesIO(raw), allow_pickle=False) as shard:
            arrays = {key: shard[key] for key in ('traj', 'probs', 'a_type', 'full_s0')}
        i = self.writer.index(arrays)
        traj, probs, native = arrays['traj'][i], arrays['probs'][i], arrays['full_s0']
        need(traj.shape == (6, 30, 2) and probs.shape == (6,) and native.shape == (6, 60, 5)
             and traj.dtype.kind == probs.dtype.kind == 'f' and traj.dtype == native.dtype
             and np.isfinite(traj).all() and np.isfinite(probs).all()
             and traj.tobytes() == native[:, :30, :2].tobytes(), 's0_native_layout')
        row = self.writer.summary(arrays, i)
        need(row.shape == (15,) and row.dtype == np.float64 and np.isfinite(row).all(), 's0_writer_layout')
        self.summaries.append(row)

    def verified_csv(self):
        need(not self.delivered and self.names is not None and len(self.summaries) == len(self.axis),
             's0_full_coverage')
        self.delivered = True
        raw = self.writer.serialize(self.axis, self.summaries)
        need(hashlib.sha256(raw).hexdigest() == self.expected, 's0_full_digest')
        self.summaries.clear()
        return raw
