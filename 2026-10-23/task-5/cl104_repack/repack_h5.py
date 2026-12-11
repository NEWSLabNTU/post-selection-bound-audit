#!/usr/bin/env python3
"""CL104 repack: rewrite each frozen root's 0.h5 with its groups in training order.

The order is read, never computed: the sample_manifest.jsonl the formal run formal-s20261006-main wrote (one canonical row
per dataset index: root_id, artifact_sha256, h5_name, record_key).  For every root the groups are copied in the order its
rows appear there.  Group names, dataset names, dtypes, shapes, bytes, layout and attrs come over unchanged (h5py
Group.copy, which is H5Ocopy); the file root group attrs are copied with their exact HDF5 type.  file_list.pkl keeps
its keys and key order; only h5_path changes.

Reads only the original files; writes only <out_base>/<root_id>/ (must not exist; out_base absolute; root_id a member of
the roots table and a single safe path component; the output's realpath directly under out_base); the new 0.h5 is
created exclusively ('w-'); fsyncs what it writes and the parent of each new root directory; deletes nothing.
Before anything is written, the source profile is checked for the whole root (profile_root; ProfileStop, nothing created):
top-level links hard; groups and datasets without attrs; members hard links to white-listed datasets that are contiguous
or compact with no external storage; no shared objects; variable-length string elements <= 4 KiB; root group attrs of
non-variable-length types only, their storage <= 64 KiB in total.  The bounds below are upper bounds only inside this
profile; the metadata written when the file is closed and the file system's rounding are not bounded here: the pilot
measures them (u_before_close, u_after_close, final_used_bytes).
--max-allocated-bytes N, checked BEFORE each write: U = per entry max(st_blocks x 512, st_size rounded up to 4 KiB) plus
the directory itself, measured after dst.flush().  Start: C + 1 MiB <= N before the directory is made.  Root attrs:
U + (attr storage + 64 B per variable-length element + 64 KiB) + C <= N; each group: U + (storage + variable-length
element bytes + 64 B per variable-length element + 4 KiB per dataset + 64 KiB) + C <= N, with C = 64 MiB + P + 8 KiB
and P the length of the new file_list pickle, built in memory first;
file_list: U + P + 8 KiB <= N.  Otherwise OverrunStop before that write.  At the end, final occupancy > N gives
final_over_limit=true in the printed row and OverrunStop (files kept).
Usage: repack_h5.py ROOTS_TABLE ROOTS_TABLE_SHA256 MANIFEST MANIFEST_SHA256 OUT_BASE [--root ROOT_ID ...] [--max-allocated-bytes N]
Prints one JSON line per root and a final summary line.  Any problem raises."""
import argparse
import hashlib
import json
import os
import pickle
import sys
import time

import h5py
import numpy as np

H5_NAME = '0.h5'
ROW_KEYS = ('root_id', 'artifact_sha256', 'h5_name', 'record_key')
FOUR_KIB, EIGHT_KIB, SIXTY_FOUR_KIB, ONE_MIB = 4096, 8192, 65536, 1 << 20
VLEN_HEAP_OVERHEAD = 64  # bytes per variable-length element in the global heap
CLOSE_METADATA_RESERVE = 64 << 20  # metadata written when the new 0.h5 is closed


class RepackError(RuntimeError):
    pass


class OverrunStop(RepackError):
    def __init__(self, msg, result=None):
        super().__init__(msg)
        self.result = result


class ProfileStop(RepackError):
    pass


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as fh:
        for block in iter(lambda: fh.read(1 << 22), b''):
            digest.update(block)
    return digest.hexdigest()


def read_checked(path, want, what):
    with open(path, 'rb') as fh:
        data = fh.read()
    got = hashlib.sha256(data).hexdigest()
    if got != want:
        raise RepackError('%s %s: SHA-256 %s, expected %s' % (what, path, got, want))
    return data


def load_roots(data):
    roots = json.loads(data.decode('utf-8'))['roots']
    for r in roots:
        for k in ('root_id', 'h5_dir', 'artifact_sha256', 'file_list_sha256', 'h_count'):
            if k not in r:
                raise RepackError('roots table row %r has no %s' % (r.get('root_id'), k))
    return roots


def manifest_order(data, roots):
    """root_id -> its record keys in manifest order.  A row that cannot locate a group stops the run."""
    by_id = {r['root_id']: r for r in roots}
    order = {r['root_id']: [] for r in roots}
    seen = set()
    for n, line in enumerate(data.decode('utf-8').splitlines(), 1):
        row = json.loads(line)
        if set(row) != set(ROW_KEYS):
            raise RepackError('manifest line %d has fields %s, need %s' % (n, sorted(row), list(ROW_KEYS)))
        root = by_id.get(row['root_id'])
        if root is None:
            raise RepackError('manifest line %d: root %s is not in the roots table' % (n, row['root_id']))
        if row['artifact_sha256'] != root['artifact_sha256'] or row['h5_name'] != H5_NAME:
            raise RepackError('manifest line %d: root %s names %s/%s, table has %s/%s' % (
                n, row['root_id'], row['h5_name'], row['artifact_sha256'], H5_NAME, root['artifact_sha256']))
        ident = (row['root_id'], row['record_key'])
        if ident in seen:
            raise RepackError('manifest line %d: root %s key %s repeats' % (n, row['root_id'], row['record_key']))
        seen.add(ident)
        order[row['root_id']].append(row['record_key'])
    for r in roots:
        if len(order[r['root_id']]) != r['h_count']:
            raise RepackError('root %s: manifest has %d rows, h_count %d' % (r['root_id'], len(order[r['root_id']]), r['h_count']))
    return order


def fsync_path(path):
    fd = os.open(path, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def used_bytes(out_dir):
    """U: per entry max(st_blocks x 512, st_size rounded up to 4 KiB), plus the directory's own st_blocks x 512."""
    total = os.lstat(out_dir).st_blocks * 512
    for name in os.listdir(out_dir):
        st = os.lstat(os.path.join(out_dir, name))
        total += max(st.st_blocks * 512, -(-st.st_size // FOUR_KIB) * FOUR_KIB)
    return total


class Gate:
    """Checks before each write that U + the write's upper bound + reserve stays within the limit (None: no checks)."""

    def __init__(self, rid, out_dir, limit, reserve):
        self.rid, self.out_dir, self.limit, self.reserve = rid, out_dir, limit, reserve
        self.max_used, self.max_total, self.checks = None, None, 0

    def check(self, bound, where):
        if self.limit is None:
            return
        used = used_bytes(self.out_dir)
        total = used + bound + self.reserve
        self.checks += 1
        self.max_used = used if self.max_used is None else max(self.max_used, used)
        self.max_total = total if self.max_total is None else max(self.max_total, total)
        if total > self.limit:
            raise OverrunStop('root %s: before %s, U %d + bound %d + reserve %d = %d B > limit %d B; nothing more written' % (
                self.rid, where, used, bound, self.reserve, total, self.limit))


def supported_dtype(dt):
    """Fixed numeric or bool, fixed-length bytes, variable-length bytes/str (same white list as verify_repack)."""
    if dt.fields is not None or dt.subdtype is not None or h5py.check_enum_dtype(dt) is not None:
        return False
    if dt.kind in 'biufS':
        return True
    return dt.kind == 'O' and h5py.check_string_dtype(dt) is not None and h5py.check_string_dtype(dt).length is None


def profile_root(src, keys, rid):
    """Source profile check, before anything is written; returns each group's write bound.

    Top-level links hard; each manifest key a group without attrs; every member a hard link to a dataset without attrs, of
    a white-listed type, contiguous or compact, no external storage; no object (group or dataset) reachable twice;
    variable-length string elements <= 4 KiB; root group attrs not variable-length, their storage <= 64 KiB in total.
    Bound per group = storage + variable-length element bytes + 64 B per variable-length element + 4 KiB per dataset
    + 64 KiB."""
    where = 'root %s: source profile' % rid
    for name in src.keys():
        if not isinstance(src.get(name, getlink=True), h5py.HardLink):
            raise ProfileStop('%s: top-level %s is a %s, not a hard link' % (where, name, type(src.get(name, getlink=True)).__name__))
    attr_storage = 0
    for name in src.attrs:
        aid = h5py.h5a.open(src.id, name.encode('utf-8'))
        dt = aid.dtype
        if dt.kind == 'O':
            raise ProfileStop('%s: root group attr %s is variable-length (%s)' % (where, name, dt))
        if (dt.kind not in 'biufS' or dt.fields is not None or dt.subdtype is not None
                or h5py.check_enum_dtype(dt) is not None):  # kind 'V' (compound, void) and anything else
            raise ProfileStop('%s: root group attr %s has dtype %s: only unstructured numeric, bool or fixed-length bytes' % (
                where, name, dt))
        attr_storage += aid.get_storage_size()
    if attr_storage > SIXTY_FOUR_KIB:
        raise ProfileStop('%s: root group attrs take %d B (> 64 KiB)' % (where, attr_storage))
    seen, bounds = {}, {}
    for key in keys:
        if key not in src or not isinstance(src[key], h5py.Group):
            raise ProfileStop('%s: key %s is not a group' % (where, key))
        group = src[key]
        if len(group.attrs):
            raise ProfileStop('%s: group %s has attrs %s' % (where, key, sorted(group.attrs)))
        objects = [(key, group)]
        total = count = 0
        for name in group:
            if not isinstance(group.get(name, getlink=True), h5py.HardLink):
                raise ProfileStop('%s: key %s member %s is not a hard link' % (where, key, name))
            ds = group[name]
            if not isinstance(ds, h5py.Dataset):
                raise ProfileStop('%s: key %s member %s is not a dataset' % (where, key, name))
            if len(ds.attrs):
                raise ProfileStop('%s: key %s dataset %s has attrs %s' % (where, key, name, sorted(ds.attrs)))
            if not supported_dtype(ds.dtype):
                raise ProfileStop('%s: key %s dataset %s has unsupported type %s' % (where, key, name, ds.dtype))
            plist = ds.id.get_create_plist()  # same rule as verify_repack.layout_problem
            if plist.get_layout() not in (h5py.h5d.CONTIGUOUS, h5py.h5d.COMPACT):
                raise ProfileStop('%s: key %s dataset %s has layout %d, not contiguous or compact' % (where, key, name, plist.get_layout()))
            if plist.get_external_count() != 0:
                raise ProfileStop('%s: key %s dataset %s has %d external storage files' % (where, key, name, plist.get_external_count()))
            objects.append(('%s/%s' % (key, name), ds))
            total += ds.id.get_storage_size()
            count += 1
            if ds.dtype.kind == 'O' and ds.shape is not None:
                for item in np.asarray(ds[()], dtype=object).ravel():
                    size = len(item if isinstance(item, bytes) else item.encode('utf-8'))
                    if size > FOUR_KIB:
                        raise ProfileStop('%s: key %s dataset %s has a %d B variable-length element (> 4 KiB)' % (where, key, name, size))
                    total += size + VLEN_HEAP_OVERHEAD
        for path, obj in objects:
            ident = hash(obj.id)  # h5py: file number + object address
            if ident in seen:
                raise ProfileStop('%s: %s is the same object as %s' % (where, path, seen[ident]))
            seen[ident] = path
        bounds[key] = total + FOUR_KIB * count + SIXTY_FOUR_KIB
    return bounds


def attrs_bound(obj):
    total = SIXTY_FOUR_KIB
    for n in obj.attrs:
        aid = h5py.h5a.open(obj.id, n.encode('utf-8'))
        total += aid.get_storage_size()
        if aid.dtype.kind == 'O':  # refused by profile_root for the root group; kept for the stated bound
            total += VLEN_HEAP_OVERHEAD * int(np.prod(aid.shape or ()))
    return total


def safe_out_dir(rid, out_base, table_ids):
    """root_id must be in the SHA-checked roots table and a single safe path component; the output must stay under out_base."""
    if not os.path.isabs(out_base):
        raise RepackError('out_base %s is not an absolute path' % out_base)
    if rid not in table_ids:
        raise RepackError('root %r is not in the roots table' % (rid,))
    if not rid or '/' in rid or '\\' in rid or rid in ('.', '..') or os.path.isabs(rid):
        raise RepackError('root %r is not a single safe path component' % (rid,))
    out_dir = os.path.join(out_base, rid)
    base_real, out_real = os.path.realpath(out_base), os.path.realpath(out_dir)
    if os.path.dirname(out_real) != base_real:
        raise RepackError('root %s: output %s resolves to %s, not directly under %s' % (rid, out_dir, out_real, base_real))
    return out_dir


def copy_root_attrs(src, dst):
    """File root group attrs with their exact HDF5 type and dataspace, raw values read and written as stored."""
    for name in src.attrs:
        aid = h5py.h5a.open(src.id, name.encode('utf-8'))
        new = h5py.h5a.create(dst.id, name.encode('utf-8'), aid.get_type(), aid.get_space())
        if aid.get_space().get_simple_extent_type() != h5py.h5s.NULL:
            buf = np.empty(aid.shape, dtype=aid.dtype)
            aid.read(buf)
            new.write(buf)


def repack_root(root, keys, out_base, limit, table_ids):
    rid = root['root_id']
    out_dir = safe_out_dir(rid, out_base, table_ids)
    src_h5 = os.path.join(root['h5_dir'], H5_NAME)
    src_fl = os.path.join(root['h5_dir'], 'file_list.pkl')
    t0 = time.time()
    if sha256_file(src_h5) != root['artifact_sha256']:
        raise RepackError('root %s: %s SHA-256 differs from the roots table' % (rid, src_h5))
    t_hash = time.time() - t0
    file_list = pickle.loads(read_checked(src_fl, root['file_list_sha256'], 'root %s file_list.pkl' % rid))
    if set(file_list) != set(keys):
        raise RepackError('root %s: file_list.pkl keys and manifest keys differ (%d only in file_list, %d only in manifest)' % (
            rid, len(set(file_list) - set(keys)), len(set(keys) - set(file_list))))

    with h5py.File(src_h5, 'r') as src:
        bounds = profile_root(src, keys, rid)

    new_h5 = os.path.join(out_dir, H5_NAME)
    pickled = pickle.dumps({k: dict(v, h5_path=new_h5) for k, v in file_list.items()})  # P, built before any write
    gate = Gate(rid, out_dir, limit, CLOSE_METADATA_RESERVE + len(pickled) + EIGHT_KIB)
    if limit is not None and gate.reserve + ONE_MIB > limit:
        raise OverrunStop('root %s: C %d B + 1 MiB > limit %d B; nothing created' % (rid, gate.reserve, limit))

    os.mkdir(out_dir)  # raises FileExistsError if it exists
    fsync_path(os.path.dirname(out_dir))
    t1 = time.time()
    with h5py.File(src_h5, 'r') as src, h5py.File(new_h5, 'w-') as dst:
        if limit is not None:
            dst.flush()
        gate.check(attrs_bound(src), 'the root attrs')
        copy_root_attrs(src, dst)
        for key in keys:
            if key not in src:
                raise RepackError('root %s: key %s is not a group in %s' % (rid, key, src_h5))
            if limit is not None:
                dst.flush()
            gate.check(bounds[key], 'group %s' % key)
            src.copy(src[key], dst, name=key)
        if limit is not None:  # same convention as the gate: flush only when a limit is set
            dst.flush()
        u_before_close = used_bytes(out_dir)
    fsync_path(new_h5)
    t_copy = time.time() - t1
    u_after_close = used_bytes(out_dir)

    def make_row(final_used, new_fl_bytes, stopped_before):
        h5_bytes, src_bytes, mb = os.path.getsize(new_h5), os.path.getsize(src_h5), 1e6
        return {'root_id': rid, 'samples': len(keys), 'src_h5_bytes': src_bytes, 'new_h5_bytes': h5_bytes,
                'final_over_limit': limit is not None and final_used > limit, 'stopped_before': stopped_before,
                'src_h5_sha256': root['artifact_sha256'], 'new_h5_sha256': sha256_file(new_h5),
                'hdf5_version': h5py.version.hdf5_version, 'limit_bytes': limit, 'gate_checks': gate.checks,
                'max_used_bytes': gate.max_used, 'max_check_bytes': gate.max_total, 'final_used_bytes': final_used,
                'u_before_close': u_before_close, 'u_after_close': u_after_close,
                'new_file_list_bytes': new_fl_bytes, 'sha_check_s': round(t_hash, 3),
                'sha_check_read_mb_s': round(src_bytes / mb / t_hash, 2) if t_hash else None,
                'copy_s': round(t_copy, 3), 'copy_write_mb_s': round(h5_bytes / mb / t_copy, 2) if t_copy else None,
                'new_h5': new_h5}

    gate.reserve = 0
    try:
        gate.check(len(pickled) + EIGHT_KIB, 'file_list.pkl')
    except OverrunStop as stop:  # 0.h5 is closed: report what was measured, keep the files
        stop.result = make_row(used_bytes(out_dir), None, 'file_list.pkl')
        print(json.dumps(stop.result, sort_keys=True), flush=True)
        raise
    new_fl = os.path.join(out_dir, 'file_list.pkl')
    with open(new_fl, 'xb') as fh:
        fh.write(pickled)
        fh.flush()
        os.fsync(fh.fileno())
    fsync_path(out_dir)
    final_used = used_bytes(out_dir)

    row = make_row(final_used, os.path.getsize(new_fl), None)
    if row['final_over_limit']:
        print(json.dumps(row, sort_keys=True), flush=True)
        raise OverrunStop('root %s: final occupancy %d B > limit %d B; files kept' % (rid, final_used, limit), result=row)
    return row


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument('roots_table')
    p.add_argument('roots_table_sha256')
    p.add_argument('manifest')
    p.add_argument('manifest_sha256')
    p.add_argument('out_base')
    p.add_argument('--root', action='append', help='only these roots (default: all, in table order)')
    p.add_argument('--max-allocated-bytes', type=int, default=None, help='per new root directory, st_blocks x 512')
    a = p.parse_args(argv)
    if not os.path.isabs(a.out_base):
        raise RepackError('out_base %s is not an absolute path' % a.out_base)
    roots = all_roots = load_roots(read_checked(a.roots_table, a.roots_table_sha256, 'roots table'))
    order = manifest_order(read_checked(a.manifest, a.manifest_sha256, 'manifest'), roots)
    if a.root:
        unknown = set(a.root) - {r['root_id'] for r in roots}
        if unknown:
            raise RepackError('unknown roots %s' % sorted(unknown))
        roots = [r for r in roots if r['root_id'] in a.root]
    if not os.path.isdir(a.out_base):
        raise RepackError('out_base %s is not an existing directory' % a.out_base)
    table_ids = {r['root_id'] for r in all_roots}
    for r in roots:
        out = safe_out_dir(r['root_id'], a.out_base, table_ids)
        if os.path.lexists(out):
            raise RepackError('root %s: output %s already exists' % (r['root_id'], out))
    start, total = time.time(), 0
    for r in roots:
        row = repack_root(r, order[r['root_id']], a.out_base, a.max_allocated_bytes, table_ids)
        total += row['new_h5_bytes']
        print(json.dumps(row, sort_keys=True), flush=True)
    wall = time.time() - start
    print(json.dumps({'kind': 'summary', 'roots': len(roots), 'new_h5_bytes': total, 'wall_s': round(wall, 3)}), flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
