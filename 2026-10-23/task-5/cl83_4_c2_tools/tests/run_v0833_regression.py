"""CL v0.83.4 regression (prompt §2 fourth item): every v0.83.3 test file, byte-identical copies in tests_v0833/ (SHA
checked against cl83_3_c2_tools/tests/), run on the v0.83.4 tools; outputs in evidence/regression_v0833/.
Two runs per file where the first cannot list its cases:
  as_is  -- the file as it is (python -B <file>).
  shim   -- the same file, unchanged, after the v0.83.4 runner module has been imported and ONE entry added to its
            APPROVALS dict: 'deploy' -> the v0.83.3 deploy line.  The v0.83.3 tests compute deploy lines and build a
            deploy payload through APPROVALS (KeyError / AssertionError at import otherwise), so without it none of
            their cases is listed.  The shim does not open a deploy path: run_mode refuses mode deploy by D-s before it
            reads any approval line, and the remote script refuses deploy at its entry; both are what the listed
            cases then show.
Results are recorded as they come; nothing is changed to make a case pass.
argv: [name ...]  (default: all)"""
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent
T5 = TOOLS.parent
OLD = TOOLS / 'tests_v0833'
SRC = T5 / 'cl83_3_c2_tools' / 'tests'
EV = TOOLS / 'evidence' / 'regression_v0833'
SHIM = r'''
import runpy, sys
sys.dont_write_bytecode = True
sys.path.insert(0, sys.argv[1])
import run_c2_v4_1 as R
R.APPROVALS = dict(R.APPROVALS, deploy='批准 CL v0.83.3 阶段 B：deploy')  # regression shim; run_mode refuses deploy by D-s first
path = sys.argv[2]
sys.argv = [path] + sys.argv[3:]
runpy.run_path(path, run_name='__main__')
'''
RUNS = {'test_proc_scan': ('as_is',), 'test_decide_c2_v4_1': ('as_is', 'shim'), 'test_runner_retry': ('as_is', 'shim'),
        'test_cross_version': ('as_is', 'shim'), 'test_unchanged_vs_v0832': ('as_is',),
        'check_untouched': ('as_is',), 'run_regression': ('as_is',), 'wsl_dk_real_kernel': ('as_is',),
        'rehearse_c2_tools_wsl': ('as_is', 'shim')}
ARGS = {'check_untouched': [str(T5 / 'cl83_3_c2_tools/evidence/START_SNAPSHOT.sha256')]}


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def summary(doc):
    if not isinstance(doc, dict):
        return None
    cases = doc.get('cases')
    if isinstance(cases, dict):
        failed = {k: v.split('\n')[0][:300] for k, v in cases.items() if v != 'PASS'}
        return {'status': doc.get('status'), 'passed': len(cases) - len(failed), 'total': len(cases), 'failed': failed}
    flags = {k: v.get('ok') for k, v in doc.items() if isinstance(v, dict) and 'ok' in v}
    return {'status': doc.get('status', doc.get('ok')), 'parts': flags}


def main(argv):
    EV.mkdir(parents=True, exist_ok=True)
    names = argv[1:] or list(RUNS)
    out = {}
    for name in names:
        f = OLD / (name + '.py')
        same = sha(f) == sha(SRC / (name + '.py'))
        res = {'file': str(f), 'sha256': sha(f), 'byte_identical_to_v0833': same}
        for mode in RUNS[name]:
            cmd = ([sys.executable, '-B', str(f)] if mode == 'as_is' else [sys.executable, '-B', '-c', SHIM, str(TOOLS), str(f)]) + ARGS.get(name, [])
            cp = subprocess.run(cmd, capture_output=True, env=dict(os.environ, PYTHONIOENCODING='utf-8'), timeout=5400)
            (EV / ('%s.%s.out.json' % (name, mode))).write_bytes(cp.stdout)
            (EV / ('%s.%s.stderr.txt' % (name, mode))).write_bytes(cp.stderr)
            try:
                doc = json.loads(cp.stdout.decode('utf-8'))
            except ValueError:
                doc = None
            res[mode] = {'returncode': cp.returncode, 'summary': summary(doc),
                         'stderr_tail': cp.stderr.decode('utf-8', 'replace')[-600:] if doc is None else ''}
        out[name] = res
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
