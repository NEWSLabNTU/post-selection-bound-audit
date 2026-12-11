"""CL183 driver on 241 (CPU only).  Calls only frozen / bound code; computes nothing itself except SHA bookkeeping.

Stages (each stops the driver on failure; status lines in N/stage.rc):
  S1  §1  wrap_cl168 (CL189 frozen) -> cl168_cross.py for seed pairs (1,2), (1,3); seed 1 in role a; --m-mm 3.2495481599264366.
          Then append T3 and T4 SHAs of each pair to N/SHA256SUMS_CL183_STAGE.txt (append only; entry = 241 absolute path).
  S3  §3  cl172_run.py seed 1 twice (r1, r2, separate interpreters); every output file must be byte-identical; append the
          B7 per-window table SHAs (r1 = formal, r2 = repeat copy; separate entries) to the stage list.
  S2  §2  cl183_jdiff.py on the three seeds' windows.csv.
  S4  §4  wrap_cl176 (CL189 frozen) -> cl176_cross.py for (1,2), (1,3), seed 1 in role a.  Before each call: every
          list:: entry used is counted in its list file and must occur exactly once; the pair's CL168 T4 file SHA is checked
          against its stage-list entry (no --expect-cl168-t4 argument exists) and then passed as a plain path.
  S5  §5  cl173.convert (CONVERTER_BINDING 69ba3bd8 code, read-only from its deploy dir) for seed 1, slice + repeat, then
          cl173.checks; then the seed-2/3 slice HEADER.json SHAs are checked against REPORT_CL173 §7, then cl173.assemble
          --kind real into N/table_real.
usage: python -B cl183_driver.py N SRC
"""
import hashlib
import os
import subprocess
import sys

N, SRC = sys.argv[1], sys.argv[2]
H = '/home/thsxw/cl131'
PY = sys.executable
C168 = H + '/cl168_cross_seed'
K182 = H + '/formal_s20261006/cl182'
CONV = H + '/cl173_converter'
P10 = H + '/policy_pipeline_v1_0'
STAGE = os.path.join(N, 'SHA256SUMS_CL183_STAGE.txt')
L182 = os.path.join(SRC, 'cl182_seed1_scoring_store_b6', 'SHA256SUMS_CL182.txt')
SD = {'1': '20261006', '2': '20261007', '3': '20261008'}
M_MM = '3.2495481599264366'
REAL = {
    'actions_1': K182 + '/scoring/out/actions.csv', 'windows_1': K182 + '/scoring/out/windows.csv',
    'store_1': K182 + '/posthoc/store/store_s1.npz', 'wq_1': K182 + '/desc/out/window_quantities.csv',
    'actions_2': H + '/cl151_scoring/out/actions.csv', 'windows_2': H + '/cl151_scoring/out/windows.csv',
    'actions_3': H + '/formal_s20261008/cl167/scoring/out/actions.csv',
    'windows_3': H + '/formal_s20261008/cl167/scoring/out/windows.csv',
    'store_2': H + '/cl169_posthoc_s3/store/store_s2.npz', 'store_3': H + '/cl169_posthoc_s3/store/store_s3.npz',
    'wq_2': H + '/cl152_desc/out/window_quantities.csv', 'wq_3': H + '/formal_s20261008/cl167/desc/out/window_quantities.csv',
    'b7_2': H + '/cl172_additivity/run/s2_r1/PER_WINDOW_B7_s2.csv', 'b7_3': H + '/cl172_additivity/run/s3_r1/PER_WINDOW_B7_s3.csv',
}


def j(*p):
    return os.path.join(SRC, *p)


def specs():
    l151, l167 = j('cl151_seed2_dev_scoring', 'SHA256SUMS_CL151.txt'), j('cl167_seed3_scoring_and_descriptives', 'SHA256SUMS_CL167.txt')
    l169, l152 = j('cl169_seed3_posthoc_replication', 'SHA256SUMS_CL169.txt'), j('cl152_seed2_oracle_descriptives', 'SHA256SUMS_CL152.txt')
    l172 = j('cl172_additivity_and_cheap_estimators', 'SHA256SUMS_CL172.txt')
    return {   # seeds 2 / 3: exactly as cl189_real_tests.specs(); seed 1: list:: entries of SHA256SUMS_CL182.txt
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
        'actions_1': 'list::%s::%s' % (L182, REAL['actions_1']), 'windows_1': 'list::%s::%s' % (L182, REAL['windows_1']),
        'store_1': 'list::%s::%s' % (L182, REAL['store_1']), 'wq_1': 'list::%s::%s' % (L182, REAL['wq_1']),
    }


T1B1 = {'1': j('cl182_seed1_scoring_store_b6', 'results', 'desc_fetch', 'desc', 'out', 'T1_B1.csv'),
        '2': j('cl152_seed2_oracle_descriptives', 'results', 'out', 'T1_B1.csv'),
        '3': j('cl167_seed3_scoring_and_descriptives', 'results', 'out', 'T1_B1.csv')}


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def status(line):
    with open(os.path.join(N, 'stage.rc'), 'a') as f:
        f.write(line + '\n')
    print(line, flush=True)


def stop(msg):
    status('STOP ' + msg)
    sys.exit(1)


def stage_append(path):
    with open(STAGE, 'a', newline='\n') as f:
        f.write('%s  %s\n' % (sha(path), path))


def list_hits(list_file, entry):
    out = []
    with open(list_file, encoding='utf-8') as f:
        for line in f:
            p = line.split(None, 1)
            if len(p) == 2 and p[1].rstrip('\r\n').lstrip('*') == entry:
                out.append(p[0])
    return out


def count_entry(list_file, entry):
    return len(list_hits(list_file, entry))


def check_once(spec):
    parts = spec.split('::')
    lf, entry = (parts[1], parts[2]) if parts[0] == 'list' else (parts[3], parts[4])
    n = count_entry(lf, entry)
    status('count %d %s :: %s' % (n, os.path.basename(lf), entry))
    if n != 1:
        stop('entry not exactly once: %s in %s (%d)' % (entry, lf, n))


def call(tag, argv, env=None):
    log = os.path.join(N, 'logs', tag)
    with open(log + '.stdout', 'w') as so, open(log + '.stderr', 'w') as se:
        rc = subprocess.call([PY, '-B'] + argv, stdout=so, stderr=se, stdin=subprocess.DEVNULL, env=env)
    status('%s_rc=%d' % (tag, rc))
    return rc


def main():
    os.makedirs(os.path.join(N, 'logs'), exist_ok=True)
    sp = specs()
    # ---------------- S1: CL168 pairs
    for b in ('2', '3'):
        tag = 'cl168_p1%s' % b
        for s in ('actions_1', 'windows_1', 'actions_' + b, 'windows_' + b):
            check_once(sp[s])
        argv = [j('cl189_cross_seed_wrappers', 'wrap_cl168.py'), '--cl168', j('cl168_cross_seed_s2_s3', 'cl168_cross.py'),
                '--seed-a', SD['1'], '--seed-b', SD[b],
                '--actions-a', REAL['actions_1'], '--windows-a', REAL['windows_1'],
                '--actions-b', REAL['actions_' + b], '--windows-b', REAL['windows_' + b],
                '--expect-actions-a', sp['actions_1'], '--expect-windows-a', sp['windows_1'],
                '--expect-actions-b', sp['actions_' + b], '--expect-windows-b', sp['windows_' + b],
                '--t1b1-a', T1B1['1'], '--t1b1-b', T1B1[b], '--m-mm', M_MM,
                '--cl152', C168 + '/cl152_desc.py', '--stat-inference', C168 + '/stat_inference.py',
                '--city-csv', C168 + '/inputs/development_v2_full_recordings.csv', '--scorer-dir', C168 + '/cl100_f3_scorer',
                '--staging', os.path.join(N, 'cl168', 'stage', 'p1' + b), '--out', os.path.join(N, 'cl168', 'out', 'p1' + b)]
        if call(tag, argv) != 0:
            stop(tag)
        for fn in ('T3_oracle_transfer.csv', 'T4_supplement_posthoc.csv'):
            stage_append(os.path.join(N, 'cl168', 'out', 'p1' + b, fn))
    status('S1_done=1')
    # ---------------- S3: CL172 seed 1, two runs
    c172 = j('cl172_additivity_and_cheap_estimators', 'cl172_run.py')
    env = dict(os.environ, OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1', NUMEXPR_NUM_THREADS='1',
               PYTHONHASHSEED='0')
    procs = {}
    for r in ('r1', 'r2'):
        log = os.path.join(N, 'logs', 'cl172_s1_' + r)
        so, se = open(log + '.stdout', 'w'), open(log + '.stderr', 'w')
        procs[r] = (subprocess.Popen([PY, '-B', c172, '--store', REAL['store_1'], '--windows', REAL['wq_1'], '--seed', 's1',
                                      '--out', os.path.join(N, 'cl172', 's1_' + r)], stdout=so, stderr=se,
                                     stdin=subprocess.DEVNULL, env=env), so, se)
    for r, (p, so, se) in procs.items():
        rc = p.wait(); so.close(); se.close()
        status('cl172_s1_%s_rc=%d' % (r, rc))
        if rc != 0:
            stop('cl172 ' + r)
    d1, d2 = (os.path.join(N, 'cl172', 's1_' + r) for r in ('r1', 'r2'))
    f1, f2 = sorted(os.listdir(d1)), sorted(os.listdir(d2))
    same = f1 == f2 and all(sha(os.path.join(d1, f)) == sha(os.path.join(d2, f)) for f in f1)
    status('cl172_s1_identical=%d files=%s' % (int(same), ','.join(f1)))
    if not same:
        stop('cl172 runs differ')
    stage_append(os.path.join(d1, 'PER_WINDOW_B7_s1.csv'))
    stage_append(os.path.join(d2, 'PER_WINDOW_B7_s1.csv'))
    status('S3_done=1')
    # ---------------- S2: cross-seed J difference
    l151, l167 = j('cl151_seed2_dev_scoring', 'SHA256SUMS_CL151.txt'), j('cl167_seed3_scoring_and_descriptives', 'SHA256SUMS_CL167.txt')
    from_list = list_hits
    w1 = from_list(L182, REAL['windows_1']); w2 = from_list(l151, 'cl151_seed2_dev_scoring/results/windows.csv')
    w3 = from_list(l167, 'cl167_seed3_scoring_and_descriptives/results/scoring/out/windows.csv')
    if not (len(w1) == len(w2) == len(w3) == 1):
        stop('windows.csv expected SHA not exactly once')
    os.makedirs(os.path.join(N, 'jdiff'), exist_ok=True)
    os.makedirs(os.path.join(N, 'jdiff'), exist_ok=True)
    if call('jdiff', [j('cl183_seed1_cross_seed_and_slices', 'cl183_jdiff.py'), '--cl152', C168 + '/cl152_desc.py',
                      '--scorer-dir', C168 + '/cl100_f3_scorer', '--stat-inference', C168 + '/stat_inference.py',
                      '--city-csv', C168 + '/inputs/development_v2_full_recordings.csv',
                      '--windows-1', REAL['windows_1'], '--windows-2', REAL['windows_2'], '--windows-3', REAL['windows_3'],
                      '--expect-1', w1[0], '--expect-2', w2[0], '--expect-3', w3[0],
                      '--out', os.path.join(N, 'jdiff', 'JDIFF.json')]) != 0:
        stop('jdiff')
    status('S2_done=1')
    # ---------------- S4: CL176 pairs
    for b in ('2', '3'):
        tag = 'cl176_p1%s' % b
        t3 = os.path.join(N, 'cl168', 'out', 'p1' + b, 'T3_oracle_transfer.csv')
        t4 = os.path.join(N, 'cl168', 'out', 'p1' + b, 'T4_supplement_posthoc.csv')
        b7a = os.path.join(N, 'cl172', 's1_r1', 'PER_WINDOW_B7_s1.csv')
        e = {'store_a': sp['store_1'], 'windows_a': sp['wq_1'], 'b7_a': 'list::%s::%s' % (STAGE, b7a),
             'store_b': sp['store_' + b], 'windows_b': sp['wq_' + b], 'b7_b': sp['b7_' + b],
             'cl168_t3': 'list::%s::%s' % (STAGE, t3)}
        for v in e.values():
            check_once(v)
        if count_entry(STAGE, t4) != 1:
            stop('T4 entry not exactly once')
        want_t4 = list_hits(STAGE, t4)[0]
        got_t4 = sha(t4)
        status('t4_check p1%s %s %s' % (b, got_t4, 'OK' if got_t4 == want_t4 else 'MISMATCH'))
        if got_t4 != want_t4:
            stop('T4 SHA')
        argv = [j('cl189_cross_seed_wrappers', 'wrap_cl176.py'), '--cl176', j('cl176_cross_seed_additivity', 'cl176_cross.py'),
                '--seed-a', SD['1'], '--seed-b', SD[b],
                '--cl172-analysis', j('cl172_additivity_and_cheap_estimators', 'cl172_analysis.py'),
                '--cl152', C168 + '/cl152_desc.py', '--scorer-dir', C168 + '/cl100_f3_scorer',
                '--stat-inference', C168 + '/stat_inference.py', '--city-csv', C168 + '/inputs/development_v2_full_recordings.csv',
                '--store-a', REAL['store_1'], '--expect-store-a', e['store_a'],
                '--windows-a', REAL['wq_1'], '--expect-windows-a', e['windows_a'],
                '--b7-a', b7a, '--expect-b7-a', e['b7_a'],
                '--store-b', REAL['store_' + b], '--expect-store-b', e['store_b'],
                '--windows-b', REAL['wq_' + b], '--expect-windows-b', e['windows_b'],
                '--b7-b', REAL['b7_' + b], '--expect-b7-b', e['b7_b'],
                '--cl168-t3', t3, '--expect-cl168-t3', e['cl168_t3'], '--cl168-t4', t4,
                '--t1b1-a', T1B1['1'], '--t1b1-b', T1B1[b],
                '--staging', os.path.join(N, 'cl176', 'stage', 'p1' + b), '--out', os.path.join(N, 'cl176', 'out', 'p1' + b)]
        if call(tag, argv) != 0:
            stop(tag)
    status('S4_done=1')
    # ---------------- S5: seed-1 slice, checks, assemble
    code = CONV + '/code'
    want = {'cl173/convert.py': '42e191d5d361abc8daef513d86e70f150009be4e76df1305f6ef87c58e643233',
            'cl173/assemble.py': 'abf4168400a9d90d2f6c3f0b5b654513c6a89911fe413c02e0bb502c3665aec1',
            'cl173/common.py': '429a7af0e7da0a8430cf51a9e392b1d2b1341923e165e4fc03bc042372a11c50',
            'cl173/__init__.py': 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855',
            'cl173/checks.py': '15c1cc6eb9fb24eabef219e8360a9b5c6875a155921376e08c0a8c9fbaa2c66a'}
    for f, w in want.items():
        g = sha(os.path.join(code, f))
        status('conv_code %s %s %s' % (f, g, 'OK' if g == w else 'MISMATCH'))
        if g != w:
            stop('converter code SHA ' + f)
    slices = {'20261007': ('55893d086de0fdd4ec7c99c1a204d4140e8c71130f5b3e7d127b43a0229a4af2', CONV + '/slices/s20261007_slice'),
              '20261008': ('30ce6ac2ec8c2ff00fcfa9e2065854e342df065e38ef9213568a4a08c6fb5f46', CONV + '/slices/s20261008_slice')}
    cenv = dict(os.environ, PYTHONPATH=code)
    E = {k: (REAL[k], sp[k]) for k in ('actions_1', 'windows_1', 'store_1')}
    exp = {}
    for k, (path, spec) in E.items():
        check_once(spec)
        lf, entry = spec.split('::')[1:3]
        exp[k] = list_hits(lf, entry)[0]
    cache = H + '/formal_s20261007/cache_v2'
    os.makedirs(os.path.join(N, 'slices'), exist_ok=True)
    for rep in ('slice', 'repeat'):
        if call('convert_20261006_' + rep, ['-m', 'cl173.convert', '--system', '20261006', '--kind', 'real',
                                            '--actions', REAL['actions_1'], '--windows', REAL['windows_1'], '--store', REAL['store_1'],
                                            '--cache', cache, '--features', P10 + '/features',
                                            '--out', os.path.join(N, 'slices', 's20261006_' + rep),
                                            '--expect-actions', exp['actions_1'], '--expect-windows', exp['windows_1'],
                                            '--expect-store', exp['store_1'],
                                            '--expect-cache', 'b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002'],
                env=cenv) != 0:
            stop('convert ' + rep)
    if call('checks_20261006', ['-m', 'cl173.checks', '--system', '20261006', '--slice', os.path.join(N, 'slices', 's20261006_slice'),
                                '--slice-repeat', os.path.join(N, 'slices', 's20261006_repeat'), '--actions', REAL['actions_1'],
                                '--windows', REAL['windows_1'], '--store', REAL['store_1'], '--ledger', H + '/formal_s20261006/ledger',
                                '--cache', cache, '--features', P10 + '/features', '--cl131', P10 + '/code_s2/inputs',
                                '--out', os.path.join(N, 'logs', 'checks_20261006.json')], env=cenv) != 0:
        stop('checks')
    for sysid, (w, d) in slices.items():
        g = sha(os.path.join(d, 'HEADER.json'))
        status('slice_header %s %s %s' % (sysid, g, 'OK' if g == w else 'MISMATCH'))
        if g != w:
            stop('slice header ' + sysid)
    if call('assemble_real', ['-m', 'cl173.assemble', '--kind', 'real', '--features', P10 + '/features',
                              '--out', os.path.join(N, 'table_real'), os.path.join(N, 'slices', 's20261006_slice'),
                              slices['20261007'][1], slices['20261008'][1]], env=cenv) != 0:
        stop('assemble')
    status('S5_done=1')
    status('all_done=1')


if __name__ == '__main__':
    main()
