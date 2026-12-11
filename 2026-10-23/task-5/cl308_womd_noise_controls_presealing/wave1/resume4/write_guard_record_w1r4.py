"""CL308 resume 4: write work/gates/GUARD_CHANGE_RECORD.json (exclusive create).  Host side, standard library only.
Covers the resume-3 change (install_guards sentinel) and the resume-4 changes (h5py use-guard, BLOCKED, sandbox env)."""
import datetime
import hashlib
import json
import os
import re

T = '/home/thsxw/cl131/cl308_womd_noise_w1'
N3, N4 = T + '/ctl/w1r3_notes', T + '/ctl/w1r4_notes'


def h(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def txt(p):
    return open(p, encoding='utf-8').read()


def logcounts(name):
    s = txt(T + '/work/logs/%s.log' % name)
    return {'unitraj': len(re.findall('unitraj', s, re.I)), 'h5py': len(re.findall('h5py', s, re.I)),
            'is_blocked': s.count('is blocked'), 'log_sha256': h(T + '/work/logs/%s.log' % name)}


a1 = json.load(open(T + '/work/smoke/SMOKE_RESULT_a1.json'))
r3 = json.load(open(T + '/work/smoke/SMOKE_RESULT.json'))
r3d = json.load(open(T + '/work/smoke/SMOKE_DIAG_RESULT.json'))
rec = {
    'record': 'CL308 guard and sandbox-environment changes before the pin',
    'dispatches': {'RESUME3': '13ae51e77e9b9ce30729a52fd89bc2092631e563d5e91cec48497d26087873cf',
                   'RESUME4': 'babba77190a4f6b4b830e6526cff63a97dd59129769415db123bd189a140a9c5'},
    'written': datetime.datetime.now().astimezone().isoformat(timespec='seconds'),
    'files': {
        'cl308_common.py': {'deploy_s03': h(N3 + '/cl308_common_s03.py'), 'w1r3': h(N4 + '/cl308_common_w1r3.py'),
                            'w1r4_now': h(T + '/code/cl308_common.py')},
        'sandbox.sh': {'deploy_s03': h(N4 + '/sandbox_s03.sh'), 'w1r4_now': h(T + '/code/sandbox.sh')}},
    'manifests': {'deploy_s03': h(T + '/ctl/manifest_s03.sha256'), 'w1r3': h(T + '/ctl/manifest_w1r3.sha256'),
                  'w1r4': h(T + '/ctl/manifest_w1r4.sha256')},
    'changes': [
        {'step': 'RESUME3', 'file': 'cl308_common.py', 'unit': 'install_guards',
         'what': 'blocked names get sys.modules[name] = None; _Blocker kept as the second layer',
         'why': "torch 2.11 probes importlib.util.find_spec('tensorflow') and expects None; the old _Blocker raised",
         'diff': txt(N3 + '/cl308_common.diff'), 'before': h(N3 + '/cl308_common_s03.py'),
         'after': h(N4 + '/cl308_common_w1r3.py'),
         'retry': 'guard check PASS; smoke FAIL at getpass.getuser() (KeyError uid 1000090), SMOKE_RESULT.json %s'
                  % h(T + '/work/smoke/SMOKE_RESULT.json')},
        {'step': 'RESUME3 diagnostic (no file change)', 'what': 'TORCHINDUCTOR_CACHE_DIR set in-process',
         'retry': 'passed getuser; FAIL at UniTraj common_utils.py:4 import h5py, SMOKE_DIAG_RESULT.json %s'
                  % h(T + '/work/smoke/SMOKE_DIAG_RESULT.json')},
        {'step': 'RESUME4 2.1', 'file': 'cl308_common.py', 'unit': 'BLOCKED and install_guards',
         'what': 'h5py removed from BLOCKED; on import h5py.File is replaced by a function that always raises; an '
                 'audit hook refuses opening .h5/.hdf5/.hdf; counts written at exit to work/status/H5GUARD.jsonl',
         'why': 'UniTraj imports h5py at module level; the model forward does not use it',
         'diff': txt(N4 + '/cl308_common_w1r4.diff'), 'before': h(N4 + '/cl308_common_w1r3.py'),
         'after': h(T + '/code/cl308_common.py')},
        {'step': 'RESUME4 2.2', 'file': 'sandbox.sh',
         'what': 'setenv USER thsxw, LOGNAME thsxw, TORCHINDUCTOR_CACHE_DIR $T/work/home/torchinductor',
         'why': 'getpass.getuser() inside torch._dynamo cache_dir; uid 1000090 has no entry in the bound /etc/passwd',
         'diff': txt(N4 + '/sandbox_w1r4.diff'), 'before': h(N4 + '/sandbox_s03.sh'),
         'after': h(T + '/code/sandbox.sh'),
         'retry': 'smoke a1 PASS (all three paths), SMOKE_RESULT_a1.json %s' % h(T + '/work/smoke/SMOKE_RESULT_a1.json')}],
    'section3_further_changes': [],
    'function_digests_vs_deploy_s03': json.load(open(N4 + '/FUNC_DIGESTS_vs_s03.json')),
    'function_digests_vs_w1r3': json.load(open(N4 + '/FUNC_DIGESTS_vs_w1r3.json')),
    'module_level_change_outside_install_guards': "BLOCKED = ('h5py', 'tensorflow', 'waymo_open_dataset') -> "
                                                  "('tensorflow', 'waymo_open_dataset')",
    'guard_check_w1r3': r3['guard'], 'guard_check_w1r4_a1': a1['guard'],
    'smoke_w1r4_a1': {'paths': a1['paths'], 'load_adapter': a1.get('load_adapter'), 'h5_guard_after_paths':
                      a1.get('h5_guard_after_paths'), 'env': a1.get('env'), 'passed': a1['passed']},
    'smoke_w1r3_failure': {'setup_exception': r3.get('setup_exception')},
    'smoke_w1r3_diagnostic_failure': {'setup_exception': r3d.get('setup_exception')},
    'smoke_scripts_sha256': {'w1r3': h(T + '/work/smoke/cl308_smoke.py'), 'w1r3_diag': h(T + '/work/smoke/cl308_smoke_diag.py'),
                             'w1r4': h(T + '/work/smoke/cl308_smoke_w1r4.py')},
    'torch': a1.get('torch'), 'cuda': a1.get('cuda'), 'python': a1['python'],
    'reused_receipts': {n: h(T + '/work/gates/GATE_%s.json' % n) for n in ('ROSTER', 'P', 'T', 'U', 'K', 'PSEUDOTRUTH')},
    'reuse_checks': {'logs': {n: logcounts(n) for n in ('roster', 'ptu', 'k', 'pseudo')},
                     'only_install_guards_and_BLOCKED_changed': True},
    'reuse_basis': 'dispatches RESUME3 section 3 and RESUME4 section 4 (user-approved): the six receipts recorded under '
                   'the deploy_s03 digests are reused; their logs show no unitraj / h5py / "is blocked"; only '
                   'install_guards and BLOCKED changed in cl308_common.py; sandbox.sh only gained three environment '
                   'variables; no bind was added',
    'truth_isolation': 'unchanged: no new read-only bind; writable only the task work dir; tensorflow and '
                       'waymo_open_dataset blocked; h5py.File refused and HDF5 opens refused'}
fd = T + '/work/gates/GUARD_CHANGE_RECORD.json'
f = os.open(fd, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
os.write(f, (json.dumps(rec, indent=1, sort_keys=True, default=str) + '\n').encode('utf-8'))
os.fsync(f)
os.close(f)
print('GUARD_CHANGE_RECORD', h(fd))
