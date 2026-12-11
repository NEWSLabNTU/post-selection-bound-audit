"""CL v0.86 P3 tests of sevena\\cl78_window_counts_v2.py (local only; read-only on every input; no server).

1-4. The four CL v0.80 tests (cl80_local_prep\\tests\\test_p5_window_counts.py 92e17466..., imported read-only and
     not modified) rerun against v2.  The only adaptation is the module's run_tool: it calls v2 instead of v1, drops
     the config key starting_frame (v2 refuses a second source) and adds the two v2 bindings (production read config
     c9986209..., registered split mapping files ce7d2a1f... / 8998cbaa...).  All CL80 assertions are kept as written.
5.   city: windows on real recordings of both registered split files resolve to the file's city; a recording absent
     from the mapping is UNRESOLVED and counted; a train window on a development recording, a wrong mapping SHA, a
     missing mapping key, a row of another split and a repeated recording are refused.
6.   starting_frame: taken from the bound read config (value and SHA recorded); an explicit run-config value, an
     unbound or altered read config and a past_len mismatch are refused; the value reaches the frame slice.
Run with python -B; temporary files only in the system temp directory, removed afterwards."""
import csv
import gzip
import hashlib
import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
SEVENA = HERE.parent
V2 = SEVENA / 'cl78_window_counts_v2.py'
T5 = Path(r'D:\Codex\2026-10-23\task-5')
CL80_TEST = T5 / r'cl80_local_prep\tests\test_p5_window_counts.py'
CL80_TEST_SHA256 = '92e17466835176e819dbc0d43aff80ac67f0e11457936d826f6f65c3591e95b5'
NL = Path(r'D:\Codex\NewsLab RTX5090\数据集')
READ_CONFIG = {'path': str(NL / r'research_execution_2026-10-23\task_E\v0_11_dynamic_autobot_writer\config\autobot_read_config.json'),
               'sha256': 'c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103'}
SPLITS = NL / r'split_registration_v2\splits'
SPLIT_MAPPING = {'train_pool_v2': {'path': str(SPLITS / 'train_pool_v2_recordings.csv'),
                                   'sha256': 'ce7d2a1fb5bc6c0a4f7a74d00ef5b7517b9f21d29268b4a678edc533c30f387b'},
                 'development_v2_full': {'path': str(SPLITS / 'development_v2_full_recordings.csv'),
                                         'sha256': '8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df'}}

RESULTS, DETAILS = {}, {}


def sha(b): return hashlib.sha256(b).hexdigest()


def sha_file(p): return sha(Path(p).read_bytes())


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


if sha_file(CL80_TEST) != CL80_TEST_SHA256:
    raise SystemExit('CL80 test file is not the bound 92e17466')
P5 = load_module('cl80_test_p5_window_counts', CL80_TEST)   # read-only import of the CL80 tests
W2 = load_module('cl78_window_counts_v2', V2)


def run_v2(tmp, cfg, adapt=True):
    """CL80 run_tool, pointed at v2.  adapt: drop starting_frame, add the two v2 bindings unless given."""
    cfg = dict(cfg)
    if adapt:
        cfg.pop('starting_frame', None)
        cfg.setdefault('read_config', READ_CONFIG)
        cfg.setdefault('split_mapping', SPLIT_MAPPING)
    raw = json.dumps(cfg, sort_keys=True).encode()
    cp_path = tmp / ('cfg_%d.json' % len(list(tmp.glob('cfg_*.json'))))
    cp_path.write_bytes(raw)
    out = tmp / ('out_%d' % len(list(tmp.glob('out_*'))))
    cp = subprocess.run([sys.executable, '-B', str(V2), str(cp_path), sha(raw), str(out)],
                        capture_output=True, text=True, timeout=1800)
    return cp, out


P5.run_tool = run_v2


def case(name, fn):
    try:
        DETAILS[name] = fn()
        RESULTS[name] = 'PASS'
    except Exception as exc:
        import traceback
        RESULTS[name] = 'FAIL: %r %s' % (exc, traceback.format_exc()[-1500:])


def split_rows(split):
    with open(SPLIT_MAPPING[split]['path'], encoding='utf-8-sig', newline='') as h:
        return list(csv.DictReader(h))


def one_per_city(rows):
    seen = {}
    for r in rows:
        seen.setdefault(r['city'], r)
    return [seen[c] for c in sorted(seen)]


def test_city_from_split_mapping():
    tmp = Path(tempfile.mkdtemp(prefix='cl86_sevena_city_'))
    try:
        inputs_before = {k: sha_file(v['path']) for k, v in SPLIT_MAPPING.items()}
        train_pick = one_per_city(split_rows('train_pool_v2'))
        dev_pick = one_per_city(split_rows('development_v2_full'))[:2]
        sdir = tmp / 'scenes'
        sdir.mkdir()
        allf = range(81)
        items, anchors, want = [], [], {}
        recs = [r['recording_id'] for r in train_pick] + ['rec_not_registered']
        for k, rid in enumerate(recs):
            sid = 'city%d' % k
            p = P5.write_scene(sdir, sid, {'T': P5.track('VEHICLE', P5.frames(81, allf)),
                                            'o': P5.track('VEHICLE', P5.frames(81, allf))})
            items.append({'recording_id': rid, 'actual_anchor_timestamp_us': 7000 + k, 'scenario_id': sid,
                          'export_name': p.name, 'path': str(p), 'sha256': sha_file(p)})
            anchors.append({'recording_id': rid, 'actual_anchor_timestamp_us': 7000 + k, 'scenario_id': sid, 's_ids': ['T']})
        want = {r['recording_id']: (r['city'], r['city_status']) for r in train_pick}
        manifest = P5.binding(tmp / 'm.json', json.dumps({'batch_id': 'b', 'scenes': items}).encode())
        es = P5.binding(tmp / 'es.json', json.dumps(P5.expected_set_doc('b', manifest, anchors, set())).encode())
        base = {'template': P5.TEMPLATE, 'seven_a_tools': P5.SEVEN_A, 'anchor_attributes': None}
        cp, out = run_v2(tmp, {**base, 'train_batches': [{'batch_id': 'b', 'expected_set': es, 'scene_manifest': manifest}]})
        assert cp.returncode == 0, cp.stderr[-3000:]
        man = [r for r in P5.read_csv(out / 'window_manifest_train.csv') if r['model'] == 'autobot']
        det = {r['window_id']: r for r in P5.read_csv(out / 'window_details_train.csv')}
        got = {r['recording_id']: r['city'] for r in man}
        for rid, (city, status) in want.items():
            assert got[rid] == city, (rid, got[rid], city)
            assert det['%s|%d|T' % (rid, 7000 + recs.index(rid))]['city_status'] == status
        assert got['rec_not_registered'] == 'UNRESOLVED'
        assert all(r['eligible'] == '1' for r in man)
        rep = json.loads((out / 'CL78_COUNT_REPORT.json').read_text(encoding='utf-8'))
        pop = rep['populations']['train']
        assert pop['city_unresolved'] == 1 and sum(pop['city_counts'].values()) == len(recs)
        assert pop['eligible'] == {'1': len(recs), '0': 0}
        assert rep['split_mapping']['train_pool_v2']['sha256'] == SPLIT_MAPPING['train_pool_v2']['sha256']
        # dev population: cities from the development split file
        ditems, drows = [], []
        for k, r in enumerate(dev_pick):
            sid = 'dcity%d' % k
            p = P5.write_scene(sdir, sid, {'ego': P5.track('VEHICLE', P5.frames(81, allf))}, sdc='ego')
            ditems.append({'recording_id': r['recording_id'], 'actual_anchor_timestamp_us': 8000 + k, 'scenario_id': sid,
                           'export_name': p.name, 'path': str(p), 'sha256': sha_file(p)})
            drows.append('%s,%s,%d\n' % (r['vehicle_day'], r['recording_id'], 8000 + k))
        dman = P5.binding(tmp / 'dm.json', json.dumps({'batch_id': 'dev-v1', 'scenes': ditems}).encode())
        buf = io.BytesIO()
        with gzip.GzipFile(fileobj=buf, mode='wb', mtime=0) as gz:
            gz.write(b'vehicle_day,recording_id,actual_anchor_timestamp_us\n' + ''.join(drows).encode())
        ego = P5.binding(tmp / 'ego.csv.gz', buf.getvalue())
        cp, out2 = run_v2(tmp, {**base, 'anchor_attributes': ego, 'dev': {'scene_manifest': dman, 'ego_list': ego, 'h5_identities': None}})
        assert cp.returncode == 0, cp.stderr[-3000:]
        dpop = json.loads((out2 / 'CL78_COUNT_REPORT.json').read_text(encoding='utf-8'))['populations']['dev_all_scoring_ego']
        dman_rows = [r for r in P5.read_csv(out2 / 'window_manifest_dev_all_scoring_ego.csv') if r['model'] == 'autobot']
        assert {r['recording_id']: r['city'] for r in dman_rows} == {r['recording_id']: r['city'] for r in dev_pick}
        assert dpop['city_unresolved'] == 0 and dpop['vehicle_day_mismatch_vs_split_mapping'] == 0
        # refusals
        refused = {}
        bad_items = [dict(items[0], recording_id=dev_pick[0]['recording_id'])]
        bm = P5.binding(tmp / 'bm.json', json.dumps({'batch_id': 'b', 'scenes': bad_items}).encode())
        bes = P5.binding(tmp / 'bes.json', json.dumps(P5.expected_set_doc('b', bm, [dict(anchors[0], recording_id=dev_pick[0]['recording_id'])], set())).encode())
        for label, cfg, needle in (
                ('train window on a development recording', {**base, 'train_batches': [{'batch_id': 'b', 'expected_set': bes, 'scene_manifest': bm}]}, 'is registered in'),
                ('mapping SHA differs', {**base, 'split_mapping': {**SPLIT_MAPPING, 'train_pool_v2': {**SPLIT_MAPPING['train_pool_v2'], 'sha256': '4' * 64}},
                                         'train_batches': []}, 'is not the bound'),
                ('mapping key missing', {**base, 'split_mapping': {'train_pool_v2': SPLIT_MAPPING['train_pool_v2']}, 'train_batches': []}, 'must bind exactly')):
            cp, _ = run_v2(tmp, cfg)
            assert cp.returncode != 0 and needle in cp.stderr, (label, cp.stderr[-500:])
            refused[label] = cp.stderr.strip().splitlines()[-1][-200:]
        hdr = 'split,vehicle_day,vehicle_day_legacy,recording_id,archive,city,city_status,selection_sha256,db_shards,compressed_member_bytes,uncompressed_db_bytes\n'
        for label, body, needle in (
                ('row of another split', 'development_v2_full,d,d,r1,a,boston,s,,1,1,1\n', 'holds a row of split'),
                ('repeated recording', 'train_pool_v2,d,d,r1,a,boston,s,,1,1,1\ntrain_pool_v2,d,d,r1,a,boston,s,,1,1,1\n', 'repeats recording')):
            p = tmp / ('split_%d.csv' % len(refused))
            p.write_bytes((hdr + body).encode('utf-8'))
            try:
                W2.load_split_mapping({'train_pool_v2': {'path': str(p), 'sha256': sha_file(p)}}, expected={'train_pool_v2': sha_file(p)})
                raise AssertionError('not refused: ' + label)
            except ValueError as exc:
                assert needle in str(exc), (label, exc)
                refused[label] = str(exc)[-200:]
        assert {k: sha_file(v['path']) for k, v in SPLIT_MAPPING.items()} == inputs_before
        return {'train_cities': {rid: got[rid] for rid in recs}, 'dev_cities': {r['recording_id']: r['city'] for r in dman_rows},
                'city_counts_train': pop['city_counts'], 'refused': refused}
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_starting_frame_from_read_config():
    tmp = Path(tempfile.mkdtemp(prefix='cl86_sevena_sf_'))
    try:
        rc_before = sha_file(READ_CONFIG['path'])
        assert rc_before == READ_CONFIG['sha256']
        items = P5.hand_fixture(tmp)
        manifest = P5.binding(tmp / 'm.json', json.dumps({'batch_id': 'b', 'scenes': items}).encode())
        anchors = [{'recording_id': 'rec0', 'actual_anchor_timestamp_us': 1000, 'scenario_id': 'hand1', 's_ids': ['T']}]
        es = P5.binding(tmp / 'es.json', json.dumps(P5.expected_set_doc('b', manifest, anchors, set())).encode())
        base = {'template': P5.TEMPLATE, 'seven_a_tools': P5.SEVEN_A, 'anchor_attributes': None,
                'train_batches': [{'batch_id': 'b', 'expected_set': es, 'scene_manifest': manifest}]}
        cp, out = run_v2(tmp, base)
        assert cp.returncode == 0, cp.stderr[-3000:]
        rep = json.loads((out / 'CL78_COUNT_REPORT.json').read_text(encoding='utf-8'))
        assert rep['starting_frame'] == {'path': READ_CONFIG['path'], 'sha256': READ_CONFIG['sha256'], 'key': 'starting_frame', 'value': 0}
        refused = {}
        doc = json.loads(Path(READ_CONFIG['path']).read_text(encoding='utf-8'))
        altered = tmp / 'autobot_read_config_sf1.json'
        altered.write_bytes(json.dumps({**doc, 'starting_frame': 1}, indent=2).encode())
        for label, cfg, adapt, needle in (
                ('explicit starting_frame in run config', {**base, 'starting_frame': 0, 'read_config': READ_CONFIG, 'split_mapping': SPLIT_MAPPING}, False, 'must come only from the bound read config'),
                ('read config other than c9986209', {**base, 'read_config': {'path': str(altered), 'sha256': sha_file(altered)}}, True, 'is not the bound c9986209'),
                ('read config file altered behind the bound SHA', {**base, 'read_config': {'path': str(altered), 'sha256': READ_CONFIG['sha256']}}, True, 'read config SHA mismatch'),
                ('read config missing', {**base, 'read_config': {}}, True, 'is not the bound c9986209')):
            cp, _ = run_v2(tmp, cfg, adapt=adapt)
            assert cp.returncode != 0 and needle in cp.stderr, (label, cp.stderr[-500:])
            refused[label] = cp.stderr.strip().splitlines()[-1][-200:]
        bad_len = tmp / 'autobot_read_config_past22.json'
        bad_len.write_bytes(json.dumps({**doc, 'past_len': 22}, indent=2).encode())
        try:
            W2.read_starting_frame({'path': str(bad_len), 'sha256': sha_file(bad_len)}, expected_sha=sha_file(bad_len))
            raise AssertionError('past_len mismatch not refused')
        except ValueError as exc:
            assert 'past_len/future_len' in str(exc)
            refused['past_len mismatch'] = str(exc)[-200:]
        value, src = W2.read_starting_frame({'path': str(altered), 'sha256': sha_file(altered)}, expected_sha=sha_file(altered))
        assert value == 1 and src['value'] == 1
        v = np.zeros(82, dtype=bool)
        v[21] = True                                       # valid only at original frame 21
        scene = {'tracks': {'x': {'state': {'valid': v}}}}
        hv0, _ = W2.history_validity(scene, 0)
        hv1, _ = W2.history_validity(scene, value)
        assert hv0['x'] == (False, False) and hv1['x'] == (True, True)
        assert sha_file(READ_CONFIG['path']) == rc_before
        return {'starting_frame': rep['starting_frame'], 'refused': refused,
                'slice_check': {'starting_frame_0': list(hv0['x']), 'starting_frame_1': list(hv1['x'])}}
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    for name in ('test_dev_two_populations', 'test_hand_fixtures', 'test_real_scenes_vs_unitraj_l601', 'test_refusals_and_read_only'):
        case('cl80_' + name, getattr(P5, name))
    case('test_city_from_split_mapping', test_city_from_split_mapping)
    case('test_starting_frame_from_read_config', test_starting_frame_from_read_config)
    out = {'tool': {'path': str(V2), 'sha256': sha_file(V2)}, 'cl80_tests': {'path': str(CL80_TEST), 'sha256': CL80_TEST_SHA256},
           'cases': RESULTS, 'details': DETAILS, 'status': 'PASS' if all(v == 'PASS' for v in RESULTS.values()) else 'FAIL'}
    print(json.dumps(out, indent=1, sort_keys=True, default=str, ensure_ascii=False))
    return 0 if out['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
