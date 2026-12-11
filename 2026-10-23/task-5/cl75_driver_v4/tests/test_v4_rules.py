"""Unit tests of v4_rules.py: §3.4(ii) comparator, §3.4(i) membership, §3.3 D classes, §3.4(iv) rulings."""
import json
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import v4_rules as R  # noqa: E402

RESULTS = {}


def case(fn):
    try:
        fn()
        RESULTS[fn.__name__] = 'PASS'
    except Exception as exc:  # a failed case is reported, the others still run
        RESULTS[fn.__name__] = 'FAIL: %r' % exc


def summary(md=1.746163617828528, vl=81, tl=81, cvl=81, typ='VEHICLE', oid='ego'):
    return {'type': typ, 'object_id': oid, 'track_length': tl, 'moving_distance': md, 'valid_length': vl,
            'continuous_valid_length': cvl}


def kinds(stored, recalc):
    return {f['field']: f['kind'] for f in R.compare_summary(stored, recalc)}


def test_equal():
    assert set(kinds(summary(), summary()).values()) == {'equal'}
    assert R.out_of_rule(R.compare_summary(summary(), summary())) == []


def test_one_ulp_within_tolerance_logged_only():
    a = 2.1571641685245444
    b = float(np.nextafter(a, np.inf))
    f = R.compare_summary(summary(md=a), summary(md=b))
    assert kinds(summary(md=a), summary(md=b))['moving_distance'] == 'within_tolerance'
    assert R.out_of_rule(f) == []


def test_eight_spacing_boundary():
    a = 2.0
    tol = 8 * float(np.spacing(2.0))
    assert kinds(summary(md=a), summary(md=a + tol))['moving_distance'] == 'within_tolerance'
    assert kinds(summary(md=a), summary(md=float(np.nextafter(a + tol, np.inf))))['moving_distance'] == 'exceeds_tolerance'


def test_near_zero_uses_scale_one():
    tol1 = 8 * float(np.spacing(1.0))  # ~1.78e-15 absolute for |v| < 1
    assert abs(tol1 - 1.7763568394002505e-15) < 1e-30
    assert kinds(summary(md=1e-3), summary(md=1e-3 + 1e-15))['moving_distance'] == 'within_tolerance'
    assert kinds(summary(md=0.0), summary(md=1.7e-15))['moving_distance'] == 'within_tolerance'
    assert kinds(summary(md=1e-3), summary(md=1e-3 + 1e-14))['moving_distance'] == 'exceeds_tolerance'


def test_integer_field_diff_one_out_of_rule():
    k = kinds(summary(vl=81), summary(vl=80))
    assert k['valid_length'] == 'int_mismatch'
    k = kinds(summary(cvl=81), summary(cvl=82))
    assert k['continuous_valid_length'] == 'int_mismatch'


def test_nan_inf_blocked():
    for bad in (float('nan'), float('inf'), float('-inf')):
        k = kinds(summary(md=bad), summary(md=bad))
        assert k['moving_distance'] == 'nonfinite', (bad, k)
        k = kinds(summary(md=1.0), summary(md=bad))
        assert k['moving_distance'] == 'nonfinite'


def test_missing_key_type_shape_blocked():
    s = summary()
    r = dict(summary())
    del r['continuous_valid_length']
    assert kinds(s, r)['<summary>'] == 'key_set_mismatch'
    r = dict(summary(), valid_length=81.0)  # int vs float: no silent conversion
    assert kinds(s, r)['valid_length'] == 'type_mismatch'
    s2, r2 = dict(s, extra=np.zeros((3,))), dict(s, extra=np.zeros((4,)))
    assert kinds(s2, r2)['extra'] == 'shape_mismatch'
    s3, r3 = dict(s, extra=np.zeros((2, 3))), dict(s, extra=np.zeros((3, 2)))
    assert kinds(s3, r3)['extra'] == 'shape_mismatch'  # same size, no broadcast / reshape
    s4, r4 = dict(s, extra=np.zeros(3, dtype=np.int64)), dict(s, extra=np.zeros(3))
    assert kinds(s4, r4)['extra'] == 'type_mismatch'
    s5, r5 = dict(s, extra=[1.0, [2.0]]), dict(s, extra=[1.0, [2.0]])
    assert 'unsupported_type' in kinds(s5, r5).values()


def test_string_fields_exact():
    assert kinds(summary(typ='VEHICLE'), summary(typ='VEHICLE '))['type'] == 'string_mismatch'
    assert kinds(summary(oid='ego'), summary(oid='Ego'))['object_id'] == 'string_mismatch'


def test_array_elementwise():
    a = np.array([1.0, 2.0, 3.0])
    b = a.copy()
    b[1] = float(np.nextafter(2.0, 3.0))
    k = kinds(dict(summary(), arr=a), dict(summary(), arr=b))
    assert k['arr[1]'] == 'within_tolerance' and k['arr[0]'] == 'equal'
    b[2] = 3.1
    assert kinds(dict(summary(), arr=a), dict(summary(), arr=b))['arr[2]'] == 'exceeds_tolerance'


def test_membership_one_ulp_still_differs():
    # stored exactly at the threshold, recomputed one ulp below: membership differs although the values are
    # within the field tolerance; §3.4(i) decides on membership, never on the numeric difference
    stored, recalc = 2.0, float(np.nextafter(2.0, 0.0))
    assert R.within_tolerance(stored, recalc)
    assert not (stored < 2.0) and (recalc < 2.0)
    m = R.membership(['a', 'ego'], ['a'])
    assert not m['same'] and m['stored_only'] == ['ego']


def anchor(key, s_ids, er_ids=None, sdc='ego', ident=None):
    return {'recording_id': key[0], 'actual_anchor_timestamp_us': key[1], 'scenario_id': 'sid', 'sdc_id': sdc,
            's_ids': s_ids, 'erecalc_ids': s_ids if er_ids is None else er_ids,
            'identity': ident or {'a_ids_absent_from_scene': [], 'start_token_matches': True,
                                  'timestamps_sha_matches': True, 'anchor_token_matches': True}}


K1, K2 = ('rec', 1), ('rec', 2)


def test_class_I_passes():
    d = R.classify_d([anchor(K1, ['a', 'b', 'ego'])], {K1: ['a', 'b']}, {K1: R.MOVING_DISTANCE_ONLY})
    assert d['passed'] and d['counts']['class_I'] == 1 and d['S_count'] == 3 and d['A_count'] == 2


def test_class_I_conditions():
    # other A exclusion reasons -> unclassified
    d = R.classify_d([anchor(K1, ['a', 'ego'])], {K1: ['a']}, {K1: ['trajectory_filter_valid_ratio_lt_0_5']})
    assert not d['passed'] and d['counts']['unclassified'] == 1
    # no A exclusion row for the ego -> unclassified
    d = R.classify_d([anchor(K1, ['a', 'ego'])], {K1: ['a']}, {})
    assert d['counts']['unclassified'] == 1
    # non-ego tracks inconsistent at the same anchor -> the ego is not class I either
    d = R.classify_d([anchor(K1, ['a', 'c', 'ego'])], {K1: ['a']}, {K1: R.MOVING_DISTANCE_ONLY})
    assert d['counts']['class_I'] == 0 and d['counts']['unclassified'] == 2
    # E_recalc drops the ego -> not class I
    d = R.classify_d([anchor(K1, ['a', 'ego'], er_ids=['a'])], {K1: ['a']}, {K1: R.MOVING_DISTANCE_ONLY})
    assert d['counts']['class_I'] == 0 and d['counts']['unclassified'] == 1


def test_class_II_blocked():
    d = R.classify_d([anchor(K1, ['a'])], {}, {})
    assert not d['passed'] and d['counts']['class_II'] == 1
    d = R.classify_d([anchor(K1, ['a'], ident={'a_ids_absent_from_scene': ['zz'], 'start_token_matches': True,
                                               'timestamps_sha_matches': True, 'anchor_token_matches': True})],
                     {K1: ['a', 'zz']}, {})
    assert d['counts']['class_II'] == 1
    d = R.classify_d([anchor(K1, ['a'], ident={'a_ids_absent_from_scene': [], 'start_token_matches': True,
                                               'timestamps_sha_matches': False, 'anchor_token_matches': True})],
                     {K1: ['a']}, {})
    assert d['counts']['class_II'] == 1
    d = R.classify_d([anchor(K1, ['a'])], {K1: ['a'], K2: ['b']}, {})
    assert d['counts']['class_II'] == 1 and d['details']['class_II'][0]['reason'].startswith('A anchor absent')


def test_reverse_blocked():
    d = R.classify_d([anchor(K1, ['a'])], {K1: ['a', 'ego']}, {})
    assert not d['passed'] and d['counts']['reverse'] == 1


def test_unclassified_non_ego_forward():
    d = R.classify_d([anchor(K1, ['a', 'b'])], {K1: ['a']}, {})
    assert not d['passed'] and d['counts']['unclassified'] == 1


BINDING = {'token': 't' * 32, 'h5_sha256': 'h' * 64, 'provenance_sha256': 'p' * 64, 'tree_state_sha256': 's' * 64,
           'scene_manifest_sha256': 'm' * 64}


def finding(stored=81, recalc=80, kind='int_mismatch', field='valid_length'):
    return {'recording_id': 'rec', 'actual_anchor_timestamp_us': 1, 'track_id': 'ego', 'field': field, 'kind': kind,
            'stored': R.fmt(stored), 'recalc': R.fmt(recalc)}


def ruling(entries):
    return {**BINDING, 'ruling_id': 'r1', 'rule_version': R.RULE_VERSION, 'entries': entries, 'reason': 'test',
            'classification': R.CLASSIFICATIONS[0], 'ruled_at': '2026-10-28T12:00:00+08:00', 'ruled_by': 'tester'}


def test_ruling_releases_exact_match_only():
    f = finding()
    r = ruling([{k: f[k] for k in R.ENTRY_KEYS}])
    assert R.validate_ruling(r, BINDING) == []
    released, pending = R.apply_rulings([f], r)
    assert len(released) == 1 and not pending
    changed = finding(recalc=79)
    released, pending = R.apply_rulings([changed], r)
    assert not released and len(pending) == 1
    other_stored = finding(stored=82)
    assert R.apply_rulings([other_stored], r)[1] == [other_stored]


def test_ruling_float_recalc_tolerance():
    a, b = 2.5, 2.4
    f = finding(stored=a, recalc=b, kind='exceeds_tolerance', field='moving_distance')
    r = ruling([{k: f[k] for k in R.ENTRY_KEYS}])
    near = finding(stored=a, recalc=float(np.nextafter(b, 3.0)), kind='exceeds_tolerance', field='moving_distance')
    assert R.apply_rulings([near], r)[0] == [near]  # re-computation within tolerance of the ruled value
    far = finding(stored=a, recalc=2.41, kind='exceeds_tolerance', field='moving_distance')
    assert R.apply_rulings([far], r)[1] == [far]


def test_ruling_binding_and_kinds():
    f = finding()
    r = ruling([{k: f[k] for k in R.ENTRY_KEYS}])
    assert R.validate_ruling(dict(r, token='x' * 32), BINDING)
    assert R.validate_ruling(dict(r, rule_version='other'), BINDING)
    assert R.validate_ruling(dict(r, classification='whatever'), BINDING)
    bad = ruling([{**{k: f[k] for k in R.ENTRY_KEYS}, 'kind': 'nonfinite'}])
    assert R.validate_ruling(bad, BINDING)
    nan = {'recording_id': 'rec', 'actual_anchor_timestamp_us': 1, 'track_id': 'ego', 'field': 'moving_distance',
           'kind': 'nonfinite', 'stored': R.fmt(float('nan')), 'recalc': R.fmt(1.0)}
    assert R.apply_rulings([nan], ruling([{**{k: nan[k] for k in R.ENTRY_KEYS}}]))[1] == [nan]


def main():
    for fn in [v for k, v in sorted(globals().items()) if k.startswith('test_')]:
        case(fn)
    out = {'cases': RESULTS, 'status': 'PASS' if all(v == 'PASS' for v in RESULTS.values()) else 'FAIL',
           'tolerance_for_abs_below_1': 8 * float(np.spacing(1.0)), 'rule_version': R.RULE_VERSION}
    print(json.dumps(out, indent=1, sort_keys=True))
    return 0 if out['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
