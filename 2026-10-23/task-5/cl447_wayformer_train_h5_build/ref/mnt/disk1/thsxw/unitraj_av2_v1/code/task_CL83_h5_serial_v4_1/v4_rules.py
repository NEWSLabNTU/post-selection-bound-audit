#!/usr/bin/env python3
"""CL v0.75 decision rules (contract revision v0.74, 修订版 12:00, SHA b1022060...), shared by the in-shell
expected-set worker and the serial driver v4.  Pure functions; numpy only for numpy.spacing.

  compare_summary   §3.4(ii): stored vs recomputed object_summary of one track.
  membership        §3.4(i):  E_stored vs E_recalc VEHICLE sets of one anchor.
  classify_d        §3.3:     D = S △ A, class I (forward ego, moving-distance-only A exclusion) / class II /
                              reverse / unclassified.
  validate_ruling, apply_rulings  §3.4(iv): a human ruling releases only exactly matching numeric findings."""
import math

import numpy as np

APPROVED_CONTRACT = 'H5_CONTRACT_REVISION_v0_74_APPROVED.md'
APPROVED_CONTRACT_SHA256 = 'b1022060a1adb66e87be511e8bb704ac4bda384154d34aaae02ff974ccd0f005'
APPROVED_CONTRACT_LABEL = '修订版 12:00'
RULE_VERSION = 'cl74-v0.74-rev1200-b1022060'
TOLERANCE_NAME = '以 1 为最小参考尺度的 8-spacing 预设工程容差'
TOLERANCE_ULPS = 8
EXACT_STRING_KEYS = ('type', 'object_id')
MOVING_DISTANCE_ONLY = ['trajectory_filter_vehicle_moving_distance_lt_2m']
WITHIN = ('equal', 'within_tolerance')
RULABLE = ('exceeds_tolerance', 'int_mismatch')  # finite, present, same type: the only kinds a ruling can release
CLASSIFICATIONS = ('有记录的正常生成阶段差异', '特定输入触发的缺陷', '广泛的生成错误')


def tolerance(a, b):
    return TOLERANCE_ULPS * float(np.spacing(max(abs(a), abs(b), 1.0)))


def within_tolerance(a, b):
    a, b = float(np.float64(a)), float(np.float64(b))
    if not (math.isfinite(a) and math.isfinite(b)):
        return False
    return abs(a - b) <= tolerance(a, b)


def fmt(value):
    """Exact, JSON-safe representation (floats with repr and hex)."""
    if isinstance(value, (bool, np.bool_)):
        return {'bool': bool(value)}
    if isinstance(value, (int, np.integer)):
        return {'int': int(value)}
    if isinstance(value, (float, np.floating)):
        f = float(value)
        return {'float': repr(f), 'hex': f.hex() if math.isfinite(f) else repr(f)}
    if isinstance(value, str):
        return {'str': value}
    if value is None:
        return {'none': True}
    if isinstance(value, np.ndarray):
        return {'ndarray': {'dtype': str(value.dtype), 'shape': list(value.shape)}}
    return {'type': type(value).__name__, 'repr': repr(value)[:200]}


def _kind(value):
    if isinstance(value, (bool, np.bool_)):
        return 'bool'
    if isinstance(value, (int, np.integer)):
        return 'int'
    if isinstance(value, (float, np.floating)):
        return 'float'
    if isinstance(value, str):
        return 'str'
    if value is None:
        return 'none'
    if isinstance(value, (np.ndarray, list, tuple)):
        return 'array'
    if isinstance(value, dict):
        return 'dict'
    return 'unsupported'


def _scalar(path, a, b, out):
    ka, kb = _kind(a), _kind(b)
    if ka != kb:
        out.append({'field': path, 'kind': 'type_mismatch', 'stored': fmt(a), 'recalc': fmt(b)})
    elif ka == 'float':
        fa, fb = float(np.float64(a)), float(np.float64(b))
        if not (math.isfinite(fa) and math.isfinite(fb)):
            out.append({'field': path, 'kind': 'nonfinite', 'stored': fmt(fa), 'recalc': fmt(fb)})
        elif fa == fb:
            out.append({'field': path, 'kind': 'equal'})
        elif abs(fa - fb) <= tolerance(fa, fb):
            out.append({'field': path, 'kind': 'within_tolerance', 'stored': fmt(fa), 'recalc': fmt(fb),
                        'abs_diff': repr(abs(fa - fb)), 'tolerance': repr(tolerance(fa, fb))})
        else:
            out.append({'field': path, 'kind': 'exceeds_tolerance', 'stored': fmt(fa), 'recalc': fmt(fb),
                        'abs_diff': repr(abs(fa - fb)), 'tolerance': repr(tolerance(fa, fb))})
    elif ka in ('int', 'bool'):
        out.append({'field': path, 'kind': 'equal'} if int(a) == int(b) else
                   {'field': path, 'kind': 'int_mismatch', 'stored': fmt(a), 'recalc': fmt(b)})
    elif ka == 'str':
        out.append({'field': path, 'kind': 'equal'} if a == b else
                   {'field': path, 'kind': 'string_mismatch', 'stored': fmt(a), 'recalc': fmt(b)})
    elif ka == 'none':
        out.append({'field': path, 'kind': 'equal'})
    elif ka == 'dict':
        _mapping(path + '.', a, b, out)
    elif ka == 'array':
        _array(path, a, b, out)
    else:
        out.append({'field': path, 'kind': 'unsupported_type', 'stored': fmt(a), 'recalc': fmt(b)})


def _array(path, a, b, out):
    try:
        xa, xb = np.asarray(a), np.asarray(b)
    except Exception:  # ragged or otherwise not an array: never broadcast or skip
        out.append({'field': path, 'kind': 'unsupported_type', 'stored': fmt(a), 'recalc': fmt(b)})
        return
    if xa.shape != xb.shape:
        out.append({'field': path, 'kind': 'shape_mismatch', 'stored': list(xa.shape), 'recalc': list(xb.shape)})
        return
    if xa.dtype.kind != xb.dtype.kind or xa.dtype.kind not in 'biuf':
        out.append({'field': path, 'kind': 'type_mismatch', 'stored': str(xa.dtype), 'recalc': str(xb.dtype)})
        return
    for index in np.ndindex(xa.shape):
        _scalar('%s%s' % (path, list(index)), xa[index].item(), xb[index].item(), out)


def _mapping(prefix, a, b, out):
    a, b = {str(k): v for k, v in a.items()}, {str(k): v for k, v in b.items()}
    missing, extra = sorted(set(a) - set(b)), sorted(set(b) - set(a))
    if missing or extra:
        out.append({'field': prefix.rstrip('.') or '<summary>', 'kind': 'key_set_mismatch',
                    'stored_only': missing, 'recalc_only': extra})
    for key in sorted(set(a) & set(b)):
        va, vb = a[key], b[key]
        if key in EXACT_STRING_KEYS:
            if type(va) is not type(vb) or va != vb:
                out.append({'field': prefix + key, 'kind': 'string_mismatch', 'stored': fmt(va), 'recalc': fmt(vb)})
            else:
                out.append({'field': prefix + key, 'kind': 'equal'})
        else:
            _scalar(prefix + key, va, vb, out)


def compare_summary(stored, recalc):
    """All field findings of one track; kinds outside WITHIN are out of rule (§3.4(ii)/(iii))."""
    out = []
    if not isinstance(stored, dict) or not isinstance(recalc, dict):
        return [{'field': '<summary>', 'kind': 'type_mismatch', 'stored': fmt(stored), 'recalc': fmt(recalc)}]
    _mapping('', stored, recalc, out)
    return out


def out_of_rule(findings):
    return [f for f in findings if f['kind'] not in WITHIN]


def membership(stored_ids, recalc_ids):
    s, r = set(stored_ids), set(recalc_ids)
    return {'same': s == r, 'stored_only': sorted(s - r), 'recalc_only': sorted(r - s)}


def classify_d(anchors, a_rows, ego_exclusions):
    """§3.3.  anchors: worker rows (recording_id, actual_anchor_timestamp_us, sdc_id, s_ids, erecalc_ids,
    identity{...}).  a_rows: {(rid, ts): [A target ids]} for this batch.  ego_exclusions: {(rid, ts): reasons list}.
    Returns counts and per-item details; passed only when class II, reverse and unclassified are all empty."""
    details = {'class_I': [], 'class_II': [], 'reverse': [], 'unclassified': []}
    s_total = a_total = 0
    seen = set()
    for row in anchors:
        key = (row['recording_id'], int(row['actual_anchor_timestamp_us']))
        seen.add(key)
        s = set(row['s_ids'])
        s_total += len(s)
        ident = row.get('identity') or {}
        base = {'recording_id': key[0], 'actual_anchor_timestamp_us': key[1], 'scenario_id': row.get('scenario_id')}
        if key not in a_rows:
            details['class_II'].append({**base, 'reason': 'anchor absent from A'})
            continue
        a = set(a_rows[key])
        a_total += len(a)
        problems = [k for k in ('start_token_matches', 'timestamps_sha_matches', 'anchor_token_matches')
                    if ident.get(k) is False]
        if ident.get('a_ids_absent_from_scene'):
            problems.append('A track ids absent from scene: %s' % ident['a_ids_absent_from_scene'])
        if problems:
            details['class_II'].append({**base, 'reason': 'identity mismatch', 'problems': problems})
            continue
        sdc = row['sdc_id']
        non_ego_same = (s - {sdc}) == (a - {sdc})
        ego_same_membership = (sdc in s) == (sdc in set(row['erecalc_ids']))
        for t in sorted(s - a):
            item = {**base, 'track_id': t}
            reasons = ego_exclusions.get(key)
            if (t == sdc and reasons == MOVING_DISTANCE_ONLY and non_ego_same and ego_same_membership):
                details['class_I'].append({**item, 'a_exclusion_reasons': reasons})
            else:
                details['unclassified'].append({**item, 'a_exclusion_reasons': reasons, 'is_sdc': t == sdc,
                                                'non_ego_consistent': non_ego_same,
                                                'ego_membership_consistent': ego_same_membership})
        for t in sorted(a - s):
            details['reverse'].append({**base, 'track_id': t})
    for key in sorted(set(a_rows) - seen):
        details['class_II'].append({'recording_id': key[0], 'actual_anchor_timestamp_us': key[1],
                                    'reason': 'A anchor absent from the scene manifest'})
    counts = {k: len(v) for k, v in details.items()}
    return {'S_count': s_total, 'A_count': a_total, 'counts': counts, 'details': details,
            'passed': counts['class_II'] == counts['reverse'] == counts['unclassified'] == 0}


RULING_KEYS = ('ruling_id', 'token', 'h5_sha256', 'provenance_sha256', 'tree_state_sha256', 'scene_manifest_sha256',
               'rule_version', 'entries', 'reason', 'classification', 'ruled_at', 'ruled_by')
ENTRY_KEYS = ('recording_id', 'actual_anchor_timestamp_us', 'track_id', 'field', 'kind', 'stored', 'recalc')


def validate_ruling(ruling, binding):
    """binding: token/h5/provenance/tree_state/manifest SHAs of the product under acceptance."""
    problems = [k for k in RULING_KEYS if k not in ruling]
    if problems:
        return ['ruling missing keys: %s' % problems]
    for key in ('token', 'h5_sha256', 'provenance_sha256', 'tree_state_sha256', 'scene_manifest_sha256'):
        if ruling[key] != binding[key]:
            problems.append('ruling %s differs from the product' % key)
    if ruling['rule_version'] != RULE_VERSION:
        problems.append('ruling rule_version differs')
    if ruling['classification'] not in CLASSIFICATIONS:
        problems.append('ruling classification not one of the three registered classes')
    if not isinstance(ruling['entries'], list) or not ruling['entries']:
        problems.append('ruling has no entries')
    for e in ruling.get('entries') or []:
        if any(k not in e for k in ENTRY_KEYS) or e['kind'] not in RULABLE:
            problems.append('ruling entry malformed or of a kind a ruling cannot release: %s' % e)
    return problems


def _same_stored(a, b):
    return a == b  # fmt() dicts: float repr+hex, int value: bit-identical / exact


def _recalc_close(ruled, new):
    if 'float' in ruled and 'float' in new:
        return within_tolerance(float(ruled['float']), float(new['float']))
    return ruled == new


def apply_rulings(findings, ruling):
    """findings: out-of-rule numeric findings with anchor/track context.  Returns (released, still_pending).
    Membership findings are never passed here and are never released."""
    released, pending = [], []
    entries = (ruling or {}).get('entries') or []
    for f in findings:
        match = next((e for e in entries if f['kind'] in RULABLE and e['kind'] == f['kind']
                      and e['recording_id'] == f['recording_id']
                      and int(e['actual_anchor_timestamp_us']) == int(f['actual_anchor_timestamp_us'])
                      and e['track_id'] == f['track_id'] and e['field'] == f['field']
                      and _same_stored(e['stored'], f['stored']) and _recalc_close(e['recalc'], f['recalc'])), None)
        (released if match else pending).append(f)
    return released, pending
