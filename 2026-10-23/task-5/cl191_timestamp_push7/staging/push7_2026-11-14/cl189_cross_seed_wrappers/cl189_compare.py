"""CL189 test comparisons (replay, role swap).  Tolerance 0: values are compared as the exact strings the original
scripts wrote (repr of float64), so string equality is float equality.  Returns a JSON-able dict with ok + details."""
import csv
import json
import os

# Runtime fields excluded from the byte comparison (CL189 test 1); listed in the report.
EXCLUDED = {'RUN_CHECKS.json': [('checks', 'started'), ('checks', 'finished')]}


def _rows(path):
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def _drop(d, path):
    for k in path[:-1]:
        d = d.get(k, {})
    d.pop(path[-1], None)


def replay(orig_dir, new_dir, extra_allowed=('WRAPPER_VALUES.json',)):
    out = {'files': {}, 'ok': True}
    of, nf = sorted(os.listdir(orig_dir)), sorted(os.listdir(new_dir))
    out['extra_files_in_new'] = sorted(set(nf) - set(of))
    out['missing_in_new'] = sorted(set(of) - set(nf))
    if out['missing_in_new'] or set(out['extra_files_in_new']) - set(extra_allowed):
        out['ok'] = False
    for fn in of:
        if fn not in nf:
            continue
        a, b = open(os.path.join(orig_dir, fn), 'rb').read(), open(os.path.join(new_dir, fn), 'rb').read()
        rec = {'byte_identical': a == b}
        if a != b and fn in EXCLUDED:
            ja, jb = json.loads(a.decode('utf-8')), json.loads(b.decode('utf-8'))
            la, lb = a.decode('utf-8').splitlines(), b.decode('utf-8').splitlines()
            diff_lines = [i for i in range(max(len(la), len(lb))) if (la[i] if i < len(la) else None) != (lb[i] if i < len(lb) else None)]
            rec['differing_line_keys'] = sorted({(la[i] if i < len(la) else lb[i]).split(':')[0].strip().strip('"') for i in diff_lines})
            for p in EXCLUDED[fn]:
                _drop(ja, p)
                _drop(jb, p)
            rec['equal_after_excluding'] = ja == jb and len(la) == len(lb)
            rec['excluded_fields'] = ['/'.join(p) for p in EXCLUDED[fn]]
            ok = rec['equal_after_excluding'] and set(rec['differing_line_keys']) <= {p[-1] for p in EXCLUDED[fn]}
        else:
            ok = a == b
        rec['ok'] = ok
        out['files'][fn] = rec
        out['ok'] &= ok
    return out


def _match(orig_rows, new_rows, keyf, label_map=None):
    """Every original row must have exactly one new row with the mapped key and identical other columns."""
    label_map = label_map or (lambda r: r)
    idx = {}
    for r in new_rows:
        idx.setdefault(keyf(r), []).append(r)
    bad, n = [], 0
    for r in orig_rows:
        m = label_map(dict(r))
        hits = idx.get(keyf(m), [])
        n += 1
        if len(hits) != 1 or hits[0] != m:
            bad.append({'orig': r, 'new': hits})
    return {'rows_compared': n, 'rows_new': len(new_rows), 'mismatches': bad[:5], 'n_mismatch': len(bad),
            'ok': not bad and n == len(new_rows)}


def _swap_cols(row, pairs):
    r = dict(row)
    for x, y in pairs:
        if x in row and y in row:
            r[x], r[y] = row[y], row[x]
    return r


def swap_cl168(orig_dir, new_dir):
    out = {'ok': True}
    key = lambda r: (r['table'], r['item'], r['direction'], r['stat'])
    for fn in ('T1_H_consistency.csv', 'T2_D_within.csv', 'T3_oracle_transfer.csv', 'T4_supplement_posthoc.csv'):
        res = _match(_rows(os.path.join(orig_dir, fn)), _rows(os.path.join(new_dir, fn)), key)
        out[fn] = res
        out['ok'] &= res['ok']
    bo = json.load(open(os.path.join(orig_dir, 'BANDS.json'), encoding='utf-8'))
    bn = json.load(open(os.path.join(new_dir, 'BANDS.json'), encoding='utf-8'))
    out['BANDS.json'] = {'ok': bo == bn, 'keys': sorted(bo)}
    out['ok'] &= bo == bn
    pairs = [('J0_s', 'J0_t'), ('H_s', 'H_t'), ('Hdel_s', 'Hdel_t'), ('rho_self_s', 'rho_self_t'), ('a_s', 'a_t'),
             ('d_s', 'd_t'), ('g_st', 'g_ts'), ('g_ss', 'g_tt'), ('gd_st', 'gd_ts'), ('gd_ss', 'gd_tt')]
    res = _match(_rows(os.path.join(orig_dir, 'window_cross.csv')), _rows(os.path.join(new_dir, 'window_cross.csv')),
                 lambda r: r['window_id'], lambda r: _swap_cols(r, pairs))
    out['window_cross.csv (extra; columns s<->t swapped)'] = res
    out['ok'] &= res['ok']
    return out


def swap_cl176(orig_dir, new_dir):
    out = {'ok': True}
    role = {'alpha seed 2 constant': 'alpha seed 3 constant', 'alpha seed 3 constant': 'alpha seed 2 constant',
            'beta seed 2 constant': 'beta seed 3 constant', 'beta seed 3 constant': 'beta seed 2 constant'}

    def relabel(r):
        for a, b in role.items():
            if r['item'].endswith(': ' + a):
                r['item'] = r['item'][:-len(a)] + b
                break
        return r
    key = lambda r: (r['table'], r['item'], r['direction'], r['stratum'], r['stat'])
    for fn in ('T1_effect_agreement.csv', 'T2_transfer_split.csv', 'T3_checks.csv'):
        res = _match(_rows(os.path.join(orig_dir, fn)), _rows(os.path.join(new_dir, fn)), key,
                     relabel if fn.startswith('T1') else None)
        out[fn] = res
        out['ok'] &= res['ok']
    bo = json.load(open(os.path.join(orig_dir, 'BANDS.json'), encoding='utf-8'))
    bn = json.load(open(os.path.join(new_dir, 'BANDS.json'), encoding='utf-8'))
    out['BANDS.json'] = {'ok': bo == bn, 'n_keys': len(bo)}
    out['ok'] &= bo == bn
    terms = ('mu', 'out', 'in', 'resid', 'l1', 'total')
    pairs = [('H_2', 'H_3'), ('a_2', 'a_3'), ('R2_2', 'R2_3'), ('const_alpha_2', 'const_alpha_3'), ('const_beta_2', 'const_beta_3')]
    pairs += [('%s_23' % t, '%s_32' % t) for t in terms] + [('%s_22' % t, '%s_33' % t) for t in terms]
    res = _match(_rows(os.path.join(orig_dir, 'PER_WINDOW_CL176.csv')), _rows(os.path.join(new_dir, 'PER_WINDOW_CL176.csv')),
                 lambda r: r['window_id'], lambda r: _swap_cols(r, pairs))
    out['PER_WINDOW_CL176.csv (columns 2<->3, 23<->32, 22<->33 swapped)'] = res
    out['ok'] &= res['ok']
    ro = json.load(open(os.path.join(orig_dir, 'RUN_CHECKS.json'), encoding='utf-8'))
    rn = json.load(open(os.path.join(new_dir, 'RUN_CHECKS.json'), encoding='utf-8'))
    m = {'five_term_sum_23': 'five_term_sum_32', 'five_term_sum_32': 'five_term_sum_23',
         'five_term_sum_22': 'five_term_sum_33', 'five_term_sum_33': 'five_term_sum_22'}
    rec_ok = all(rn['reconcile'][m.get(k, k)] == v for k, v in ro['reconcile'].items()) and ro['checks'] == rn['checks']
    sm = {'store_2': 'store_3', 'store_3': 'store_2', 'windows_2': 'windows_3', 'windows_3': 'windows_2',
          'b7_2': 'b7_3', 'b7_3': 'b7_2'}
    sha_ok = all(rn['input_sha256'][sm.get(k, k)] == v for k, v in ro['input_sha256'].items())
    out['RUN_CHECKS.json (reconcile 23<->32, 22<->33; input keys 2<->3)'] = {'ok': rec_ok and sha_ok}
    out['ok'] &= rec_ok and sha_ok
    return out
