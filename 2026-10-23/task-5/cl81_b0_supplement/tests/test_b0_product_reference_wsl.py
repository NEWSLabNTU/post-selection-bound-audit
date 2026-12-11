"""CL v0.81 P3 (B-0): the pre-shell product-reference check with the REAL /proc scan (WSL Ubuntu 22.04, python3.10).

Real code: the B-0 supplement_committed.py (deployment-set copy), the real cross_stage_ledger.py (81af7620,
_processes_referencing), serial_driver.py v4 (write_new / log) and v4_rules.py (numpy stand-in, as in the CL v0.75
rehearsals: the import succeeds, any use raises).  Replaced (only here): layer_a (passes), batch_cfg, and launch_supp,
which raises ShellWouldStart -- reaching it proves the gate let the shell start.
Cases: (1) nothing holds the product -> the shell would start; (2) a separate process holds an open read handle on
0.h5 (path only in its environment, not on its command line, cwd '/') -> supplement_batch returns
BLOCKED_PRODUCT_REFERENCED, run report written without a result, no shell; (3) after that process has exited -> the
shell would start again.  The tree under /var/tmp/cl81_b0_refs is removed afterwards."""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
B0 = HERE.parent
DEPLOY = B0 / 'deploy' / 'task_CL76_supplement_v1'
C_PY = Path(r'D:\Codex\2026-10-23\task-5\task_D_batch6_index_gate_native_v0_6\package\C\cross_stage_ledger.py')
WSL = ['wsl.exe', '-d', 'Ubuntu-22.04', '--']
T = '/var/tmp/cl81_b0_refs'

RUNNER = r'''
import hashlib, json, os, pathlib, subprocess, sys
T = sys.argv[1]
sys.path[:0] = [T + '/np', T + '/code', T + '/c']
import cross_stage_ledger as C
import supplement_committed as SC
out = {'sha256': {n: hashlib.sha256(open(p, 'rb').read()).hexdigest() for n, p in
                  (('supplement_committed.py', SC.__file__), ('cross_stage_ledger.py', C.__file__))}}
prod = pathlib.Path(T + '/P/product'); prod.mkdir(parents=True)
(prod / '0.h5').write_bytes(b'h5' * 8)
control = pathlib.Path(T + '/P/control'); control.mkdir(parents=True)
b = {'batch_id': 'train-s02-batch-0006', 'token': 'c8f9bda2e52743e59083faea2f10922b', 'output_root': str(prod),
     'reservation_bytes': 1}
class ShellWouldStart(Exception):
    pass
def no_shell(*a, **k):
    raise ShellWouldStart()
SC.layer_a = lambda b, client, D, C: ({'problems': []}, [], {'tree_state': {}})
SC.batch_cfg = lambda cfg, b: {}
SC.launch_supp = no_shell
def attempt():
    try:
        return SC.supplement_batch({}, b, None, None, C, control, 'cfgsha')
    except ShellWouldStart:
        return 'SHELL_WOULD_START'
out['1_no_holder'] = attempt()
env = dict(os.environ, HOLD=str(prod / '0.h5'))
h = subprocess.Popen([sys.executable, '-c', "import os, time; f = open(os.environ['HOLD'], 'rb'); print('held', flush=True); time.sleep(4)"],
                     env=env, stdout=subprocess.PIPE, cwd='/')
h.stdout.readline()
out['holder_pid'] = h.pid
out['holder_cmdline_has_product'] = str(prod) in open('/proc/%d/cmdline' % h.pid, 'rb').read().decode('utf-8', 'replace')
out['direct_scan'] = C._processes_referencing(prod, {os.getpid()})
out['2_holder'] = attempt()
h.wait()
out['3_after_exit'] = attempt()
reps = []
for p in sorted(control.rglob('SUPPLEMENT_RUN_REPORT.json')):
    d = json.load(open(p))
    reps.append({'outcome': d.get('outcome'), 'has_result': 'result' in d, 'steps': d.get('steps'),
                 'refs': (d.get('layer_a') or {}).get('product_references'), 'problems': (d.get('layer_a') or {}).get('problems')})
out['run_reports'] = reps
out['records'] = sorted(str(p.name) for p in control.rglob('SUPPLEMENT_*.json') if p.name != 'SUPPLEMENT_RUN_REPORT.json')
print('RESULT ' + json.dumps(out, default=str))
'''
NUMPY_STANDIN = ('"""Rehearsal stand-in for numpy (WSL has none; nothing downloaded): the import succeeds, any use raises."""\n\n\n'
                 'def __getattr__(name):\n    raise RuntimeError(\'numpy stand-in: numpy.%s used in the rehearsal\' % name)\n')


def wsl(cmd, stdin=None, timeout=300):
    return subprocess.run(WSL + ['bash', '-c', cmd], input=stdin, capture_output=True, timeout=timeout)


def win2wsl(p):
    p = str(Path(p).resolve())
    return '/mnt/' + p[0].lower() + p[2:].replace('\\', '/')


def main():
    assert wsl('rm -rf %s && mkdir -p %s/code %s/c %s/np/numpy' % (T, T, T, T)).returncode == 0
    for n in ('supplement_committed.py', 'serial_driver.py', 'v4_rules.py'):
        assert wsl('cp "%s" %s/code/%s' % (win2wsl(DEPLOY / n), T, n)).returncode == 0
    assert wsl('cp "%s" %s/c/cross_stage_ledger.py' % (win2wsl(C_PY), T)).returncode == 0
    wsl('cat > %s/np/numpy/__init__.py' % T, stdin=NUMPY_STANDIN.encode())
    wsl('cat > %s/runner.py' % T, stdin=RUNNER.encode())
    cp = wsl('cd / && python3 -B %s/runner.py %s' % (T, T))
    line = next((l for l in cp.stdout.decode().splitlines() if l.startswith('RESULT ')), None)
    r = json.loads(line[7:]) if line else {'stderr': cp.stderr.decode()[-3000:], 'stdout': cp.stdout.decode()[-2000:]}
    wsl('rm -rf %s' % T)
    holder = [x for x in r.get('direct_scan', []) if x.get('pid') == r.get('holder_pid')]
    reps = r.get('run_reports', [])
    ok = (r.get('sha256', {}).get('supplement_committed.py') == 'fa3c6266afebe7c54858d456958d55d38bfc8a21c14649e167d8efc87101569e'
          and r.get('sha256', {}).get('cross_stage_ledger.py') == '81af76204a029a9087e50259e3514367269a92a02352af6714000d22322e0d8f'
          and r.get('1_no_holder') == 'SHELL_WOULD_START' and r.get('2_holder') == 'BLOCKED_PRODUCT_REFERENCED'
          and r.get('3_after_exit') == 'SHELL_WOULD_START' and r.get('holder_cmdline_has_product') is False
          and len(holder) == 1 and any(x.startswith('fd:') for x in holder[0]['reasons'])
          and sum(1 for x in reps if x['outcome'] == 'REFUSED_BEFORE_SHELL_PRODUCT_REFERENCED (BLOCKED)' and not x['has_result']
                  and x['steps'] == ['a_files'] and x['problems'] == ['a process references the product dir']) == 1
          and r.get('records') == [])
    out = {'status': 'PASS' if ok else 'FAIL', 'result': r, 'holder_scan_row': holder, 'returncode': cp.returncode}
    print(json.dumps(out, indent=1, ensure_ascii=False, default=str))
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
