"""CL v0.81 P1(d): R14 draft tests -- one positive case, every counterexample of the prompt must not map, a log without
context identifiers must give UNVERIFIED.  Synthetic logs only (the real native.log is not local).  A deliberately
naive "find a pair" reference implementation is run on the same cases to show the duplicate-pair cases discriminate."""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'tools'))
import r14_rule as R  # noqa: E402

SID, NAME = 'c45dc019878158f4', 'sd_nuplan_v1.1_c45dc019878158f4.pkl'
OSID, ONAME = '1b46a5cf797151ba', 'sd_nuplan_v1.1_1b46a5cf797151ba.pkl'
ITEM = {'scenario_id': SID, 'export_name': NAME, 'anchor_index': 20, 'records_in_scene': 0,
        'category': 'EXCEPTION_IN_NATIVE_LOG'}
NOC = 'Warning: no center objects at time step 20, scene_id=%s'
NONE = "Warning: 'NoneType' object is not iterable in %s"


def log(lines):
    return ('\n'.join(lines) + '\n').encode('utf-8')


def base_lines():
    return ['0/2915 data processed', NOC % OSID, NONE % ONAME, NOC % SID, NONE % NAME, '291/2915 data processed']


def ctx(lines, value='worker0'):
    return [value] * len(lines)


def naive(item, raw):
    """What R14 must NOT be: 'some no-center line and some NoneType line exist for the scene'."""
    text = raw.decode('utf-8', 'replace')
    return (re.search(re.escape(NOC % item['scenario_id']).replace('20', r'\d+'), text) is not None
            and (NONE % item['export_name']) in text)


def case(label, lines, want, item=None, context='same', sha=None):
    item = dict(ITEM, **(item or {}))
    raw = log(lines) if lines is not None else None
    cids = None if context is None else ctx(lines) if context == 'same' else context
    r = R.evaluate(item, raw, log_sha256=sha, context_ids=cids)
    return label, {'want': want, 'got': r['result'], 'ok': r['result'] == want,
                   'not_satisfied': r['not_satisfied'], 'undecidable': r['undecidable'],
                   'naive_pair_found': naive(item, raw) if raw is not None else None, 'lines': r['lines'],
                   'record_fields': sorted(r)}


def main():
    cases = []
    b = base_lines()
    # positive
    cases.append(case('positive', b, 'MAPPED'))
    # counterexamples (prompt r2 P1(d)), each must not map
    cases.append(case('nonetype_text_differs', [l.replace('is not iterable', 'is not subscriptable') if NAME in l else l for l in b], 'NOT_MAPPED'))
    cases.append(case('nonetype_text_differs_attribute', [("Warning: 'NoneType' object has no attribute 'shape' in %s" % NAME) if l == NONE % NAME else l for l in b], 'NOT_MAPPED'))
    cases.append(case('export_name_mismatch', [NONE % 'sd_nuplan_v1.1_ffffffffffffffff.pkl' if l == NONE % NAME else l for l in b], 'NOT_MAPPED'))
    cases.append(case('scene_id_mismatch', [NOC % 'ffffffffffffffff' if l == NOC % SID else l for l in b], 'NOT_MAPPED'))
    cases.append(case('missing_no_center_line', [l for l in b if l != NOC % SID], 'NOT_MAPPED'))
    cases.append(case('missing_nonetype_line', [l for l in b if l != NONE % NAME], 'NOT_MAPPED'))
    cases.append(case('extra_exception_line_for_scene', b + ["Warning: KeyError('sdc_id') in %s" % NAME], 'NOT_MAPPED'))
    cases.append(case('extra_traceback_for_scene', b + ['Traceback (most recent call last):', '  File "x.py", line 1, in <module>',
                                                        'ValueError: scene SHA differs from allow-list: %s' % NAME], 'NOT_MAPPED'))
    cases.append(case('extra_scene_warning_obj_invalid', b[:3] + ['Warning: obj_idx=0 is not valid at time step 20, scene_id=%s' % SID] + b[3:], 'NOT_MAPPED'))
    ctx_diff = ctx(b)
    ctx_diff[b.index(NONE % NAME)] = 'worker1'
    cases.append(case('different_worker_context', b, 'NOT_MAPPED', context=ctx_diff))
    cases.append(case('other_export_between', b[:4] + ["Warning: 'NoneType' object is not iterable in %s" % ONAME] + b[4:], 'NOT_MAPPED'))
    cases.append(case('other_export_between_progress_style', b[:4] + ['Warning: something in %s' % ONAME] + b[4:], 'NOT_MAPPED'))
    cases.append(case('t_ne_anchor_index', [l.replace('time step 20, scene_id=%s' % SID, 'time step 19, scene_id=%s' % SID) for l in b], 'NOT_MAPPED'))
    cases.append(case('records_ge_1', b, 'NOT_MAPPED', item={'records_in_scene': 1}))
    cases.append(case('records_many', b, 'NOT_MAPPED', item={'records_in_scene': 12}))
    cases.append(case('duplicate_pair_twice', b + [NOC % SID, NONE % NAME], 'NOT_MAPPED'))
    cases.append(case('duplicate_pair_three_times', b + [NOC % SID, NONE % NAME, NOC % SID, NONE % NAME], 'NOT_MAPPED'))
    cases.append(case('duplicate_no_center_only', b + [NOC % SID], 'NOT_MAPPED'))
    cases.append(case('duplicate_nonetype_only', b + [NONE % NAME], 'NOT_MAPPED'))
    cases.append(case('log_without_context_info', b, 'UNVERIFIED', context=None))
    # further conservative paths
    cases.append(case('order_reversed', b[:3] + [NONE % NAME, NOC % SID] + b[5:], 'NOT_MAPPED'))
    cases.append(case('unattributed_line_between', b[:4] + ['some unexplained line'] + b[4:], 'UNVERIFIED'))
    cases.append(case('records_unknown', b, 'UNVERIFIED', item={'records_in_scene': None}))
    cases.append(case('log_not_available', None, 'UNVERIFIED', context=None))
    cases.append(case('log_sha_mismatch', b, 'NOT_MAPPED', sha='0' * 64))
    cases.append(case('category_filter_silent', b, 'NOT_APPLICABLE', item={'category': 'FILTER_SILENT'}))
    cases.append(case('no_context_and_records_ge_1', b, 'NOT_MAPPED', item={'records_in_scene': 1}, context=None))
    out = dict(cases)
    ok = all(v['ok'] for v in out.values())
    never_mapped = [k for k, v in out.items() if k != 'positive' and v['got'] == 'MAPPED']
    naive_maps_duplicates = all(out[k]['naive_pair_found'] for k in ('duplicate_pair_twice', 'duplicate_pair_three_times'))
    # (iv) the mapping record of the positive case
    pos = R.evaluate(ITEM, log(b), context_ids=ctx(b))
    record_ok = (pos['original_category'] == 'EXCEPTION_IN_NATIVE_LOG' and pos['mapped_category'] == 'NO_CENTER_OBJECTS'
                 and pos['rule'] == 'R14' and pos['ruling_basis'] == '待裁定' and pos['log_sha256']
                 and [l['line_no'] for l in pos['lines']] == [4, 5] and 'not thereby allowed' in pos['effect_if_mapped'])
    summary = {'status': 'PASS' if ok and not never_mapped and naive_maps_duplicates and record_ok else 'FAIL',
               'cases': len(out), 'as_expected': sum(v['ok'] for v in out.values()),
               'counterexamples_mapped': never_mapped,
               'naive_find_a_pair_would_map_duplicates': naive_maps_duplicates,
               'positive_record_iv_ok': bool(record_ok), 'positive_record': pos}
    print(json.dumps({'summary': summary, 'cases': out}, indent=1, ensure_ascii=False))
    return 0 if summary['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
