"""CL v0.88.1 regression: the v0.83.4 test files run as they are (python -B <file>; SHA before and after), on the v0.83.4
tools they import, from cl83_4_c2_tools/tests.  Outputs go to evidence/regression_v0834/ here.  Not run: run_regression.py
and run_v0833_regression.py write into cl83_4_c2_tools/evidence, which this task must not change (registered, not run);
check_untouched.py needs that directory's own start snapshot of its task (run, result recorded).
Results are recorded as they come; nothing is changed to make a case pass."""
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
T5 = TOOLS.parent
OLD = T5 / 'cl83_4_c2_tools' / 'tests'
EV = TOOLS / 'evidence' / 'regression_v0834'
RUN = ('test_proc_scan', 'test_unchanged_vs_v0833', 'test_decide_c2_v4_1', 'test_runner_retry', 'test_cross_version', 'wsl_dk_real_kernel',
       'rehearse_c2_tools_wsl')
NOT_RUN = {'run_regression.py': 'writes into cl83_4_c2_tools/evidence/regression_current', 'run_v0833_regression.py': 'writes into cl83_4_c2_tools/evidence/regression_v0833',
           'check_untouched.py': 'its argument is the v0.83.4 task start snapshot; the state it compares (before stage C) is over'}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    EV.mkdir(parents=True, exist_ok=True)
    out = {'not_run': NOT_RUN, 'runs': {}}
    for name in RUN:
        path = OLD / (name + '.py')
        before = sha(path)
        try:
            cp = subprocess.run([sys.executable, '-B', str(path)], capture_output=True, env=dict(os.environ, PYTHONIOENCODING='utf-8'), timeout=3000, cwd=str(T5))
            rc, stdout, stderr = cp.returncode, cp.stdout, cp.stderr
        except subprocess.TimeoutExpired as exc:
            rc, stdout, stderr = 'timeout', exc.stdout or b'', exc.stderr or b''
        (EV / (name + '.out.txt')).write_bytes(stdout)
        (EV / (name + '.stderr.txt')).write_bytes(stderr)
        rec = {'returncode': rc, 'sha256': before, 'sha_unchanged': sha(path) == before, 'stdout_bytes': len(stdout)}
        try:
            doc = json.loads(stdout)
            res = doc.get('results') or doc.get('RESULTS')
            if isinstance(res, dict):
                vals = list(res.values())
                rec['cases'] = len(vals)
                rec['passed'] = sum(1 for v in vals if v == 'PASS' or v is True or (isinstance(v, dict) and v.get('ok')))
                rec['failed'] = {k: (v if isinstance(v, str) else json.dumps(v, ensure_ascii=False))[:400] for k, v in res.items()
                                 if not (v == 'PASS' or v is True or (isinstance(v, dict) and v.get('ok')))}
            rec['top_keys'] = sorted(doc)[:20]
        except ValueError:
            rec['not_json'] = True
        out['runs'][name] = rec
        (EV / 'SUMMARY.json').write_bytes(json.dumps(out, indent=1, ensure_ascii=False).encode('utf-8'))
    print(json.dumps({k: {x: v.get(x) for x in ('returncode', 'cases', 'passed')} for k, v in out['runs'].items()}))


if __name__ == '__main__':
    main()
