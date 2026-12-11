"""CL715 plan addendum 03, local part (ruling CL742 section 3 item 1): put the stored cross-seed readings next to the K4 results.

Reads only: the saved output of the 241 cross-seed run (records\\s23_*_out.txt; the X_SUMMARY.json line between the markers, checked
against the sha256 printed on 241) and, from each of the three local stored-result dirs named by the ruling, exactly three files:
T2_D_within.csv, T3_oracle_transfer.csv, BANDS.json. Rows are selected by table number, item name, direction and stat as written in
the tables; every selected row is recorded in the output. Nothing is copied by hand.

Checks (exit 4 on failure):
  XSHA      the X_SUMMARY line's sha256 equals the digest printed on 241;
  BANDS     each stored transfer band in T3 equals the BANDS.json entry for the same table|item|direction (1e-12 relative);
  REPRO-T3  per direction src -> dst: the stored transfer value equals the 241 run's v_agg3 (1e-9 relative), and the stored H-bar of
            the destination equals the destination's K3 H point (1e-9 relative); every stored direction is matched exactly once.
Then, per direction, the stored transfer band widened by the migration bound (b_full; and, for reference, by the rule part alone)
and its reading relative to 0 and Delta (cl715_cert.reading_check); per pair, the stored within-window Spearman (day-equal mean and
window quantiles) next to both seeds' K4 shares. Pairs that involve a seed whose two-level line did not pass are flagged.
usage: python -E -s -B cl715_x_table.py --x-output OUT.txt --stored DIR1,DIR2,DIR3 --out NEW.json
       python -E -s -B cl715_x_table.py --selftest NEW.json
"""
import argparse
import csv
import hashlib
import json
import os
import sys

import cl715_cert as C
import cl715_lib as X

T2_MEAN = 'within-window Spearman of D_w(.) over the 14*L_w swaps'
T2_DIST = 'within-window Spearman of D_w(.): window distribution'
T3_TRANSFER = 'oracle-action transfer: day-equal mean of D^(dst)_w(a*_src), all windows (zero extension)'
T3_HBAR = 'H-bar of the destination seed'
FILES = ('T2_D_within.csv', 'T3_oracle_transfer.csv', 'BANDS.json')


def rel_ok(a, b, tol):
    return abs(float(a) - float(b)) <= tol * max(1.0, abs(float(b)))


def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


def extract_x(text):
    lines = text.splitlines()
    try:
        i, j = lines.index('X_SUMMARY_BEGIN'), lines.index('X_SUMMARY_END')
    except ValueError:
        return None, None, 'markers missing'
    body = lines[i + 1:j]
    shas = [l.split()[1] for l in lines if l.startswith('X_SUMMARY_SHA256 ')]
    if len(body) != 1 or len(shas) != 1:
        return None, None, 'expected one summary line and one digest line, got %d and %d' % (len(body), len(shas))
    got = hashlib.sha256((body[0] + '\n').encode('utf-8')).hexdigest()
    if got != shas[0]:
        return None, None, 'sha256 %s != printed %s' % (got, shas[0])
    return json.loads(body[0]), got, None


def read_stored(d):
    t2 = list(csv.DictReader(open(os.path.join(d, FILES[0]), encoding='utf-8', newline='')))
    t3 = list(csv.DictReader(open(os.path.join(d, FILES[1]), encoding='utf-8', newline='')))
    bands = json.load(open(os.path.join(d, FILES[2]), encoding='utf-8'))
    return t2, t3, bands


def pick(rows, table, item, stat, direction=None):
    sel = [r for r in rows if r['table'] == table and r['item'] == item and r['stat'] == stat
           and (direction is None or r['direction'] == direction)]
    return sel


def fnum(s):
    return float(s) if s not in ('', None) else None


def tables(xs, stored_dirs):
    delta = float(xs['delta_mm'])
    out = {'directions': {}, 'pairs': {}, 'checks': {'BANDS': True, 'REPRO_T3': True, 'directions_matched_once': True}}
    seen = {}
    for d in stored_dirs:
        t2, t3, bands = read_stored(d)
        dirs = sorted(set(r['direction'] for r in t3 if r['table'] == '3' and r['item'] == T3_TRANSFER))
        for dr in dirs:
            seen[dr] = seen.get(dr, 0) + 1
            rt = pick(t3, '3', T3_TRANSFER, 'day-equal mean', dr)
            rh = pick(t3, '3', T3_HBAR, 'day-equal mean', dr)
            if len(rt) != 1 or len(rh) != 1:
                out['checks']['directions_matched_once'] = False
                continue
            rt, rh = rt[0], rh[0]
            key = '3|%s|%s' % (T3_TRANSFER, dr)
            bd = bands.get(key)
            band_ok = bool(bd is not None and rel_ok(bd['ci_low'], fnum(rt['band_low']), 1e-12)
                           and rel_ok(bd['ci_high'], fnum(rt['band_high']), 1e-12)
                           and rel_ok(bd['theta_hat'], fnum(rt['value']), 1e-12))
            out['checks']['BANDS'] = out['checks']['BANDS'] and band_ok
            src, dst = [s.strip() for s in dr.split('->')]
            mine = xs['K4_migration'].get(dr)
            h_dst = xs['K3_per_system'][dst]['H']['point']
            repro = bool(mine is not None and rel_ok(fnum(rt['value']), mine['v_agg3'], 1e-9)
                         and rel_ok(fnum(rh['value']), h_dst, 1e-9))
            out['checks']['REPRO_T3'] = out['checks']['REPRO_T3'] and repro
            row = {'stored_dir': d, 'stored_rows': {'transfer': rt, 'hbar': rh}, 'bands_json_key': key, 'bands_json_equal': band_ok,
                   'repro_t3': repro, 'mine_v_agg3': mine['v_agg3'] if mine else None, 'dst_H_point': h_dst}
            if mine:
                row['migration_bound'] = {k: mine[k] for k in ('b_rule_part', 'b_own_part', 'b_full', 'src_uncertified',
                                                                 'src_uncertified_abstain_possible', 'own_bound_max_window')}
                row['check_b_full'] = C.reading_check(fnum(rt['value']), fnum(rt['band_low']), fnum(rt['band_high']), mine['b_full'], delta)
                row['check_b_rule_part_only'] = C.reading_check(fnum(rt['value']), fnum(rt['band_low']), fnum(rt['band_high']),
                                                                mine['b_rule_part'], delta)
                row['involves_seed_line_not_passed'] = mine['involves_seed_line_not_passed']
            out['directions'][dr] = row
        seeds_here = sorted(set(s.strip() for dr in dirs for s in dr.split('->')))
        pm = pick(t2, '2', T2_MEAN, 'day-equal mean', 'both')
        dist = {st: pick(t2, '2', T2_DIST, st, 'both') for st in ('min', 'q25', 'median', 'q75', 'max')}
        pair = {'stored_dir': d, 'seeds': seeds_here,
                'spearman_day_equal_mean_row': pm[0] if len(pm) == 1 else None,
                'spearman_window_distribution_rows': {k: (v[0] if len(v) == 1 else None) for k, v in dist.items()},
                'K4_per_seed': {s: xs['K4_pairs_per_seed'][s] for s in seeds_here},
                'involves_seed_line_not_passed': any(not xs['two_level_line'][s]['line_passed'] for s in seeds_here)}
        if len(pm) != 1 or any(len(v) != 1 for v in dist.values()):
            out['checks']['directions_matched_once'] = False
        out['pairs'][' & '.join(seeds_here)] = pair
    if sorted(seen) != sorted(xs['K4_migration']) or any(v != 1 for v in seen.values()):
        out['checks']['directions_matched_once'] = False
    out['checks']['ALL_OK'] = all(out['checks'].values())
    return out


def run(a):
    if os.path.exists(a.out):
        print('STOP: output exists'); return 2
    xs, xsha, err = extract_x(open(a.x_output, encoding='utf-8').read())
    if err:
        print('STOP: XSHA', err); return 4
    dirs = a.stored.split(',')
    files = {os.path.join(d, f): sha(os.path.join(d, f)) for d in dirs for f in FILES}
    res = tables(xs, dirs)
    res.update({'x_output': a.x_output, 'x_summary_sha256': xsha, 'stored_files_sha256': files,
                'two_level_line': xs['two_level_line']})
    X.write_new(a.out, X.canonical(res) + '\n')
    print(X.canonical(res['checks']))
    return 0 if res['checks']['ALL_OK'] else 4


def selftest(out):
    work = out + '.d'                      # synthetic stored tables are kept next to the output (nothing is deleted)
    if os.path.exists(out) or os.path.exists(work):
        print('STOP: output exists'); return 2
    checks = {}
    xs = {'delta_mm': 3.0, 'K4_migration': {'a -> b': {'v_agg3': 10.0, 'b_rule_part': 0.1, 'b_own_part': 0.05, 'b_full': 0.15,
                                                       'src_uncertified': 1, 'src_uncertified_abstain_possible': 0,
                                                       'own_bound_max_window': 2.0, 'involves_seed_line_not_passed': False},
                                          'b -> a': {'v_agg3': 8.0, 'b_rule_part': 0.1, 'b_own_part': 0.0, 'b_full': 0.1,
                                                     'src_uncertified': 0, 'src_uncertified_abstain_possible': 0,
                                                     'own_bound_max_window': 0.0, 'involves_seed_line_not_passed': True}},
          'K3_per_system': {'a': {'H': {'point': 20.0}}, 'b': {'H': {'point': 30.0}}},
          'K4_pairs_per_seed': {'a': {'pooled_share': 0.001}, 'b': {'pooled_share': 0.002}},
          'two_level_line': {'a': {'line_passed': True}, 'b': {'line_passed': False}}}
    hdr = 'table,item,direction,stat,value,band_low,band_high,band_status,band_se,band_q,n_windows,n_days,n_na_windows,n_na_days,note\n'

    def make(dirpath, a_to_b_value):
        with open(os.path.join(dirpath, FILES[0]), 'x', encoding='utf-8', newline='') as fh:
            fh.write(hdr)
            fh.write('2,%s,both,day-equal mean,0.2,,,point only,,,10,2,0,0,x\n' % T2_MEAN)
            for st in ('min', 'q25', 'median', 'q75', 'max'):
                fh.write('2,%s,both,%s,0.1,,,point only,,,10,2,0,0,x\n' % (T2_DIST, st))
        with open(os.path.join(dirpath, FILES[1]), 'x', encoding='utf-8', newline='') as fh:
            fh.write(hdr)
            fh.write('3,"%s",a -> b,day-equal mean,%r,9.0,11.0,b,,,10,2,0,0,x\n' % (T3_TRANSFER, a_to_b_value))
            fh.write('3,%s,a -> b,day-equal mean,30.0,,,point only,,,10,2,0,0,\n' % T3_HBAR)
            fh.write('3,"%s",b -> a,day-equal mean,8.0,3.05,9.0,b,,,10,2,0,0,x\n' % T3_TRANSFER)
            fh.write('3,%s,b -> a,day-equal mean,20.0,,,point only,,,10,2,0,0,\n' % T3_HBAR)
        bands = {'3|%s|a -> b' % T3_TRANSFER: {'ci_low': 9.0, 'ci_high': 11.0, 'theta_hat': a_to_b_value},
                 '3|%s|b -> a' % T3_TRANSFER: {'ci_low': 3.05, 'ci_high': 9.0, 'theta_hat': 8.0}}
        with open(os.path.join(dirpath, FILES[2]), 'x', encoding='utf-8') as fh:
            json.dump(bands, fh)

    good, bad = os.path.join(work, 'good'), os.path.join(work, 'bad')
    os.makedirs(good); os.makedirs(bad)
    make(good, 10.0)
    make(bad, 10.0 * (1 + 1e-6))
    rg, rb = tables(xs, [good]), tables(xs, [bad])
    checks['U1_good_all_ok'] = bool(rg['checks']['ALL_OK'])
    checks['U2_shifted_stored_value_fails'] = bool(rg['checks']['ALL_OK'] and not rb['checks']['REPRO_T3'])
    # b -> a band [3.05, 9.0] widened by 0.1 crosses Delta = 3.0 at the low end -> reading changes; flag carried.
    ba = rg['directions']['b -> a']
    checks['U3_band_cross_and_flag'] = bool(ba['check_b_full']['band_reading_unchanged'] is False and ba['involves_seed_line_not_passed']
                                            and rg['pairs']['a & b']['involves_seed_line_not_passed'])
    body = X.canonical({'k': 1})
    good_sha = hashlib.sha256((body + '\n').encode('utf-8')).hexdigest()
    ok_x = extract_x('x\nX_SUMMARY_BEGIN\n%s\nX_SUMMARY_END\nX_SUMMARY_SHA256 %s\n' % (body, good_sha))
    bad_x = extract_x('x\nX_SUMMARY_BEGIN\n%s\nX_SUMMARY_END\nX_SUMMARY_SHA256 %s\n' % (body, '0' * 64))
    checks['U4_xsha_pass_and_fail'] = bool(ok_x[2] is None and ok_x[0] == {'k': 1} and bad_x[2] is not None)
    checks['ALL_PASS'] = all(checks.values())
    X.write_new(out, X.canonical(checks) + '\n')
    print(X.canonical(checks))
    return 0 if checks['ALL_PASS'] else 1


def main():
    ap = argparse.ArgumentParser()
    for k in ('--x-output', '--stored', '--out', '--selftest'):
        ap.add_argument(k)
    a = ap.parse_args()
    if sys.stdout.encoding and sys.stdout.encoding.lower() not in ('utf-8', 'utf8'):
        sys.stdout.reconfigure(errors='backslashreplace')
    if a.selftest:
        return selftest(a.selftest)
    return run(a)


if __name__ == '__main__':
    sys.exit(main())
