"""CL173 converter, step 2: three system slices -> one label table in the frozen CL162 format.

Writes only when exactly the three slices for 20261006 / 20261007 / 20261008 are given, all of the same kind, each
passing validate_slice (format, marker, binding to this feature table, array file SHAs, shapes, dtypes, finite values,
switch in {-1, 0, 1}, source SHAs present for real slices).  No placeholder for a missing system.

Table header = frozen write_label_table() keys (format, synthetic, marker, systems, metrics, binding, arrays) plus
  'slices': per system {system, header_sha256, arrays {name: SHA-256 of the slice .npy}, sources}
  'assembler_sha256'
kind synthetic -> "synthetic": true + the CL162 synthetic marker (readable by frozen v1.0 open_label_table);
kind real      -> "synthetic": false + REAL_MARKER (readable only by v1.1 with the explicit unlock switch).
Because every table array is C-ordered with the system on axis 0, the np.save bytes of table[name][s] equal the
slice file's bytes; v1.1 checks this binding.

Usage: python -B -m cl173.assemble --features F --out O --kind real S_20261006 S_20261007 S_20261008
"""
import argparse
import json
import os
import sys

import numpy as np

from .common import (ARRAYS, METRICS, REAL_MARKER, SLICE_FORMAT, SYNTHETIC_MARKER, SYSTEMS, TABLE_FORMAT,
                     ConvertError, dump_json, feature_binding, is_sha, npy_bytes, sha256_bytes, sha256_file)

SOURCE_KEYS = ('actions_csv', 'windows_csv', 'store')


def feature_sizes(feat_dir):
    man = json.load(open(os.path.join(feat_dir, 'MANIFEST.json'), encoding='utf-8'))
    n_oi = man['index_oi.npy']['shape'][0]
    n_o = man['x_o.npy']['shape'][0]
    with open(os.path.join(feat_dir, 'eval_windows.csv'), encoding='utf-8') as f:
        n_eval = sum(1 for _ in f) - 1
    return n_oi, n_o, n_eval


def validate_slice(path, feat_dir, kind=None, system=None):
    """Load and check one slice; returns (header, header SHA, arrays).  Raises ConvertError on any failure."""
    hp = os.path.join(path, 'HEADER.json')
    if not os.path.isfile(hp):
        raise ConvertError('no HEADER.json in %s' % path)
    h = json.load(open(hp, encoding='utf-8'))
    if h.get('format') != SLICE_FORMAT:
        raise ConvertError('%s: slice format %r' % (path, h.get('format')))
    if kind is not None and h.get('kind') != kind:
        raise ConvertError('%s: kind %r, need %r' % (path, h.get('kind'), kind))
    want_marker = {'real': REAL_MARKER, 'synthetic': SYNTHETIC_MARKER}.get(h.get('kind'))
    if want_marker is None or h.get('marker') != want_marker:
        raise ConvertError('%s: kind / marker' % path)
    if system is not None and h.get('system') != system:
        raise ConvertError('%s: system %r, need %r' % (path, h.get('system'), system))
    if h.get('system') not in SYSTEMS or h.get('system_index') != SYSTEMS.index(h['system']):
        raise ConvertError('%s: system index' % path)
    if h.get('metrics') != list(METRICS):
        raise ConvertError('%s: metrics' % path)
    if h.get('binding') != feature_binding(feat_dir):
        raise ConvertError('%s: bound to a different feature table' % path)
    src = h.get('sources') or {}
    if h['kind'] == 'synthetic' and (src.get('store_header') or {}).get('split') != 'synthetic':
        raise ConvertError('%s: synthetic-marked slice without a synthetic store' % path)
    if h['kind'] == 'real':
        for k in SOURCE_KEYS:
            if not is_sha((src.get(k) or {}).get('sha256')):
                raise ConvertError('%s: source %s SHA missing' % (path, k))
    n_oi, n_o, n_eval = feature_sizes(feat_dir)
    shapes = {'D': ([3, n_oi], 'float64'), 'Gdel': ([3, n_o], 'float64'), 'JS0': ([3, n_eval], 'float64'),
              'switch': ([n_eval], 'int8')}
    arrays = {}
    for name in ARRAYS:
        p = os.path.join(path, name + '.npy')
        spec = h['arrays'][name]
        if sha256_file(p) != spec['sha256']:
            raise ConvertError('%s: %s.npy SHA differs from the header' % (path, name))
        a = np.load(p, allow_pickle=False)
        if [list(a.shape), str(a.dtype)] != [shapes[name][0], shapes[name][1]] or \
                [spec['shape'], spec['dtype']] != [shapes[name][0], shapes[name][1]]:
            raise ConvertError('%s: %s shape / dtype' % (path, name))
        arrays[name] = a
    if not all(np.isfinite(arrays[n]).all() for n in ('D', 'Gdel', 'JS0')):
        raise ConvertError('%s: non-finite value' % path)
    if not np.isin(arrays['switch'], (-1, 0, 1)).all():
        raise ConvertError('%s: switch outside {-1, 0, 1}' % path)
    return h, sha256_file(hp), arrays


def assemble(slice_dirs, feat_dir, out, kind):
    if kind not in ('real', 'synthetic'):
        raise ConvertError('kind')
    if len(slice_dirs) != 3:
        raise ConvertError('need exactly three slices (20261006, 20261007, 20261008), got %d' % len(slice_dirs))
    loaded = [validate_slice(p, feat_dir, kind=kind, system=SYSTEMS[s]) for s, p in enumerate(slice_dirs)]
    for k in SOURCE_KEYS:
        shas = [((h.get('sources') or {}).get(k) or {}).get('sha256') for h, _, _ in loaded]
        if len(set(shas)) != len(shas):
            raise ConvertError('two slices share the same %s source (SHA %s)' % (k, shas))
    table = {}
    for name in ARRAYS:
        table[name] = np.ascontiguousarray(np.stack([arr[name] for _, _, arr in loaded]))
    for s, (h, _, arr) in enumerate(loaded):
        for name in ARRAYS:
            if sha256_bytes(npy_bytes(table[name][s])) != h['arrays'][name]['sha256']:
                raise ConvertError('stacking changed the bytes of system %d %s' % (s, name))
    os.makedirs(out, exist_ok=False)
    header = {'format': TABLE_FORMAT, 'systems': list(SYSTEMS), 'metrics': list(METRICS),
              'binding': feature_binding(feat_dir), 'arrays': {},
              'slices': [{'system': h['system'], 'header_sha256': hsha,
                          'arrays': {n: h['arrays'][n]['sha256'] for n in ARRAYS}, 'sources': h.get('sources', {})}
                         for h, hsha, _ in loaded],
              'assembler_sha256': sha256_file(os.path.abspath(__file__))}
    if kind == 'synthetic':
        header.update(synthetic=True, synthetic_marker=SYNTHETIC_MARKER)
    else:
        header.update(synthetic=False, real_marker=REAL_MARKER)
    for name in ARRAYS:
        p = os.path.join(out, name + '.npy')
        np.save(p, table[name], allow_pickle=False)
        header['arrays'][name] = {'sha256': sha256_file(p), 'shape': list(table[name].shape),
                                  'dtype': str(table[name].dtype)}
    dump_json(os.path.join(out, 'HEADER.json'), header)
    return header


def main(argv=None):
    ap = argparse.ArgumentParser(description='CL173: three system slices -> frozen-format label table')
    ap.add_argument('--features', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--kind', required=True, choices=('real', 'synthetic'))
    ap.add_argument('slices', nargs='*', help='slice directories in system order 20261006 20261007 20261008')
    a = ap.parse_args(argv)
    h = assemble(a.slices, a.features, a.out, a.kind)
    print(json.dumps({'table_header_sha256': sha256_file(os.path.join(a.out, 'HEADER.json')),
                      'arrays': {k: v['sha256'] for k, v in h['arrays'].items()}}, sort_keys=True))
    return 0


if __name__ == '__main__':
    sys.exit(main())
