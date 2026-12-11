"""expected_set.py on real local scene content (rehearsal_env.py), each output judged by the driver's
judge_expected.  Only the checker is a stand-in, so serial_driver.CHECKER_SHA is pointed at the stand-in's SHA for
these in-process judgements (test-only; the deployed driver keeps dee55254...)."""
import json
import shutil
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import rehearsal_env as RE  # noqa: E402
import serial_driver as S  # noqa: E402
import v4_rules as R  # noqa: E402

RESULTS, DETAILS = {}, {}
SPECS = [(p, None) for p in RE.SCENES]


def pick(data, want):
    """A track id by the filter's own criteria on the stored (= recomputed, after extension) summaries."""
    trajs_valid = {k: np.asarray(t['state']['valid'])[20] > 0 for k, t in data['tracks'].items()}
    for k, s in data['metadata']['object_summary'].items():
        ratio = s['valid_length'] / s['track_length']
        if k == 'ego' or not trajs_valid[k] or ratio < 0.5:
            continue
        if want == 'vehicle_kept' and s['type'] == 'VEHICLE' and s['moving_distance'] >= 2.5:
            return k
        if want == 'vehicle_dropped_by_distance' and s['type'] == 'VEHICLE' and s['moving_distance'] < 1.5:
            return k
        if want == 'pedestrian' and s['type'] == 'PEDESTRIAN':
            return k
    raise LookupError(want)


def run_case(name, specs, a_ids=None, env_extra=None, ego_rows=None, tamper=None):
    tmp = Path(tempfile.mkdtemp(prefix='cl75_es_%s_' % name))
    try:
        env = RE.Rehearsal(tmp, specs, a_ids=a_ids)
        if tamper:
            tamper(env)
        out = env.tmp / 'expected_set.json'
        cp, plan_sha = env.run(out, env_extra=env_extra)
        assert cp.returncode == 0, cp.stdout[-2000:] + cp.stderr[-2000:]
        es = json.loads(out.read_text(encoding='utf-8'))
        exc = RE.binding(env.tmp / 'ego_exclusions.json', json.dumps({'rows': ego_rows or []}).encode())
        S.CHECKER_SHA = RE.sha_file(env.e_dir / 'corrected_target_gate.py')
        j = S.judge_expected(env.bcfg(exc), out, plan_sha, R)
        return es, j, env
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def case(fn):
    try:
        DETAILS[fn.__name__] = fn()
        RESULTS[fn.__name__] = 'PASS'
    except Exception as exc:
        RESULTS[fn.__name__] = 'FAIL: %r' % exc


def test_s_bound_before_checker_and_pass():
    es, j, env = run_case('first', SPECS)
    s_by_k = {k: a['s_ids'] for k, a in enumerate(es['anchors'])}
    o = es['order']
    assert o['s_scan_done_unix_ns'] <= o['s_inputs_bound_unix_ns'] <= o['checker_started_unix_ns'] < o['checker_ended_unix_ns']
    out = es['checker']['stdout_json']
    assert out['stand_in'] == {'expected_set_existed_at_checker_time': False, 'inputs_bound_and_verified': True}
    assert out['a_sha256'] == es['checker']['inputs']['expected_targets']['sha256']
    assert out['sample_sha256'] == es['checker']['inputs']['expected_sample']['sha256']
    assert j['verification_status'] == 'D_BLOCKED', j['statuses']  # A empty here: every S item is an unclassified forward difference
    # second pass: A = S except the ego of anchor 0, whose A exclusion is moving-distance-only -> class I, PASS
    a_ids = {k: [t for t in v if not (k == 0 and t == 'ego')] for k, v in s_by_k.items()}
    assert 'ego' in s_by_k[0]
    key0 = env.keys[0]
    rows = [{'recording_id': key0[0], 'actual_anchor_timestamp_us': key0[1], 'all_reasons': R.MOVING_DISTANCE_ONLY}]
    es2, j2, _ = run_case('second', SPECS, a_ids=a_ids, ego_rows=rows)
    assert j2['verification_status'] == 'PASS', (j2['statuses'], j2['report']['problems'])
    d = j2['report']['difference_report']
    assert d['counts'] == {'class_I': 1, 'class_II': 0, 'reverse': 0, 'unclassified': 0}
    assert d['S_count'] == es2['S']['triples'] and d['A_count'] == es2['S']['triples'] - 1
    return {'S_triples': es2['S']['triples'], 'order': es2['order'], 'counts': d['counts'], 'timing': es2['timing']}


def test_erecalc_independent_copy_membership_mismatch():
    state = {}

    def lower_stored(data):  # stored summary says 1.5 m for a vehicle whose positions give >= 2.5 m
        k = pick(data, 'vehicle_kept')
        state['lowered'] = k
        data['metadata']['object_summary'][k]['moving_distance'] = 1.5

    def raise_stored(data):  # stored summary says 2.5 m for a vehicle whose positions give < 1.5 m
        k = pick(data, 'vehicle_dropped_by_distance')
        state['raised'] = k
        data['metadata']['object_summary'][k]['moving_distance'] = 2.5
    specs = [(RE.SCENES[0], lower_stored), (RE.SCENES[2], raise_stored)] + SPECS[3:5]
    es, j, _ = run_case('indep', specs)
    a0, a1 = es['anchors'][0], es['anchors'][1]
    assert state['lowered'] not in a0['s_ids'] and state['lowered'] in a0['erecalc_ids']   # E_stored used the stored 1.5
    assert state['raised'] in a1['s_ids'] and state['raised'] not in a1['erecalc_ids']      # E_stored used the stored 2.5
    assert es['stored_summary_untouched']['ok'] is True
    assert es['membership']['mismatch_count'] == 2
    kinds = {(f['track_id'], f['field']): f['kind'] for f in es['numeric']['out_of_rule']}
    assert kinds[(state['lowered'], 'moving_distance')] == 'exceeds_tolerance'
    assert j['verification_status'] == 'MEMBERSHIP_MISMATCH' and 'PENDING_REVIEW' in j['statuses']
    return {'lowered': state['lowered'], 'raised': state['raised'], 'statuses': j['statuses']}


def test_one_ulp_logged_only():
    def nudge(data):
        k = pick(data, 'vehicle_kept')
        s = data['metadata']['object_summary'][k]
        s['moving_distance'] = float(np.nextafter(s['moving_distance'], np.inf))
    es, j, _ = run_case('ulp', [(RE.SCENES[0], nudge)])
    assert es['numeric']['out_of_rule_count'] == 0 and es['membership']['mismatch_count'] == 0
    assert es['numeric']['within_tolerance']['moving_distance']['count'] >= 1
    assert 'PENDING_REVIEW' not in j['statuses'] and 'MEMBERSHIP_MISMATCH' not in j['statuses']
    return {'within_tolerance': es['numeric']['within_tolerance'], 'statuses': j['statuses']}


def test_integer_field_pending_review():
    def bump(data):
        k = pick(data, 'pedestrian')
        data['metadata']['object_summary'][k]['continuous_valid_length'] += 1
    es, j, _ = run_case('int', [(RE.SCENES[0], bump)])
    assert es['membership']['mismatch_count'] == 0
    assert [f['kind'] for f in es['numeric']['out_of_rule']] == ['int_mismatch']
    assert j['verification_status'] == 'PENDING_REVIEW', j['statuses']
    return {'finding': es['numeric']['out_of_rule'][0]}


def test_nan_and_missing_key_blocked():
    def nan(data):
        k = pick(data, 'pedestrian')
        data['metadata']['object_summary'][k]['moving_distance'] = float('nan')

    def drop_key(data):
        k = pick(data, 'pedestrian')
        del data['metadata']['object_summary'][k]['continuous_valid_length']
    es, j, _ = run_case('nan', [(RE.SCENES[0], nan), (RE.SCENES[2], drop_key)])
    kinds = sorted(f['kind'] for f in es['numeric']['out_of_rule'])
    assert kinds == ['key_set_mismatch', 'nonfinite'], kinds
    assert j['verification_status'] == 'PENDING_REVIEW'
    return {'kinds': kinds}


def test_h_not_equal_s_blocked():
    es, j, _ = run_case('hne', SPECS[:2], env_extra={'CL75_TEST_H_DROP': 'ego'})
    assert j['verification_status'] in ('S_NE_H', 'D_BLOCKED') and 'S_NE_H' in j['statuses']
    assert j['report']['H_vs_S']['missing'] >= 1
    return {'H_vs_S': {k: v for k, v in j['report']['H_vs_S'].items() if k != 'missing_items'}}


def test_scene_sha_mismatch_invalid():
    def tamper(env):
        doc = json.loads(Path(env.manifest['path']).read_text())
        doc['scenes'][0]['sha256'] = '0' * 64
        env.manifest = RE.binding(env.manifest['path'], json.dumps(doc).encode())
    es, j, _ = run_case('sha', SPECS[:2], tamper=tamper)
    assert es['scenes']['failures'][0]['reason'] == 'scene SHA differs from manifest'
    assert j['verification_status'] == 'EXPECT_INVALID'
    return {'failure': es['scenes']['failures'][0]['reason']}


def main():
    for fn in [v for k, v in sorted(globals().items()) if k.startswith('test_')]:
        case(fn)
    out = {'cases': RESULTS, 'details': DETAILS,
           'status': 'PASS' if all(v == 'PASS' for v in RESULTS.values()) else 'FAIL'}
    print(json.dumps(out, indent=1, sort_keys=True, default=str))
    return 0 if out['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
