"""Pre-native census, mapping and eligibility (spec Order step 2-3; W:9-21; X A1; rows 005, 268, 269).

Label-free part (`prepare_mapping`) runs before any provider is constructed: partition of the 5,867-row stage-0 list into
cached scenes and registered native exceptions, lexical ordinals over the cached IDs, folds. Label-dependent part
(`eligibility`) consumes only the single eligibility Boolean per pre-native scene, produced by the one source scan.
"""
import math

from .common import Stop, fold_of, ids_digest, sha256_bytes

REGISTERED_NATIVE_FAILURE = ('IndexError', 'find_true_segments')     # B:50, W:18 (empty-mask IndexError)


def check_stage0_objects(stage0_rows):
    """Label-free schema of the formal stage-0 object lists (CL250 window_candidates_cl250.py:92-98; CL152:156-159):
    exactly context_occupancy context objects and L outside objects; every object's current_distance is a finite number
    exactly when current_valid is true and null otherwise; ranks, types and history counts present."""
    for r in stage0_rows:
        ctx, out = r.get('context'), r.get('outside')
        if not isinstance(ctx, list) or not isinstance(out, list) or len(ctx) != int(r['context_occupancy']) or \
                len(out) != int(r['L']):
            raise Stop('stage0_schema', 'object list lengths')
        for o in ctx + out:
            v, d = o.get('current_valid'), o.get('current_distance', 'absent')
            if not isinstance(v, bool) or d == 'absent' or not isinstance(o.get('track_id'), str) or \
                    not isinstance(o.get('rank'), int) or not isinstance(o.get('history_valid_frames'), int) or \
                    'object_type' not in o:
                raise Stop('stage0_schema', 'object fields')
            finite = isinstance(d, (int, float)) and not isinstance(d, bool) and math.isfinite(float(d))
            if finite != v or (not v and d is not None):
                raise Stop('stage0_schema', 'anchor validity and distance finiteness disagree')


def prepare_mapping(stage0_rows, cache, exclusions, folds_rows):
    check_stage0_objects(stage0_rows)
    pre_ids = [r['scenario_id'] for r in stage0_rows]
    if len(set(pre_ids)) != len(pre_ids):
        raise Stop('prenative_identity', 'duplicate pre-native ID')
    pre_idx = [int(r['superset_index']) for r in stage0_rows]
    if len(set(pre_idx)) != len(pre_idx):
        raise Stop('prenative_identity', 'duplicate pre-native index')
    cached = set(cache.ids)
    excl = {}
    for e in exclusions:
        if (e.get('exception_type'), e.get('function')) != REGISTERED_NATIVE_FAILURE:
            raise Stop('unrecognized_native_failure', 'exception outside the registered empty-mask IndexError')
        if e['scenario_id'] in excl:
            raise Stop('prenative_identity', 'duplicate exception')
        excl[e['scenario_id']] = int(e['superset_index'])
    by_id = dict(zip(pre_ids, pre_idx))
    for w, i in excl.items():
        if by_id.get(w) != i:
            raise Stop('prenative_identity', 'exception not in the pre-native list')
    for w, i in zip(cache.ids, cache.indices):
        if by_id.get(w) != i:
            raise Stop('prenative_identity', 'cached scene not in the pre-native list')
    if cached & set(excl) or len(cached) + len(excl) != len(pre_ids):
        raise Stop('prenative_partition', 'cache and exceptions not a disjoint exhaustive partition')
    # lexical ordinal over the cached IDs by raw UTF-8 bytes (W:13,17; A:210)
    lex = sorted(cache.ids, key=lambda s: s.encode('utf-8'))
    lexical = {w: k for k, w in enumerate(lex)}
    a_list, b_list = list(cache.ids), lex
    diff = sum(1 for x, y in zip(a_list, b_list) if x != y)
    # folds: sealed rule, file must agree on every row
    fold = {}
    for r in folds_rows:
        f = int(r['fold'])
        if f != fold_of(r['scenario_id']):
            raise Stop('fold_identity', 'fold differs from the sealed hash rule')
        fold[r['scenario_id']] = f
    if [r['scenario_id'] for r in folds_rows] != list(cache.ids):
        raise Stop('fold_identity', 'fold rows differ from cache order')
    counts = [0] * 5
    for f in fold.values():
        counts[f] += 1
    rows_by_id = {r['scenario_id']: r for r in stage0_rows}
    prenative = []
    for r in stage0_rows:
        w = r['scenario_id']
        prenative.append({'scenario_id': w, 'superset_index': int(r['superset_index']), 'sdc_id': r['sdc_id'],
                          'cached': w in cached, 'native_failure': w in excl})
    receipt = {'prenative': len(pre_ids), 'cached': len(cached), 'native_exceptions': len(excl),
               'stored_vs_lexical_equal': a_list == b_list, 'stored_vs_lexical_diff_positions': diff,
               'stored_order_sha256': ids_digest(a_list), 'lexical_order_sha256': ids_digest(b_list),
               'index_values_equal_rank': list(cache.indices) == list(range(len(cache.indices))),
               'fold_counts': counts}
    return {'prenative': prenative, 'lexical': lexical, 'fold': fold, 'stage0': rows_by_id, 'receipt': receipt}


def eligibility(mapping, cache, validity):
    """validity: {scenario_id: bool all 30 frames 21-50 valid} for EVERY pre-native scene (spec Order step 2)."""
    pre = mapping['prenative']
    if set(validity) != {r['scenario_id'] for r in pre}:
        raise Stop('eligibility_coverage', 'validity missing for a pre-native scene')
    C = sum(1 for r in pre if r['cached'] and validity[r['scenario_id']])
    F = sum(1 for r in pre if r['native_failure'] and validity[r['scenario_id']])
    cap = (C + F) // 100
    passed = F <= cap
    census = {'prenative': len(pre), 'cached': sum(1 for r in pre if r['cached']),
              'native_failures': sum(1 for r in pre if r['native_failure']), 'C': C, 'F': F, 'C_plus_F': C + F,
              'cap': cap, 'cap_pass': passed}
    if not passed:
        raise Stop('native_cap', 'future-valid native failures exceed floor((C+F)/100)')
    if C <= 0:
        raise Stop('empty_final_set', 'n=0')
    final = [w for w, i in sorted(zip(cache.ids, cache.indices), key=lambda t: t[1]) if validity[w]]
    compact = {w: k for k, w in enumerate(final)}
    census['n'] = len(final)
    return final, compact, census


def mapping_rows(mapping, cache, compact, metas):
    rows = []
    for w, i in zip(cache.ids, cache.indices):
        k = compact.get(w)
        m = metas[w]
        rows.append({'scenario_id': w, 'superset_index': i, 'lexical_ordinal': mapping['lexical'][w],
                     'fold': mapping['fold'][w], 'eligible': k is not None, 'compact_ordinal': k, 'bootstrap_row': k,
                     'L': int(m['L_w']), 'n_occ': int(m['n_occ'])})
    return rows


def digest_rows(rows):
    import json
    return sha256_bytes(json.dumps(rows, ensure_ascii=False, separators=(',', ':'), sort_keys=True).encode('utf-8'))
