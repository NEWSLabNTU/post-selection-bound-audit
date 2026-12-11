"""CL298 B v2: independent local re-check of the fetched real B outputs against the local copies of the delivered
CL259 / CL290 real outputs.  Reads only result files (per-window totals/switches, per-fold choices); no truth, no label
table, no H5.  Written after the real run; not part of the frozen package and not run on 241.

Gain columns are compared as IEEE-754 float64 bit patterns parsed from the CSV text (both sides are written with
repr(float)), switches as int, windows aligned by window_id.  Per-fold choices are compared two ways: (1) a strict
canonical-JSON equality after dropping '_'-prefixed keys and writing non-finite floats as repr, independent of the
bound helpers; (2) the bound criterion (cl290_core.same_choice after cl244_run.strip), for agreement with B_CHECK.
"""
import csv
import hashlib
import json
import math
import os
import struct
import sys

T5 = 'D:/Codex/2026-10-23/task-5'
FETCH = T5 + '/cl298_womd_one_forward_port/exec/b_v2_fetch/real_b_v2'
CODE = T5 + '/cl298_womd_one_forward_port/exec/code'
REF = {'cl259_dir': T5 + '/cl259_direction_prior_selection_controls/results/real/out',
       'cl290_dir': T5 + '/cl290_own_swap_override/part1/results/real/out'}
SEEDS = [20261006, 20261007, 20261008]
PAIRS259 = {'N1': 'N1|F0', 'N2': 'N2|F0', 'N3': 'N3|F0', 'N4': 'N4|F0', 'N5': 'N5|F0', 'N6': 'N6|F0', 'S_donor': 'Sdonor|F0'}
PAIRS290 = {'M1': 'M1', 'M2': 'M2'}
DIAG259 = ['baseline', 'C|F0', 'CG|F0', 'S|F0']
# columns present in both CL259 and CL290 outputs: a consistency side-check between the two references
CROSS = ['total|baseline', 'total|N6|F0', 'total|S|F0', 'total|Sdonor|F0', 'act|N6|F0', 'act|S|F0', 'act|Sdonor|F0']


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def read_csv(p):
    with open(p, newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    ids = [r['window_id'] for r in rows]
    if len(set(ids)) != len(ids):
        raise SystemExit('duplicate window_id in %s' % p)
    return {r['window_id']: r for r in rows}, rows[0].keys()


def bits(s):
    if s == '':
        return None
    return struct.pack('<d', float(s))


def cmp_total(a, b, ids, col_a, col_b):
    nd, nonfinite, first = 0, 0, None
    for w in ids:
        x, y = bits(a[w][col_a]), bits(b[w][col_b])
        if x is None or y is None or not math.isfinite(float(a[w][col_a])):
            nonfinite += 1
        if x != y:
            nd += 1
            first = first or w
    return {'n': len(ids), 'n_bit_diff': nd, 'n_nonfinite_or_empty': nonfinite, 'equal': nd == 0 and nonfinite == 0,
            'first_diff_window': first}


def cmp_act(a, b, ids, col_a, col_b):
    nd, bad = 0, 0
    for w in ids:
        x, y = a[w][col_a], b[w][col_b]
        if x not in ('0', '1') or y not in ('0', '1'):
            bad += 1
        if int(x) != int(y):
            nd += 1
    return {'n': len(ids), 'n_diff': nd, 'n_not_0_1': bad, 'equal': nd == 0 and bad == 0}


def canon(o):
    if isinstance(o, dict):
        return {str(k): canon(v) for k, v in o.items() if not str(k).startswith('_')}
    if isinstance(o, list):
        return [canon(v) for v in o]
    if isinstance(o, float):
        return repr(o) if not math.isfinite(o) else ('f', o.hex())
    if isinstance(o, str) and o in ('inf', '-inf', 'nan'):
        return repr(float(o))
    return o


def main():
    sys.path.insert(0, CODE)
    import cl244_run as R244          # noqa: E402  (bound helper, local copy of the packaged file)
    import cl290_core as K0           # noqa: E402
    cfg = json.load(open(CODE + '/config_b_real.json', encoding='utf-8'))
    out = {'inputs': {}, 'seeds': {}}
    # reference files: local copies, SHA must equal the bound reference SHA in config_b_real
    s259 = os.path.join(REF['cl259_dir'], 'SUMMARY.json'); s290 = os.path.join(REF['cl290_dir'], 'SUMMARY.json')
    for name, p, want in [('cl259_summary', s259, cfg['refs']['cl259_summary'][1]),
                          ('cl290_summary', s290, cfg['refs']['cl290_summary'][1])]:
        got = sha(p); out['inputs'][name] = {'path': p, 'sha256': got, 'matches_config': got == want}
    S259 = json.load(open(s259, encoding='utf-8')); S290 = json.load(open(s290, encoding='utf-8'))
    all_ok = all(v['matches_config'] for v in out['inputs'].values())
    for seed in SEEDS:
        k = str(seed)
        p_new = os.path.join(FETCH, 'PER_WINDOW_B_s%d.csv' % seed)
        p259 = os.path.join(REF['cl259_dir'], 'PER_WINDOW_s%d.csv' % seed)
        p290 = os.path.join(REF['cl290_dir'], 'PER_WINDOW_s%d.csv' % seed)
        for name, p, want in [('cl259_per_window_%s' % k, p259, cfg['refs']['cl259_per_window'][k][1]),
                              ('cl290_per_window_%s' % k, p290, cfg['refs']['cl290_per_window'][k][1])]:
            got = sha(p); out['inputs'][name] = {'path': p, 'sha256': got, 'matches_config': got == want}
            all_ok &= got == want
        out['inputs']['b_per_window_%s' % k] = {'path': p_new, 'sha256': sha(p_new)}
        new, _ = read_csv(p_new); r259, _ = read_csv(p259); r290, _ = read_csv(p290)
        ids = sorted(new)
        r = {'windows': len(ids), 'ids_equal_259': set(new) == set(r259), 'ids_equal_290': set(new) == set(r290)}
        r['fold_equal'] = all(new[w]['fold'] == r259[w]['fold'] == r290[w]['fold'] for w in ids)
        r['replaceable_equal'] = all(new[w]['replaceable'] == r259[w]['replaceable'] == r290[w]['replaceable'] for w in ids)
        r['replaceable_count'] = sum(int(new[w]['replaceable']) for w in ids)
        r['pairs'] = {}
        params = json.load(open(os.path.join(FETCH, 'PARAMS_B_s%d.json' % seed), encoding='utf-8'))
        pf259 = S259['results']['per_fold'][k]; pf290 = S290['results']['per_fold'][k]
        seed_ok = r['ids_equal_259'] and r['ids_equal_290'] and r['fold_equal'] and r['replaceable_equal']

        def chosen(new_list, ref_list):
            nb = {x['outer_fold']: x['chosen'] for x in new_list}; rb = {x['outer_fold']: x['chosen'] for x in ref_list}
            folds_ok = sorted(nb) == list(range(5)) and sorted(rb) == list(range(5)) and len(new_list) == 5 and len(ref_list) == 5
            strict = {a: canon(nb[a]) == canon(rb[a]) for a in range(5)} if folds_ok else {}
            bound = {a: bool(K0.same_choice(R244.strip(nb[a]), rb[a])) for a in range(5)} if folds_ok else {}
            return {'folds_ok': folds_ok, 'strict_canonical_equal_per_fold': [strict.get(a) for a in range(5)],
                    'bound_same_choice_per_fold': [bound.get(a) for a in range(5)],
                    'equal': folds_ok and all(strict.values()) and all(bound.values())}

        for arm, col in PAIRS259.items():
            d = {'source': 'CL259', 'total': cmp_total(new, r259, ids, 'total|' + col, 'total|' + col),
                 'act': cmp_act(new, r259, ids, 'act|' + col, 'act|' + col), 'chosen': chosen(params[col], pf259[col])}
            r['pairs'][arm] = d; seed_ok &= d['total']['equal'] and d['act']['equal'] and d['chosen']['equal']
        for arm, col in PAIRS290.items():
            d = {'source': 'CL290', 'total': cmp_total(new, r290, ids, 'total|' + col, 'total|' + col),
                 'act': cmp_act(new, r290, ids, 'act|' + col, 'act|' + col)}
            r['pairs'][arm] = d; seed_ok &= d['total']['equal'] and d['act']['equal']
        r['M1_M2_inherited_N6_chosen_vs_CL290'] = chosen(params['N6|F0'], pf290['N6|F0'])
        seed_ok &= r['M1_M2_inherited_N6_chosen_vs_CL290']['equal']
        r['diagnostics_not_criterion'] = {}
        for col in DIAG259:
            d = {'total': cmp_total(new, r259, ids, 'total|' + col, 'total|' + col)}
            if col != 'baseline':
                d['act'] = cmp_act(new, r259, ids, 'act|' + col, 'act|' + col)
            if col in params and col in pf259:
                d['chosen'] = chosen(params[col], pf259[col])
            r['diagnostics_not_criterion'][col] = d
        r['cross_reference_CL259_vs_CL290'] = {
            c: (cmp_total(r259, r290, ids, c, c) if c.startswith('total|') else cmp_act(r259, r290, ids, c, c))['equal']
            for c in CROSS}
        r['passed'] = bool(seed_ok)
        all_ok &= seed_ok
        out['seeds'][k] = r
    out['passed'] = bool(all_ok)
    print(json.dumps(out, indent=1, sort_keys=True))
    return 0 if all_ok else 1


if __name__ == '__main__':
    sys.exit(main())
