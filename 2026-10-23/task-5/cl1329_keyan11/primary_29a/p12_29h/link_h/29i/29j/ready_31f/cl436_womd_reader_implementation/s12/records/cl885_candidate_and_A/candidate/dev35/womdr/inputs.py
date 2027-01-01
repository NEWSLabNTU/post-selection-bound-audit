"""Label-free inputs, bound by digest from a run configuration (spec "Input files and identities"; W:38-41).

The production entry and the stand-in use the same loaders; only the configuration (paths and digests) differs.
Nothing here opens an evaluation label, annotation or converted source.
"""
import csv
import io
import json
import os

import numpy as np

from .common import Stop, check_sha, sha256_bytes, sha256_file

LEDGER_FIELDS = ('traj', 'probs', 'top1', 'a_type', 'o_slot', 'i_index')
# receipt binders (rows 001-004, noise gates, row 269) live in receipts.py


def read_jsonl(path):
    with open(path, encoding='utf-8') as f:
        return [json.loads(line) for line in f if line.strip()]


def read_csv_rows(path):
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def verified_buffer(path, expected, label):
    with open(path, 'rb') as f:
        raw = f.read()
    if sha256_bytes(raw) != expected:
        raise Stop('input_digest', label)
    return raw


def confined(root, rel):
    p = os.path.realpath(os.path.join(root, rel))
    if not p.startswith(os.path.realpath(root) + os.sep):
        raise Stop('path_confinement', rel)
    return p


class Cache:
    def __init__(self, spec):
        self.dir = spec['dir']
        idx = os.path.join(self.dir, 'WINDOWS.jsonl')
        check_sha(idx, spec['index_sha256'], 'cache index')
        rows = read_jsonl(idx)
        self.rows = sorted(rows, key=lambda r: r['superset_index'])
        self.ids = [r['scenario_id'] for r in self.rows]
        self.indices = [int(r['superset_index']) for r in self.rows]
        if len(set(self.ids)) != len(self.ids) or len(set(self.indices)) != len(self.indices):
            raise Stop('cache_identity', 'duplicate ID or index')
        if any(r['window_id'] != r['scenario_id'] for r in self.rows):
            raise Stop('cache_identity', 'window_id != scenario_id')
        if len(self.rows) != int(spec['expected_n']):
            raise Stop('cache_identity', 'cached count')
        self.pos = {w: i for i, w in enumerate(self.ids)}

    def load(self, i, arrays=True):
        row = self.rows[i]
        mp = confined(self.dir, row['meta_file'])
        check_sha(mp, row['meta_sha256'], 'cache meta')
        with open(mp, encoding='utf-8') as f:
            meta = json.load(f)
        if not (meta['scenario_id'] == row['scenario_id'] and meta['superset_index'] == row['superset_index']
                and meta.get('future_zero') is True):
            raise Stop('cache_identity', 'meta identity or history-only marker')
        a = None
        if arrays:
            ap = confined(self.dir, row['npz_file'])
            check_sha(ap, row['npz_sha256'], 'cache shard')
            with np.load(ap, allow_pickle=False) as z:
                a = {k: z[k] for k in ('s0_obj_trajs', 's0_obj_trajs_mask')}
        return meta, a


class Ledger:
    """Original (with order controls and full_s0) or N2 ledger; INDEX joined to the cache by ID and stored index."""

    def __init__(self, spec, cache, seed, kind='original', *, native_rebuild=None):
        self.dir, self.kind, self.seed = spec['dir'], kind, seed
        self.native_rebuild = native_rebuild
        index = os.path.join(self.dir, 'INDEX.json')
        if native_rebuild is None:
            check_sha(index, spec['index_sha256'], 'ledger index')
        else:
            raw = verified_buffer(index, spec['index_sha256'], 'ledger index')
            native_rebuild.bind_index(raw)
        check_sha(os.path.join(self.dir, 'HEADER.json'), spec['header_sha256'], 'ledger header')
        if kind == 'original':
            check_sha(os.path.join(self.dir, 'ACTION_IDENTITIES.jsonl'), spec['identities_sha256'], 'action identities')
        if native_rebuild is None:
            with open(index, encoding='utf-8') as f:
                rows = json.load(f)
        else:
            rows = json.loads(raw.decode('utf-8'))
        with open(os.path.join(self.dir, 'HEADER.json'), encoding='utf-8') as f:
            self.header = json.load(f)
        if int(self.header['seed']) != int(seed) or self.header['store'] != 'xy30':
            raise Stop('ledger_provenance', 'header seed/store')
        if self.header['cache_index_sha256'] != spec['cache_index_sha256']:
            raise Stop('ledger_provenance', 'header cache digest')
        self.rows = sorted(rows, key=lambda r: r['superset_index'])
        if [(r['scenario_id'], int(r['superset_index'])) for r in self.rows] != list(zip(cache.ids, cache.indices)):
            raise Stop('ledger_identity', 'ledger and cache index differ')
        self.pos = {r['scenario_id']: i for i, r in enumerate(self.rows)}

    def load(self, scenario_id):
        row = self.rows[self.pos[scenario_id]]
        p = confined(self.dir, row['file'])
        if self.native_rebuild is None:
            check_sha(p, row['sha256'], 'ledger shard')
            source = p
        else:
            raw = verified_buffer(p, row['sha256'], 'ledger shard')
            source = io.BytesIO(raw)
        keys = list(LEDGER_FIELDS)
        if self.kind == 'original':
            keys += ['order_traj', 'order_probs', 'order_top1', 'full_s0']
        with np.load(source, allow_pickle=False) as z:
            names = set(z.files)
            if self.kind == 'n2' and names != set(LEDGER_FIELDS):
                raise Stop('n2_fields', 'N2 ledger must carry exactly the six action fields')
            arrays = {k: z[k] for k in keys}
        for k in LEDGER_FIELDS:
            if not np.isfinite(arrays[k]).all() if arrays[k].dtype.kind == 'f' else False:
                raise Stop('ledger_values', 'non-finite stored prediction')
        if self.kind == 'original':
            s0 = int(np.flatnonzero(arrays['a_type'] == 0)[0])
            full = arrays['full_s0'][:, :30, :2]
            t = arrays['traj'][s0]
            if t.shape != full.shape or t.dtype != full.dtype or t.tobytes() != full.tobytes():
                raise Stop('ledger_native', 'S0 xy30 differs from full_s0')
        if self.native_rebuild is not None:
            self.native_rebuild.shard(row['file'], raw)
        return arrays, int(row['actions'])


def load_table_csv(spec, label):
    path, want = spec
    check_sha(path, want, label)
    return read_csv_rows(path)


class Cl429Tables:
    """CL429 C-train and 12b training tables (A:331-335,478; spec Input row 30). Bound by TABLES_SHA256SUMS.txt.
    Values are loaded into RAM only; this class never prints or serialises a table value."""

    def __init__(self, spec):
        self.dir = spec['dir']
        lst = os.path.join(self.dir, 'TABLES_SHA256SUMS.txt')
        check_sha(lst, spec['list_sha256'], 'CL429 table list')
        self.digests = {}
        with open(lst, encoding='utf-8') as f:
            for line in f:
                if line.strip():
                    h, name = line.split(None, 1)
                    self.digests[name.strip()] = h
        self.upstream_records_sha256 = spec.get('records_sha256')
        if self.upstream_records_sha256 and not any(v == self.upstream_records_sha256 for v in self.digests.values()):
            raise Stop('cl429_binding', 'upstream RECORDS digest not in the table list')

    def _path(self, name):
        if name not in self.digests:
            raise Stop('cl429_binding', 'table not listed')
        p = os.path.join(self.dir, name)
        check_sha(p, self.digests[name], 'CL429 table')
        return p

    def c_train(self, seed):
        """Return (cuts (9,), median (10,30,2), layer_counts (10,)) for the seed (CorrectionTable layout, TableAPI)."""
        with np.load(self._path('C_TRAIN_%d.npz' % seed), allow_pickle=False) as z:
            arrays = {k: z[k] for k in z.files}
        with open(self._path('C_TRAIN_%d_META.json' % seed), encoding='utf-8') as f:
            meta = json.load(f)
        return arrays, meta

    def table_12b(self, seed):
        with open(self._path('TABLE_12B_%d.json' % seed), encoding='utf-8') as f:
            return json.load(f)


def file_digest_map(paths):
    return {os.path.basename(p): sha256_file(p) for p in paths}
