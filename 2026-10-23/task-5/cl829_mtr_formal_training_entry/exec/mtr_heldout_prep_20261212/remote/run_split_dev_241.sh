nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
set -eu
umask 077
D=/home/thsxw/cl829_mtr_input_split_r1
SRC=/home/thsxw/cl829_mtr_dev_input_20261212/package_r1
A=$(df -B1 --output=avail /home/thsxw | tail -1); echo avail $A
[ "$A" -gt 60000000000 ]
date -Is
test ! -e $D
mkdir $D
cp -r $SRC $D/package
chmod -R u+w $D/package
cd $D/package
cat > tools/build_inputs_split.py <<'EOF_0'
"""MTR nuPlan inputs of one split (dev | heldout) for every window of its scene manifest; derived from build_dev_inputs.py 5287d048.

Differences: the window list, its order and the window ids come from the scene manifest alone; the member reference is the 14-slot AutoBot
cache of the split (first 14 objects and the set of all objects); a held-out build needs a release file named by digest in the registration and
opens nothing before that check; standard output carries counts and digests only.

The accepted single-window program run_raw_window.py (b08156c4) is imported unchanged: its native_class and process_once do the
preprocessing, its Config binding fixes the settings.  Only the source differs: the archived scene (bytes checked against the scene
manifest, restricted unpickler) instead of the raw packet.  Everything after the anchor frame is set to zero in memory right after the
scene is opened, only frames 0..20 are handed on, and future frames are local zeros exactly as in the single-window program.  Scene
metadata that could be future derived (object_summary, tracks_to_predict, ...) is never read: names are listed, values are not.

usage: build_inputs_split.py --facts F --facts-sha256 H --registration R --registration-sha256 H --select fixed32|all --out DIR [--workers N]
Out: windows/<window_id>/{history.npz,INPUT.json}, WINDOWS.jsonl, RECEIPT.json.  A window that differs from its reference stops the run.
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
BLOCKED = {'dev': re.compile(r'truth|sealed|heldout|held_out|confirmation|judge?ment', re.I), 'heldout': re.compile(r'truth|sealed|confirmation|judge?ment', re.I)}
EVENT = {'dev': 'MTR nuPlan development input build, not a read', 'heldout': 'MTR nuPlan held-out input build, not a read'}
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
    if '/' in name or not row['path'].endswith('/scenarios/' + name):
        raise ValueError('scene path')
    root = Path(G['facts']['scene_root']).resolve()
    path = (root / 'scenarios' / name).resolve()
    if path.parent != root / 'scenarios' or BLOCKED[G['facts']['split']].search(str(path)):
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


def window_key(row):
    key = {'recording_id': row['recording_id'], 'anchor_us': int(row['actual_anchor_timestamp_us']), 'center_id': 'ego'}
    text = json.dumps(key, ensure_ascii=False, allow_nan=False, sort_keys=True, separators=(',', ':'))
    return key, hashlib.sha256(text.encode('utf-8')).hexdigest()


def reference_rows(facts):
    """Object ids of the split's 14-slot cache: composite key -> its index row."""
    root, out = Path(facts['reference_cache']), {}
    raw = (root / 'WINDOWS.jsonl').read_bytes()
    if hashlib.sha256(raw).hexdigest() != facts['reference_windows_sha256']:
        raise ValueError('reference cache index')
    for line in raw.decode('utf-8').splitlines():
        r = json.loads(line)
        out[r['window_id']] = {'meta_file': r['meta_file'], 'meta_sha256': r['meta_sha256']}
    return out


def same_members(slots, cands, ref):
    """The 14-slot predictor sees the same scene: same nearest 14 objects in the same order, same set of all objects."""
    data = (Path(G['facts']['reference_cache']) / ref['meta_file']).read_bytes()
    if hashlib.sha256(data).hexdigest() != ref['meta_sha256']:
        raise ValueError('reference meta digest')
    m = json.loads(data)
    ours = [s for s in slots[1:] if s is not None] + list(cands)
    theirs = [s for s in m['slot_ids'][1:] if s is not None] + list(m['cand_ids'])
    return slots[0] == m['slot_ids'][0] and ours[:14] == theirs[:14] and sorted(ours) == sorted(theirs) and len(set(ours)) == len(ours)


def write_window(directory, arrays, meta):
    directory.mkdir(parents=True)
    np.savez(directory / 'history.npz', **arrays)
    manifest = {'version': 'mtr-history-membership-1',
                'producer': 'build_inputs_split.py: run_raw_window.py b08156c4 definitions on the archived %s scene, history only' % G['facts']['split'],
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
        key, wid = window_key(row)
        scene, facts = history_scene(row)
        arrays, slots, cands, ctype, valid = project(scene)
        meta = {'window_id': wid, 'target_id': 'ego', 'slot_ids': slots, 'cand_ids': cands, 'center_objects_type': ctype,
                'dataset_name': 'nuplan', 'frame': G['R'].entry.FRAME, 'window_key': key, 'scenario_id': row['scenario_id'],
                'source_scene_sha256': row['sha256']}
        want, npz = write_window(Path(out) / 'windows' / wid, arrays, meta)
        return dict(index=i, window_id=wid, input_sha256=want, history_sha256=npz, bytes=os.path.getsize(Path(out) / 'windows' / wid / 'history.npz'),
                    members_equal_reference=same_members(slots, cands, ref), n_slots=sum(s is not None for s in slots),
                    n_candidates=len(cands), history_valid=valid, seconds=round(time.time() - t, 2), **facts)
    except Exception as e:
        return dict(index=i, window_id=window_key(row)[1], error=repr(e), trace=traceback.format_exc()[-1500:])


def init(facts):
    setup(facts)


def authorised(a, facts):
    """Checked before the scene manifest, the reference cache or any scene is opened."""
    reg = bound_json(a.registration, a.registration_sha256)
    split = facts['split']
    if (reg.get('event'), reg.get('split'), reg.get('host'), reg.get('labels')) != (EVENT[split], split, 241, 'none') or a.select not in reg['selections'] \
            or reg['facts_sha256'] != a.facts_sha256:
        raise SystemExit('REFUSED: registration')
    if split == 'heldout':
        path, want = reg.get('release'), reg.get('release_sha256')
        if not path or not want or not Path(path).is_file() or sha_file(path) != want:
            raise SystemExit('REFUSED: no held-out release')
        text = Path(path).read_text(encoding='utf-8')
        if facts['scene_manifest_sha256'] not in text or a.facts_sha256 not in text:
            raise SystemExit('REFUSED: the release does not name this scene manifest and these facts')
    return reg


def run(a, facts):
    authorised(a, facts)
    setup(facts)
    scenes = bound_json(facts['scene_manifest'], facts['scene_manifest_sha256'])['scenes']
    n = len(scenes)
    if n != facts['windows_total'] or len({window_key(r)[1] for r in scenes}) != n:
        raise SystemExit('REFUSED: scene count or duplicate window')
    ref = reference_rows(facts)
    ids = ['%s|%d|ego' % (r['recording_id'], int(r['actual_anchor_timestamp_us'])) for r in scenes]      # cl131.common.window_id
    if set(ids) != set(ref):
        raise SystemExit('REFUSED: the reference cache covers other windows')
    chosen = {'fixed32': [k * n // FIXED for k in range(FIXED)], 'all': list(range(n))}[a.select]
    out = Path(a.out)
    out.mkdir(parents=True)
    begun = time.time()
    jobs = [(i, scenes[i], ref[ids[i]], str(out)) for i in chosen]
    rows, bad = [], []
    with multiprocessing.get_context('spawn').Pool(a.workers, initializer=init, initargs=(facts,)) as pool, open(out / 'WINDOWS.jsonl', 'w', encoding='utf-8') as f:
        for r in pool.imap(one, jobs, chunksize=1):
            rows.append(r)
            f.write(json.dumps(r, sort_keys=True, ensure_ascii=False) + '\n')
            f.flush()
            if 'error' in r or not r['members_equal_reference']:
                bad.append(r['index'])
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
    result = dict(schema='cl829-mtr-input-build-receipt-v1', split=facts['split'], scene_manifest_sha256=facts['scene_manifest_sha256'],
                  reference_windows_sha256=facts['reference_windows_sha256'], labels_read=False, future_written=False,
                  actions=sum(1 + (r['n_slots'] - 1) * (1 + r['n_candidates']) for r in good), replaceable=sum(r['n_slots'] == 32 and r['n_candidates'] > 0 for r in good),
                  window_order_sha256=hashlib.sha256(''.join(r['window_id'] + '\n' for r in good).encode()).hexdigest(), status='PASS' if not bad and len(rows) == n else 'STOPPED', selection=a.select, windows=n, written=len(good), bad=bad, seconds=round(time.time() - begun, 1),
                  workers=a.workers, bytes=sum(r['bytes'] for r in good), totals=summed, facts_sha256=a.facts_sha256, registration_sha256=a.registration_sha256,
                  windows_jsonl_sha256=sha_file(out / 'WINDOWS.jsonl'), program_sha256=sha_file(__file__), numpy=np.__version__, torch=G['torch'].__version__,
                  python=sys.version.split()[0], threads=facts['threads'], sum_seconds=round(sum(r['seconds'] for r in good), 1),
                  inputs_sha256=hashlib.sha256(''.join(r['input_sha256'] + '\n' for r in good).encode()).hexdigest(),
                  n_slots_below_32=sum(r['n_slots'] < 32 for r in good), candidates=sum(r['n_candidates'] for r in good))
    save_json(out / 'RECEIPT.json', result)
    print(json.dumps(result, sort_keys=True, ensure_ascii=False), flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--facts', required=True)
    p.add_argument('--facts-sha256', required=True)
    p.add_argument('--registration', required=True)
    p.add_argument('--registration-sha256', required=True)
    p.add_argument('--select', choices=('fixed32', 'all'), required=True)
    p.add_argument('--out', required=True)
    p.add_argument('--workers', type=int, default=1)
    a = p.parse_args()
    os.umask(0o077)
    facts = bound_json(a.facts, a.facts_sha256)
    if BLOCKED[facts['split']].search(a.out):
        raise SystemExit('REFUSED: out path')
    return run(a, facts)


if __name__ == '__main__':
    sys.exit(main())
EOF_0
echo 'a31b3664a37cfeb5489d67a877f0cc149584e36cd0a20f0757deec2687993dac  tools/build_inputs_split.py' | sha256sum -c
cat > tools/FACTS_dev.json <<'EOF_1'
{
 "package_sha256": {
  "cl131_post_seed2_tools/tools/cl131/__init__.py": "989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126",
  "cl131_post_seed2_tools/tools/cl131/cache_build.py": "b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3",
  "cl131_post_seed2_tools/tools/cl131/common.py": "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa",
  "cl131_post_seed2_tools/tools/cl131/invariants.py": "d63d43a6b1d8c9a5b403f10f91bb9ec58232e1a5153344c99b183781fe17bfc0",
  "cl131_post_seed2_tools/tools/cl131/ledger.py": "45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5",
  "cl131_post_seed2_tools/tools/cl131/lw_report.py": "a81005df7cda325b086a5d1e4f55f3af9dafb45e256836e72ff24fa0875b71b4",
  "cl131_post_seed2_tools/tools/cl131/model_adapter.py": "24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb",
  "cl131_post_seed2_tools/tools/cl131/native_rows.py": "a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa",
  "cl131_post_seed2_tools/tools/cl131/predictor_quality.py": "e49f026fc27575b713547537ebb0c34b03a3a4e4fd23c5e737001e0593f5db4e",
  "cl131_post_seed2_tools/tools/cl131/scoring.py": "3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231",
  "cl131_post_seed2_tools/tools/cl131/semantics.py": "ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289",
  "cl131_post_seed2_tools/tools/cl131/speed.py": "795735dd5bda8f6d059e07f48a8283463848dbbc546ecd3c012ee7b701fc1dd2",
  "label_free_entry/real_window/mtr_source_readback/CONFIG_BINDING.json": "89123c5b34de0799d948b47eff3685bde500197f4c1e97e1db7d22726c739ebd",
  "label_free_entry/real_window/mtr_source_readback/bound_source/unitraj/configs/config.yaml": "d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b",
  "label_free_entry/real_window/mtr_source_readback/bound_source/unitraj/configs/method/MTR.yaml": "19c28e26ffffb543b899757cabf93766dacc30f8412bc2a4346855f06eed2c74",
  "label_free_entry/real_window/mtr_source_readback/bound_source/unitraj/datasets/MTR_dataset.py": "4be79963d616b6074dceeb2bc2adddf0b26d7ec540d76e1bfb1349af629d0c6c",
  "label_free_entry/real_window/mtr_source_readback/bound_source/unitraj/datasets/base_dataset.py": "c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3",
  "label_free_entry/real_window/mtr_source_readback/bound_source/unitraj/datasets/common_utils.py": "f26f3866d4058beea7f5f139db572ca0cfdda748b6950f6ae546852876ff1e7a",
  "label_free_entry/real_window/mtr_source_readback/bound_source/unitraj/datasets/types.py": "ba69838632f0068e486619a5f692c7cf04c2ae57b5d4d17261163fed2a36d850",
  "label_free_entry/real_window/mtr_source_readback/run_raw_window.py": "b08156c4c581188885fb8f5a3af037471e0b96eec3d69ac01fe785353878f96b",
  "label_free_entry/real_window/raw_history_route/CLAIMS_HANDOFF_3.txt": "3b722a7689cfbb884dee08218b0871228743c3e67a83f16880f456a4df1c52ce",
  "label_free_entry/real_window/raw_history_route/CONVERSION_METADATA.json": "25e2cd089700a7997514b31c599b2ccbfc59f117b78b0575837e143376315de3",
  "label_free_entry/real_window/raw_history_route/DELIVERY_FACTS.json": "e2aedb248bf636677cad4a4be9d5cf923c87897c4172ba610e132594e8eb9d48",
  "label_free_entry/real_window/raw_history_route/HANDOFF.md": "a4eac391cf374b2cf6763ff2e56365e9ad29e1da44f27240bcaa64ea2ac4da5b",
  "label_free_entry/real_window/raw_history_route/HISTORY_FRAMES.json": "de82a81ae23fbd08561ab8f2a72ad27589dafa597f74453a7b0c21b70e51b314",
  "label_free_entry/real_window/raw_history_route/ORIGINAL_SOURCE_ORDER.json": "ee4548ad60c9873ee6b4b6d22d77d08d4168a63c713a00757bfe2f7db337a87b",
  "label_free_entry/real_window/raw_history_route/PACKET_MANIFEST.json": "05b7773f12232f1a812192c49a66067ed27f913c7a568cb42d0b126111d2f078",
  "label_free_entry/real_window/raw_history_route/PLAN.md": "963276a28bbc251b9a738162b5f86578083568575c11bf83b1f581ef53f38a5c",
  "label_free_entry/real_window/raw_history_route/READBACK.json": "1ec9ef20d7f0850a9d3e669ded766c2106f7b965b6f7193f04e471a7274a400f",
  "label_free_entry/real_window/raw_history_route/REGISTERED_ROW.json": "4563e01e3a144b8751dad688de792c614e1510eb5d6ff6b9e15d20fbb06aca34",
  "label_free_entry/real_window/raw_history_route/SCENE_HISTORY.npz": "afbd1161e00b95e0c56f2224ce8aabb0e1db3c02504ab33f2ef414c7e0a71f7b",
  "label_free_entry/real_window/raw_history_route/SOURCE_BINDING.json": "e27bcf7f48e92dd1c517ad97b4aece77e46b4ff05f2d117402da4772b9a6c58a",
  "label_free_entry/real_window/raw_history_route/STATIC_MAP.json": "a9d6dc7b71a942ce0d020499eabfb93f773ea36a97d654d848b3ae5f8b774f25",
  "label_free_entry/real_window/raw_history_route/TRACK_METADATA.json": "32f402dd59b4aec24162a4b321d48f49456f8628a49a426abbca9dc7e8a197b0",
  "label_free_entry/real_window/raw_history_route/bind_static_map_identity_243.sh": "dcbd67f81597db6f8e10dc36e0619d8acea5f5d2f7c270a41a1f2518bf97cbaa",
  "label_free_entry/real_window/raw_history_route/extract_fixed_history_map_243.sh": "b15bb06baaaee0dde689ffcddee25f08ba469056da797df2e432c2a0beb9c2e5",
  "label_free_entry/real_window/raw_history_route/inspect_conversion_metadata_243.sh": "b89103aee6316eabecdaf4202a888da77689a090d522795f663cb46cbe6c783c",
  "label_free_entry/real_window/raw_history_route/inspect_order_metadata_producer_243.sh": "057ee4d8ced3f849f3b1f94176cb9760169b6c95841fc32f85940a203192a481",
  "label_free_entry/real_window/raw_history_route/inspected_code/common_utils.py": "e5743911f4ca025e6b8c08bb900a3e5233ee0ac5fa5073c44bc457a38411d3e5",
  "label_free_entry/real_window/raw_history_route/inspected_code/gpkg_mapsdb.py": "f8e200475596b4a4c7ba7a5ada9bf8a26d99024bf1817bb5a86d3d07d82f70e1",
  "label_free_entry/real_window/raw_history_route/inspected_code/nuplan_scenario.py": "28cb9004ab629bc89e8b33c9cdd5ea3d8e437cc3687fdc9a181909797a64eb7a",
  "label_free_entry/real_window/raw_history_route/inspected_code/nuplan_scenario_queries.py": "f3430350de5c4392b053106e994f79c1d50bb0c9db39b056dd8bb51fb17b8a71",
  "label_free_entry/real_window/raw_history_route/inspected_code/nuplan_scenario_utils.py": "857b59554dc4087eac45f0a808c19468c799b93cdd25a000a61fdf0973ac5853",
  "label_free_entry/real_window/raw_history_route/inspected_code/query_session.py": "ebfb0def3aaf0f70abd575449a710626da97eee26b68220538adb1a8096dec6d",
  "label_free_entry/real_window/raw_history_route/inspected_code/route_utils.py": "9fcd808b973c24944a96eea7df9bca6fb38f6b88566c863ab995146ac805161a",
  "label_free_entry/real_window/raw_history_route/inspected_code/scenario_description.py": "f4b440f479bd022e22f69f4dba19ba66d01d0559f1892147e18ec391ceacacdf",
  "label_free_entry/real_window/raw_history_route/inspected_code/scenarionet_utils.py": "0bf9952b11ea1f0294f851b7dbaccbc6badc47f71d40d57fa4e27cae1350c8f5",
  "label_free_entry/real_window/raw_history_route/locate_raw_catalogue_243.sh": "09e2f0344866099995ac276650531ebaef1a27ad17ba5eb415c3363b6ab1ec9a",
  "label_free_entry/real_window/raw_history_route/locate_registered_source_241.sh": "dda4cca69d1736753587e891252191a07e20530b0f72efbe5af2c9b544573707",
  "label_free_entry/real_window/raw_history_route/package_increment.py": "98ec76440929a1b81f539cdde46a0b60f90ac049819e632dd1e4e6396450702d",
  "label_free_entry/real_window/raw_history_route/read_original_order_metadata_243.sh": "aeb954c64ed28986775341a10d9bf152eb189f9e773e7972964e5a74087d9b84",
  "label_free_entry/real_window/raw_history_route/receipts/5545_10.4.42.241/meta.json": "c71a5ae0667584ee77902fd93f74e47c2050c6fa9857e93b081b5b22561cc936",
  "label_free_entry/real_window/raw_history_route/receipts/5545_10.4.42.241/request.txt": "72a745739da5635c743d6b8606a33476fa7e524506ac67da4bbb90133ce76924",
  "label_free_entry/real_window/raw_history_route/receipts/5545_10.4.42.241/stderr.txt": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
  "label_free_entry/real_window/raw_history_route/receipts/5545_10.4.42.241/stdout.txt": "1999b6072f47de373f59a3972f07a02abed17f62059da05d707bc0f8fa4d9dd3",
  "label_free_entry/real_window/raw_history_route/receipts/5546_10.4.42.241/meta.json": "7c414a1a1f11451881761d0151ddada5f533d77c3e21a7261d2cad885264a469",
  "label_free_entry/real_window/raw_history_route/receipts/5546_10.4.42.241/request.txt": "29297d1d432e24a7dffe29af4f3c9ff081babdceb2afc751d2f40185b5ef0181",
  "label_free_entry/real_window/raw_history_route/receipts/5546_10.4.42.241/stderr.txt": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
  "label_free_entry/real_window/raw_history_route/receipts/5546_10.4.42.241/stdout.txt": "1fdffcf63c575799e189d207d12a76997d1a8f9c38ba2526ff49f4ad04bc4f4f",
  "label_free_entry/real_window/raw_history_route/receipts/5547_10.4.42.243/meta.json": "111dbe162360649b68ba156ef836ed2b917baf7857604c798fea5cda6aab3307",
  "label_free_entry/real_window/raw_history_route/receipts/5547_10.4.42.243/request.txt": "654c3d06ee551946997add8c3b9b62a1202c88e61bc40bab6645e6f5d95bee97",
  "label_free_entry/real_window/raw_history_route/receipts/5547_10.4.42.243/stderr.txt": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
  "label_free_entry/real_window/raw_history_route/receipts/5547_10.4.42.243/stdout.txt": "dcfd402bee08be20bdc0378b067f1f85d4edace94bd707de718aee57e03ff944",
  "label_free_entry/real_window/raw_history_route/receipts/5548_10.4.42.243/meta.json": "67580a3fa1da004a283f55aaa64a6d0e9dfd1e556223c54985525e69c19e7aec",
  "label_free_entry/real_window/raw_history_route/receipts/5548_10.4.42.243/request.txt": "b04c8fa297f4cb44772cd07db7e0d1055912de83908d4e1fb785752dd11d8a70",
  "label_free_entry/real_window/raw_history_route/receipts/5548_10.4.42.243/stderr.txt": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
  "label_free_entry/real_window/raw_history_route/receipts/5548_10.4.42.243/stdout.txt": "788d861725585634d00b7835ba4ff41ce561a32490bd5f00fa0eaf0a52dce9ae",
  "label_free_entry/real_window/raw_history_route/receipts/5549_10.4.42.243/meta.json": "ab5fd8db02aaee9e9627b13d1583a1d2509c5b99babd4708446a8793d6bc8d76",
  "label_free_entry/real_window/raw_history_route/receipts/5549_10.4.42.243/request.txt": "6d2be242010fad55d5a3dc462b1d4d8d100bd439a35846038d75da73f5edc35a",
  "label_free_entry/real_window/raw_history_route/receipts/5549_10.4.42.243/stderr.txt": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
  "label_free_entry/real_window/raw_history_route/receipts/5549_10.4.42.243/stdout.txt": "c4f871d6caa89654d6c66b9521bc8273c4a84aef778eb7f4889ce6bd23f197c9",
  "label_free_entry/real_window/raw_history_route/receipts/5550_10.4.42.243/meta.json": "b93c1fb6049afb7ee0eb3f34b3d00833c4f2ee97ca6e9c3f9836f18be82a8f1a",
  "label_free_entry/real_window/raw_history_route/receipts/5550_10.4.42.243/request.txt": "8e7c43aee0f16b1584e97eccbc941aa8c04c62722239f63ce0ae99b5933ef298",
  "label_free_entry/real_window/raw_history_route/receipts/5550_10.4.42.243/stderr.txt": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
  "label_free_entry/real_window/raw_history_route/receipts/5550_10.4.42.243/stdout.txt": "16bdcdbae64c272eac1907008cad6a08a5bc69a8edc4364b0455e36e67e899e0",
  "label_free_entry/real_window/raw_history_route/receipts/5551_10.4.42.243/meta.json": "a46a20ba1454a43e74c5f4c6acaf6cab44f7a338934278c465023200eb80471a",
  "label_free_entry/real_window/raw_history_route/receipts/5551_10.4.42.243/request.txt": "3cca52a2a57aad3fa3dd842b3901c864ff22e8e0573a99919ed305e0ed6c66a2",
  "label_free_entry/real_window/raw_history_route/receipts/5551_10.4.42.243/stderr.txt": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
  "label_free_entry/real_window/raw_history_route/receipts/5551_10.4.42.243/stdout.txt": "a411e4fa566ed1c2677198ae9f88ec995b19b62769be6c5960d70cc465ecf8ca",
  "label_free_entry/real_window/raw_history_route/receipts/5552_10.4.42.243/meta.json": "0fdfcd13777708cc2ee08f278f85a002b6b176c0de001a0d05c9ac0909338cbb",
  "label_free_entry/real_window/raw_history_route/receipts/5552_10.4.42.243/request.txt": "7452d47d30704e09d7c0182a307b0a08b7ccb47b5c10b220570076549f6fe75a",
  "label_free_entry/real_window/raw_history_route/receipts/5552_10.4.42.243/stderr.txt": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
  "label_free_entry/real_window/raw_history_route/receipts/5552_10.4.42.243/stdout.txt": "eaccefa0d348eb57fe4c08dde03dcd0638751fa7371c13f2bacc809aaf47945e",
  "label_free_entry/real_window/raw_history_route/resolve_relocated_catalogue_241.sh": "6ae100f7176e16a867bcb82dc3e4f466f5c8e9a474474a0d77191c95301104d2",
  "label_free_entry/work/editor.py": "048ba2c38c652fc1e8ce23ba72e2594c576ed708fa1e25d197759cdd0df8b259",
  "label_free_entry/work/entry.py": "3ac8dca533cb1f5c0b17ca900ca479c870d4d0a81e86f6aceab4a7369a4352fe",
  "label_free_entry/work/mtr_adapter.py": "34b715e81106429b8c3f8a6889498f34c764d974a24ee30910a39f416ea461b5",
  "tools/build_dev_inputs.py": "5287d048b3225b1b8057ac62f489ffeacab11444411948754f13a48fcac03599"
 },
 "reference_cache": "/home/thsxw/cl131/formal_s20261007/cache_v2",
 "reference_windows_sha256": "0cf183635e72775fd0af649e20944f0ecfd4889335539ca3cc54add5ae5abc57",
 "scene_manifest": "/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/code/task_CL75_h5_serial_v4/inputs/dev_scene_manifest.json",
 "scene_manifest_sha256": "31a32838fb822309991d4b085fbd55dd5780b3941bf8a8ff446df2be46015e75",
 "scene_root": "/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/data/scenarionet/task_D_dev_anchors_2026-10-23_v1",
 "schema": "cl829-mtr-split-input-facts-v1",
 "split": "dev",
 "threads": 1,
 "windows_total": 2915
}
EOF_1
echo '37cfe3cd29d4793f961fc3b9b9859422988754aedef25ff541346f9695f61f4e  tools/FACTS_dev.json' | sha256sum -c
cat > tools/REGISTRATION_dev.json <<'EOF_2'
{
 "dispatch": "SUPPLEMENT_CL1017_20_MTR_NUPLAN_INPUTS_AND_PREP.md section 2",
 "dispatch_sha256": "fd62a9275a51a24be21ee714b0f857b22c3767ba89187ee5490a538955325608",
 "event": "MTR nuPlan development input build, not a read",
 "facts_sha256": "37cfe3cd29d4793f961fc3b9b9859422988754aedef25ff541346f9695f61f4e",
 "host": 241,
 "labels": "none",
 "recorded": "2026-12-12T14:37:43+08:00",
 "scope": "rehearsal of the held-out builder on the 2,915 development scenes; frames after the anchor are zeroed in memory and never written; no label is read",
 "selections": [
  "fixed32",
  "all"
 ],
 "split": "dev"
}
EOF_2
echo 'add18d07969c49b9c66516511aba9934d160862e7e706fdb6291fbfefce86f43  tools/REGISTRATION_dev.json' | sha256sum -c
cd $D
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10
E="env -i HOME=$D PATH=/usr/bin:/bin LANG=C.UTF-8 CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1"
setsid $E nice -n 19 $P -s -B package/tools/build_inputs_split.py --facts package/tools/FACTS_dev.json --facts-sha256 37cfe3cd29d4793f961fc3b9b9859422988754aedef25ff541346f9695f61f4e --registration package/tools/REGISTRATION_dev.json --registration-sha256 add18d07969c49b9c66516511aba9934d160862e7e706fdb6291fbfefce86f43 --select all --out dev_all --workers 6 > dev_all_stdout.txt 2> dev_all_stderr.txt < /dev/null &
sleep 25
cat dev_all_stdout.txt; tail -c 800 dev_all_stderr.txt; wc -l dev_all/WINDOWS.jsonl; uptime
echo STARTED
