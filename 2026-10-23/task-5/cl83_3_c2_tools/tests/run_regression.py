"""CL v0.83.1 regression: CL81 cl81_c2_resume/tests/test_c2_local.py and v4 cl75_driver_v4/stage_c/test_decide_c.py,
byte-for-byte unchanged (SHA before / after), python -B, each run twice:
  as_is     -- the test with the modules it imports itself (v4 driver 567968a6, CL81 draft, stage C remote);
  v4_1      -- the same file with cl83_driver_v4_1/serial_driver.py pre-loaded as sys.modules['serial_driver'].
Results are recorded as they come, per part; nothing is changed to make a part pass."""
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
T5 = TOOLS.parent
EV = TOOLS / 'evidence' / 'regression'
TESTS = {'cl81_test_c2_local': T5 / 'cl81_c2_resume/tests/test_c2_local.py',
         'v4_stage_c_test_decide_c': T5 / 'cl75_driver_v4/stage_c/test_decide_c.py'}
V41 = T5 / 'cl83_driver_v4_1/serial_driver.py'
BOOT = r'''
import importlib.util, runpy, sys
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('serial_driver', sys.argv[1])
mod = importlib.util.module_from_spec(spec)
sys.modules['serial_driver'] = mod
spec.loader.exec_module(mod)
path = sys.argv[2]
sys.argv = [path]
runpy.run_path(path, run_name='__main__')
'''


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def run(cmd, name):
    cp = subprocess.run(cmd, capture_output=True, env=dict(os.environ, PYTHONIOENCODING='utf-8'), timeout=1800)
    (EV / (name + '.out.json')).write_bytes(cp.stdout)
    (EV / (name + '.stderr.txt')).write_bytes(cp.stderr)
    try:
        doc = json.loads(cp.stdout.decode('utf-8'))
    except ValueError:
        doc = None
    return cp.returncode, doc, cp.stderr.decode('utf-8', 'replace')[-1200:]


def parts(doc):
    if not isinstance(doc, dict):
        return None
    out = {}
    for k, v in doc.items():
        if isinstance(v, dict):
            flags = {kk: vv for kk, vv in v.items() if isinstance(vv, bool) or kk in ('ok', 'status')}
            out[k] = flags or '(no flags)'
    return out


def main():
    EV.mkdir(parents=True, exist_ok=True)
    out = {'v4_1_driver_sha256': sha(V41), 'tests': {}}
    for name, path in TESTS.items():
        before = sha(path)
        res = {}
        for mode, cmd in (('as_is', [sys.executable, '-B', str(path)]),
                          ('v4_1', [sys.executable, '-B', '-c', BOOT, str(V41), str(path)])):
            rc, doc, err = run(cmd, '%s_%s' % (name, mode))
            res[mode] = {'returncode': rc, 'status': (doc or {}).get('status'), 'parts': parts(doc), 'stderr_tail': err if rc else ''}
        out['tests'][name] = {'path': str(path), 'sha256_before': before, 'sha256_after': sha(path), **res}
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
