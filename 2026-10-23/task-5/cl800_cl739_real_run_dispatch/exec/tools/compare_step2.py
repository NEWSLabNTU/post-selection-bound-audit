"""CL800 step 2 comparer (own check): reads the saved stdout of remote/s800_step2_deploy.sh and compares with values
computed here from the local files: the five deployed files' SHA-256; every code file equals C11 (sha256sum -c all OK,
49 files, the CODEFILE list equals C11 exactly); the config keys include the dispatch's required keys, budgets and
rehearsal absent; every path in the config exists on 241 except the run root (created by the driver); config SHA.
run(text, exp) returns the failures; expected(T5, cfg) builds exp.
usage: python -I -B compare_step2.py T5_ROOT DRIVER_REAL_JSON SSH_STDOUT"""
import hashlib
import json
import os
import sys

REQUIRED = ('mode', 'root', 'code_dir', 'matched', 'stat_inference', 'feasibility_record', 'cost_levels_file',
            'cost_sets_file', 'labels', 'unlock', 'addendum05', 'freeze_record', 'identity_reference',
            'identity_reference_reports', 'stage0_expected_sha256', 'parallel')


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def expected(T5, cfgp):
    A2 = os.path.join(T5, 'cl739_v1_3_and_stage0_dispatch', 'v1_3_final2', 'attempt2')
    files = {'V1_3_PACKAGE_CL739_final2.tar': os.path.join(A2, 'V1_3_PACKAGE_CL739_final2.tar'),
             'UNLOCK_CL739_PLANTED_v1.json': os.path.join(T5, 'cl800_cl739_real_run_dispatch', 'UNLOCK_CL739_PLANTED_v1.json'),
             'FREEZE_RECORD_v1_3_r3.md': os.path.join(A2, 'FREEZE_RECORD_v1_3_r3.md'),
             'driver_real.json': cfgp,
             'V1_3_FINAL2_FILE_SHA.txt': os.path.join(A2, 'V1_3_FINAL2_FILE_SHA.txt')}
    c11 = {}
    for ln in open(files['V1_3_FINAL2_FILE_SHA.txt'], encoding='utf-8'):
        h, n = ln.rstrip('\n').split('  ', 1)
        c11[n] = h
    cfg = json.load(open(cfgp, encoding='utf-8'))
    return {'deployed': {k: sha(v) for k, v in files.items()}, 'c11': c11, 'cfg_sha': sha(cfgp), 'root': cfg['root']}


def run(text, exp):
    fails = []

    def chk(name, obs, exp_):
        ok = obs == exp_
        print('CHECK %s observed=%s expected=%s %s' % (name, obs, exp_, 'PASS' if ok else 'FAIL'))
        if not ok:
            fails.append(name)

    lines = text.splitlines()
    dep, cf, cc, paths, one = {}, {}, [], {}, {}
    for ln in lines:
        if ln.startswith('DEPLOYED '):
            h, n = ln[9:].split(None, 1)
            dep[n.strip()] = h
        elif ln.startswith('CODEFILE '):
            h, n = ln[9:].split(None, 1)
            cf[n.strip()] = h
        elif ln.startswith('CODECHECK '):
            cc.append(ln[10:])
        elif ln.startswith('CONFIG_path '):
            k, st, v = ln[12:].split(' ', 2)
            paths[k] = st
        elif ln.split(' ', 1)[0] in ('CODE_n_files', 'CONFIG_keys', 'CONFIG_has_budgets', 'CONFIG_has_rehearsal',
                                     'CONFIG_sha', 'DF_avail_bytes'):
            k, _, v = ln.partition(' ')
            one[k] = one.get(k, []) + [v.strip()]
    g = {k: (v[0] if len(v) == 1 else '<%d lines>' % len(v)) for k, v in one.items()}
    chk('no_STOP_line', [x for x in lines if x.startswith('STOP')], [])
    for n, h in exp['deployed'].items():
        chk('deployed %s' % n, dep.get(n, '<missing>'), h)
    chk('codecheck_n_OK', sum(1 for x in cc if x.endswith(': OK')), 49)
    chk('codecheck_not_OK', [x for x in cc if not x.endswith(': OK')], [])
    chk('code_n_files', g.get('CODE_n_files'), '49')
    chk('codefile_list_eq_C11', sorted(k for k in set(cf) | set(exp['c11']) if cf.get(k) != exp['c11'].get(k)), [])
    try:
        keys = json.loads(g.get('CONFIG_keys', 'null'))
    except ValueError:
        keys = None
    chk('config_required_keys_present', sorted(k for k in REQUIRED if not keys or k not in keys), [])
    chk('config_has_budgets', g.get('CONFIG_has_budgets'), 'False')
    chk('config_has_rehearsal', g.get('CONFIG_has_rehearsal'), 'False')
    chk('config_paths_absent_other_than_root', sorted(k for k, st in paths.items() if st != 'exists' and k != 'root'), [])
    chk('config_root_absent_before_launch', paths.get('root'), 'absent')
    chk('config_n_paths_reported>=18', len(paths) >= 18, True)
    chk('config_sha', g.get('CONFIG_sha'), exp['cfg_sha'])
    chk('end_marker', '=== end' in text, True)
    return fails


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    T5, cfgp, so = sys.argv[1:4]
    fails = run(open(so, encoding='utf-8').read(), expected(T5, cfgp))
    print('RESULT=%s' % ('PASS' if not fails else 'FAIL'))
    sys.exit(1 if fails else 0)
