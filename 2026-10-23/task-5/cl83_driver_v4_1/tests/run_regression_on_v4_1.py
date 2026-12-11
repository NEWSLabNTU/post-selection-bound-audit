"""CL v0.83 regression: the ORIGINAL tests, byte-for-byte unchanged (SHA recorded before and after), run on v4.1.

Two ways to put v4.1 under an unchanged test:
  inject  -- the test imports `serial_driver` from its own dir; a bootstrap pre-loads cl83_driver_v4_1/serial_driver.py
             as sys.modules['serial_driver'] and then runs the test file as __main__ (python -B; no file written);
  mirror  -- the test copies `serial_driver.py` from its parent dir into a temp code dir (test_serial_driver_v4.py):
             a temp mirror <tmp>/cl75_driver_v4/{tests/<test byte copy>, serial_driver.py = v4.1, the other V4_FILES
             unchanged} is run instead, each test_* function of the unchanged file called on its own (a SystemExit
             of one case does not end the others).  Its fixtures build v4-schema configs, so v4.1 must refuse them;
             the per-case result is recorded as is, not counted as a pass.
Each test's stdout is kept as evidence; PYTHONIOENCODING=utf-8."""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
D41 = HERE.parent
T5 = D41.parent
V4 = T5 / 'cl75_driver_v4'
EV = D41 / 'evidence'
BOOT = r'''
import importlib.util, runpy, sys
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('serial_driver', sys.argv[1])
mod = importlib.util.module_from_spec(spec)
sys.modules['serial_driver'] = mod
spec.loader.exec_module(mod)
assert mod.DRIVER_VERSION == 'cl75-serial-v4.1'
path = sys.argv[2]
sys.argv = [path]
runpy.run_path(path, run_name='__main__')
'''
PER_CASE = r'''
import importlib.util, json, sys
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('mirror_test', sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
cases = {}
for name in sorted(k for k in vars(mod) if k.startswith('test_')):
    try:
        getattr(mod, name)()
        cases[name] = 'PASS'
    except BaseException as exc:  # SystemExit from load_config included: recorded per case, not fatal
        cases[name] = 'FAIL: %s: %s' % (type(exc).__name__, exc)
print(json.dumps({'cases': cases, 'status': 'PASS' if all(v == 'PASS' for v in cases.values()) else 'FAIL'}))
'''
INJECT = ['stage_c/test_decide_c.py', 'tests/test_expected_set_worker.py']
MIRROR = ['tests/test_serial_driver_v4.py']


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def run(cmd, name):
    env = dict(os.environ, PYTHONIOENCODING='utf-8')
    cp = subprocess.run(cmd, capture_output=True, env=env, timeout=1800)
    (EV / ('regression_%s.out.json' % name)).write_bytes(cp.stdout)
    (EV / ('regression_%s.stderr.txt' % name)).write_bytes(cp.stderr)
    try:
        doc = json.loads(cp.stdout.decode('utf-8'))
    except ValueError:
        doc = None
    return cp.returncode, doc, cp.stderr.decode('utf-8', errors='replace')[-1500:]


def main():
    out = {'driver_v4_1_sha256': sha(D41 / 'serial_driver.py'), 'tests': {}}
    for rel in INJECT:
        path = V4 / rel
        before = sha(path)
        rc, doc, err = run([sys.executable, '-B', '-c', BOOT, str(D41 / 'serial_driver.py'), str(path)], Path(rel).stem)
        out['tests'][rel] = {'mode': 'inject', 'test_sha256_before': before, 'test_sha256_after': sha(path), 'returncode': rc,
                             'status': (doc or {}).get('status'), 'stderr_tail': err if rc else ''}
    for rel in MIRROR:
        path = V4 / rel
        before = sha(path)
        tmp = Path(tempfile.mkdtemp(prefix='cl83_mirror_'))
        try:
            m = tmp / 'cl75_driver_v4'
            (m / 'tests').mkdir(parents=True)
            shutil.copy(path, m / rel)
            shutil.copy(D41 / 'serial_driver.py', m / 'serial_driver.py')
            for n in ('expected_set.py', 'v4_rules.py', 'verify_full_h5.py', 'dev_filter_confirm.py'):
                shutil.copy(V4 / n, m / n)
            assert sha(m / rel) == before
            rc, doc, err = run([sys.executable, '-B', '-c', PER_CASE, str(m / rel)], Path(rel).stem + '_mirror')
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        cases = (doc or {}).get('cases') or {}
        out['tests'][rel] = {'mode': 'mirror', 'test_sha256_before': before, 'test_sha256_after': sha(path), 'returncode': rc,
                             'status': (doc or {}).get('status'), 'cases_total': len(cases),
                             'cases_pass': sorted(k for k, v in cases.items() if v == 'PASS'),
                             'cases_fail_reason': {k: ('unsupported config schema' if 'unsupported config schema' in v else v[:300])
                                                   for k, v in cases.items() if v != 'PASS'}}
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
