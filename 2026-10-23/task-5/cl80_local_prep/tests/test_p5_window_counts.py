"""CL v0.80 P5 tests of cl78_window_counts.py (local; read-only on real scenes; no server).

1. Real scenes: the 6 local ScenarioNet nuPlan scenes (extended to 81 frames as in the v0.75 rehearsal, copies in a
   temp dir).  S per scene from the REAL bound UniTraj preprocess (c190bd89) in a subprocess, which also evaluates
   base_dataset L601 on the obj_trajs_past argument of get_agent_data.  The tool's per-window N must equal
   L601 count - 1 for every target, and the occupied agent slots must equal min(N + 1, max_num_agents).
2. Hand fixtures: history-only / future-only / anchor-invalid / pedestrian tracks; a crowded scene (N = 20 ->
   AutoBot L 6, A 84; Wayformer L 0); a 51-frame scene front-padded exactly as preprocess does.
3. dev: both candidate populations; H5 population absent when no H5 identity set is bound.
4. Refusals (SHA mismatches) and read-only (scene SHA / mtime unchanged).
seven_a_tools.py (b895a371, unchanged) produces the summaries.  Run with python -B."""
import copy
import csv
import gzip
import hashlib
import io
import json
import os
import pickle
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
CL80 = HERE.parent
T5 = Path(r'D:\Codex\2026-10-23\task-5')
DEPLOY = T5 / r'cl76_supplement_6_7\deploy\task_CL76_supplement_v1'
PR = Path(r'D:\Codex\NewsLab RTX5090\数据集\pretraining_readiness_2026-10-21')
SEVEN_A = {'path': str(PR / 'code' / 'seven_a_tools.py'), 'sha256': 'b895a37136231f4ad37d57b1e810c4b6e902b51b6964ef87e49c6ca9fa382d40'}
TEMPLATE = {'path': str(PR / 'window_manifest_template.csv'), 'sha256': 'f4f7f0f5662554885ea0fca15c60e24f344c34bf5e6dad0758b9becc4bbb1bd1'}
sys.path.insert(0, str(T5 / r'cl75_driver_v4\tests'))
import rehearsal_env as RE  # noqa: E402  (read-only import)

RESULTS, DETAILS = {}, {}


def case(fn):
    try:
        DETAILS[fn.__name__] = fn()
        RESULTS[fn.__name__] = 'PASS'
    except Exception as exc:
        import traceback
        RESULTS[fn.__name__] = 'FAIL: %r %s' % (exc, traceback.format_exc()[-1200:])


def sha(b): return hashlib.sha256(b).hexdigest()


def sha_file(p): return sha(Path(p).read_bytes())


def binding(path, data):
    Path(path).write_bytes(data)
    return {'path': str(path), 'sha256': sha(data)}


def run_tool(tmp, cfg):
    raw = json.dumps(cfg, sort_keys=True).encode()
    cp_path = tmp / ('cfg_%d.json' % len(list(tmp.glob('cfg_*.json'))))
    cp_path.write_bytes(raw)
    out = tmp / ('out_%d' % len(list(tmp.glob('out_*'))))
    cp = subprocess.run([sys.executable, '-B', str(CL80 / 'cl78_window_counts.py'), str(cp_path), sha(raw), str(out)],
                        capture_output=True, text=True, timeout=1800)
    return cp, out


def read_csv(path):
    with open(path, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def expected_set_doc(batch_id, manifest_binding, anchors, h_triples):
    table = [{'identity': list(t), 'expected': 1, 'actual': 1} for t in sorted(h_triples)]
    return {'schema': 'cl75-expected-set-v1', 'batch_id': batch_id, 'inputs': {'scene_manifest': manifest_binding},
            'anchors': anchors, 'checker': {'returncode': 0, 'stdout_json': {'identity_count_table': table}}}


def attrs_csv(rows):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=['recording_id', 'actual_anchor_timestamp_us', 'vehicle_day', 'city'], lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue().encode()


def test_real_scenes_vs_unitraj_l601():
    tmp = Path(tempfile.mkdtemp(prefix='cl80_p5_real_'))
    try:
        stubs = RE.build_stubs(tmp / 'stubs')
        sys.path.insert(0, str(stubs))
        from metadrive.scenario.scenario_description import ScenarioDescription as SD
        unitraj = RE.build_unitraj(tmp / 'unitraj')
        e_dir = tmp / 'E'
        shutil.copytree(RE.E_SRC, e_dir)
        sdir = tmp / 'scenes'
        sdir.mkdir()
        before_src = {str(p): (sha_file(p), os.stat(p).st_mtime_ns) for p in RE.SCENES}
        items, paths = [], []
        for k, src in enumerate(RE.SCENES):
            data = pickle.load(open(src, 'rb'))
            RE.extend_to_81(data, SD)
            sid = str(data['metadata']['scenario_id'])
            rid = '_'.join(str(data['metadata']['log_name']).split('_')[:2])
            p = sdir / ('sd_nuplan_v1.1_%s.pkl' % sid)
            p.write_bytes(pickle.dumps(data, protocol=pickle.HIGHEST_PROTOCOL))
            paths.append(str(p))
            items.append({'recording_id': rid, 'actual_anchor_timestamp_us': 1600000000000000 + k * 2000000, 'scenario_id': sid,
                          'export_name': p.name, 'path': str(p), 'sha256': sha_file(p)})
        env = {**os.environ, 'PYTHONDONTWRITEBYTECODE': '1', 'OMP_NUM_THREADS': '1', 'CUDA_VISIBLE_DEVICES': ''}
        cp = subprocess.run([sys.executable, '-B', str(HERE / 'unitraj_reference_counts.py'), str(stubs), str(unitraj),
                             str(e_dir), str(DEPLOY)] + paths, capture_output=True, text=True, timeout=1800, env=env)
        assert cp.returncode == 0, cp.stderr[-3000:]
        ref = json.loads(cp.stdout.strip().splitlines()[-1])
        by_sid = {r['scenario_id']: r for r in ref}
        manifest = binding(tmp / 'scene_manifest.json', json.dumps({'batch_id': 'train-s02-batch-0099', 'scenes': items}).encode())
        anchors, h = [], set()
        for it in items:
            r = by_sid[it['scenario_id']]
            s_ids = sorted(r.get('centres') or [])
            anchors.append({'recording_id': it['recording_id'], 'actual_anchor_timestamp_us': it['actual_anchor_timestamp_us'],
                            'scenario_id': it['scenario_id'], 's_ids': s_ids})
            h |= {(it['recording_id'], it['actual_anchor_timestamp_us'], t) for t in s_ids}
        dropped = sorted(h)[0]
        h.discard(dropped)                                  # one S target not covered by H
        es = binding(tmp / 'expected_set.json', json.dumps(expected_set_doc('train-s02-batch-0099', manifest, anchors, h)).encode())
        attrs = binding(tmp / 'attrs.csv', attrs_csv([{'recording_id': it['recording_id'], 'actual_anchor_timestamp_us': it['actual_anchor_timestamp_us'],
                                                        'vehicle_day': it['recording_id'][:10] + '_' + it['recording_id'].split('_')[1],
                                                        'city': 'test-city'} for it in items]))
        cfg = {'template': TEMPLATE, 'seven_a_tools': SEVEN_A, 'anchor_attributes': attrs, 'starting_frame': 0,
               'train_batches': [{'batch_id': 'train-s02-batch-0099', 'expected_set': es, 'scene_manifest': manifest}]}
        cp, out = run_tool(tmp, cfg)
        assert cp.returncode == 0, cp.stderr[-3000:]
        details = read_csv(out / 'window_details_train.csv')
        man = read_csv(out / 'window_manifest_train.csv')
        assert list(man[0].keys()) == ['model', 'window_id', 'vehicle_day', 'recording_id', 'city', 'split', 'eligible', 'N', 'exclusion_reason']
        assert len(man) == 2 * len(details) == 2 * len(h | {dropped})
        mismatches, slots = [], []
        for d in details:
            r = by_sid[d['scenario_id']]
            want = r['l601_count'] - 1
            if int(d['N']) != want:
                mismatches.append((d['window_id'], d['N'], want))
            i = r['centres'].index(d['track_id'])
            slots.append((int(d['N']), r['occupied_slots'][i], r['max_num_agents']))
            if r['occupied_slots'][i] != min(int(d['N']) + 1, r['max_num_agents']):
                mismatches.append(('slots', d['window_id'], r['occupied_slots'][i]))
        assert not mismatches, mismatches[:10]
        rep = json.loads((out / 'CL78_COUNT_REPORT.json').read_text(encoding='utf-8'))
        b = rep['batches']['train-s02-batch-0099']
        assert b['scenes_with_unequal_target_N'] == 0 and b['targets_without_valid_history'] == 0 and b['scenes_padded'] == 0
        pop = rep['populations']['train']
        assert pop['h_covered'] == {'1': len(details) - 1, '0': 1, 'unknown': 0}
        s7 = pop['seven_a_summary']['models']
        assert s7['autobot']['K'] == 14 and s7['wayformer']['K'] == 31 and s7['autobot']['windows_total'] == len(details)
        after_src = {str(p): (sha_file(p), os.stat(p).st_mtime_ns) for p in RE.SCENES}
        assert after_src == before_src
        return {'scenes': len(items), 'windows': len(details), 'N_per_scene': {r['scenario_id']: r['l601_count'] - 1 for r in ref},
                'centres_per_scene': {r['scenario_id']: len(r['centres']) for r in ref}, 'past_frames': sorted({r['past_frames'] for r in ref}),
                'slot_checks': len(slots), 'anchor_invalid_candidates_total': pop['anchor_invalid_candidates_total'],
                'autobot': {k: s7['autobot'][k] for k in ('windows_legal_swap', 'action_total', 'N_quantiles')},
                'wayformer': {k: s7['wayformer'][k] for k in ('windows_legal_swap', 'action_total')}}
    finally:
        sys.path[:] = [p for p in sys.path if not p.startswith(str(tmp))]
        for m in [m for m in sys.modules if m.startswith('metadrive') or m.startswith('scenarionet') or m in ('h5py', 'omegaconf', 'hydra')]:
            sys.modules.pop(m, None)
        shutil.rmtree(tmp, ignore_errors=True)


def track(typ, valid):
    return {'type': typ, 'state': {'valid': np.asarray(valid, dtype=bool)}}


def frames(n, on):
    v = np.zeros(n, dtype=bool)
    v[list(on)] = True
    return v


def write_scene(sdir, sid, tracks, sdc='T'):
    p = Path(sdir) / ('sd_nuplan_v1.1_%s.pkl' % sid)
    p.write_bytes(pickle.dumps({'metadata': {'scenario_id': sid, 'sdc_id': sdc}, 'tracks': tracks}))
    return p


def hand_fixture(tmp):
    sdir = tmp / 'scenes'
    sdir.mkdir()
    allf = range(81)
    s1 = write_scene(sdir, 'hand1', {'T': track('VEHICLE', frames(81, allf)), 'P2': track('VEHICLE', frames(81, allf)),
                                     'A': track('VEHICLE', frames(81, [0])),            # history only, frame 0
                                     'B': track('VEHICLE', frames(81, range(21, 81))),  # future only -> not a candidate
                                     'P': track('PEDESTRIAN', frames(81, [20])),        # any type counts
                                     'C': track('VEHICLE', frames(81, [10]))})          # invalid at anchor, counted
    crowd = {'T': track('VEHICLE', frames(81, allf))}
    crowd.update({'o%02d' % i: track('VEHICLE', frames(81, allf)) for i in range(20)})
    s2 = write_scene(sdir, 'hand2', crowd)
    # 51 frames: preprocess front-pads by 30 -> original frames 0..5 land on 30..35 (future); 'H' not a candidate.
    s3 = write_scene(sdir, 'hand3', {'T': track('VEHICLE', frames(51, range(51))), 'H': track('VEHICLE', frames(51, range(6))),
                                     'F': track('VEHICLE', frames(51, range(45, 51)))})
    items = []
    for k, p in enumerate((s1, s2, s3)):
        items.append({'recording_id': 'rec%d' % k, 'actual_anchor_timestamp_us': 1000 + k, 'scenario_id': 'hand%d' % (k + 1),
                      'export_name': p.name, 'path': str(p), 'sha256': sha_file(p)})
    return items


def test_hand_fixtures():
    tmp = Path(tempfile.mkdtemp(prefix='cl80_p5_hand_'))
    try:
        items = hand_fixture(tmp)
        manifest = binding(tmp / 'm.json', json.dumps({'batch_id': 'b', 'scenes': items}).encode())
        anchors = [{'recording_id': 'rec0', 'actual_anchor_timestamp_us': 1000, 'scenario_id': 'hand1', 's_ids': ['T', 'P2']},
                   {'recording_id': 'rec1', 'actual_anchor_timestamp_us': 1001, 'scenario_id': 'hand2', 's_ids': ['T']},
                   {'recording_id': 'rec2', 'actual_anchor_timestamp_us': 1002, 'scenario_id': 'hand3', 's_ids': ['T']}]
        es = binding(tmp / 'es.json', json.dumps(expected_set_doc('b', manifest, anchors, set())).encode())
        cfg = {'template': TEMPLATE, 'seven_a_tools': SEVEN_A, 'anchor_attributes': None,
               'train_batches': [{'batch_id': 'b', 'expected_set': es, 'scene_manifest': manifest}]}
        cp, out = run_tool(tmp, cfg)
        assert cp.returncode == 0, cp.stderr[-3000:]
        d = {r['window_id']: r for r in read_csv(out / 'window_details_train.csv')}
        # hand1, target T: candidates P2, A, P, C (not B) -> N 4; anchor-invalid: A, C -> 2.  Target P2: T, A, P, C -> 4.
        assert d['rec0|1000|T']['N'] == '4' and d['rec0|1000|T']['anchor_invalid_candidates'] == '2'
        assert d['rec0|1000|P2']['N'] == '4'
        assert d['rec1|1001|T']['N'] == '20'
        # hand3 (51 frames, front-padded by 30): history frames 0..20 are padding except none; T valid from padded frame 30
        # -> no valid history for T itself; H (orig 0..5 -> 30..35) and F (orig 45..50 -> 75..80) not candidates -> N 0
        assert d['rec2|1002|T']['N'] == '0' and d['rec2|1002|T']['scene_padded'] == '1' and d['rec2|1002|T']['target_valid_history'] == '0'
        rep = json.loads((out / 'CL78_COUNT_REPORT.json').read_text(encoding='utf-8'))
        s7 = rep['populations']['train']['seven_a_summary']['models']
        # AutoBot: N 4, 4, 20, 0 -> L 0, 0, 6, 0 -> A total 14*6 = 84; Wayformer K 31 -> all L 0, A 0.
        assert s7['autobot']['action_total'] == 84 and s7['autobot']['windows_legal_swap'] == 1
        assert s7['wayformer']['action_total'] == 0 and s7['wayformer']['windows_legal_swap'] == 0
        b = rep['batches']['b']
        assert b['scenes_padded'] == 1 and b['targets_without_valid_history'] == 1 and b['scenes_with_unequal_target_N'] == 0
        assert rep['populations']['train']['h_covered'] == {'1': 0, '0': 4, 'unknown': 0}
        assert rep['populations']['train']['city_unresolved'] == 4
        return {'N': {k: v['N'] for k, v in d.items()}, 'autobot_action_total': s7['autobot']['action_total'],
                'wayformer_action_total': s7['wayformer']['action_total'], 'padded_scene_flagged': b['scenes_padded']}
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_dev_two_populations():
    tmp = Path(tempfile.mkdtemp(prefix='cl80_p5_dev_'))
    try:
        sdir = tmp / 'scenes'
        sdir.mkdir()
        items, rows = [], []
        for k in range(3):
            tr = {'ego': track('VEHICLE', frames(81, range(81)))}
            tr.update({'x%d' % i: track('VEHICLE', frames(81, range(81))) for i in range(k + 15)})   # N = 15, 16, 17
            p = write_scene(sdir, 'dev%d' % k, tr, sdc='ego')
            items.append({'recording_id': 'drec%d' % k, 'actual_anchor_timestamp_us': 5000 + k, 'scenario_id': 'dev%d' % k,
                          'export_name': p.name, 'path': str(p), 'sha256': sha_file(p)})
            rows.append({'vehicle_day': 'day%d' % (k % 2), 'recording_id': 'drec%d' % k, 'actual_anchor_timestamp_us': 5000 + k})
        manifest = binding(tmp / 'dm.json', json.dumps({'batch_id': 'dev-v1', 'scenes': items}).encode())
        buf = io.BytesIO()
        with gzip.GzipFile(fileobj=buf, mode='wb', mtime=0) as gz:
            gz.write(b'vehicle_day,recording_id,actual_anchor_timestamp_us\n' +
                     b''.join(('%s,%s,%d\n' % (r['vehicle_day'], r['recording_id'], r['actual_anchor_timestamp_us'])).encode() for r in rows))
        ego = binding(tmp / 'ego.csv.gz', buf.getvalue())
        base = {'template': TEMPLATE, 'seven_a_tools': SEVEN_A, 'anchor_attributes': ego}
        cp, out = run_tool(tmp, {**base, 'dev': {'scene_manifest': manifest, 'ego_list': ego, 'h5_identities': None}})
        assert cp.returncode == 0, cp.stderr[-3000:]
        rep = json.loads((out / 'CL78_COUNT_REPORT.json').read_text(encoding='utf-8'))
        assert rep['populations']['dev_all_scoring_ego']['windows'] == 3 and isinstance(rep['populations']['dev_h5_ego'], str)
        h5 = binding(tmp / 'h5ids.json', json.dumps({'identities': [['drec0', 5000], ['drec2', 5002]]}).encode())
        cp, out2 = run_tool(tmp, {**base, 'dev': {'scene_manifest': manifest, 'ego_list': ego, 'h5_identities': h5}})
        assert cp.returncode == 0, cp.stderr[-3000:]
        rep2 = json.loads((out2 / 'CL78_COUNT_REPORT.json').read_text(encoding='utf-8'))
        a, b = rep2['populations']['dev_h5_ego'], rep2['populations']['dev_all_scoring_ego']
        assert a['windows'] == 2 and b['windows'] == 3 and b['h_covered'] == {'1': 2, '0': 1, 'unknown': 0}
        # AutoBot K 14: N 15, 16, 17 -> L 1, 2, 3 -> A 14, 28, 42; dev_all total 84, dev_h5 (drec0, drec2) 14 + 42 = 56
        assert b['seven_a_summary']['models']['autobot']['action_total'] == 84
        assert a['seven_a_summary']['models']['autobot']['action_total'] == 56
        tp = b['seven_a_summary']['throughput_sample']['rows']
        return {'dev_all_windows': b['windows'], 'dev_h5_windows': a['windows'], 'autobot_A_all': 84, 'autobot_A_h5': 56,
                'throughput_sample_rows': tp, 'vehicle_days': b['seven_a_summary']['models']['autobot']['vehicle_days_eligible']}
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_refusals_and_read_only():
    tmp = Path(tempfile.mkdtemp(prefix='cl80_p5_ref_'))
    try:
        items = hand_fixture(tmp)
        before = {i['path']: (sha_file(i['path']), os.stat(i['path']).st_mtime_ns) for i in items}
        manifest = binding(tmp / 'm.json', json.dumps({'batch_id': 'b', 'scenes': items}).encode())
        anchors = [{'recording_id': 'rec0', 'actual_anchor_timestamp_us': 1000, 'scenario_id': 'hand1', 's_ids': ['T']}]
        es = binding(tmp / 'es.json', json.dumps(expected_set_doc('b', manifest, anchors, set())).encode())
        base = {'template': TEMPLATE, 'seven_a_tools': SEVEN_A, 'anchor_attributes': None}
        out = {}
        for label, cfg in (
                ('expected_set SHA', {**base, 'train_batches': [{'batch_id': 'b', 'expected_set': {**es, 'sha256': '0' * 64}, 'scene_manifest': manifest}]}),
                ('manifest differs', {**base, 'train_batches': [{'batch_id': 'b', 'expected_set': es, 'scene_manifest': {**manifest, 'sha256': '1' * 64}}]}),
                ('template SHA', {**base, 'template': {**TEMPLATE, 'sha256': '2' * 64}, 'train_batches': []})):
            cp, _ = run_tool(tmp, cfg)
            assert cp.returncode != 0, label
            out[label] = cp.stderr.strip().splitlines()[-1][-200:]
        bad = [dict(i) for i in items]
        bad[0]['sha256'] = '3' * 64
        m2 = binding(tmp / 'm2.json', json.dumps({'batch_id': 'b', 'scenes': bad}).encode())
        es2 = binding(tmp / 'es2.json', json.dumps(expected_set_doc('b', m2, anchors, set())).encode())
        cp, _ = run_tool(tmp, {**base, 'train_batches': [{'batch_id': 'b', 'expected_set': es2, 'scene_manifest': m2}]})
        assert cp.returncode != 0 and 'scene SHA differs' in cp.stderr
        out['scene SHA'] = cp.stderr.strip().splitlines()[-1][-200:]
        after = {i['path']: (sha_file(i['path']), os.stat(i['path']).st_mtime_ns) for i in items}
        assert after == before
        return out
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    for fn in [v for k, v in sorted(globals().items()) if k.startswith('test_')]:
        case(fn)
    out = {'cases': RESULTS, 'details': DETAILS, 'status': 'PASS' if all(v == 'PASS' for v in RESULTS.values()) else 'FAIL'}
    print(json.dumps(out, indent=1, sort_keys=True, default=str, ensure_ascii=False))
    return 0 if out['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
