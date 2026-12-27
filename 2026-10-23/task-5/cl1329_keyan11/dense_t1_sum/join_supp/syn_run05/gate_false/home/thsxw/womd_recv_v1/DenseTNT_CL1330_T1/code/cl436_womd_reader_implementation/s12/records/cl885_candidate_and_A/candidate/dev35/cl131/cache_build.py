"""Tool 1: dev action-input cache (label-free).

Per window of the registered list: S0 agent/map tensors exactly as stored in the H5 record (whitelisted fields only),
the outside candidates E_w with their native rows (native_rows.recompute), N_w, L_w = max(N_w - K, 0), and
history-only per-object features.  T1 is checked here: S0 rebuilt from the recomputed rows by provenance slot ids
must equal the H5 tensors bit for bit, which is also what shows E_w rows went through the same transform.
Windows without an H5 ego record (the 783 coverage gap, A5) get N_w/L_w from the scene alone and no tensors.
"""
import argparse
import csv
import gzip
import io
import json
import os
import sys

import numpy as np

from . import native_rows as NR
from .common import (load_json, read_bytes, A, K, PAST, CUR, AGENT_FIELDS, WINDOW_FIELDS, H5_INPUT_WHITELIST, T1_FIELDS, BlindRefused,
                     InvariantFailed, append_jsonl, atomic_write_bytes, atomic_write_json, guard_path, read_jsonl,
                     sha256_file, sha256_json, shard_key, tools_sha256, window_id)
from .semantics import arrays_equal

CACHE_VERSION = 'cl131-cache-1'


class H5InputSource:
    """Reads only whitelisted datasets of a group; future fields are never opened."""

    def __init__(self, path):
        import h5py  # server only
        self.path = guard_path(path)
        self._f = h5py.File(path, 'r')
        self.opened = []

    def read(self, group, fields):
        bad = set(fields) - H5_INPUT_WHITELIST
        if bad:
            raise BlindRefused('label-free step asked for non-whitelisted H5 fields %s' % sorted(bad))
        g = self._f[group]
        out = {}
        for f in fields:
            v = g[f][()]
            if isinstance(v, bytes):
                v = v.decode('utf-8')
            out[f] = v
            self.opened.append((group, f))
        return out

    def close(self):
        self._f.close()


class DictInputSource:
    """Same interface over an in-memory {group: record} (synthetic fixtures)."""

    def __init__(self, records):
        self.records = records
        self.opened = []

    def read(self, group, fields):
        bad = set(fields) - H5_INPUT_WHITELIST
        if bad:
            raise BlindRefused('label-free step asked for non-whitelisted H5 fields %s' % sorted(bad))
        out = {}
        for f in fields:
            v = self.records[group][f]
            out[f] = v.decode('utf-8') if isinstance(v, bytes) else (np.array(v) if isinstance(v, np.ndarray) else v)
            self.opened.append((group, f))
        return out

    def close(self):
        pass


def read_window_list(path):
    guard_path(path)
    opener = gzip.open if path.endswith('.gz') else open
    with opener(path, 'rt', encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))
    out = []
    for r in rows:
        out.append({'window_id': window_id(r['recording_id'], r['actual_anchor_timestamp_us']),
                    'vehicle_day': r['vehicle_day'], 'recording_id': r['recording_id'],
                    'anchor_us': int(r['actual_anchor_timestamp_us'])})
    ids = [r['window_id'] for r in out]
    if len(set(ids)) != len(ids):
        raise InvariantFailed('window list has duplicate window ids')
    return out


def read_manifest(path):
    m = load_json(guard_path(path))
    by_key = {}
    for s in m['scenes']:
        by_key[(s['recording_id'], int(s['actual_anchor_timestamp_us']))] = s
    return by_key


def read_provenance(path):
    by_scene = {}
    for line in read_jsonl(path):
        by_scene.setdefault(str(line['scenario_id']), []).append(line)
    return by_scene


def _type_code(row_trajs, row_mask):
    idx = np.flatnonzero(row_mask)
    if not len(idx):
        return 0
    onehot = row_trajs[idx[-1], 6:9]
    return int(np.argmax(onehot)) + 1 if onehot.any() else 4


def object_features(rows_by_id, ids):
    """History-only per-object features: anchor-frame distance to the ego (centre frame), anchor validity,
    number of valid history frames, type code (1 veh, 2 ped, 3 cyc, 4 other)."""
    dist, cur, nvf, typ = [], [], [], []
    for oid in ids:
        r = rows_by_id[oid]
        m = np.asarray(r['obj_trajs_mask']).astype(bool)
        cur.append(bool(m[CUR]))
        dist.append(float(np.hypot(*np.asarray(r['obj_trajs'][CUR, 0:2], dtype=np.float64))) if m[CUR] else float('nan'))
        nvf.append(int(m.sum()))
        typ.append(_type_code(np.asarray(r['obj_trajs']), m))
    return {'dist_t0_m': np.array(dist, dtype=np.float64), 'cur_valid': np.array(cur, dtype=bool),
            'hist_valid_frames': np.array(nvf, dtype=np.int16), 'type_code': np.array(typ, dtype=np.int8)}


def ego_features(s0):
    t, m = np.asarray(s0['obj_trajs'][0], dtype=np.float64), np.asarray(s0['obj_trajs_mask'][0]).astype(bool)
    speed = float(np.hypot(t[CUR, 35], t[CUR, 36])) if m[CUR] else float('nan')
    path = 0.0
    for k in range(1, PAST):
        if m[k] and m[k - 1]:
            path += float(np.hypot(t[k, 0] - t[k - 1, 0], t[k, 1] - t[k - 1, 1]))
    return {'ego_speed_t0_mps': speed, 'ego_hist_path_m': path, 'ego_hist_valid_frames': int(m.sum())}


def t1_compare(h5, rebuilt):
    res = {}
    for f in T1_FIELDS:
        res[f] = arrays_equal(h5[f], rebuilt[f])
    return res


def rebuild_s0(rec, slot_ids):
    s0 = {}
    for f in AGENT_FIELDS:
        proto = rec['rows'][slot_ids[0]][f]
        arr = np.zeros((A,) + proto.shape, dtype=proto.dtype)
        for k, oid in enumerate(slot_ids):
            if oid is not None:
                arr[k] = rec['rows'][oid][f]
        s0[f] = arr
    for f, v in rec['window'].items():
        s0[f] = np.asarray(v)
    return s0


def build_window(w, scene_entry, prov_lines, source, native_cls, read_config, scene_root=None):
    """One window -> (meta, arrays or None)."""
    path = scene_entry['path'] if scene_root is None else os.path.join(scene_root, os.path.basename(scene_entry['path']))
    raw = NR.load_scene_bytes(path, scene_entry['sha256'])
    scene, globals_seen = NR.unpickle_scene(raw)
    del raw
    sdc = str(scene['metadata']['sdc_id'])
    hist = NR.history_only(scene, PAST)
    del scene
    n_pool, n_pool_cur_invalid = NR.count_pool(hist, sdc, PAST)
    meta = dict(w, scenario_id=scene_entry['scenario_id'], scene_sha256=scene_entry['sha256'], sdc_id=sdc,
                N_w=n_pool, L_w=max(n_pool - K, 0), pool_cur_invalid=n_pool_cur_invalid, pickle_globals=globals_seen)
    ego_lines = [p for p in prov_lines if str(p['center_objects_id']) == sdc]
    if not ego_lines:
        meta['status'] = 'no_h5_record'
        return meta, None
    if len(ego_lines) != 1:
        raise InvariantFailed('%s: %d ego provenance lines' % (w['window_id'], len(ego_lines)))
    line = ego_lines[0]
    slot_ids = [None if x is None else str(x) for x in line['slot_object_ids']]
    if len(slot_ids) != A or slot_ids[0] != sdc:
        raise InvariantFailed('%s: provenance slots %r' % (w['window_id'], slot_ids))
    h5 = source.read(line['group_name'], AGENT_FIELDS + WINDOW_FIELDS + ('center_objects_id', 'scenario_id'))
    if str(h5['center_objects_id']) != sdc or str(h5['scenario_id']) != scene_entry['scenario_id']:
        raise InvariantFailed('%s: H5 group %s is not this scene/ego' % (w['window_id'], line['group_name']))
    t1 = None
    attempts = {}
    for centers in ('ego', 'native'):
        try:
            rec = NR.recompute(native_cls, read_config, hist, sdc, centers=centers)
        except InvariantFailed as exc:   # e.g. the writer's filter drops this ego: recorded, judged below as a T1 failure
            attempts[centers] = {'error': str(exc)}
            continue
        rebuilt = rebuild_s0(rec, slot_ids)
        t1 = t1_compare(h5, rebuilt)
        attempts[centers] = {'t1_failed_fields': sorted(k for k, v in t1.items() if not v)}
        if 'map_polylines' in attempts[centers]['t1_failed_fields']:
            a = np.asarray(h5['map_polylines']).reshape(len(h5['map_polylines']), -1)
            b = np.asarray(rebuilt['map_polylines']).reshape(len(rebuilt['map_polylines']), -1)
            attempts[centers]['map_polyline_multiset_equal'] = sorted(r.tobytes() for r in a) == sorted(r.tobytes() for r in b)
        if all(t1.values()):
            break
    if t1 is None:
        meta.update(status='t1_fail', problems=['no recompute succeeded'], t1_attempts=attempts)
        return meta, None
    order = rec['order']
    nv = sum(1 for x in slot_ids if x is not None)
    meta.update(h5_group=line['group_name'], slot_ids=slot_ids, n_valid=nv, t1=t1, t1_centers=rec['centers'],
                provenance_n_valid=int(line['n_valid_slots']), t1_attempts=attempts)
    pool = [o for o in order if o != sdc]
    problems = []
    if len(pool) != n_pool:
        problems.append('recomputed pool %d != scene count %d' % (len(pool), n_pool))
    if nv != min(len(order), A) or int(line['n_valid_slots']) != nv:
        problems.append('n_valid %d, provenance %s, recomputed objects %d' % (nv, line['n_valid_slots'], len(order)))
    if not set(slot_ids[:nv]) <= set(order):
        problems.append('S0 ids not in the recomputed history-valid set')
    if not all(t1.values()):
        problems.append('T1 failed: %s' % sorted(k for k, v in t1.items() if not v))
    if problems:
        meta.update(status='t1_fail', problems=problems)
        return meta, None
    in_s0 = set(slot_ids[:nv])
    cand_ids = sorted((o for o in pool if o not in in_s0), key=lambda s: s.encode('utf-8'))
    if len(cand_ids) != meta['L_w']:
        raise InvariantFailed('%s: |E_w| %d != L_w %d' % (w['window_id'], len(cand_ids), meta['L_w']))
    s0 = {f: np.asarray(h5[f]) for f in AGENT_FIELDS}
    arrays = {'s0_' + f: s0[f] for f in AGENT_FIELDS}
    for f in WINDOW_FIELDS:
        arrays['w_' + f] = np.asarray(h5[f])
    for f in AGENT_FIELDS:
        proto = s0[f][0]
        c = np.zeros((len(cand_ids),) + proto.shape, dtype=proto.dtype)
        for j, oid in enumerate(cand_ids):
            c[j] = rec['rows'][oid][f]
        arrays['cand_' + f] = c
    feat_ids = slot_ids[1:nv] + cand_ids
    for k, v in object_features(rec['rows'], feat_ids).items():
        arrays['feat_' + k] = v
    meta.update(status='cached', cand_ids=cand_ids, feat_ids=feat_ids, n_occ=nv - 1,
                cand_cur_invalid=int(sum(1 for o in cand_ids if not np.asarray(rec['rows'][o]['obj_trajs_mask'])[CUR])),
                **ego_features(s0))
    return meta, arrays


def npz_bytes(arrays):
    buf = io.BytesIO()
    np.savez(buf, **arrays)
    return buf.getvalue()


def load_window(cache_dir, row):
    """Verified read of one cached window: (meta, arrays)."""
    mp, ap = os.path.join(cache_dir, row['meta_file']), os.path.join(cache_dir, row['npz_file']) if row.get('npz_file') else None
    if sha256_file(mp) != row['meta_sha256']:
        raise InvariantFailed('cache meta SHA mismatch: %s' % mp)
    meta = load_json(mp)
    arrays = None
    if ap:
        if sha256_file(ap) != row['npz_sha256']:
            raise InvariantFailed('cache shard SHA mismatch: %s' % ap)
        with np.load(ap, allow_pickle=False) as z:
            arrays = {k: z[k] for k in z.files}
    return meta, arrays


def cache_index(cache_dir):
    header = load_json(os.path.join(cache_dir, 'HEADER.json'))
    rows = {r['window_id']: r for r in read_jsonl(os.path.join(cache_dir, 'WINDOWS.jsonl'))}
    return header, rows


def _verified(cache_dir, row):
    try:
        load_window(cache_dir, row)
        return True
    except (InvariantFailed, OSError, ValueError):
        return False


def build_cache(out_dir, windows, manifest, provenance, source, native_cls, read_config, header_extra, scene_root=None,
                log=print):
    """Resumable: windows already listed with verifying SHAs are skipped."""
    os.makedirs(guard_path(out_dir), exist_ok=True)
    os.makedirs(os.path.join(out_dir, 'w'), exist_ok=True)
    header = dict(header_extra, version=CACHE_VERSION, tools_sha256=tools_sha256(), K=K, A=A)
    hp = os.path.join(out_dir, 'HEADER.json')
    if os.path.exists(hp):
        old = load_json(hp)
        if sha256_json(old) != sha256_json(header):
            raise InvariantFailed('cache dir %s holds a cache with a different header; use a new directory' % out_dir)
    else:
        atomic_write_json(hp, header)
    done = {r['window_id']: r for r in read_jsonl(os.path.join(out_dir, 'WINDOWS.jsonl'))}
    stats = {'skipped': 0, 'built': 0, 'repaired': 0}
    for w in windows:
        wid = w['window_id']
        if wid in done and _verified(out_dir, done[wid]):
            stats['skipped'] += 1
            continue
        if wid in done:
            stats['repaired'] += 1
        entry = manifest.get((w['recording_id'], w['anchor_us']))
        if entry is None:
            raise InvariantFailed('%s: no scene in the manifest' % wid)
        meta, arrays = build_window(w, entry, provenance.get(str(entry['scenario_id']), []), source, native_cls, read_config,
                                    scene_root)
        key = shard_key(wid)
        row = {'window_id': wid, 'status': meta['status'], 'meta_file': 'w/%s.json' % key}
        if arrays is not None:
            row['npz_file'] = 'w/%s.npz' % key
            row['npz_sha256'] = atomic_write_bytes(os.path.join(out_dir, row['npz_file']), npz_bytes(arrays))
        row['meta_sha256'] = atomic_write_json(os.path.join(out_dir, row['meta_file']), meta)
        append_jsonl(os.path.join(out_dir, 'WINDOWS.jsonl'), row)
        stats['built'] += 1
        log('%s %s N=%d L=%d' % (wid, meta['status'], meta['N_w'], meta['L_w']))
    return stats


def main(argv=None):
    ap = argparse.ArgumentParser(description='CL131 tool 1: label-free dev action-input cache')
    ap.add_argument('--out', required=True)
    ap.add_argument('--split', required=True, choices=('dev', 'train', 'synthetic'))
    ap.add_argument('--window-list', required=True)
    ap.add_argument('--scene-manifest', required=True)
    ap.add_argument('--scene-root', help='directory holding the scene files when they are not at the manifest path')
    ap.add_argument('--provenance', required=True)
    ap.add_argument('--h5', required=True)
    ap.add_argument('--h5-sha256', help='expected SHA of the H5 file; hashed before use when given')
    ap.add_argument('--read-config', required=True)
    ap.add_argument('--unitraj-root', required=True)
    ap.add_argument('--provenance-base-dataset', required=True)
    ap.add_argument('--provenance-base-dataset-sha256', required=True,
                    help='SHA of the writer that built this H5 (old dev H5: 8eb457b6...; CL133 dev H5: 651d3030...); '
                         'the file is refused unless it hashes to this value')
    ap.add_argument('--windows', help='file with one window id per line (default: all)')
    ap.add_argument('--first', type=int)
    a = ap.parse_args(argv)
    for p in (a.out, a.window_list, a.scene_manifest, a.provenance, a.h5, a.read_config):
        guard_path(p)
    if sha256_file(a.read_config) != NR.READ_CONFIG_SHA256:
        raise SystemExit('read config SHA differs from the bound c99862...')
    read_config = load_json(a.read_config)
    windows = read_window_list(a.window_list)
    if a.windows:
        want = [l.strip() for l in open(a.windows, encoding='utf-8') if l.strip()]
        by = {w['window_id']: w for w in windows}
        windows = [by[x] for x in want]
    if a.first:
        windows = windows[:a.first]
    h5_sha = sha256_file(a.h5) if a.h5_sha256 else None
    if a.h5_sha256 and h5_sha != a.h5_sha256:
        raise SystemExit('H5 SHA differs')
    native_cls, native_sha = NR.load_native_class(a.unitraj_root, a.provenance_base_dataset, a.provenance_base_dataset_sha256)
    header = {'split': a.split, 'window_list_sha256': sha256_file(a.window_list),
              'scene_manifest_sha256': sha256_file(a.scene_manifest), 'provenance_sha256': sha256_file(a.provenance),
              'h5_path': a.h5, 'h5_sha256': h5_sha, 'read_config_sha256': NR.READ_CONFIG_SHA256,
              'native_base_dataset_sha256': native_sha}
    source = H5InputSource(a.h5)
    try:
        stats = build_cache(a.out, windows, read_manifest(a.scene_manifest), read_provenance(a.provenance), source,
                            native_cls, read_config, header, a.scene_root)
    finally:
        source.close()
    print(json.dumps(stats))
    print('h5_fields_opened', sorted({f for _, f in source.opened}))


if __name__ == '__main__':
    sys.exit(main())
