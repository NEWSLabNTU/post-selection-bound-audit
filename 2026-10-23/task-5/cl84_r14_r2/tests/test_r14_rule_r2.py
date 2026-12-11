"""CL v0.84 P1: R14-r2 tests (synthetic logs; the real 14 items are in tools/r14_r2_mapping_14.py).

Part 1 -- the 28 R14 cases, inputs taken verbatim from cl81_dev_v1/tests/test_r14_rule.py (imported, not copied),
evaluated by R14-r2.  Approval note clause 2: only a case changed by the now-allowed type warning may change its
expectation, each listed with old / new expectation and basis; every other case keeps the R14 expectation.
Part 2 -- new R14-r2 cases: positives with zero, one, many legal not-selected lines; counterexamples (type still in
the selected set, warning after the no-center line, mixed other warnings or obj_idx, cross-scene not-selected lines,
other wordings, proofs missing / not closed, order evidence broken).  A naive "drop every line that says not
selected" variant is run on the same logs to show the cases discriminate.
Part 3 -- structure: no scene_id in the rule source, R14 files unchanged, record fields."""
import contextlib
import hashlib
import io
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
T5 = ROOT.parent
sys.path.insert(0, str(ROOT))
import r14_rule_r2 as R2  # noqa: E402

OLD_RULE = T5 / 'cl81_dev_v1' / 'tools' / 'r14_rule.py'
OLD_TEST = T5 / 'cl81_dev_v1' / 'tests' / 'test_r14_rule.py'
OLD_RULE_SHA = '48b7227efd9a8781bf5ca1a73ebb44ef1266deabd906e3068508a2d8395a0dca'
OLD_TEST_SHA = '088dc3c21889d0e496350205ed8736d94e4a9e663eaa220d6c63af838becf3d3'
PROOF = ROOT / 'R14_R2_PROOF.json'
R1_JSON = T5 / 'cl82_dev_v1_evidence' / 'R1_NATIVE_LOG_EVIDENCE.json'

SID, OSID, XSID = '5a5a5a5a5a5a5a5a', '0b0b0b0b0b0b0b0b', '0c0c0c0c0c0c0c0c'
NAME, ONAME = 'sd_nuplan_v1.1_%s.pkl' % SID, 'sd_nuplan_v1.1_%s.pkl' % OSID
ITEM = {'scenario_id': SID, 'export_name': NAME, 'anchor_index': 20, 'records_in_scene': 0,
        'category': 'EXCEPTION_IN_NATIVE_LOG'}
NOC = 'Warning: no center objects at time step 20, scene_id=%s'
NONE = "Warning: 'NoneType' object is not iterable in %s"
NS = R2.NOT_SELECTED_PREFIX + '%s'
OBJ = 'Warning: obj_idx=3 is not valid at time step 20, scene_id=%s'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def proofs():
    raw = PROOF.read_bytes()
    doc = json.loads(raw)
    digest = hashlib.sha256(raw).hexdigest()
    t, c = doc['type_condition_proof'], doc['context_code_proof']
    return ({'status': t['status'], 'text': t['text'], 'open_links': t['open_links'], 'proof_sha256': digest},
            {'status': c['status'], 'open_links': c['open_links'], 'proof_sha256': digest})


TYPE_OK, CTX_OK = proofs()


def log(lines):
    return ('\n'.join(lines) + '\n').encode('utf-8')


def scene(n_ns, sid=SID, name=NAME):
    return [NS % sid] * n_ns + [NOC % sid, NONE % name]


def frame(own):
    """progress, a previous scene that also had not-selected lines, the item's lines, a following normal scene"""
    return (['0/2915 data processed', NS % OSID] + [NOC % OSID, NONE % ONAME] + own
            + [NS % XSID, NS % XSID, '291/2915 data processed'])


def naive(item, lines, **kw):
    """What R14-r2 must NOT be: R14 plus 'ignore every line that contains not selected'."""
    kept = [l for l in lines if 'not selected' not in l and 'not a selected' not in l]
    return R2.evaluate(item, log(kept), **kw)['result']


def run(label, lines, want, item=None, context=None, ctx_proof=CTX_OK, type_proof=TYPE_OK, type_ev=None, sha_=None):
    item = dict(ITEM, **(item or {}))
    cids = None if context is None else [context] * len(lines) if isinstance(context, str) else context
    kw = {'log_sha256': sha_, 'context_ids': cids, 'context_proof': ctx_proof, 'type_proof': type_proof,
          'type_in_selected': type_ev}
    r = R2.evaluate(item, log(lines), **kw)
    return label, {'want': want, 'got': r['result'], 'ok': r['result'] == want, 'not_satisfied': r['not_satisfied'],
                   'undecidable': r['undecidable'],
                   'conditions': {k: (v or {}).get('result') for k, v in r['conditions'].items()},
                   'allowed_not_selected_count': r.get('allowed_not_selected_count'),
                   'naive_drop_not_selected_result': naive(item, lines, **kw)}


def part1():
    """the 28 R14 inputs, evaluated by R14 (unchanged) and by R14-r2"""
    sys.path.insert(0, str(OLD_TEST.parent))
    import test_r14_rule as OLD  # noqa: E402  (its own import puts cl81_dev_v1/tools first and loads r14_rule)

    def collect(module):
        OLD.R = module
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = OLD.main()
        return code, json.loads(buf.getvalue())

    import r14_rule as R14  # noqa: E402
    code_old, old = collect(R14)

    class Adapter:  # R14 call signature -> R14-r2, same arguments, no proofs (the inputs stay those of R14)
        @staticmethod
        def evaluate(item, raw, log_sha256=None, context_ids=None):
            return R2.evaluate(item, raw, log_sha256=log_sha256, context_ids=context_ids)

    code_new, new = collect(Adapter)
    OLD.R = R14
    rows, changed = {}, []
    for k, v in old['cases'].items():
        n = new['cases'][k]
        rows[k] = {'r14_expected': v['want'], 'r14_got': v['got'], 'r14_ok': v['ok'], 'r14_r2_got': n['got'],
                   'r14_r2_expected': v['want'], 'unchanged': n['got'] == v['want']}
        if n['got'] != v['want']:
            changed.append(k)
    has_ns = [k for k in old['cases'] if any('not a selected type' in (l.get('text') or '')
                                             for l in old['cases'][k]['lines'])]
    return {'cases': len(rows), 'r14_original_exit': code_old, 'r14_original_status': old['summary']['status'],
            'r14_original_as_expected': old['summary']['as_expected'],
            'r14_r2_as_r14_expected': sum(r['unchanged'] for r in rows.values()),
            'expectation_changes': [], 'cases_whose_r2_result_differs_from_r14_expectation': changed,
            'cases_containing_a_not_selected_line': has_ns,
            'r14_test_source_mentions_not_a_selected_type': 'not a selected type' in OLD_TEST.read_text(encoding='utf-8'),
            'clause_2_note': 'none of the 28 R14 inputs contains a not-selected line and no proof is passed (inputs '
                             'unchanged), so clause 2 allows no change; every case keeps its R14 expectation',
            'r14_r2_positive_record_rule': new['summary']['positive_record']['rule'],
            'old_summary_record_check_note': 'the R14 test also checks rule == "R14" in its positive record; under '
                                             'R14-r2 that field is "R14-r2" by design (summary status %s), the 28 '
                                             'case results are compared case by case above' % new['summary']['status'],
            'rows': rows}


def part2():
    c = []
    c.append(run('r2_zero_not_selected_lines', frame(scene(0)), 'MAPPED'))
    c.append(run('r2_one_not_selected_line', frame(scene(1)), 'MAPPED'))
    c.append(run('r2_many_not_selected_lines', frame(scene(13)), 'MAPPED'))
    c.append(run('r2_run_right_after_progress_line', ['0/2915 data processed'] + scene(3) + ['291/2915 data processed'],
                 'MAPPED'))
    c.append(run('r2_per_line_context_ids_same', frame(scene(2)), 'MAPPED', context='worker0', ctx_proof=None))
    c.append(run('r2_per_line_type_evidence_false', frame(scene(2)), 'MAPPED', type_proof=None,
                 type_ev={5: False, 6: False}))
    # counterexamples
    c.append(run('r2_type_in_selected_set', frame(scene(2)), 'NOT_MAPPED', type_ev={6: True}))
    c.append(run('r2_type_proof_missing', frame(scene(2)), 'UNVERIFIED', type_proof=None))
    c.append(run('r2_type_proof_not_closed', frame(scene(2)), 'UNVERIFIED',
                 type_proof=dict(TYPE_OK, status='NOT_CLOSED', open_links=['T1_unique_print_site'])))
    c.append(run('r2_type_proof_for_other_text', frame(scene(2)), 'UNVERIFIED',
                 type_proof=dict(TYPE_OK, text='Warning: something else for scene_id=')))
    c.append(run('r2_not_selected_between_pair', frame([NS % SID, NOC % SID, NS % SID, NONE % NAME]), 'NOT_MAPPED'))
    c.append(run('r2_not_selected_after_nonetype', frame(scene(1) + [NS % SID]), 'NOT_MAPPED'))
    c.append(run('r2_gap_line_between_run_and_no_center', frame([NS % SID, 'some unexplained line', NOC % SID,
                                                                 NONE % NAME]), 'NOT_MAPPED'))
    c.append(run('r2_obj_idx_line_in_run', frame([NS % SID, OBJ % SID, NS % SID, NOC % SID, NONE % NAME]), 'NOT_MAPPED'))
    c.append(run('r2_obj_idx_line_alone', frame([OBJ % SID, NOC % SID, NONE % NAME]), 'NOT_MAPPED'))
    c.append(run('r2_other_warning_in_run', frame([NS % SID, 'Warning: empty HDMap %s' % SID, NOC % SID, NONE % NAME]),
                 'NOT_MAPPED'))
    c.append(run('r2_other_scene_not_selected_inside_run', frame([NS % SID, NS % XSID, NOC % SID, NONE % NAME]),
                 'NOT_MAPPED'))
    own_early = ['0/2915 data processed', NS % SID, NS % OSID, NOC % OSID, NONE % ONAME] + scene(1) + ['291/2915 data processed']
    c.append(run('r2_own_not_selected_in_other_scene_region', own_early, 'NOT_MAPPED'))
    c.append(run('r2_other_scene_not_selected_between_pair', frame([NS % SID, NOC % SID, NS % XSID, NONE % NAME]),
                 'UNVERIFIED'))
    c.append(run('r2_near_text_trailing_space', frame([NS % SID + ' ', NOC % SID, NONE % NAME]), 'NOT_MAPPED'))
    c.append(run('r2_other_wording_contains_not_selected', frame(['Warning: agent not selected for scene_id=%s' % SID,
                                                                  NOC % SID, NONE % NAME]), 'NOT_MAPPED'))
    c.append(run('r2_prefix_variant', frame(['Warning: type in data is not a selected type for scene_id=%s' % SID,
                                             NOC % SID, NONE % NAME]), 'NOT_MAPPED'))
    c.append(run('r2_duplicate_pair_with_run', frame(scene(2) + scene(1)), 'NOT_MAPPED'))
    c.append(run('r2_context_proof_missing', frame(scene(2)), 'UNVERIFIED', ctx_proof=None))
    c.append(run('r2_context_proof_not_closed', frame(scene(2)), 'UNVERIFIED',
                 ctx_proof=dict(CTX_OK, status='NOT_CLOSED', open_links=['C1_single_call_no_workers'])))
    c.append(run('r2_order_scene_returns_elsewhere', frame(scene(2)) + [NS % OSID], 'UNVERIFIED'))
    c.append(run('r2_order_progress_not_increasing', frame(scene(2)) + ['0/2915 data processed'], 'UNVERIFIED'))
    c.append(run('r2_order_two_denominators', frame(scene(2)) + ['582/2914 data processed'], 'UNVERIFIED'))
    lines = frame(scene(2))
    ids = ['worker0'] * len(lines)
    ids[lines.index(NS % SID)] = 'worker1'
    c.append(run('r2_per_line_context_differs_for_run_line', lines, 'NOT_MAPPED', context=ids, ctx_proof=None))
    c.append(run('r2_records_ge_1_with_run', frame(scene(2)), 'NOT_MAPPED', item={'records_in_scene': 1}))
    c.append(run('r2_t_ne_anchor_with_run', [l.replace('time step 20, scene_id=%s' % SID, 'time step 19, scene_id=%s' % SID)
                                              for l in frame(scene(2))], 'NOT_MAPPED'))
    c.append(run('r2_log_sha_mismatch_with_run', frame(scene(2)), 'NOT_MAPPED', sha_='0' * 64))
    c.append(run('r2_category_filter_silent_with_run', frame(scene(2)), 'NOT_APPLICABLE', item={'category': 'FILTER_SILENT'}))
    out = dict(c)
    positives = [k for k, v in out.items() if v['want'] == 'MAPPED']
    mapped_counter = [k for k, v in out.items() if v['want'] != 'MAPPED' and v['got'] == 'MAPPED']
    naive_maps = [k for k, v in out.items() if v['want'] != 'MAPPED' and v['naive_drop_not_selected_result'] == 'MAPPED']
    return {'cases': len(out), 'as_expected': sum(v['ok'] for v in out.values()), 'positives': positives,
            'counterexamples_mapped': mapped_counter,
            'naive_drop_not_selected_would_map': naive_maps, 'rows': out}


def part3():
    src = Path(R2.__file__).read_text(encoding='utf-8')
    ids = [e['scenario_id'] for e in json.loads(R1_JSON.read_text(encoding='utf-8'))['exception_14']]
    hex16 = sorted(set(re.findall(r'(?<![0-9a-f])[0-9a-f]{16}(?![0-9a-f])', src)))
    r = R2.evaluate(ITEM, log(frame(scene(2))), context_proof=CTX_OK, type_proof=TYPE_OK)
    keys = set()

    def walk(o):
        if isinstance(o, dict):
            keys.update(o)
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)

    walk(r)
    typeish = sorted(k for k in keys if k != 'type_values_output' and any(w in k.lower() for w in
                                                                         ('type_value', 'object_id', 'obj_type', 'object_type')))
    checks = {'no_exception_14_scene_id_in_rule_source': not any(i in src for i in ids),
              'no_16_hex_literal_in_rule_source': hex16 == [],
              'r14_rule_unchanged': sha(OLD_RULE) == OLD_RULE_SHA,
              'r14_test_unchanged': sha(OLD_TEST) == OLD_TEST_SHA,
              'all_conditions_reported': all(v is not None for v in r['conditions'].values()),
              'result_note_present': r['result_note'] == R2.RESULT_NOTE,
              'no_type_value_output': r['type_condition']['type_values_output'] is False and typeish == [],
              'log_has_no_worker_identifier_kept': r['context']['log_has_worker_identifier'] is False}
    return {'checks': checks, 'ok': all(checks.values()), 'positive_record': r}


def main():
    p1, p2, p3 = part1(), part2(), part3()
    ok = (p1['r14_original_exit'] == 0 and p1['r14_original_status'] == 'PASS' and p1['cases'] == 28
          and p1['r14_r2_as_r14_expected'] == 28 and not p1['cases_whose_r2_result_differs_from_r14_expectation']
          and p2['as_expected'] == p2['cases'] and not p2['counterexamples_mapped'] and p2['naive_drop_not_selected_would_map']
          and p3['ok'])
    summary = {'status': 'PASS' if ok else 'FAIL',
               'part1_r14_cases': p1['cases'], 'part1_r14_original': '%s %d/28' % (p1['r14_original_status'],
                                                                                   p1['r14_original_as_expected']),
               'part1_r14_r2_as_r14_expected': p1['r14_r2_as_r14_expected'],
               'part1_expectation_changes': p1['expectation_changes'],
               'part2_cases': p2['cases'], 'part2_as_expected': p2['as_expected'],
               'part2_counterexamples_mapped': p2['counterexamples_mapped'],
               'part2_naive_would_map': p2['naive_drop_not_selected_would_map'], 'part3': p3['checks'],
               'proof_sha256': TYPE_OK['proof_sha256']}
    print(json.dumps({'summary': summary, 'part1': p1, 'part2': p2, 'part3': p3}, indent=1, ensure_ascii=False))
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
