"""MTR nuPlan development inputs for every registered window: scene store on 241 -> accepted single-window entry -> one input per window.

The accepted single-window program run_raw_window.py (b08156c4) is imported unchanged: its native_class and process_once do the
preprocessing, its Config binding fixes the settings.  Only the source differs: the archived scene (bytes checked against the scene
manifest, restricted unpickler) instead of the raw packet.  Everything after the anchor frame is set to zero in memory right after the
scene is opened, only frames 0..20 are handed on, and future frames are local zeros exactly as in the single-window program.  Scene
metadata that could be future derived (object_summary, tracks_to_predict, ...) is never read: names are listed, values are not.

usage (see FACTS for every path and digest):
  build_dev_inputs.py run --facts F --facts-sha256 H --registration R --registration-sha256 H --select a1|fixed32|all --out DIR [--workers N]
  build_dev_inputs.py packet --facts F --facts-sha256 H --out DIR        (the raw packet of a1 through the same code on this machine)
Out: windows/<window_id>/{history.npz,INPUT.json}, WINDOWS.jsonl, RESULT.json.  A window that differs from its references stops the run.
"""
import argparse
import hashlib
import json
import multiprocessing
import os
import re
import sys
import time
import traceback
from pathlib import Path

sys.dont_write_bytecode = True
import numpy as np

HERE = Path(__file__).resolve().parents[1]
SOURCE = HERE / 'label_free_entry/real_window/mtr_source_readback'
sys.path.insert(0, str(SOURCE))
PAST, FUTURE, SLOTS, FIXED = 21, 60, 32, 32
STATE = ('position', 'heading', 'velocity', 'valid', 'length', 'width', 'height')
BLOCKED = re.compile(r'truth|sealed|heldout|held_out|confirmation|judge?ment', re.I)
G = {}


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def bound_json(path, want):
    data = Path(path).read_bytes()
    if hashlib.sha256(data).hexdigest() != want:
        raise ValueError('digest differs: %s' % path)
    return json.loads(data)


def save_json(path, value):
    tmp = str(path) + '.part'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(value, f, indent=1, sort_keys=True, ensure_ascii=False)
        f.write('\n')
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def setup(facts):
    """Load the accepted program and the scene reader; all source digests are checked first."""
    for rel, want in facts['package_sha256'].items():
        if sha_file(HERE / rel) != want:
            raise ValueError('package file differs: ' + rel)
    import torch
    torch.set_num_threads(int(facts['threads']))
    import run_raw_window as R
    from cl131 import native_rows as N
    binding = R.read(SOURCE / 'CONFIG_BINDING.json')
    cls, maptypes = R.native_class(binding)
    cfg = binding['resolved_read_settings']
    if (cfg['past_len'], cfg['future_len'], cfg['max_num_agents'], cfg['starting_frame']) != (PAST, FUTURE, SLOTS, 0):
        raise ValueError('read settings')
    G.update(R=R, N=N, cls=cls, maptypes=maptypes, cfg=cfg, facts=facts, torch=torch)
    return G


def scene_path(row):
    name = row['export_name']
    if '/' in name or not row['path'].endswith('/scenarios/' + name) or BLOCKED.search(row['path']):
        raise ValueError('scene path')
    root = Path(G['facts']['scene_root']).resolve()
    path = (root / 'scenarios' / name).resolve()
    if path.parent != root / 'scenarios' or BLOCKED.search(str(path)):
        raise ValueError('scene escaped its root')
    return path


def history_scene(row):
    """The archived scene as the single-window program's scene dict, history only."""
    N = G['N']
    raw = N.load_scene_bytes(str(scene_path(row)), row['sha256'])
    full, _ = N.unpickle_scene(raw)
    hist = N.history_only(full, PAST)
    del raw, full
    meta = hist['metadata']
    if str(meta['scenario_id']) != row['scenario_id'] or str(meta['sdc_id']) != 'ego':
        raise ValueError('scene identity')
    ts = np.asarray(meta['ts'])[:PAST]
    if ts.shape != (PAST,) or not np.array_equal(ts, np.asarray([i * 0.1 for i in range(PAST)])):
        raise ValueError('metadata.ts is not the nominal 0.1 s clock: %r' % ts.tolist())
    tracks, dtypes = {}, {}
    for oid, tr in hist['tracks'].items():
        state = {}
        for f in STATE:
            a = np.asarray(tr['state'][f])
            if a.shape[0] < PAST or np.any(a[PAST:] != 0):
                raise ValueError('future left in memory')
            a = a[:PAST]
            state[f] = np.concatenate((a, np.zeros((FUTURE,) + a.shape[1:], dtype=a.dtype)), axis=0)
            dtypes.setdefault(f, set()).add(str(a.dtype) + str(list(a.shape[1:])))
        tracks[str(oid)] = {'type': tr['type'] or 'UNSET', 'state': state}
    if len(tracks) != len(hist['tracks']):
        raise ValueError('object ids collide as strings')
    maps, mtypes = {}, {}
    for key, v in hist['map_features'].items():
        if v['type'] not in G['maptypes']:
            raise ValueError('unresolved map type symbol: %s' % v['type'])
        mtypes[v['type']] = mtypes.get(v['type'], 0) + 1
        v = dict(v)
        for f in ('polyline', 'polygon', 'position'):
            if f in v:
                dtypes.setdefault('map_' + f, set()).add(str(np.asarray(v[f]).dtype))
                v[f] = np.asarray(v[f], dtype=np.float64)
        maps[key] = v
    scene = {'tracks': tracks, 'map_features': maps, 'dynamic_map_states': {},
             'metadata': {'scenario_id': row['scenario_id'], 'sdc_id': 'ego', 'dataset': 'nuplan',
                          'ts': np.asarray([i * 0.1 for i in range(PAST)]), 'tracks_to_predict': {'ego': {}}}}
    types = {}
    for t in tracks.values():
        types[t['type']] = types.get(t['type'], 0) + 1
    facts = dict(tracks=len(tracks), object_types=types, map_types=mtypes, map_features=len(maps),
                 archive_dtypes={k: sorted(v) for k, v in dtypes.items()}, metadata_names=sorted(map(str, meta)),
                 dataset_name_in_archive=str(meta.get('dataset')), map_center_in_archive='map_center' in meta)
    return scene, facts


def project(scene):
    """Same two passes and the same array layout as run_raw_window.main."""
    R, cls, cfg = G['R'], G['cls'], G['cfg']
    entry = R.entry
    native, native_ids, trace = R.process_once(cls, cfg, scene)
    full, allids, _ = R.process_once(cls, dict(cfg, max_num_agents=len(scene['tracks'])), scene)
    pool = {oid: j for j, oid in enumerate(allids) if oid is not None}
    candidates = sorted(set(pool) - set(native_ids), key=lambda x: x.encode('utf-8'))
    for j, oid in enumerate(native_ids):
        for f in entry.AGENT_FIELDS:
            if oid is not None and native[f][j].tobytes() != full[f][pool[oid]].tobytes():
                raise ValueError('a native row depends on the capacity: %s %s' % (oid, f))
    arrays = {'s0_' + f: native[f] for f in entry.AGENT_FIELDS}
    arrays.update({'cand_' + f: np.stack([full[f][pool[o]] for o in candidates]) if candidates else native[f][:0].copy()
                   for f in entry.AGENT_FIELDS})
    arrays.update({'w_' + f: np.asarray(native[f]) for f in entry.WINDOW_FIELDS})
    return arrays, [None if o is None else str(o) for o in native_ids], [str(o) for o in candidates], int(native['center_objects_type']), int(trace['valid_past_mask'].sum())


def compare_rows(arrays, cache_file, want):
    """Bitwise comparison of the agent rows with the accepted Wayformer cache (its native rows were checked against the H5)."""
    if sha_file(cache_file) != want:
        raise ValueError('cache shard digest')
    out = {}
    with np.load(cache_file, allow_pickle=False) as z:
        for f in G['R'].entry.AGENT_FIELDS:
            for p in ('s0_', 'cand_'):
                a, b = arrays[p + f], z[p + f]
                out[p + f] = bool(a.dtype == b.dtype and a.shape == b.shape and a.tobytes() == b.tobytes())
    return out


def write_window(directory, arrays, meta):
    directory.mkdir(parents=True)
    np.savez(directory / 'history.npz', **arrays)
    manifest = {'version': 'mtr-history-membership-1',
                'producer': 'build_dev_inputs.py: run_raw_window.py b08156c4 definitions on the archived development scene, history only',
                'windows': [{'file': 'history.npz', 'sha256': sha_file(directory / 'history.npz'), 'meta': meta}]}
    save_json(directory / 'INPUT.json', manifest)
    want = sha_file(directory / 'INPUT.json')
    _, back = G['R'].entry.load_input(directory / 'INPUT.json', want)     # full contract check on the written bytes
    got = back[0][1]
    if set(got) != set(arrays) or any(got[k].tobytes() != np.asarray(arrays[k]).tobytes() for k in got):
        raise ValueError('readback differs')
    return want, manifest['windows'][0]['sha256']


def one(job):
    i, row, ref, out = job
    t = time.time()
    try:
        key = ref['key']
        if (key['recording_id'], key['anchor_us'], key['center_id']) != (row['recording_id'], int(row['actual_anchor_timestamp_us']), 'ego'):
            raise ValueError('window and scene order differ')
        scene, facts = history_scene(row)
        arrays, slots, cands, ctype, valid = project(scene)
        meta = {'window_id': ref['window_id'], 'target_id': 'ego', 'slot_ids': slots, 'cand_ids': cands, 'center_objects_type': ctype,
                'dataset_name': 'nuplan', 'frame': G['R'].entry.FRAME, 'window_key': key, 'scenario_id': row['scenario_id'],
                'source_scene_sha256': row['sha256']}
        want, npz = write_window(Path(out) / 'windows' / ref['window_id'], arrays, meta)
        rows = compare_rows(arrays, Path(G['facts']['cache_dir']) / (ref['window_id'] + '.npz'), ref['shard_sha256'])
        ok = slots == ref['slot_ids'] and cands == ref['candidate_ids']
        return dict(index=i, window_id=ref['window_id'], input_sha256=want, history_sha256=npz, bytes=os.path.getsize(Path(out) / 'windows' / ref['window_id'] / 'history.npz'),
                    members_equal_cache=ok, rows_equal_cache=rows, all_equal=ok and all(rows.values()), n_slots=sum(s is not None for s in slots),
                    n_candidates=len(cands), history_valid=valid, seconds=round(time.time() - t, 2), **facts)
    except Exception as e:
        return dict(index=i, window_id=ref['window_id'], error=repr(e), trace=traceback.format_exc()[-1500:])


def init(facts):
    setup(facts)


def select(scenes, windows, which):
    if len(scenes) != len(windows):
        raise ValueError('scene and window counts differ')
    n = len(windows)
    return {'a1': [0], 'fixed32': [k * n // FIXED for k in range(FIXED)], 'all': list(range(n))}[which]


def run(a, facts):
    reg = bound_json(a.registration, a.registration_sha256)
    if (reg.get('event'), reg.get('host'), reg.get('labels')) != ('MTR nuPlan development input build, not a read', 241, 'none') or a.select not in reg['selections'] \
            or reg['facts_sha256'] != a.facts_sha256:
        raise ValueError('no build registration for this selection')
    setup(facts)
    scenes = bound_json(facts['scene_manifest'], facts['scene_manifest_sha256'])['scenes']
    index = bound_json(Path(facts['cache_dir']) / 'INDEX.json', facts['cache_index_sha256'])
    chosen = select(scenes, index['windows'], a.select)
    out = Path(a.out)
    out.mkdir(parents=True)
    begun = time.time()
    jobs = [(i, scenes[i], index['windows'][i], str(out)) for i in chosen]
    rows, bad = [], []
    with multiprocessing.get_context('spawn').Pool(a.workers, initializer=init, initargs=(facts,)) as pool, open(out / 'WINDOWS.jsonl', 'w', encoding='utf-8') as f:
        for r in pool.imap(one, jobs, chunksize=1):
            rows.append(r)
            f.write(json.dumps(r, sort_keys=True, ensure_ascii=False) + '\n')
            f.flush()
            if 'error' in r or not r['all_equal']:
                bad.append(r['index'])
                if 'error' in r or a.select != 'a1':
                    pool.terminate()
                    break
            if len(rows) % 100 == 0:
                print(json.dumps({'done': len(rows), 'of': len(jobs), 'seconds': round(time.time() - begun)}), flush=True)
    finish(out, a, facts, rows, bad, len(jobs), begun)
    return 0 if not bad and len(rows) == len(jobs) else 3


def finish(out, a, facts, rows, bad, n, begun):
    good = [r for r in rows if 'error' not in r]
    summed = {}
    for name in ('object_types', 'map_types'):
        for r in good:
            for k, v in r[name].items():
                summed.setdefault(name, {})[k] = summed.get(name, {}).get(k, 0) + v
    result = dict(status='PASS' if not bad and len(rows) == n else 'STOPPED', selection=a.select, windows=n, written=len(good), bad=bad, seconds=round(time.time() - begun, 1),
                  workers=a.workers, bytes=sum(r['bytes'] for r in good), totals=summed, facts_sha256=a.facts_sha256, registration_sha256=a.registration_sha256,
                  windows_jsonl_sha256=sha_file(out / 'WINDOWS.jsonl'), program_sha256=sha_file(__file__), numpy=np.__version__, torch=G['torch'].__version__,
                  python=sys.version.split()[0], threads=facts['threads'], sum_seconds=round(sum(r['seconds'] for r in good), 1),
                  inputs_sha256=hashlib.sha256(''.join(r['input_sha256'] + '\n' for r in good).encode()).hexdigest(),
                  n_slots_below_32=sum(r['n_slots'] < 32 for r in good), candidates=sum(r['n_candidates'] for r in good))
    save_json(out / 'RESULT.json', result)
    print(json.dumps(result, sort_keys=True, ensure_ascii=False), flush=True)


def packet(a, facts):
    """The accepted raw packet of a1 on this machine: separates a machine or library effect from a source effect."""
    setup(facts)
    R = G['R']
    src = R.verify_packet()
    scene, order, _ = R.source_scene(src, G['maptypes'])
    arrays, slots, cands, ctype, _ = project(scene)
    out = Path(a.out)
    out.mkdir(parents=True)
    np.savez(out / 'history.npz', **arrays)
    save_json(out / 'PACKET.json', dict(slot_ids=slots, cand_ids=cands, center_objects_type=ctype, source_order=order,
                                        history_npz_sha256=sha_file(out / 'history.npz'), numpy=np.__version__, torch=G['torch'].__version__))
    print('PACKET', sha_file(out / 'history.npz'))
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode', choices=('run', 'packet'))
    p.add_argument('--facts', required=True)
    p.add_argument('--facts-sha256', required=True)
    p.add_argument('--registration')
    p.add_argument('--registration-sha256')
    p.add_argument('--select', choices=('a1', 'fixed32', 'all'))
    p.add_argument('--out', required=True)
    p.add_argument('--workers', type=int, default=1)
    a = p.parse_args()
    if BLOCKED.search(a.out):
        raise SystemExit('REFUSED: out path')
    facts = bound_json(a.facts, a.facts_sha256)
    return run(a, facts) if a.mode == 'run' else packet(a, facts)


if __name__ == '__main__':
    sys.exit(main())
