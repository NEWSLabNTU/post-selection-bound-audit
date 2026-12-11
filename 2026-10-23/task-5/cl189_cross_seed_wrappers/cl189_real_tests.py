"""CL189 tests on real seed-2/3 data (241): replay, wrong target, role swap for both wrappers, read_t3 equivalence.
usage: python -B cl189_real_tests.py --src N/src --work N/real --out-json N/REAL_TESTS.json
Every wrapper run is a fresh interpreter (subprocess).  Reads only existing outputs; writes only under --work.
"""
import argparse
import csv
import hashlib
import json
import os
import subprocess
import sys

S2, S3 = '20261007', '20261008'
H = '/home/thsxw/cl131'
C168 = H + '/cl168_cross_seed'                        # CL168 run dir: helpers (cl152_desc, stat_inference, city, scorer)
ORIG168 = C168 + '/out'
ORIG176 = H + '/cl176_cross_seed/run/r1'
REAL = {
    'actions_2': H + '/cl151_scoring/out/actions.csv', 'windows_2': H + '/cl151_scoring/out/windows.csv',
    'actions_3': H + '/formal_s20261008/cl167/scoring/out/actions.csv',
    'windows_3': H + '/formal_s20261008/cl167/scoring/out/windows.csv',
    'store_2': H + '/cl169_posthoc_s3/store/store_s2.npz', 'store_3': H + '/cl169_posthoc_s3/store/store_s3.npz',
    'wq_2': H + '/cl152_desc/out/window_quantities.csv', 'wq_3': H + '/formal_s20261008/cl167/desc/out/window_quantities.csv',
    'b7_2': H + '/cl172_additivity/run/s2_r1/PER_WINDOW_B7_s2.csv', 'b7_3': H + '/cl172_additivity/run/s3_r1/PER_WINDOW_B7_s3.csv',
    't3': C168 + '/out/T3_oracle_transfer.csv',
}


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def specs(src):
    j = lambda *p: os.path.join(src, *p)                                       # noqa: E731
    l151, l167 = j('cl151_seed2_dev_scoring', 'SHA256SUMS_CL151.txt'), j('cl167_seed3_scoring_and_descriptives', 'SHA256SUMS_CL167.txt')
    l169, l152 = j('cl169_seed3_posthoc_replication', 'SHA256SUMS_CL169.txt'), j('cl152_seed2_oracle_descriptives', 'SHA256SUMS_CL152.txt')
    l172, l168 = j('cl172_additivity_and_cheap_estimators', 'SHA256SUMS_CL172.txt'), j('cl168_cross_seed_s2_s3', 'SHA256SUMS_CL168.txt')
    return {
        'actions_2': 'json::%s::seed_values.registered.actions::%s::cl169_seed3_posthoc_replication/results/t1/cl155_wrap.json'
                     % (j('cl169_seed3_posthoc_replication', 'results', 't1', 'cl155_wrap.json'), l169),
        'actions_3': 'json::%s::seed_values.registered.actions::%s::cl169_seed3_posthoc_replication/results/s3/cl155_A.wrap.json'
                     % (j('cl169_seed3_posthoc_replication', 'results', 's3', 'cl155_A.wrap.json'), l169),
        'windows_2': 'list::%s::cl151_seed2_dev_scoring/results/windows.csv' % l151,
        'windows_3': 'list::%s::cl167_seed3_scoring_and_descriptives/results/scoring/out/windows.csv' % l167,
        'store_2': 'list::%s::%s' % (j('cl169_seed3_posthoc_replication', 'results', 'store', 'store_s2.sha256'), REAL['store_2']),
        'store_3': 'list::%s::%s' % (j('cl169_seed3_posthoc_replication', 'results', 'store', 'store_s3.sha256'), REAL['store_3']),
        'wq_2': 'list::%s::results/out/window_quantities.csv' % l152,
        'wq_3': 'list::%s::cl167_seed3_scoring_and_descriptives/results/out/window_quantities.csv' % l167,
        'b7_2': 'list::%s::cl172_additivity_and_cheap_estimators/results/s2_r1/PER_WINDOW_B7_s2.csv' % l172,
        'b7_3': 'list::%s::cl172_additivity_and_cheap_estimators/results/s3_r1/PER_WINDOW_B7_s3.csv' % l172,
        't3': 'list::%s::results/out/T3_oracle_transfer.csv' % l168,
    }


def t1b1(src, s):
    return os.path.join(src, 'cl152_seed2_oracle_descriptives', 'results', 'out', 'T1_B1.csv') if s == '2' else \
        os.path.join(src, 'cl167_seed3_scoring_and_descriptives', 'results', 'out', 'T1_B1.csv')


def argv168(src, work, tag, first, t1b1_first=None):
    sp, sd = specs(src), {'2': S2, '3': S3}
    second = '3' if first == '2' else '2'
    return [os.path.join(src, 'cl189_cross_seed_wrappers', 'wrap_cl168.py'),
            '--cl168', os.path.join(src, 'cl168_cross_seed_s2_s3', 'cl168_cross.py'),
            '--seed-a', sd[first], '--seed-b', sd[second],
            '--actions-a', REAL['actions_' + first], '--windows-a', REAL['windows_' + first],
            '--actions-b', REAL['actions_' + second], '--windows-b', REAL['windows_' + second],
            '--expect-actions-a', sp['actions_' + first], '--expect-windows-a', sp['windows_' + first],
            '--expect-actions-b', sp['actions_' + second], '--expect-windows-b', sp['windows_' + second],
            '--t1b1-a', t1b1_first or t1b1(src, first), '--t1b1-b', t1b1(src, second), '--m-mm', '3.2495481599264366',
            '--cl152', C168 + '/cl152_desc.py', '--stat-inference', C168 + '/stat_inference.py',
            '--city-csv', C168 + '/inputs/development_v2_full_recordings.csv', '--scorer-dir', C168 + '/cl100_f3_scorer',
            '--staging', os.path.join(work, 'stage', tag), '--out', os.path.join(work, 'out', tag)]


def argv176(src, work, tag, first, t4=None):
    sp, sd = specs(src), {'2': S2, '3': S3}
    second = '3' if first == '2' else '2'
    a = [os.path.join(src, 'cl189_cross_seed_wrappers', 'wrap_cl176.py'),
         '--cl176', os.path.join(src, 'cl176_cross_seed_additivity', 'cl176_cross.py'), '--seed-a', sd[first], '--seed-b', sd[second],
         '--cl172-analysis', os.path.join(src, 'cl172_additivity_and_cheap_estimators', 'cl172_analysis.py'),
         '--cl152', C168 + '/cl152_desc.py', '--scorer-dir', C168 + '/cl100_f3_scorer',
         '--stat-inference', C168 + '/stat_inference.py', '--city-csv', C168 + '/inputs/development_v2_full_recordings.csv']
    for role, s in (('a', first), ('b', second)):
        a += ['--store-' + role, REAL['store_' + s], '--expect-store-' + role, sp['store_' + s],
              '--windows-' + role, REAL['wq_' + s], '--expect-windows-' + role, sp['wq_' + s],
              '--b7-' + role, REAL['b7_' + s], '--expect-b7-' + role, sp['b7_' + s]]
    a += ['--cl168-t3', REAL['t3'], '--expect-cl168-t3', sp['t3'],
          '--cl168-t4', t4 or os.path.join(src, 'cl168_cross_seed_s2_s3', 'results', 'out', 'T4_supplement_posthoc.csv'),
          '--t1b1-a', t1b1(src, first), '--t1b1-b', t1b1(src, second),
          '--staging', os.path.join(work, 'stage', tag), '--out', os.path.join(work, 'out', tag)]
    return a


def call(argv, work, tag):
    p = subprocess.run([sys.executable, '-B'] + argv, capture_output=True, text=True)
    with open(os.path.join(work, 'logs', tag + '.stderr'), 'w', encoding='utf-8') as f:
        f.write(p.stderr)
    return p.returncode


def out_files(work, tag):
    d = os.path.join(work, 'out', tag)
    return sorted(os.listdir(d)) if os.path.isdir(d) else None


def corrupt_csv(src_path, dst_path, match, col, new):
    with open(src_path, newline='', encoding='utf-8') as f:
        rows = list(csv.reader(f))
    head, n = rows[0], 0
    for r in rows[1:]:
        d = dict(zip(head, r))
        if all(d[k] == v for k, v in match.items()):
            old = r[head.index(col)]
            r[head.index(col)] = new(old)
            n += 1
    if n != 1:
        raise SystemExit('corrupt_csv: %d rows matched' % n)
    with open(dst_path, 'w', newline='', encoding='utf-8') as f:
        csv.writer(f, lineterminator='\n').writerows(rows)
    return {'source': src_path, 'source_sha256': sha(src_path), 'copy': dst_path, 'copy_sha256': sha(dst_path),
            'row': match, 'column': col}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('--work', required=True)
    ap.add_argument('--out-json', required=True)
    a = ap.parse_args()
    sys.path.insert(0, os.path.join(a.src, 'cl189_cross_seed_wrappers'))
    import cl189_compare as C
    import wrap_cl176 as W176
    for d in ('stage', 'out', 'logs', 'bad_sources'):
        os.makedirs(os.path.join(a.work, d))
    R = {'original_outputs_sha256': {'cl168': {f: sha(os.path.join(ORIG168, f)) for f in sorted(os.listdir(ORIG168))},
                                     'cl176': {f: sha(os.path.join(ORIG176, f)) for f in sorted(os.listdir(ORIG176))}}}
    # ---- test 1: replay
    R['cl168_replay_rc'] = call(argv168(a.src, a.work, 'cl168_replay', '2'), a.work, 'cl168_replay')
    R['cl168_replay'] = C.replay(ORIG168, os.path.join(a.work, 'out', 'cl168_replay'))
    R['cl176_replay_rc'] = call(argv176(a.src, a.work, 'cl176_replay', '2'), a.work, 'cl176_replay')
    R['cl176_replay'] = C.replay(ORIG176, os.path.join(a.work, 'out', 'cl176_replay'))
    # ---- test 2: wrong reconciliation target in a copied source file
    bad1 = os.path.join(a.work, 'bad_sources', 'T1_B1_seed2_H_plus_1e-6.csv')
    R['cl168_bad_source'] = corrupt_csv(t1b1(a.src, '2'), bad1, {'item': 'H (oracle headroom)', 'metric': 'Top-1 ADE',
                                        'stratum': 'all', 'stat': 'day-equal mean'}, 'value', lambda v: repr(float(v) + 1e-6))
    R['cl168_bad_rc'] = call(argv168(a.src, a.work, 'cl168_bad', '2', t1b1_first=bad1), a.work, 'cl168_bad')
    R['cl168_bad_out_files'] = out_files(a.work, 'cl168_bad')
    bad2 = os.path.join(a.work, 'bad_sources', 'T4_same_a_plus_1.csv')
    R['cl176_bad_source'] = corrupt_csv(os.path.join(a.src, 'cl168_cross_seed_s2_s3', 'results', 'out', 'T4_supplement_posthoc.csv'),
                                        bad2, {'table': '4', 'item': W176.SAME_ITEM, 'direction': 'both', 'stat': 'windows'},
                                        'value', lambda v: str(int(v) + 1))
    R['cl176_bad_rc'] = call(argv176(a.src, a.work, 'cl176_bad', '2', t4=bad2), a.work, 'cl176_bad')
    R['cl176_bad_out_files'] = out_files(a.work, 'cl176_bad')
    # ---- tests 3 and 4: role swap
    R['cl168_swap_rc'] = call(argv168(a.src, a.work, 'cl168_swap', '3'), a.work, 'cl168_swap')
    R['cl168_swap'] = C.swap_cl168(ORIG168, os.path.join(a.work, 'out', 'cl168_swap'))
    R['cl176_swap_rc'] = call(argv176(a.src, a.work, 'cl176_swap', '3'), a.work, 'cl176_swap')
    R['cl176_swap'] = C.swap_cl176(ORIG176, os.path.join(a.work, 'out', 'cl176_swap'))
    # ---- read_t3 equivalence on the real CL168 table 3
    Y = W176.load_original(os.path.join(a.src, 'cl176_cross_seed_additivity', 'cl176_cross.py'))
    o = Y.read_t3(REAL['t3'])
    Y.SEED = {'2': S2, '3': S3}
    n = W176.bind_read_t3(Y)(REAL['t3'])
    R['read_t3_equivalence'] = {'original': o, 'replacement': n, 'identical': o == n,
                                'diff': W176.read_t3_diff(W176.load_original(os.path.join(a.src, 'cl176_cross_seed_additivity', 'cl176_cross.py')).read_t3)}
    R['ok'] = {
        'test1_replay': R['cl168_replay_rc'] == 0 and R['cl168_replay']['ok'] and R['cl176_replay_rc'] == 0 and R['cl176_replay']['ok'],
        'test2_wrong_target': R['cl168_bad_rc'] != 0 and not R['cl168_bad_out_files'] and R['cl176_bad_rc'] != 0 and not R['cl176_bad_out_files'],
        'test3_swap_cl168': R['cl168_swap_rc'] == 0 and R['cl168_swap']['ok'],
        'test4_swap_cl176': R['cl176_swap_rc'] == 0 and R['cl176_swap']['ok'],
        'read_t3_equivalence': R['read_t3_equivalence']['identical'],
    }
    R['all_ok'] = all(R['ok'].values())
    with open(a.out_json, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(R, f, indent=1, sort_keys=True, ensure_ascii=False, default=str)
    print(json.dumps(R['ok'], sort_keys=True))
    return 0 if R['all_ok'] else 1


if __name__ == '__main__':
    sys.exit(main())
