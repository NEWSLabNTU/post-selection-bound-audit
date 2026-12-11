#!/usr/bin/env python3
"""CL104r1 verify: check repacked roots against the originals.  Independent of repack_h5.py (shares no code with it).

Two modes, exactly one per run:
--order-only  reads the roots table, the manifest and the 20 ORIGINAL file_list.pkl (SHA-checked), no H5 at all:
              np.random.seed(20261006), then per root in table order np.random.shuffle(list(file_list.items())) as upstream
              base_dataset.py line 528 does; the keys so produced, root after root, must equal the manifest row by row.
--root ID     one root only, and only that root's files are hashed.  Passing it does NOT check the order: --order-only
              on the same inputs must pass as well.
              * its own manifest rows: exactly 4 fields, the table's artifact_sha256, h5_name 0.h5, h_count rows, and
                the same key set as the original file_list;
              * storage: every top-level key and group member of the original and the new 0.h5 is a hard link; every dataset (original and
                new) is contiguous or compact with no external storage; no original group (root included) tracks link
                or attribute creation order (member order is not compared: the consumer reads by name);
              * the new file_list is read once as bytes, hashed and unpickled from those bytes; the new 0.h5 is hashed
                before and after the check and must not change;
              * original file_list: every value a dict; every h5_path resolves (realpath) to h5_dir/0.h5;
              * new file_list: same keys in the same order; values dicts with the same field names in the same order;
                h5_path absolute and resolving to the new 0.h5; every other field equal (supported types only: str,
                bytes, int, float, bool, unstructured numeric or bool numpy scalars/arrays without dtype metadata;
                floats bitwise);
              * top level: the original and the new 0.h5 each hold exactly the manifest keys of this root;
              * root group attrs, group attrs, dataset attrs: names, HDF5 type and values equal;
              * per dataset: supported type only (fixed numeric or bool, fixed bytes, variable-length bytes/str); HDF5 type,
                dtype, shape, layout, chunks, compression and SHA-256 of the bytes equal; new datasets unchunked, uncompressed;
              * physical order (a locality proxy for large data only): extents [offset, offset + storage_size).  Datasets
                with storage_size >= 2,048 B are large: the largest large end of sample i must be <= the smallest large
                offset of sample i+1; a sample with no large dataset fails.  Datasets with 0 < storage_size < 2,048 B are
                small (HDF5 pools them in a shared block by default): never a failure, only their distance to their own
                sample's large range is reported per root (max, median, P99 in MiB).  storage_size > 0 without an offset
                fails; datasets with storage_size 0 are skipped and counted.
Usage: verify_repack.py ROOTS_TABLE ROOTS_TABLE_SHA256 MANIFEST MANIFEST_SHA256 NEW_BASE (--order-only | --root ROOT_ID)
JSON lines out, the last one the verdict.  Exit 0 only if everything passed.  Only MAX_LISTED problems are listed."""
import argparse
import hashlib
import json
import os
import pickle
import statistics
import struct
import sys

import h5py
import numpy as np

SEED = 20261006
H5_NAME = '0.h5'
ROW_KEYS = ('root_id', 'artifact_sha256', 'h5_name', 'record_key')
MAX_LISTED = 20
LARGE_BYTES = 2048  # HDF5's default small-data block size
MIB = float(1 << 20)


def drift_stats(distances):
    """Max, median and P99 (nearest rank) in MiB of small-data distances to their own sample's large range."""
    if not distances:
        return {'count': 0, 'max_mib': None, 'median_mib': None, 'p99_mib': None}
    d = sorted(distances)
    rank = max(1, -(-99 * len(d) // 100))
    return {'count': len(d), 'max_mib': d[-1] / MIB, 'median_mib': statistics.median(d) / MIB, 'p99_mib': d[rank - 1] / MIB}


class Problems:
    def __init__(self):
        self.count, self.listed = 0, []

    def add(self, msg):
        self.count += 1
        if len(self.listed) < MAX_LISTED:
            self.listed.append(msg)


def file_sha(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as fh:
        for block in iter(lambda: fh.read(1 << 22), b''):
            digest.update(block)
    return digest.hexdigest()


def checked_bytes(path, want, what):
    with open(path, 'rb') as fh:
        data = fh.read()
    if hashlib.sha256(data).hexdigest() != want:
        raise SystemExit('%s %s: SHA-256 differs from %s' % (what, path, want))
    return data


def supported_dtype(dt):
    """Fixed numeric or bool, fixed-length bytes, variable-length bytes/str.  Anything else is not supported."""
    if dt.fields is not None or dt.subdtype is not None or h5py.check_enum_dtype(dt) is not None:
        return False
    if dt.kind in 'biufS':
        return True
    return dt.kind == 'O' and h5py.check_string_dtype(dt) is not None and h5py.check_string_dtype(dt).length is None


def value_bytes(value, dt):
    """Bytes of a value of a supported dtype; variable-length elements are length-prefixed."""
    if dt.kind != 'O':
        return np.ascontiguousarray(np.asarray(value, dtype=dt)).tobytes()
    out = []
    for item in np.asarray(value, dtype=object).ravel():
        b = item if isinstance(item, bytes) else item.encode('utf-8')
        out.append(len(b).to_bytes(8, 'little') + b)
    return b''.join(out)


def compare_attrs(old_obj, new_obj, where, P):
    if sorted(old_obj.attrs) != sorted(new_obj.attrs):
        P.add('%s: attr names differ: %s vs %s' % (where, sorted(old_obj.attrs), sorted(new_obj.attrs)))
        return
    for name in sorted(old_obj.attrs):
        oa, na = (h5py.h5a.open(o.id, name.encode('utf-8')) for o in (old_obj, new_obj))
        if not oa.get_type().equal(na.get_type()):
            P.add('%s attr %s: HDF5 type differs' % (where, name))
            continue
        if not supported_dtype(oa.dtype):
            P.add('%s attr %s: unsupported type %s' % (where, name, oa.dtype))
            continue
        if oa.get_space().get_simple_extent_type() == h5py.h5s.NULL or na.get_space().get_simple_extent_type() == h5py.h5s.NULL:
            if oa.get_space().get_simple_extent_type() != na.get_space().get_simple_extent_type():
                P.add('%s attr %s: dataspace differs' % (where, name))
            continue
        vals = []
        for a in (oa, na):
            buf = np.empty(a.shape, dtype=a.dtype)
            a.read(buf)
            vals.append((a.shape, value_bytes(buf, a.dtype)))
        if vals[0] != vals[1]:
            P.add('%s attr %s: value differs' % (where, name))


def field_problem(a, b):
    """None if equal; floats and numpy values compared bitwise (so an identical NaN is equal)."""
    def supported(x):
        if type(x) in (str, bytes, int, float, bool):
            return True
        return ((isinstance(x, np.generic) or type(x) is np.ndarray) and x.dtype.fields is None
                and x.dtype.kind in 'biuf' and x.dtype.metadata is None)
    if not supported(a) or not supported(b):
        return 'unsupported type %s / %s' % (type(a).__name__, type(b).__name__)
    if type(a) is not type(b):
        return 'type %s vs %s' % (type(a).__name__, type(b).__name__)
    if type(a) is float:
        return None if struct.pack('<d', a) == struct.pack('<d', b) else 'value differs'
    if isinstance(a, (np.generic, np.ndarray)):
        same = a.dtype == b.dtype and np.shape(a) == np.shape(b) and np.ascontiguousarray(a).tobytes() == np.ascontiguousarray(b).tobytes()
        return None if same else 'value differs'
    return None if a == b else 'value differs'


def check_file_lists(old_list, new_list, old_h5, new_h5, P):
    old_real, new_real = os.path.realpath(old_h5), os.path.realpath(new_h5)
    for k, old in old_list.items():
        if old is None or not isinstance(old, dict):
            P.add('original file_list key %s: value is %s' % (k, 'None' if old is None else 'not a dict'))
        elif not isinstance(old.get('h5_path'), str) or os.path.realpath(old['h5_path']) != old_real:
            P.add('original file_list key %s: h5_path %r is not %s' % (k, old.get('h5_path'), old_h5))
    if list(new_list) != list(old_list):
        P.add('new file_list: key order or key set differs from the original (%d vs %d keys)' % (len(new_list), len(old_list)))
    for k, old in old_list.items():
        if k not in new_list:
            P.add('new file_list key %s: missing' % k)
            continue
        new = new_list[k]
        if new is None or not isinstance(new, dict):
            P.add('new file_list key %s: value is %s' % (k, 'None' if new is None else 'not a dict'))
            continue
        if not isinstance(old, dict):
            continue
        if list(new) != list(old):
            P.add('new file_list key %s: fields %s, original %s' % (k, list(new), list(old)))
            continue
        if not isinstance(new.get('h5_path'), str) or os.path.realpath(new['h5_path']) != new_real:
            P.add('new file_list key %s: h5_path %r is not %s' % (k, new.get('h5_path'), new_h5))
        elif not os.path.isabs(new['h5_path']):
            P.add('new file_list key %s: h5_path %r is not absolute' % (k, new['h5_path']))
        for f in old:
            if f != 'h5_path':
                why = field_problem(old[f], new[f])
                if why:
                    P.add('new file_list key %s field %s: %s' % (k, f, why))


def compare_dataset(key, name, od, nd, P):
    if not od.id.get_type().equal(nd.id.get_type()):
        P.add('key %s dataset %s: HDF5 type differs' % (key, name))
        return
    if not supported_dtype(od.dtype):
        P.add('key %s dataset %s: unsupported type %s' % (key, name, od.dtype))
        return
    views = []
    for ds in (od, nd):
        digest = 'empty' if ds.shape is None else hashlib.sha256(value_bytes(ds[()], ds.dtype)).hexdigest()
        views.append({'dtype': str(ds.dtype), 'shape': ds.shape, 'layout': ds.id.get_create_plist().get_layout(),
                      'chunks': ds.chunks, 'compression': ds.compression, 'sha256': digest})
    for field in views[0]:
        if views[0][field] != views[1][field]:
            P.add('key %s dataset %s: %s differs (%r vs %r)' % (key, name, field, views[0][field], views[1][field]))
    if nd.chunks is not None or nd.compression is not None:
        P.add('key %s dataset %s: new dataset is chunked or compressed' % (key, name))
    compare_attrs(od, nd, 'key %s dataset %s' % (key, name), P)


def layout_problem(ds):
    """Only contiguous or compact storage inside the file itself: no virtual, chunked-elsewhere or external storage."""
    plist = ds.id.get_create_plist()
    if plist.get_layout() not in (h5py.h5d.CONTIGUOUS, h5py.h5d.COMPACT):
        return 'layout %d is not contiguous or compact' % plist.get_layout()
    if plist.get_external_count() != 0:
        return 'has %d external storage files' % plist.get_external_count()
    return None


def creation_order_problem(group):
    plist = group.id.get_create_plist()
    if plist.get_link_creation_order() or plist.get_attr_creation_order():
        return 'link or attribute creation order tracking is enabled'
    return None


def check_manifest_rows(root, rows, old_list, P):
    """--root checks its own manifest rows: 4 fields, the table's artifact SHA, 0.h5, h_count rows, the original key set."""
    for n, row in enumerate(rows):
        if set(row) != set(ROW_KEYS):
            P.add('manifest row %d of root %s has fields %s' % (n, root['root_id'], sorted(row)))
        elif row['artifact_sha256'] != root['artifact_sha256'] or row['h5_name'] != H5_NAME:
            P.add('manifest row %d of root %s names %s/%s, roots table has %s/%s' % (
                n, root['root_id'], row['h5_name'], row['artifact_sha256'], H5_NAME, root['artifact_sha256']))
    if len(rows) != root['h_count']:
        P.add('manifest has %d rows for root %s, h_count %d' % (len(rows), root['root_id'], root['h_count']))
    keys = {row.get('record_key') for row in rows}
    if keys != set(old_list):
        P.add('manifest key set of root %s differs from the original file_list (%d only in manifest, %d only in file_list)' % (
            root['root_id'], len(keys - set(old_list)), len(set(old_list) - keys)))


def check_root(root, rows, new_dir, old_list):
    rid, P, zero, drift = root['root_id'], Problems(), 0, []
    keys = [row.get('record_key') for row in rows]
    old_h5 = os.path.join(root['h5_dir'], H5_NAME)
    new_h5, new_fl = os.path.join(new_dir, H5_NAME), os.path.join(new_dir, 'file_list.pkl')
    h5_sha_before = file_sha(new_h5)
    with open(new_fl, 'rb') as fh:
        new_fl_bytes = fh.read()
    new_fl_sha = hashlib.sha256(new_fl_bytes).hexdigest()
    new_list = pickle.loads(new_fl_bytes)
    check_manifest_rows(root, rows, old_list, P)
    check_file_lists(old_list, new_list, old_h5, new_h5, P)

    last_end = None
    with h5py.File(old_h5, 'r') as old_f, h5py.File(new_h5, 'r') as new_f:
        for label, f in (('original', old_f), ('new', new_f)):
            names = set(f.keys())
            if names != set(keys):
                P.add('%s 0.h5 top level: %d objects not in the manifest (e.g. %s), %d manifest keys absent (e.g. %s)' % (
                    label, len(names - set(keys)), sorted(names - set(keys))[:1], len(set(keys) - names), sorted(set(keys) - names)[:1]))
        soft = set()
        for label, f in (('original', old_f), ('new', new_f)):
            for n in sorted(f.keys()):
                link = f.get(n, getlink=True)
                if not isinstance(link, h5py.HardLink):
                    soft.add(n)
                    P.add('%s 0.h5 top-level %s is a %s, not a hard link' % (label, n, type(link).__name__))
        why = creation_order_problem(old_f)
        if why:
            P.add('original file root group: %s' % why)
        compare_attrs(old_f, new_f, 'file root group', P)
        for key in keys:
            if key in soft:
                continue
            if key not in old_f or key not in new_f:
                P.add('key %s: group missing in %s 0.h5' % (key, 'original' if key not in old_f else 'new'))
                continue
            og, ng = old_f[key], new_f[key]
            if not isinstance(og, h5py.Group) or not isinstance(ng, h5py.Group):
                P.add('key %s: not a group' % key)
                continue
            why = creation_order_problem(og)
            if why:
                P.add('original key %s: %s' % (key, why))
            compare_attrs(og, ng, 'key %s' % key, P)
            if set(og.keys()) != set(ng.keys()):
                P.add('key %s: dataset names differ: original %s, new %s' % (key, sorted(og.keys()), sorted(ng.keys())))
            large, small = [], []
            for name in sorted(set(og.keys()) & set(ng.keys())):
                links = [(label, g.get(name, getlink=True)) for label, g in (('original', og), ('new', ng))]
                for label, link in links:
                    if not isinstance(link, h5py.HardLink):
                        P.add('key %s member %s: %s is a %s, not a hard link' % (key, name, label, type(link).__name__))
                if any(not isinstance(link, h5py.HardLink) for _l, link in links):
                    continue
                od, nd = og[name], ng[name]
                if not isinstance(od, h5py.Dataset) or not isinstance(nd, h5py.Dataset):
                    P.add('key %s dataset %s: not a dataset' % (key, name))
                    continue
                bad = [(label, layout_problem(ds)) for label, ds in (('original', od), ('new', nd)) if layout_problem(ds)]
                for label, why in bad:
                    P.add('key %s dataset %s: %s %s' % (key, name, label, why))
                if bad:
                    continue
                compare_dataset(key, name, od, nd, P)
                size = nd.id.get_storage_size()
                if size == 0:
                    zero += 1
                    continue
                off = nd.id.get_offset()
                if off is None:
                    P.add('key %s dataset %s: storage_size %d but no offset' % (key, name, size))
                    continue
                (large if size >= LARGE_BYTES else small).append((off, off + size))
            if not large:
                P.add('key %s: no large dataset (>= %d B) with an offset; physical order cannot be checked' % (key, LARGE_BYTES))
                continue
            lo, hi = min(e[0] for e in large), max(e[1] for e in large)
            if last_end is not None and last_end > lo:
                P.add('physical order: key %s large data starts at %d, before the previous sample ends (%d)' % (key, lo, last_end))
            last_end = hi
            drift.extend(max(0, lo - start, end - hi) for start, end in small)

    h5_sha_after = file_sha(new_h5)
    if h5_sha_after != h5_sha_before:
        P.add('new 0.h5 changed during the check: SHA-256 %s before, %s after' % (h5_sha_before, h5_sha_after))
    return {'root_id': rid, 'samples': len(keys), 'old_h5_sha256': root['artifact_sha256'],
            'old_file_list_sha256': root['file_list_sha256'], 'new_file_list_sha256': new_fl_sha,
            'new_h5_sha256': h5_sha_before, 'zero_storage_datasets': zero, 'small_data_drift': drift_stats(drift),
            'hdf5_version': h5py.version.hdf5_version, 'note': '--root passing does not check the order; --order-only on the same inputs must pass too',
            'passed': P.count == 0, 'problem_count': P.count, 'problems': P.listed}


def load_old_list(r):
    return pickle.loads(checked_bytes(os.path.join(r['h5_dir'], 'file_list.pkl'), r['file_list_sha256'],
                                      'root %s original file_list.pkl' % r['root_id']))


def order_only(table, roots, manifest):
    np.random.seed(SEED)
    replay = []
    for r in roots:
        data_list = list(load_old_list(r).items())
        np.random.shuffle(data_list)
        replay.extend((r['root_id'], r['artifact_sha256'], H5_NAME, k) for k, _v in data_list)
    mismatched, first = 0, []
    for i in range(min(len(replay), len(manifest))):
        if replay[i] != manifest[i]:
            mismatched += 1
            if len(first) < MAX_LISTED:
                first.append(i)
    expected_n = table.get('n', sum(r['h_count'] for r in roots))
    return {'kind': 'order_replay', 'seed': SEED, 'replay_rows': len(replay), 'manifest_rows': len(manifest),
            'expected_rows': expected_n, 'mismatched_rows': mismatched, 'first_mismatches': first,
            'passed': len(replay) == len(manifest) == expected_n and not mismatched}


def main(argv=None):
    p = argparse.ArgumentParser()
    for name in ('roots_table', 'roots_table_sha256', 'manifest', 'manifest_sha256', 'new_base'):
        p.add_argument(name)
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument('--order-only', action='store_true')
    mode.add_argument('--root')
    a = p.parse_args(argv)
    table = json.loads(checked_bytes(a.roots_table, a.roots_table_sha256, 'roots table').decode('utf-8'))
    roots = table['roots']
    rows = [json.loads(line) for line in checked_bytes(a.manifest, a.manifest_sha256, 'manifest').decode('utf-8').splitlines()]
    manifest = [tuple(r.get(k) for k in ROW_KEYS) for r in rows]
    if a.order_only:
        row = order_only(table, roots, manifest)
    else:
        found = [r for r in roots if r['root_id'] == a.root]
        if not found:
            raise SystemExit('unknown root %s' % a.root)
        r = found[0]
        old_h5 = os.path.join(r['h5_dir'], H5_NAME)
        if file_sha(old_h5) != r['artifact_sha256']:
            raise SystemExit('root %s: original %s SHA-256 differs from the roots table' % (r['root_id'], old_h5))
        own_rows = [m for m in rows if m.get('root_id') == r['root_id']]
        row = check_root(r, own_rows, os.path.join(a.new_base, r['root_id']), load_old_list(r))
    print(json.dumps(row, sort_keys=True), flush=True)
    print(json.dumps({'kind': 'verdict', 'mode': 'order-only' if a.order_only else 'root', 'root': a.root, 'passed': row['passed']}), flush=True)
    return 0 if row['passed'] else 1


if __name__ == '__main__':
    sys.exit(main())
