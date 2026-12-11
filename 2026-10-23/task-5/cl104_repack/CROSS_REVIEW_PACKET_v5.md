# Cross-family review packet v5 — targeted check of your v4 findings only

Your v4 review is included at the end. The authors revised the code to address v4 findings 1–6. This is a TARGETED check: for each of your six v4 findings, answer FIXED / PARTLY FIXED / NOT FIXED, with file + line evidence from the code below, and one sentence of reason. Then answer: is there anything left that should block a single, non-overlapping ONE-ROOT pilot (one root, ~24 GB; originals opened read-only)? Report only NEW issues if they are [BLOCKER] for that pilot. Keep the answer short.

Note on finding 1: the authors chose a profile restriction (preflight rejects non-contiguous/compact layout, external storage, variable-length or >64 KiB root attrs, group/dataset attrs, non-hard links, shared objects, vlen elements >4 KiB) plus bound terms (64 B heap overhead per vlen element). Close-time metadata and filesystem rounding are explicitly measured in the pilot rather than bounded; judge whether the code now states and implements this honestly.


---

## File: `repack_h5.py` (SHA-256 5b7dcd5e62551f7613f087ddef081eec0bac7cf08d989084a0da11e1b8c050c9)

```python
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
        if aid.dtype.kind == 'O':
            raise ProfileStop('%s: root group attr %s is variable-length (%s)' % (where, name, aid.dtype))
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

    gate.reserve = 0
    gate.check(len(pickled) + EIGHT_KIB, 'file_list.pkl')
    new_fl = os.path.join(out_dir, 'file_list.pkl')
    with open(new_fl, 'xb') as fh:
        fh.write(pickled)
        fh.flush()
        os.fsync(fh.fileno())
    fsync_path(out_dir)
    final_used = used_bytes(out_dir)

    h5_bytes, src_bytes = os.path.getsize(new_h5), os.path.getsize(src_h5)
    mb = 1e6
    row = {'root_id': rid, 'samples': len(keys), 'src_h5_bytes': src_bytes, 'new_h5_bytes': h5_bytes,
            'final_over_limit': limit is not None and final_used > limit,
            'src_h5_sha256': root['artifact_sha256'], 'new_h5_sha256': sha256_file(new_h5),
            'hdf5_version': h5py.version.hdf5_version, 'limit_bytes': limit, 'gate_checks': gate.checks,
            'max_used_bytes': gate.max_used, 'max_check_bytes': gate.max_total, 'final_used_bytes': final_used,
            'u_before_close': u_before_close, 'u_after_close': u_after_close,
            'new_file_list_bytes': os.path.getsize(new_fl), 'sha_check_s': round(t_hash, 3),
            'sha_check_read_mb_s': round(src_bytes / mb / t_hash, 2) if t_hash else None,
            'copy_s': round(t_copy, 3), 'copy_write_mb_s': round(h5_bytes / mb / t_copy, 2) if t_copy else None,
            'new_h5': new_h5}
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

```


---

## File: `job_repack.py` (SHA-256 2b177d61aa615b8204f2d4a7f1341c7acfd903b0cef6ae249872d869ebf265b8)

```python
#!/usr/bin/env python3
"""CL106r1 repack job: the detached job one start runner launches.  Phase pilot repacks the pilot root and compares the
real read path; phase rest repacks the other roots in roots-table order.  One reservation at a time.

argv: job_repack.py JOB_DIR   (JOB_DIR/job.json is the job payload the start runner wrote)
Writes only: JOB_DIR/{rows.jsonl, terminal.json, order_only.jsonl, order_only.stderr}, <write_domain>/{done,verify,pilot}/...,
and through repack_h5 one <out_base>/<root_id>/ per root.  Deletes nothing, signals nothing, never touches a GPU.

Ledger protocol: REPORT_CL106r1.md section 1 and the reviewer's rulings on it:
* task_id <task_prefix><root_id>-<attempt>; component h5_trainorder_repack; stage autobot_h5.
* socket.setdefaulttimeout(120) in main(): ledger_client.py b048aabe sets no timeout of its own and never resets one
  (checked again at load: the client source must not contain settimeout or setblocking).
* reserve raises or times out: no retry; one status, row by task_id: ACTIVE with the same output_root, bytes, stage
  and component -> take its token; no row -> stopped_reserve_unconfirmed; any other row -> stopped_reserve_mismatch.
* after the reservation, authorize_write(0, R) as the old driver did (cl83_driver_v4_1/serial_driver.py:856-857).
* repack in this process with --max-allocated-bytes R - 256 MiB.  repack_h5 (CL104r2 a099173c) checks before every write
  (U + bound + C <= limit) and raises OverrunStop before the limit is crossed.  OverrunStop or any other error: close every
  HDF5 file, measure; <= R -> hold (terminal held); > R -> stopped_overrun_unbillable, no hold.
* verify --root counts only together with --order-only on the same roots table and manifest (CL104r2 item 13): the job
  runs --order-only in its precheck and records it in every root's progress row and done record.
* commit raises or times out: one status, row by token: COMMITTED -> success; ACTIVE -> stopped_commit_unconfirmed
  (no hold); anything else -> stopped_commit_state_unexpected.
CL106r3 (PROMPT_CL104r4_CL106r3 part B): reconcile writes the identity file before its log row; a second deadline check
right before reserve(); flock on write_domain/repack.process.lock for the process; repack_h5 output kept on failure and
occupancy around closing in every record; a zero-sample read is inconclusive, never an error.
CL106r2 (PROMPT_CL104r3_CL106r2_fix_local.md part B): the reservation identity is written to
<write_domain>/reservations/reservation_<root>.json before anything else and rides on every later terminal; a failure with
no output root makes it empty and holds that; the deadline is checked before every reservation; one exclusive lock per
phase start (<write_domain>/repack.lock.<lock_tag>); pilot validity; done records bind the roots table and manifest SHAs.
Terminal states: stopped_locked, stopped_precheck, deadline_before_<root_id>, stopped_budget_gate, stopped_reservation_busy,
stopped_reserve_unconfirmed, stopped_reserve_mismatch, stopped_reservation_record_failed, held, stopped_hold_unconfirmed,
stopped_zero_output_unsettled, stopped_overrun_unbillable, stopped_commit_unconfirmed, stopped_commit_state_unexpected,
verify_failed, deadline_after_<root_id>, pilot_completed, pilot_inconclusive, completed_verified, error.
COMMITTED only says the space is billed; it does not say the data is accepted."""
import contextlib
import ctypes
import hashlib
import importlib
import io
import json
import os
import socket
import subprocess
import sys
import time

MIB, GIB = 1 << 20, 1 << 30
CLIENT_TIMEOUT_S = 120
CHUNK = 16 << 20


class Stop(Exception):
    """The job ends in this terminal state; detail says why."""

    def __init__(self, state, **detail):
        super().__init__(state)
        self.state, self.detail = state, detail


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha_file(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as fh:
        for block in iter(lambda: fh.read(CHUNK), b''):
            digest.update(block)
    return digest.hexdigest()


def write_new(path, data):
    with open(path, 'xb') as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())


def json_bytes(obj):
    return (json.dumps(obj, sort_keys=True, indent=1, default=repr) + '\n').encode('utf-8')


def tree_state(root):
    """The root itself and every entry below it, st_blocks x 512, as the ledger's _tree_state counts (81af7620 :84-110)."""
    rows, total = [], 0
    for base, dirs, names in os.walk(root):
        dirs.sort()
        for name in [''] + sorted(dirs) + sorted(names) if base == root else sorted(dirs) + sorted(names):
            path = os.path.join(base, name) if name else base
            st = os.lstat(path)
            if os.path.islink(path):
                raise RuntimeError('symlink in %s: %s' % (root, path))
            total += st.st_blocks * 512
            rows.append((os.path.relpath(path, root), st.st_size, st.st_blocks * 512, st.st_mtime_ns))
    return {'allocated_bytes': total, 'entries': len(rows), 'state_sha256': sha_bytes(json.dumps(rows).encode('utf-8'))}


def sha256_manifest(root):
    """Same definition as d_parent.sha256_manifest (1f6d777b :32-40), the commit sha256 of the old driver."""
    digest = hashlib.sha256()
    files = []
    for base, _dirs, names in os.walk(root):
        files += [os.path.join(base, n) for n in names]
    for path in sorted(files, key=lambda p: os.path.relpath(p, root).replace(os.sep, '/')):
        digest.update(os.path.relpath(path, root).replace(os.sep, '/').encode('utf-8') + b'\0')
        with open(path, 'rb') as fh:
            for block in iter(lambda: fh.read(1 << 20), b''):
                digest.update(block)
    return digest.hexdigest()


def reservation_for(orig, percent, fixed):
    """orig + (orig x percent%, rounded up to whole MiB) + fixed."""
    part = -(-orig * percent // 100)
    return orig + -(-part // MIB) * MIB + fixed


def budget_gate(status, stage, reservation, floor):
    u = status['stages'][stage]
    projected = u['committed_bytes'] + u['reserved_bytes'] + u['fixed_overhead_bytes'] + reservation
    disk = status['current_free_bytes'] - status['inflight_unwritten_bytes'] - reservation
    return {'stage': stage, 'cap_bytes': u['cap_bytes'], 'committed_bytes': u['committed_bytes'], 'reserved_bytes': u['reserved_bytes'],
            'fixed_overhead_bytes': u['fixed_overhead_bytes'], 'reservation_bytes': reservation, 'projected_bytes': projected,
            'current_free_bytes': status['current_free_bytes'], 'inflight_unwritten_bytes': status['inflight_unwritten_bytes'],
            'free_after_bytes': disk, 'floor_bytes': floor, 'ok': projected <= u['cap_bytes'] and disk >= floor}


def close_occupancy(row):
    """r3 B4: occupancy before and after closing 0.h5, as repack_h5 reports it (None when it reported nothing)."""
    if not isinstance(row, dict):
        return None
    return {k: row.get(k) for k in ('u_before_close', 'u_after_close', 'final_used_bytes', 'final_over_limit')}


def close_h5():
    """Close every HDF5 file still open in this process; returns how many were open."""
    import h5py
    ids = h5py.h5f.get_obj_ids(h5py.h5f.OBJ_ALL, h5py.h5f.OBJ_FILE)
    for fid in ids:
        h5py.File(fid).close()
    left = h5py.h5f.get_obj_count(h5py.h5f.OBJ_ALL, h5py.h5f.OBJ_FILE)
    if left:
        raise RuntimeError('%d HDF5 files still open after closing' % left)
    return len(ids)


def resident_fraction(path):
    """Share of the file's pages in the page cache, by mincore(2) over a read-only shared mapping (ctypes)."""
    libc = ctypes.CDLL(None, use_errno=True)
    libc.mmap.restype = ctypes.c_void_p
    libc.mmap.argtypes = [ctypes.c_void_p, ctypes.c_size_t, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_long]
    libc.munmap.argtypes = [ctypes.c_void_p, ctypes.c_size_t]
    libc.mincore.argtypes = [ctypes.c_void_p, ctypes.c_size_t, ctypes.POINTER(ctypes.c_ubyte)]
    size = os.path.getsize(path)
    page = os.sysconf('SC_PAGE_SIZE')
    pages = (size + page - 1) // page
    if pages == 0:
        return {'path': path, 'bytes': 0, 'pages': 0, 'resident_pages': 0, 'fraction': 0.0}
    fd = os.open(path, os.O_RDONLY)
    try:
        addr = libc.mmap(None, size, 1, 1, fd, 0)  # PROT_READ, MAP_SHARED
        if addr is None or addr == ctypes.c_void_p(-1).value:
            raise OSError(ctypes.get_errno(), 'mmap %s' % path)
        try:
            vec = (ctypes.c_ubyte * pages)()
            if libc.mincore(addr, size, vec) != 0:
                raise OSError(ctypes.get_errno(), 'mincore %s' % path)
            resident = sum(b & 1 for b in bytes(vec))
        finally:
            libc.munmap(addr, size)
    finally:
        os.close(fd)
    return {'path': path, 'bytes': size, 'pages': pages, 'resident_pages': resident, 'fraction': resident / pages}


def cached_kib():
    try:
        with open('/proc/meminfo', 'rb') as fh:
            text = fh.read().decode('ascii', 'replace')
    except OSError:
        return None
    rows = [line.split() for line in text.splitlines() if line.startswith('Cached:')]
    return int(rows[0][1]) if rows else None


def load_client(led):
    """ledger_client.py from its server directory, unchanged, after its SHA and the no-timeout-reset check."""
    path = os.path.join(led['client_dir'], 'ledger_client.py')
    with open(path, 'rb') as fh:
        data = fh.read()
    if sha_bytes(data) != led['client_sha256']:
        raise RuntimeError('%s: SHA-256 %s, expected %s' % (path, sha_bytes(data), led['client_sha256']))
    for word in ('settimeout', 'setblocking'):
        if word in data.decode('utf-8'):
            raise RuntimeError('%s contains %s: the default timeout could be reset' % (path, word))
    sys.path.insert(0, led['client_dir'])
    module = importlib.import_module('ledger_client')
    if os.path.realpath(module.__file__) != os.path.realpath(path):
        raise RuntimeError('ledger_client imported from %s, not %s' % (module.__file__, path))
    return module.LedgerClient(led['endpoint'])


class Job:
    def __init__(self, cfg, client=None, clock=time.monotonic, sleep=time.sleep):
        self.cfg, self.client, self.clock, self.sleep = cfg, client, clock, sleep
        self.led = cfg['ledger']
        self.jd, self.wd = cfg['job_dir'], cfg['write_domain']
        self.where = {'root': None, 'step': 'start'}
        self.orig, self.t0, self.order_only = {}, clock(), None
        self.current_reservation = None  # r2 B1: the identity every later terminal carries, until the root is done
        self.process_lock = None  # r3 B3: fd holding flock(LOCK_EX) on write_domain/repack.process.lock

    # --- records -------------------------------------------------------------------------------------------------
    def log(self, kind, **row):
        row = dict(row, kind=kind, t_unix=time.time(), elapsed_s=round(self.clock() - self.t0, 3))
        with open(os.path.join(self.jd, 'rows.jsonl'), 'ab') as fh:
            fh.write((json.dumps(row, sort_keys=True, default=repr) + '\n').encode('utf-8'))
            fh.flush()
            os.fsync(fh.fileno())
        return row

    def log_quiet(self, kind, **row):
        """A log row that must not change the outcome when the log cannot be written (failure paths)."""
        try:
            self.log(kind, **row)
        except Exception:
            pass

    def at(self, root, step):
        self.where = {'root': root, 'step': step}

    def done_path(self, rid):
        return os.path.join(self.wd, 'done', rid + '.json')

    def task_id(self, rid):
        return '%s%s-%s' % (self.led['task_prefix'], rid, self.cfg['attempt'])

    def status(self):
        return self.client.status()

    def row_by(self, status, key, value):
        rows = [r for r in status['reservations'] if r.get(key) == value]
        if len(rows) > 1:
            raise Stop('stopped_reserve_mismatch', reason='%d ledger rows with %s %s' % (len(rows), key, value))
        return rows[0] if rows else None

    # --- the run -------------------------------------------------------------------------------------------------
    def run(self):
        try:
            return self._run()
        finally:
            if self.process_lock is not None:  # r3 B3: released with the process; closed here so an in-process caller can go on
                os.close(self.process_lock)
                self.process_lock = None

    def _run(self):
        try:
            roots, todo = self.precheck()
            for n, root in enumerate(todo):
                self.one_root(root)
                if self.cfg['phase'] == 'rest' and n + 1 < len(todo) and self.clock() - self.t0 >= self.cfg['deadline_s']:
                    raise Stop('deadline_after_' + root['root_id'], remaining=[r['root_id'] for r in todo[n + 1:]],
                               deadline_s=self.cfg['deadline_s'])
            detail = {'note': 'COMMITTED is space only; acceptance needs the user-signed freeze equivalence record'}
            if self.cfg['phase'] == 'pilot':
                self.at(self.cfg['pilot_root'], 'pilot_compare')
                result = self.pilot_compare(roots)
                state = 'pilot_completed' if result['valid'] else 'pilot_inconclusive'  # r2 B5(c)
                detail['invalid_reasons'] = result['invalid_reasons']
            else:
                state = 'completed_verified'
            self.end(state, **detail)
            return 0
        except Stop as stop:
            self.end(stop.state, **stop.detail)
            return 0
        except Exception as exc:
            self.end('error', where=self.where, error='%s: %s' % (type(exc).__name__, exc))
            raise

    def end(self, state, **detail):
        record = {'state': state, 'phase': self.cfg['phase'], 'where': self.where, 'detail': detail, 't_unix': time.time(),
                  'elapsed_s': round(self.clock() - self.t0, 3), 'reservation': self.current_reservation}
        write_new(os.path.join(self.jd, 'terminal.json'), json_bytes(record))  # first: a failing log must not cost the terminal
        try:
            self.log('terminal', state=state)
        except Exception:  # the terminal file is already written and fsynced
            pass

    def acquire_process_lock(self):
        """r3 B3: an exclusive flock(LOCK_EX|LOCK_NB) on the shared write_domain/repack.process.lock for the life of the job
        process; held by anyone else -> stopped_locked.  The file is opened, never truncated or removed."""
        import fcntl
        path = os.path.join(self.wd, 'repack.process.lock')
        fd = os.open(path, os.O_RDWR | os.O_CREAT, 0o644)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as exc:
            os.close(fd)
            raise Stop('stopped_locked', lock='repack.process.lock', reason='held by another process: %r' % exc)
        self.process_lock = fd
        return {'process_lock': path, 'pid': os.getpid()}

    def acquire_lock(self):
        """r2 B4: one exclusive lock per phase start, write_domain/repack.lock.<lock_tag>, never removed.  Every other
        phase's lock must name a job that already wrote its terminal file."""
        mine = 'repack.lock.' + self.cfg['lock_tag']
        for name in sorted(os.listdir(self.wd)):
            if not name.startswith('repack.lock') or name == mine:
                continue
            try:
                with open(os.path.join(self.wd, name), 'rb') as fh:
                    other = json.loads(fh.read().decode('utf-8'))
                ended = os.path.isfile(os.path.join(other['job_dir'], 'terminal.json'))
            except (OSError, ValueError, KeyError, TypeError) as exc:
                raise Stop('stopped_locked', lock=name, reason='unreadable lock: %r' % exc)
            if not ended:
                raise Stop('stopped_locked', lock=name, reason='its job has no terminal file', other=other)
        identity = {'lock': mine, 'phase': self.cfg['phase'], 'job_dir': self.jd, 'deploy_dir': self.cfg['deploy_dir'], 'pid': os.getpid(),
                    't_unix': time.time()}
        try:
            fd = os.open(os.path.join(self.wd, mine), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o444)
        except FileExistsError:
            raise Stop('stopped_locked', lock=mine, reason='this lock already exists')
        try:
            os.write(fd, json_bytes(identity))
            os.fsync(fd)
        finally:
            os.close(fd)
        return identity

    # --- 2.1 -----------------------------------------------------------------------------------------------------
    def precheck(self):
        c = self.cfg
        self.at(None, 'precheck')
        for sub in ('done', 'verify', 'pilot', 'reservations'):
            os.makedirs(os.path.join(self.wd, sub), exist_ok=True)
        self.log('process_lock', **self.acquire_process_lock())
        self.log('lock', **self.acquire_lock())  # the per-start lock file stays as the record
        try:
            smi = subprocess.run(c['nvidia_smi'], stdin=subprocess.DEVNULL, capture_output=True, timeout=120)
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise Stop('stopped_precheck', reason='nvidia-smi could not run: %r' % exc)
        self.log('nvidia_smi', returncode=smi.returncode, stdout=smi.stdout.decode('utf-8', 'replace')[-4000:],
                 stderr=smi.stderr.decode('utf-8', 'replace')[-2000:])
        if smi.returncode != 0:
            raise Stop('stopped_precheck', reason='nvidia-smi returned %d' % smi.returncode)
        try:
            if self.client is None:
                self.client = load_client(self.led)
            st = self.status()
        except Exception as exc:
            raise Stop('stopped_precheck', reason='ledger client or status', error='%s: %s' % (type(exc).__name__, exc))
        self.log('ledger_status', stage=st['stages'].get(self.led['stage']), current_free_bytes=st['current_free_bytes'],
                 inflight_unwritten_bytes=st['inflight_unwritten_bytes'],
                 non_terminal=[r for r in st['reservations'] if r['state'] in ('ACTIVE', 'HELD')])
        with open(c['roots_table'], 'rb') as fh:
            table_bytes = fh.read()
        if sha_bytes(table_bytes) != c['roots_table_sha256']:
            raise Stop('stopped_precheck', reason='roots table SHA %s' % sha_bytes(table_bytes))
        roots = json.loads(table_bytes.decode('utf-8'))['roots']
        got = sha_file(c['manifest'])
        if got != c['manifest_sha256']:
            raise Stop('stopped_precheck', reason='manifest SHA %s, expected %s' % (got, c['manifest_sha256']))
        for r in roots:
            self.at(r['root_id'], 'precheck_original')
            h5, fl = os.path.join(r['h5_dir'], '0.h5'), os.path.join(r['h5_dir'], 'file_list.pkl')
            row = {'root_id': r['root_id'], 'h5_allocated': os.stat(h5).st_blocks * 512, 'file_list_allocated': os.stat(fl).st_blocks * 512,
                   'h5_bytes': os.path.getsize(h5)}
            row.update(h5_sha_equal=sha_file(h5) == r['artifact_sha256'], file_list_sha_equal=sha_file(fl) == r['file_list_sha256'])
            self.log('original', **row)
            if not (row['h5_sha_equal'] and row['file_list_sha_equal']):
                raise Stop('stopped_precheck', reason='root %s: original SHA differs from the roots table' % r['root_id'])
            self.orig[r['root_id']] = row['h5_allocated'] + row['file_list_allocated']
        self.at(None, 'verify_order_only')
        rc, out = self.verify(['--order-only'], os.path.join(self.jd, 'order_only'))
        self.log('order_only', returncode=rc, **out)
        if rc != 0:
            raise Stop('stopped_precheck', reason='verify_repack --order-only returned %d' % rc)
        # CL104r2: --root passing does not cover the order; it counts only with --order-only passing on the same inputs.
        self.order_only = dict(out, returncode=rc, passed=True, roots_table_sha256=c['roots_table_sha256'], manifest_sha256=c['manifest_sha256'])
        self.at(None, 'precheck_outputs')
        ids = [r['root_id'] for r in roots]
        if c['pilot_root'] not in ids:
            raise Stop('stopped_precheck', reason='pilot root %s is not in the roots table' % c['pilot_root'])
        phase_roots = [r for r in roots if (r['root_id'] == c['pilot_root']) == (c['phase'] == 'pilot')]
        existing = sorted(os.listdir(c['out_base']))
        for name in existing:
            problem = self.recorded_problem(name, st, ids)
            if problem:
                raise Stop('stopped_precheck', reason='existing %s: %s' % (os.path.join(c['out_base'], name), problem))
        todo = []
        for r in phase_roots:
            if r['root_id'] in existing:
                continue
            if os.path.lexists(self.done_path(r['root_id'])):
                raise Stop('stopped_precheck', reason='root %s: a done record without its directory' % r['root_id'])
            if self.row_by(st, 'task_id', self.task_id(r['root_id'])) is not None:
                raise Stop('stopped_precheck', reason='task_id %s is already in the ledger' % self.task_id(r['root_id']))
            todo.append(r)
        self.log('precheck_passed', phase=c['phase'], skipped=[r['root_id'] for r in phase_roots if r['root_id'] in existing],
                 todo=[r['root_id'] for r in todo])
        return roots, todo

    def recorded_problem(self, name, status, ids):
        """An existing output directory is allowed only as a root this job recorded COMMITTED and verified."""
        if name not in ids:
            return 'not a root of the roots table'
        try:
            with open(self.done_path(name), 'rb') as fh:
                rec = json.loads(fh.read().decode('utf-8'))
        except FileNotFoundError:
            return 'not recorded by this job as COMMITTED and verified'
        if rec.get('verify_passed') is not True:
            return 'the record does not say verified'
        bound = (self.cfg['roots_table_sha256'], self.cfg['manifest_sha256'])  # r2 B6
        if (rec.get('roots_table_sha256'), rec.get('manifest_sha256')) != bound:
            return 'the record names roots table / manifest %s / %s, bound %s / %s' % (
                rec.get('roots_table_sha256'), rec.get('manifest_sha256'), bound[0], bound[1])
        row = self.row_by(status, 'token', rec.get('token'))
        out = os.path.realpath(os.path.join(self.cfg['out_base'], name))
        if not row or row['state'] != 'COMMITTED' or row['task_id'] != rec.get('task_id') or row['output_root'] != out:
            return 'ledger row %r does not match the record' % (row,)
        return None

    # --- 2.2 -----------------------------------------------------------------------------------------------------
    def reservation(self, orig):
        m = self.cfg['margin']
        return reservation_for(orig, m['percent'], m['fixed_bytes'])

    def limit(self, reservation):
        return reservation - self.cfg['margin']['limit_headroom_bytes']

    def one_root(self, r):
        c, rid = self.cfg, r['root_id']
        out = os.path.join(c['out_base'], rid)
        task_id, reservation = self.task_id(rid), self.reservation(self.orig[rid])
        limit, steps = self.limit(reservation), {}
        if self.clock() - self.t0 >= c['deadline_s']:  # r2 B3: before every reservation, the first one too
            raise Stop('deadline_before_' + rid, deadline_s=c['deadline_s'], elapsed_s=round(self.clock() - self.t0, 3))
        t = self.clock()
        self.at(rid, 'status_gate')
        st = self.status()
        gate = budget_gate(st, self.led['stage'], reservation, self.led['floor_bytes'])
        self.log('budget_gate', root_id=rid, **gate)
        if not gate['ok']:
            raise Stop('stopped_budget_gate', root=rid, gate=gate)
        busy = [x for x in st['reservations'] if x['task_id'].startswith(self.led['task_prefix']) and x['state'] in ('ACTIVE', 'HELD')]
        if busy:
            raise Stop('stopped_reservation_busy', root=rid, rows=busy)
        steps['status_s'], t = self.clock() - t, self.clock()
        if self.clock() - self.t0 >= c['deadline_s']:  # r3 B2: again right before reserve(), after the status read
            raise Stop('deadline_before_' + rid, deadline_s=c['deadline_s'], elapsed_s=round(self.clock() - self.t0, 3), after='status')
        self.at(rid, 'reserve')
        reconciled = None
        try:
            res = self.client.reserve(task_id=task_id, stage=self.led['stage'], component=self.led['component'], output_root=out,
                                      bytes_requested=reservation)
            token, how = res['token'], 'reply'
        except Exception as exc:
            reconciled = self.reconcile_reserve(task_id, out, reservation, exc)  # r3 B1: returns, logs nothing
            token, how = reconciled['row']['token'], 'status'
        steps['reserve_s'], t = self.clock() - t, self.clock()
        identity = {'root_id': rid, 'task_id': task_id, 'token': token, 'reservation_bytes': reservation, 'output_root': out,
                    'confirmed_by': how}
        self.at(rid, 'reservation_record')
        try:  # r2 B1: the identity is on disk before anything else happens
            write_new(os.path.join(self.wd, 'reservations', 'reservation_%s.json' % rid), json_bytes(identity))
        except Exception as exc:
            raise Stop('stopped_reservation_record_failed', root=rid, token=token, task_id=task_id, reservation_bytes=reservation,
                       error='%s: %s' % (type(exc).__name__, exc))
        self.current_reservation = identity
        try:
            if reconciled is not None:  # r3 B1: logged only after the identity file is on disk
                self.log('reserve_reconciled', task_id=task_id, reserve_error=reconciled['reserve_error'], row=reconciled['row'])
            self.log('reserved', limit_bytes=limit, **identity)
            self.at(rid, 'authorize_write')
            self.client.authorize_write(token=token, actual_written_bytes=0, next_write_bytes=reservation)  # serial_driver.py:856-857
            self.at(rid, 'repack')
            row = self.repack(rid, limit)
            steps['repack_s'], t = self.clock() - t, self.clock()
            self.at(rid, 'measure')
            first = tree_state(out)
            self.sleep(c['settle_s'])
            second = tree_state(out)
            if first != second:
                raise RuntimeError('root %s: the new tree changed between two snapshots' % rid)
            actual = second['allocated_bytes']
            if actual > reservation:
                raise RuntimeError('root %s: %d B allocated, reservation %d B' % (rid, actual, reservation))
            manifest = sha256_manifest(out)
            file_list_alloc = os.lstat(os.path.join(out, 'file_list.pkl')).st_blocks * 512
            steps['measure_s'], t = self.clock() - t, self.clock()
        except Exception as exc:
            self.write_failure(rid, token, out, reservation, exc)
        self.at(rid, 'commit')
        try:
            commit = self.client.commit(token=token, actual_allocated_bytes=actual, artifact_path=out, sha256=manifest)
            how = 'reply'
        except Exception as exc:
            commit, how = self.reconcile_commit(rid, token, exc), 'status'
        steps['commit_s'], t = self.clock() - t, self.clock()
        self.log('committed', root_id=rid, token=token, actual_bytes=actual, manifest_sha256=manifest, confirmed_by=how, result=commit)
        self.at(rid, 'verify_root')
        rc, vout = self.verify(['--root', rid], os.path.join(self.wd, 'verify', rid))
        steps['verify_s'] = self.clock() - t
        progress = {'root_id': rid, 'task_id': task_id, 'token': token, 'reservation_bytes': reservation, 'limit_bytes': limit,
                    'roots_table_sha256': c['roots_table_sha256'], 'manifest_sha256': c['manifest_sha256'],
                    'actual_bytes': actual, 'steps_s': {k: round(v, 3) for k, v in steps.items()},
                    'repack': {k: row.get(k) for k in ('samples', 'src_h5_bytes', 'new_h5_bytes', 'new_h5_sha256', 'sha_check_s',
                                                       'sha_check_read_mb_s', 'copy_s', 'copy_write_mb_s', 'hdf5_version', 'limit_bytes',
                                                       'gate_checks', 'max_used_bytes', 'max_check_bytes', 'final_used_bytes',
                                                       'u_before_close', 'u_after_close', 'new_file_list_bytes')},
                    'file_list_allocated_bytes': file_list_alloc, 'occupancy_close': close_occupancy(row),
                    'order_only_same_inputs': self.order_only,
                    'repack_mb_s': round(row['new_h5_bytes'] / 1e6 / steps['repack_s'], 2) if steps['repack_s'] else None,
                    'verify': dict(vout, returncode=rc, passed=rc == 0), 'ledger': 'COMMITTED (space only, not data acceptance)'}
        self.log('root_end', **progress)
        if rc != 0:
            raise Stop('verify_failed', root=rid, verify=progress['verify'], kept=out)
        write_new(self.done_path(rid), json_bytes(dict(progress, verify_passed=True)))
        self.current_reservation = None

    def reconcile_reserve(self, task_id, out, reservation, exc):
        error = '%s: %s' % (type(exc).__name__, exc)
        try:
            st = self.status()
        except Exception as e2:
            raise Stop('stopped_reserve_unconfirmed', task_id=task_id, reserve_error=error, status_error=repr(e2))
        row = self.row_by(st, 'task_id', task_id)
        if row is None:
            raise Stop('stopped_reserve_unconfirmed', task_id=task_id, reserve_error=error, written_bytes=0)
        want = {'state': 'ACTIVE', 'output_root': os.path.realpath(out), 'reserved_bytes': reservation,
                'stage': self.led['stage'], 'component': self.led['component']}
        diff = {k: [row.get(k), v] for k, v in want.items() if row.get(k) != v}
        if diff:
            raise Stop('stopped_reserve_mismatch', task_id=task_id, reserve_error=error, row=row, differs=diff)
        return {'row': row, 'reserve_error': error}

    def reconcile_commit(self, rid, token, exc):
        error = '%s: %s' % (type(exc).__name__, exc)
        try:
            row = self.row_by(self.status(), 'token', token)
        except Stop:
            raise
        except Exception as e2:
            raise Stop('stopped_commit_unconfirmed', root=rid, token=token, commit_error=error, status_error=repr(e2))
        state = row and row['state']
        if state == 'COMMITTED':
            self.log('commit_reconciled', root_id=rid, commit_error=error, row=row)
            return {'reconciled_row': row}
        if state == 'ACTIVE':
            raise Stop('stopped_commit_unconfirmed', root=rid, token=token, commit_error=error, row=row)
        raise Stop('stopped_commit_state_unexpected', root=rid, token=token, commit_error=error, row=row)

    def write_failure(self, rid, token, out, reservation, exc):
        """OverrunStop or any error after the reservation: close HDF5, measure, then hold only if it fits.  r2 B2: with no
        output root yet, an empty one is made first, so the hold has a root and close_held can work on it later.
        repack_h5 f2eab39b (CL104r3): ProfileStop comes before anything is written, and OverrunStop can come before the
        root directory exists (C + 1 MiB > limit): both take the empty-root-and-hold path.  OverrunStop with
        final_over_limit comes after the files are written and kept: measured, held only if <= R."""
        closed = close_h5()
        made_empty = False
        if not os.path.isdir(out):
            try:
                os.mkdir(out)
                made_empty = True
            except Exception as e2:
                raise Stop('stopped_zero_output_unsettled', root=rid, token=token, reservation_bytes=reservation,
                           error='%s: %s' % (type(exc).__name__, exc), mkdir_error='%s: %s' % (type(e2).__name__, e2))
        actual = tree_state(out)['allocated_bytes']
        detail = {'root': rid, 'token': token, 'reservation_bytes': reservation, 'actual_bytes': actual, 'step': self.where['step'],
                  'error': '%s: %s' % (type(exc).__name__, exc), 'error_type': type(exc).__name__,
                  'overrun_stop': type(exc).__name__ == 'OverrunStop', 'profile_stop': type(exc).__name__ == 'ProfileStop',
                  'h5_files_closed': closed, 'kept': out, 'empty_root_made': made_empty,
                  'overrun_result': getattr(exc, 'result', None),  # r3 B4: OverrunStop.result (final_over_limit: the whole row)
                  'occupancy_close': close_occupancy(getattr(exc, 'result', None))}
        self.log_quiet('write_failure', **detail)
        if actual > reservation:
            raise Stop('stopped_overrun_unbillable', **detail)
        try:
            held = self.client.hold(token=token, actual_written_bytes=actual, reason=detail['error'][:1000])
        except Exception as e2:
            try:
                row = self.row_by(self.status(), 'token', token)
            except Exception as e3:
                row = 'status unavailable: %r' % e3
            raise Stop('stopped_hold_unconfirmed', hold_error='%s: %s' % (type(e2).__name__, e2), ledger_row=row, **detail)
        raise Stop('held', hold=held, **detail)

    def repack(self, rid, limit):
        """r3 B4: on any error, repack_h5's stdout and stderr are kept in <job_dir>/repack_<root>.out, then the error goes on."""
        import repack_h5
        c, out, err = self.cfg, io.StringIO(), io.StringIO()
        try:
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                repack_h5.main([c['roots_table'], c['roots_table_sha256'], c['manifest'], c['manifest_sha256'], c['out_base'],
                                '--root', rid, '--max-allocated-bytes', str(limit)])
        except Exception as exc:
            text = '# error %s: %s\n# stdout\n%s# stderr\n%s' % (type(exc).__name__, exc, out.getvalue(), err.getvalue())
            try:
                write_new(os.path.join(self.jd, 'repack_%s.out' % rid), text.encode('utf-8'))
            except Exception as e2:
                exc.repack_out_error = repr(e2)
            raise
        rows = [json.loads(line) for line in out.getvalue().splitlines()]
        return next(r for r in rows if r.get('root_id') == rid)

    def verify(self, mode, stem):
        c = self.cfg
        argv = [c['python'], '-B', c['verify_script'], c['roots_table'], c['roots_table_sha256'], c['manifest'], c['manifest_sha256'],
                c['out_base']] + mode
        with open(stem + '.jsonl', 'xb') as out, open(stem + '.stderr', 'xb') as err:
            rc = subprocess.run(argv, stdin=subprocess.DEVNULL, stdout=out, stderr=err).returncode
        with open(stem + '.jsonl', 'rb') as fh:
            data = fh.read()
        lines = data.decode('utf-8', 'replace').splitlines()
        return rc, {'argv': argv, 'output': stem + '.jsonl', 'output_sha256': sha_bytes(data), 'last_line': lines[-1] if lines else None}

    # --- 2.3 -----------------------------------------------------------------------------------------------------
    def evict(self, roots):
        """Read other roots' 0.h5 in table order, whole files, until evict_bytes have been read."""
        want, done, files = self.cfg['pilot']['evict_bytes'], 0, []
        t0 = time.perf_counter()
        for r in roots:
            if done >= want:
                break
            path = os.path.join(r['h5_dir'], '0.h5')
            n = 0
            with open(path, 'rb') as fh:
                for block in iter(lambda: fh.read(CHUNK), b''):
                    n += len(block)
            done += n
            files.append({'path': path, 'bytes': n})
        s = time.perf_counter() - t0
        return {'files': files, 'read_bytes': done, 'wanted_bytes': want, 'reached': done >= want, 'seconds': s,
                'mb_s': done / 1e6 / s if s else None}

    def pilot_compare(self, roots):
        p, rid = self.cfg['pilot'], self.cfg['pilot_root']
        root = next(r for r in roots if r['root_id'] == rid)
        new_dir = os.path.join(self.cfg['out_base'], rid)
        new_h5, old_h5 = os.path.join(new_dir, '0.h5'), os.path.join(root['h5_dir'], '0.h5')
        others = [r for r in roots if r['root_id'] != rid]
        keys = self.manifest_keys(rid, p['samples'])
        result = {'root_id': rid, 'samples': len(keys), 'resident_limit': p['resident_limit']}
        for label, h5, override in (('new', new_h5, {'h5_dir': new_dir, 'train_data_path': 'data/%s/%s' % (rid, os.path.basename(self.cfg['out_base']))}),
                                    ('old', old_h5, {})):
            self.at(rid, 'evict_before_' + label)
            result['evict_before_' + label] = self.log('evict', before=label, **self.evict(others))
            resident = {'new': resident_fraction(new_h5), 'old': resident_fraction(old_h5)}
            resident['both_below_limit'] = all(resident[k]['fraction'] < p['resident_limit'] for k in ('new', 'old'))
            result['resident_before_' + label] = self.log('resident', before=label, **resident)
            self.at(rid, 'loader_' + label)
            just_before = lambda path=h5: resident_fraction(path)  # r2 B5(a): measured right before the timed loop starts
            result['pass_' + label] = self.log('loader_pass', file=label, **self.loader_pass(rid, override, h5, keys, just_before))
        reasons = []  # r2 B5(a)-(c)
        if len(keys) != p['samples']:
            reasons.append('the manifest gives %d keys of %s, not %d' % (len(keys), rid, p['samples']))
        for label in ('new', 'old'):
            run = result['pass_' + label]
            at_start = (run.get('resident_at_start') or {}).get('fraction')
            if at_start is None or at_start >= p['resident_limit']:
                reasons.append('%s file: %r resident when the timing started (limit %s)' % (label, at_start, p['resident_limit']))
            if run.get('samples') != p['samples'] or run.get('in_request_order') is not True:
                reasons.append('%s file: %r samples read, in request order %r; %d requested' % (
                    label, run.get('samples'), run.get('in_request_order'), p['samples']))
        result.update(valid=not reasons, invalid_reasons=reasons, primary_metric='samples_per_s',
                      mb_s_note='reference only: estimated from each file\'s own size per sample')
        result['close_increment'] = self.close_increment(rid)  # r2 B5(e)
        write_new(os.path.join(self.wd, 'pilot', 'throughput.json'), json_bytes(result))
        return result

    def close_increment(self, rid):
        """r2 B5(e), as ruled after CL104 added u_before_close / u_after_close (repack_h5 07667b93): the 0.h5 closing
        increment is u_after_close - u_before_close; the file_list occupancy is reported apart."""
        with open(self.done_path(rid), 'rb') as fh:
            done = json.loads(fh.read().decode('utf-8'))
        rep = done['repack']
        before, after, final = rep.get('u_before_close'), rep.get('u_after_close'), rep.get('final_used_bytes')
        if None in (before, after, final):
            raise RuntimeError('root %s: repack output lacks u_before_close / u_after_close / final_used_bytes' % rid)
        return {'u_before_close': before, 'u_after_close': after, 'close_increment_bytes': after - before,
                'basis': 'U (repack_h5.used_bytes) after the last flush with 0.h5 open, and after close and fsync',
                'file_list': {'allocated_bytes': done['file_list_allocated_bytes'], 'size_bytes': rep.get('new_file_list_bytes'),
                              'final_minus_u_after_close_bytes': final - after}}

    def manifest_keys(self, rid, n):
        keys = []
        with open(self.cfg['manifest'], 'rb') as fh:
            for line in fh:
                row = json.loads(line)
                if row['root_id'] == rid:
                    keys.append(row['record_key'])
                    if len(keys) == n:
                        break
        return keys

    def loader_pass(self, rid, override, h5_path, keys, just_before):
        """The rev10 read path as io_diag (cl102_postrun/io_diag.py:85-144): config, load_runtime, bound sources, read
        layout, model config, IdentityTrackingDataset, build_loader; root rid alone, its manifest order, SequentialSampler."""
        p = self.cfg['pilot']
        if p['entry_src'] not in sys.path:
            sys.path.insert(0, p['entry_src'])
        import entry_config
        import entry_determinism
        import entry_launcher
        import entry_samples
        import train_entry
        if train_entry.sha256_file(p['config']) != p['config_sha256']:
            raise RuntimeError('rev10 config %s SHA differs' % p['config'])
        with open(p['config'], 'rb') as fh:
            values = entry_config.resolve(json.loads(fh.read().decode('utf-8')), 'train')
        entry_launcher.check_code(p['entry_src'], values['entry_code_sha256'])
        found = [r for r in values['train_roots'] if r['root_id'] == rid]
        if len(found) != 1:
            raise RuntimeError('train_roots: %d entries for %s' % (len(found), rid))
        os.environ.update(values['required_process_env'])
        os.environ['CUDA_VISIBLE_DEVICES'] = ''  # no GPU is read
        rt = train_entry.load_runtime(values)
        train_entry.check_bound_sources(values)
        one = dict(values, train_roots=[dict(found[0], **override)], load_num_workers=p['workers'])
        train_entry.check_read_layout(one)
        cfg = train_entry.resolve_model_config(rt, one)
        entry_determinism.seed_all(values['seed'], rt.torch, rt.np, rt.pl)
        dataset = rt.build_dataset(cfg, val=False)
        where = {k: i for i, k in enumerate(dataset.data_loaded_keys)}
        indices = [where[k] for k in keys]
        if keys and os.path.realpath(dataset.data_loaded[keys[0]]['h5_path']) != os.path.realpath(h5_path):
            raise RuntimeError('the dataset reads %s, not %s' % (dataset.data_loaded[keys[0]]['h5_path'], h5_path))
        generator = rt.torch.Generator()
        generator.manual_seed(values['seed'])
        timed = _Timed(entry_samples.IdentityTrackingDataset(dataset))
        loader = train_entry.build_loader(rt, one, timed, indices, generator)
        sampler, batch = type(loader.sampler).__name__, loader.batch_size
        if sampler != 'SequentialSampler' or batch != p['batch'] or loader.num_workers != p['workers']:
            raise RuntimeError('loader %s batch %s workers %s' % (sampler, batch, loader.num_workers))
        cached0, seen, each = cached_kib(), [], []
        at_start = just_before()
        start = time.perf_counter()
        for out in loader:
            seen.extend(out['batch']['cl89_sample_indices'])
            each.extend(out['getitem_s'])
        wall = time.perf_counter() - start
        cached1 = cached_kib()
        n_file = len(dataset)
        dataset.close_files()
        getattr(type(dataset)._get_file, 'cache_clear', lambda: None)()
        return dict(pass_summary(seen, indices, each, wall, os.path.getsize(h5_path), n_file), h5_path=h5_path, sampler=sampler,
                    batch=batch, workers=p['workers'], resident_at_start=at_start, cached_kib_before=cached0, cached_kib_after=cached1,
                    cached_kib_delta=None if None in (cached0, cached1) else cached1 - cached0)


def pass_summary(seen, indices, each, wall, file_bytes, file_samples):
    """One timed read, summarised.  r3 B5: zero samples read gives null rates and percentiles, never an exception; the
    validity rule (exact count, request order) then marks the pass invalid."""
    each = sorted(each)
    pick = (lambda q: each[min(len(each) - 1, int(q * len(each)))]) if each else (lambda q: None)
    rate = len(seen) / wall if wall and seen else None
    est = file_bytes / file_samples * len(seen) if file_samples else None
    return {'samples': len(seen), 'requested': len(indices), 'in_request_order': list(seen) == list(indices), 'wall_s': wall,
            'samples_per_s': rate, 'mb_s_estimated': est / 1e6 / wall if wall and est else None,
            'mb_s_basis': 'reference only: this file\'s bytes / its samples x samples read',
            'getitem_p50_s': pick(0.5), 'getitem_p90_s': pick(0.9)}


class _Timed:
    """As io_diag Timed: __getitem__ time measured where it runs (the worker), returned with the item."""

    def __init__(self, tracking):
        self.tracking = tracking

    def __getitem__(self, idx):
        t0 = time.perf_counter()
        item = self.tracking[idx]
        return time.perf_counter() - t0, item

    def collate(self, items):
        return {'batch': self.tracking.collate([item for _s, item in items]), 'getitem_s': [s for s, _item in items]}


def main(argv=None):
    argv = sys.argv if argv is None else argv
    job_dir = argv[1]
    with open(os.path.join(job_dir, 'job.json'), 'rb') as fh:
        cfg = json.loads(fh.read().decode('utf-8'))
    if os.path.realpath(cfg['job_dir']) != os.path.realpath(job_dir):
        raise SystemExit('job.json names job_dir %s, argv %s' % (cfg['job_dir'], job_dir))
    socket.setdefaulttimeout(CLIENT_TIMEOUT_S)  # ruling 2: every ledger socket gets 120 s; the client sets none itself
    sys.path.insert(0, cfg['deploy_dir'])
    return Job(cfg).run()


if __name__ == '__main__':
    sys.exit(main())

```


---

## File: `run_repack_start.py` (SHA-256 aa2deaefe7da6ae3b70b9c8bec7f840814805c94a7ae42b1ef61c1449cdccef2)

```python
# -*- coding: utf-8 -*-
"""CL106r2 repack job, the start runner (CL106r1 plus PROMPT_CL104r3_CL106r2 part B: per-start lock tag in the job payload, the
remote refuses when that lock exists, new approval lines; the job takes the lock itself, exclusively): one SSH that deploys, starts the detached job (job_repack.py) and ends.  Pattern of CL99
run_formal.py over runner_common_cl98 (fixed order: no attempt dir, bindings, token scan, compile, stdin SHA, local listing,
--confirmed, one SSH, judge).  The remote file is REMOTE_SRC below (the PROMPT allows no other file); it is token-scanned,
compiled in memory and bound by the stdin SHA like a remote file on disk.  Two phases, each its own approval and stdin:
  pilot  root 0007 only, then the real-path throughput comparison; terminal pilot_completed;
  rest   the other 19 roots in roots-table order; check limit 129,600 s.
Not approved: local development only.  No precheck runs over SSH here; the job does all of 2.1 itself.
argv: run_repack_start.py "<approval line>" [--confirmed "<the words of the approval>"]
Exit: 0 the job is running on its own (nothing about its result); 6 no job was started; 1 the SSH result is not clear; 2 argv;
3 local check; 4 attempt exists; 5 stopped at the local listing."""
import base64
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parent
sys.path.insert(0, str(T5 / 'cl98_server_test_d0_tools'))
import runner_common_cl98 as C  # noqa: E402

MIB, GIB = 1 << 20, 1 << 30
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
PATHS = {'project_root': P, 'interpreter': P + '/env/miniforge3/envs/unitraj_cu128/bin/python', 'write_domain': P + '/runtime/task_CL106_repack',
         'out_base': P + '/data/h5_trainorder', 'socket': P + '/runtime/cross_stage_scheduler_v1/scheduler.sock',
         'client_dir': P + '/code/task_C_cross_stage_ledger_v1_2', 'entry_src': P + '/code/task_CL99_formal'}
MANIFEST = P + '/runtime/task_CL99_formal/formal-s20261006-main/runs/bdd7bd7001924031be56297455f9bca2/sample_manifest.jsonl'  # REPORT_CL104.md 2.1
MANIFEST_SHA = 'a5a28b884f8a0f97400a5a8ba7b73926266db347093617377c12929bf2772430'
CLIENT_SHA = 'b048aabe884bdafe7c627fd6a7977b5b8f7bd74296b0bc255b14cc11296b2805'  # REPORT_CL106r1.md 1.1
REV10_CONFIG_SHA = '280d7e401fe3bb2573c1089067217d90b4fc601fc0d9b113e3a8431df48b91d0'  # cl102_postrun/io_diag.py:23
ROOTS_REL = 'cl98_server_test_d0_tools/tpack_t8r2/T8_ROOTS_FINAL.json'
ROOTS_SHA = '8b6c1a8ad9ce68eb6e216540193e2c8782286b1a6facf4fe9f67251c971a0f67'
PILOT_ROOT = 'train-s02-batch-0007-autobot-full'  # the root of the I/O diagnostic
ATTEMPT = 'a01'
DEPLOY_FILES = ('job_repack.py', 'repack_h5.py', 'verify_repack.py')
# CL106r3 B6: rebound to CL104r4 (FINAL_SHA_CL104r2.txt rewritten for r4, 52af80ec; repack_h5.py 5b7dcd5e).
PHASES = {
    'pilot': {'approval': '批准 CL106r2：重排试点作业脱离启动', 'deploy_dir': P + '/code/task_CL106_repack_pilot_s01',
              'lock_tag': 'pilot_s01', 'expected_stdin_sha': '8cbec8d9caaebab4476b0c5ddf4854fce346634370a63373264deaef307bdd29'},
    # r2 B4: the next phase starts only after the user writes in the application that the previous phase's terminal was checked
    'rest': {'approval': '批准 CL106r2：重排其余 19 根作业脱离启动（上一阶段终态已核）', 'deploy_dir': P + '/code/task_CL106_repack_rest_s01',
             'lock_tag': 'rest_s01', 'expected_stdin_sha': 'd1f1a390c61b19384b26f75a4c5e745b433e945c80aadbd828fdb541a1248916'},
}
DEADLINE_S = 129600  # 36 h, a check limit only
SSH_TIMEOUT_S = 300
SETTLE_S = 5
BINDINGS = (('cl104_repack/PROMPT_CL106r1_repack_job_local.md', '381eb62349483afc5e77ad68c9bd9c6a277b4c4f1cb5282f2fdf6a019ec9e1d3'),
            ('cl104_repack/PROMPT_CL104r3_CL106r2_fix_local.md', '460586f59bc937c6d3cb551def6593420e38b2cd09415631d8114eecebf746b0'),
            ('cl104_repack/PROMPT_CL104r4_CL106r3_fix_local.md', '4add0797d2d6377a8eef7eff28e181312d09a1d56ad27391ccca37630dc05de0'),
            ('cl104_repack/FINAL_SHA_CL104r2.txt', '52af80eccc36bc9102e87b878d3a0b555195f084c5a9bc21fe5c01c9b7aeee6b'),  # rewritten for r4
            ('cl104_repack/repack_h5.py', '5b7dcd5e62551f7613f087ddef081eec0bac7cf08d989084a0da11e1b8c050c9'),  # CL104r4
            ('cl104_repack/verify_repack.py', '9a38222fc54052925f5a2ae464a09d1dcdb91f7c262243107ee29bd0d40e6f12'),  # CL104r3
            (ROOTS_REL, ROOTS_SHA))

REMOTE_SRC = r'''"""CL106r1 repack start, sent on stdin to the server Python with -B -I -S.  It checks the account and the paths, writes the new
deploy dir (code files, roots table, job payload), makes the write domain and the output base if absent, starts the detached job
and ends.  It talks to no ledger, reads no data file, sends no signal and removes nothing."""
import base64
import hashlib
import json
import os
import pwd
import socket
import stat
import subprocess
import sys
import time

PAYLOAD = json.loads(base64.b64decode(PAYLOAD_B64).decode('utf-8'))  # noqa: F821 (prepended by the runner)
PAYLOAD_SHA = hashlib.sha256(PAYLOAD_B64.encode('ascii')).hexdigest()  # noqa: F821
DDIR = PAYLOAD['deploy_dir']
JOB = DDIR + '/job'


def emit(section, **kw):
    kw.update(section=section, t_ns=time.time_ns())
    sys.stdout.write(json.dumps(kw, sort_keys=True, ensure_ascii=True, default=repr) + '\n')
    sys.stdout.flush()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def lstat_or_none(path):
    try:
        return os.lstat(path)
    except FileNotFoundError:
        return None


def symlink_component(path):
    cur = ''
    for part in path.split('/')[1:]:
        cur += '/' + part
        s = lstat_or_none(cur)
        if s is not None and stat.S_ISLNK(s.st_mode):
            return cur
    return None


def make_dir(path):
    os.mkdir(path, 0o755)


def put(path, data, mode):
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    try:
        done = 0
        while done < len(data):
            done += os.write(fd, data[done:])
        os.fsync(fd)
        os.fchmod(fd, mode)
    finally:
        os.close(fd)


def lstart(pid):
    env = dict(os.environ)
    env['LC_ALL'] = 'C'
    proc = subprocess.Popen(['ps', '-o', 'lstart=', '-p', str(int(pid))], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, close_fds=True, env=env)
    out, err = proc.communicate(timeout=30)
    return ' '.join(out.decode('ascii', 'replace').split()) if proc.returncode == 0 else None


def start_ticks(pid):
    with open('/proc/%d/stat' % pid, 'rb') as fh:
        raw = fh.read().decode('ascii', 'replace')
    return int(raw[raw.rfind(')') + 2:].split()[19])


def main():
    emit('identity_time', uid=os.getuid(), account=pwd.getpwuid(os.getuid()).pw_name, hostname=socket.gethostname(),
         payload_sha256=PAYLOAD_SHA, remote_script_sha256=PAYLOAD.get('remote_script_sha256'), time_ns=time.time_ns())
    problems = []
    if pwd.getpwuid(os.getuid()).pw_name != PAYLOAD['account'] or socket.gethostname() != PAYLOAD['hostname']:
        problems.append('account or hostname differs from the payload')
    if not os.path.isfile(PAYLOAD['interpreter']):
        problems.append('interpreter missing: ' + PAYLOAD['interpreter'])
    for path in (DDIR, PAYLOAD['write_domain'], PAYLOAD['out_base']):
        bad = symlink_component(path)
        if bad:
            problems.append('symlink component %s in %s' % (bad, path))
        parent = path.rsplit('/', 1)[0]
        if lstat_or_none(parent) is None or not stat.S_ISDIR(lstat_or_none(parent).st_mode):
            problems.append('parent dir missing: ' + parent)
    lock = PAYLOAD['write_domain'] + '/repack.lock.' + PAYLOAD['lock_tag']
    if lstat_or_none(lock) is not None:
        problems.append('this start lock already exists: ' + lock)
    if lstat_or_none(DDIR) is not None:
        problems.append('deploy dir exists: ' + DDIR)
    files = {}
    for name, spec in sorted(PAYLOAD['deploy']['files'].items()):
        data = base64.b64decode(spec['b64'])
        if sha(data) != spec['sha256'] or '/' in name:
            problems.append('file %s does not match its SHA' % name)
        files[name] = data
    job_bytes = base64.b64decode(PAYLOAD['job']['b64'])
    if sha(job_bytes) != PAYLOAD['job']['sha256']:
        problems.append('job payload does not match its SHA')
    emit('precheck', problems=problems)
    if problems:
        emit('done', reached='precheck', started=False, reason='; '.join(problems))
        return
    make_dir(DDIR)
    make_dir(JOB)
    for name, data in sorted(files.items()):
        put(DDIR + '/' + name, data, 0o444)
        emit('deployed', name=name, sha256=sha(data), size=len(data))
    put(JOB + '/job.json', job_bytes, 0o444)
    emit('deployed', name='job/job.json', sha256=sha(job_bytes), size=len(job_bytes))
    for path in (PAYLOAD['write_domain'], PAYLOAD['out_base']):
        if lstat_or_none(path) is None:
            make_dir(path)
            emit('created_dir', path=path)
        else:
            emit('existing_dir', path=path, is_dir=stat.S_ISDIR(lstat_or_none(path).st_mode))
    argv = [PAYLOAD['interpreter'], '-B', '-I', DDIR + '/job_repack.py', JOB]
    out_fd = os.open(JOB + '/stdout.txt', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    err_fd = os.open(JOB + '/stderr.txt', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out_fd, stderr=err_fd, cwd=JOB, close_fds=True, start_new_session=True)
    os.close(out_fd)
    os.close(err_fd)
    record = {'pid': proc.pid, 'argv': argv, 'start_ticks': start_ticks(proc.pid), 'lstart': lstart(proc.pid), 't_ns': time.time_ns()}
    put(JOB + '/job_started.json', (json.dumps(record, sort_keys=True) + '\n').encode('ascii'), 0o444)
    time.sleep(PAYLOAD['settle_s'])
    code = proc.poll()
    emit('job_started', record=record, alive_after_settle=code is None, returncode=code)
    emit('done', reached='started', started=code is None, reason=None if code is None else 'the job ended within %s s' % PAYLOAD['settle_s'])


if __name__ == '__main__':
    main()
'''
ALLOWED = (('os.mkdir(path, 0o755)', 1), ('os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)', 1),
           ("os.open(JOB + '/stdout.txt', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1),
           ("os.open(JOB + '/stderr.txt', os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)", 1), ('os.write(fd, data[done:])', 1),
           ('os.fsync(fd)', 1), ('os.fchmod(fd, mode)', 1), ('os.close(fd)', 1), ('os.close(out_fd)', 1), ('os.close(err_fd)', 1))
COUNTS = {'subprocess.Popen(': 2, 'start_new_session=True': 1, 'stdin=subprocess.DEVNULL': 2, 'socket.socket(': 0, '.sendall(': 0,
          'sqlite3': 0, 'os.kill': 0, 'os.unlink': 0, 'os.remove': 0, 'time.sleep(': 1}


class Embedded:
    """Stands where runner_common_cl98 expects the remote file: prepare() only calls read_bytes()."""

    def __init__(self, src):
        self.data = src.encode('utf-8')

    def read_bytes(self):
        return self.data


def file_spec(data):
    return {'b64': base64.b64encode(data).decode('ascii'), 'sha256': C.sha(data)}


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=1) + '\n').encode('utf-8')


def job_config(phase, deploy_dir, paths=PATHS):
    """job.json: everything the job reads; nothing else is decided on the server."""
    return {'schema': 'cl106r2-repack-job-v1', 'phase': phase, 'lock_tag': PHASES[phase]['lock_tag'], 'deploy_dir': deploy_dir, 'job_dir': deploy_dir + '/job',
            'roots_table': deploy_dir + '/roots_table.json', 'roots_table_sha256': ROOTS_SHA, 'manifest': MANIFEST, 'manifest_sha256': MANIFEST_SHA,
            'out_base': paths['out_base'], 'write_domain': paths['write_domain'], 'python': paths['interpreter'],
            'verify_script': deploy_dir + '/verify_repack.py', 'nvidia_smi': ['nvidia-smi'], 'pilot_root': PILOT_ROOT, 'attempt': ATTEMPT,
            'deadline_s': DEADLINE_S, 'settle_s': 2.0,
            'margin': {'percent': 2, 'fixed_bytes': 256 * MIB, 'limit_headroom_bytes': 256 * MIB},
            'ledger': {'endpoint': {'kind': 'unix', 'path': paths['socket']}, 'client_dir': paths['client_dir'], 'client_sha256': CLIENT_SHA,
                       'stage': 'autobot_h5', 'component': 'h5_trainorder_repack', 'task_prefix': 'autobot_h5:trainorder-',
                       'floor_bytes': 4 * 10 ** 12},
            'pilot': {'evict_bytes': 90 * GIB, 'samples': 20000, 'workers': 2, 'batch': 128, 'resident_limit': 0.10,
                      'entry_src': paths['entry_src'], 'config': paths['entry_src'] + '/configs/formal-s20261006-main.json',
                      'config_sha256': REV10_CONFIG_SHA}}


def make_payload(phase, root, script_sha):
    deploy_dir = PHASES[phase]['deploy_dir']
    files = {name: file_spec((HERE / name).read_bytes()) for name in DEPLOY_FILES}
    files['roots_table.json'] = file_spec((root / ROOTS_REL).read_bytes())
    job = json_bytes(job_config(phase, deploy_dir))
    return {'tool_version': C.TOOL_VERSION, 'gate': 'repack_' + phase, 'account': C.ACCOUNT, 'hostname': C.HOSTNAME, 'python': PATHS['interpreter'],
            'interpreter': PATHS['interpreter'], 'remote_script_sha256': script_sha, 'deploy_dir': deploy_dir, 'deploy': {'dir': deploy_dir, 'files': files},
            'job': file_spec(job), 'write_domain': PATHS['write_domain'], 'out_base': PATHS['out_base'], 'settle_s': SETTLE_S,
            'lock_tag': PHASES[phase]['lock_tag']}


def judge(rows, payload, result, ev, adir):
    done = result.get('done') or {}
    verdict = {'gate': payload['gate'], 'reached': done.get('reached'), 'started': done.get('started'), 'stop_reason': done.get('reason'),
               'precheck': C.one(rows, 'precheck'), 'deployed': [r for r in rows if r.get('section') == 'deployed'], 'job_started': C.one(rows, 'job_started'),
               'remote_completion_unknown': result.get('remote_completion_unknown'),
               'scope': 'whether a job was started: nothing about the repack, and nothing about whether the job outlives this SSH; that takes a status read'}
    if result['exit_code'] != 0 or result['remote_completion_unknown']:
        code = 1
    elif done.get('started') is True:
        code = 0
    else:
        code = 6
    verdict['summary'] = {'exit': code, 'reached': done.get('reached'), 'started': done.get('started'), 'reason': done.get('reason')}
    return verdict, code


def gate(phase):
    def build(root, script_sha):
        payload = make_payload(phase, root, script_sha)
        return payload, [], {'phase': phase, 'job_sha256': payload['job']['sha256'], 'files': {k: v['sha256'] for k, v in payload['deploy']['files'].items()}}
    return C.Gate('repack_' + phase, PHASES[phase]['approval'], Embedded(REMOTE_SRC), SSH_TIMEOUT_S, PHASES[phase]['expected_stdin_sha'],
                  ALLOWED, COUNTS, build, judge, BINDINGS, socket_send=False)


GATES = {PHASES[p]['approval']: gate(p) for p in PHASES}

if __name__ == '__main__':
    g = GATES.get(sys.argv[1] if len(sys.argv) > 1 else None)
    if g is None:
        print('refused: argv[1] must be one of %s' % json.dumps(sorted(GATES), ensure_ascii=False))
        raise SystemExit(2)
    raise SystemExit(C.run_gate(g, sys.argv, ev_root=str(HERE / 'evidence')))

```


---

## Your v4 review, verbatim (SHA-256 71301a84d5aae7997aabb2dda8ed9e68ecb68f544a5e05066dee4807de63c9f9)

## Verdict

**Not yet under the stated “worst outcome is a HELD reservation” claim.** Restricting the source profile is a reasonable alternative to supporting general HDF5, but the **implemented profile still does not make the proposed group bound an upper bound**. One reservation-recording failure path from v3 also remains unchanged.

The zero-output hold, ordinary reservation logging, verifier link checks, and normal pilot-validity checks are substantial improvements.

Line numbers below count from the supplied code blocks. This is a static review, not an executed test run.

## Remaining findings

### 1. [BLOCKER] The enforced profile still admits allocations omitted from the bound

**Sources:** `repack_h5.py:153–201, 219–227, 259–267`.

There are concrete counterexamples **inside the implemented profile**, not merely unsupported general HDF5 features:

- **Root attributes remain unrestricted.** `profile_root()` explicitly allows them, while `attrs_bound()` still sums attribute storage sizes plus 64 KiB (`:158, 200–201`). A variable-length root attribute’s heap payload is not bounded by its descriptor storage. `copy_root_attrs()` then copies that payload (`:219–227`). This is the same v3 §1.2 defect; it was not covered by removing group/dataset attributes.

- **Variable-length element payload is counted, but per-element heap overhead is not.** At `:183–196`, the bound adds storage, actual string bytes, and 4 KiB **per dataset**. The profile limits each string’s length, but not the number of strings in a dataset. Heap-object headers, alignment and heap-container overhead grow with the number of elements. A contiguous dataset containing a large array of short strings passes this preflight; its heap overhead can exceed 4 KiB plus the group’s 64 KiB allowance. Counting payload bytes alone does not establish the claimed bound.

- **Storage layout is not restricted by preflight.** A hard-linked chunked dataset with a whitelisted dtype and no attributes passes `profile_root()`. Its chunk-index metadata is not included in `get_storage_size()` and need not fit 4 KiB per dataset. The verifier’s contiguous/compact and no-external-storage restrictions exist at `verify_repack.py:205–212`, but are applied only during verification (`:297–302`), **after copying and committing**.

Thus the statement “Inside that profile the bounds below are real upper bounds” at `repack_h5.py:14–15` is still false. These omissions are **not** the explicitly deferred close/pickle/directory allowances.

**Before the pilot:** enforce the actual project’s relevant restrictions before creation—particularly bounded root attributes, storage layout, and variable-length element cardinality/overhead—or account for those terms. This does not require general HDF5 support.

The final measurement is a useful detector, not prevention. If retained allocation exceeds \(R\), `job_repack.py:528–529` deliberately leaves `stopped_overrun_unbillable`, not HELD. A 256 MiB cushion does not prove that this cannot happen.

### 2. [MAJOR] Reserve reconciliation still logs before preserving the acquired identity

**Sources:** `job_repack.py:417–427, 475–490, 251–258`.

The ordinary successful-reply path now records the reservation before `log('reserved')`. But the reconciled path still does:

```python
self.log('reserve_reconciled', ..., row=row)
return row['token']
```

at `:489–490`, before reaching the reservation-file write.

Concrete failure:

1. Reserve succeeds at the server, but its reply is lost.
2. Status finds the matching ACTIVE reservation.
3. Writing/fsyncing `reserve_reconciled` fails.
4. Execution reaches the generic error terminal with `current_reservation is None`.

There is then **no reservation identity file, no output directory, and no token-bearing job terminal**. The reservation remains visible in the ledger, but the v3 local-tracking/settlement hole remains.

Return the reconciled identity without logging; preserve it and write the exclusive identity record before optional logging. Add the combined regression: lost reserve reply **plus** failure of `reserve_reconciled` logging. The new ordinary `reserved`-log test does not exercise this path.

### 3. [MAJOR] The deadline still can expire during status work before reserve

**Source:** `job_repack.py:398–414`.

The new check fixes expiry during precheck, including before the first root. However, it precedes:

- the status RPC;
- budget logging;
- the busy-reservation check.

The status call alone can consume up to the configured socket timeout. If it returns after the deadline, `reserve()` is still called without another clock check.

This is the second deadline case explicitly identified in v3. Recheck immediately before dispatching `reserve()`. A regression should advance the clock during `status()`, rather than merely start with an already-expired deadline.

This is not an allocation-safety blocker for an otherwise short pilot, but the advertised deadline rule is not fully implemented.

### 4. [MAJOR, overlapping starts] Different lock tags do not provide mutual exclusion

**Source:** `job_repack.py:264–290`.

The cross-phase check and exclusive creation are separate operations on **different filenames**:

1. Pilot lists the directory and sees no locks.
2. Rest lists it and sees no locks.
3. Pilot exclusively creates `repack.lock.pilot_s01`.
4. Rest exclusively creates `repack.lock.rest_s01`.

Both succeed. Neither checks again. The status/busy check remains another read-then-reserve sequence (`:402–414`).

Same-tag exclusion is fixed; **cross-tag exclusion is not**. With overlapping restart tags for the same root/task, the token-adoption problem from v3 also remains possible.

Use a common process-lifetime exclusion mechanism, while retaining per-start files as evidence. Alternatively, describe non-overlap as an externally enforced approval prerequisite—not a property established by these lock files.

**This need not block one sole authorized `pilot_s01` launch**, but it blocks claiming that arbitrary phase/start overlap is safely excluded.

### 5. [MAJOR, acknowledged follow-up] Close-growth reporting must be wired through the job, including failure paths

**Sources:** `job_repack.py:462–465, 524–527, 540–547, 614–622`; `repack_h5.py:292–294`.

The pending before/after-close measurements are necessary. Merely adding them to repack’s result will not complete the pilot instrumentation:

- The job copies only a fixed whitelist of repack fields into progress/done records (`:462–465`).
- `close_increment()` reads the done record and still computes `final_used_bytes - max_used_bytes` (`:614–622`).
- On an exception, `Job.repack()` discards its captured stdout (`:540–547`).
- `write_failure()` does not retain `OverrunStop.result` (`:524–527`), so the new final-over-limit result is also lost from the job evidence.

Consequently, **the failure case in which the allowance proves insufficient can lose precisely the measurements the pilot was supposed to obtain**.

Finish the known follow-up end-to-end: preserve the explicit pre/post-close values in ordinary records and in failure evidence. Do not require a successful done record or throughput comparison to retrieve them.

### 6. [MINOR] A zero-sample loader pass raises instead of becoming inconclusive

**Source:** `job_repack.py:674–691`.

If iteration yields no batches, `each` remains empty. The percentile calls through `pick()` then raise `IndexError` before `pilot_compare()` can apply its sample-count validity rule.

This fails closed—it cannot produce a false valid comparison—but produces `error`, not the promised `pilot_inconclusive`. Return empty/null percentile values so the zero-count result reaches the validity check.

## What v3 findings are now fixed or appropriately scoped?

| Finding | Disposition |
|---|---|
| Group/dataset attributes and shared copied objects | **Addressed by preflight restriction** for traversed manifest objects: `repack_h5.py:164–197`. This removes those specific amplification cases, but does not establish the entire bound. |
| Initialization before any limit decision | **Advertised pre-creation check added:** `repack_h5.py:249–254`. |
| Final over-limit result returned as success | **Fixed:** `repack_h5.py:279–295`. Failure telemetry still needs the wiring described above. |
| Original-side external/soft links | **Fixed in verification:** `verify_repack.py:259–264, 286–302`; rejected links are not dereferenced. |
| Ordinary reserved-log, close or measurement failure loses identity | **Fixed after successful identity recording:** `job_repack.py:423–447`, with identity included by `end()` at `:255–258`. Reconciliation logging remains the exception. |
| Missing output makes HELD residue uncloseable | **Fixed on the successful mkdir/hold path:** `job_repack.py:516–538`. The existing empty directory is compatible with the ledger’s retained-residue closure procedure. |
| Restart records accept different table/manifest pins | **Fixed:** `job_repack.py:375–382`. Restart still means a fresh job/deployment/start identity, not reuse of the same exclusive files. |
| Residency measured before setup; invalid counts/order accepted | **Fixed for normally returned passes:** timing-boundary probe at `job_repack.py:675–676`, validity checks at `:598–609`, actual index comparison at `:688`. |
| Incomparable estimated MB/s treated as primary | **Fixed:** samples/s is primary at `job_repack.py:608–609, 689–690`. The result remains a threshold-qualified loader diagnostic, not proof of equally cold requested pages or training speed-up. |

The documented empirical treatment of close growth and filesystem rounding is reasonable **as an experiment**, once the measurements survive failure. It is not an enforced allocation ceiling. Likewise, declared memory and multiprocessing footprint remain measured/deferred scope, rather than newly proven bounds; the actual restarted-training manifest gate remains a separate pre-training requirement.

## One-root pilot decision

On the normal closed, stable-output path, I found **no new intentional settlement of a measured value above \(R\)**: the commit-side and hold-side checks remain at `job_repack.py:441–447, 528–538`. The remaining danger is **over-\(R\) residue that cannot be settled through the approved path**, plus the reconciliation-recording hole—not a server deliberately accepting an over-\(R\) amount.

Before approving this packet’s one-root pilot, I would require:

1. Resolve the allocation terms admitted by preflight but omitted from the claimed bound.
2. Close the reconciled-reserve logging hole.
3. Complete the acknowledged close-growth follow-up through both success and failure reporting.

The cross-tag lock defect can be excluded operationally for a **single, non-overlapping pilot**, but must not be represented as fixed. No visible new write-open or deletion of original HDF5 files was introduced by these changes.
