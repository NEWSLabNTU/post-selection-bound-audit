"""Must-fail checks of judge_poll_r2.py (r2 2026-12-07: adds the waiting case) on copies of one real poll (writes only under SCRATCH).

usage: python -I -S -B selftest_judge.py REAL_SSH_LOG_DIR POLL_SCRIPT SCRATCH
Each case changes one thing in the copied poll output and expects one exit code.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def case(base, scratch, name, edit, want, script):
    d = scratch / name
    shutil.copytree(base, d)
    text = (d / 'stdout.txt').read_bytes().decode('utf-8')
    lines = text.split('\n')
    i = [k for k, l in enumerate(lines) if l.startswith('CL829_POLL ')][0]
    r = json.loads(lines[i].split(' ', 1)[1])
    meta = json.loads((d / 'meta.json').read_text(encoding='utf-8'))
    edit(r, meta)
    lines[i] = 'CL829_POLL ' + json.dumps(r, sort_keys=True)
    (d / 'stdout.txt').write_bytes('\n'.join(lines).encode('utf-8'))
    (d / 'meta.json').write_text(json.dumps(meta), encoding='utf-8')
    rc = subprocess.run([sys.executable, '-I', '-S', '-B', str(HERE / 'judge_poll_r2.py'), str(d), script]).returncode
    print('CASE %s want %s got %s %s' % (name, want, rc, 'PASS' if rc == want else 'FAIL'))
    return rc == want


def main():
    base, script, scratch = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    scratch.mkdir(parents=True, exist_ok=False)
    cases = [
        ('unchanged', lambda r, m: None, 0),
        ('child_exit_1', lambda r, m: r.update(child06_exit={'exit_code': 1}), 10),
        ('serial_exit', lambda r, m: r.update(serial_exit={'error': 'x'}), 10),
        ('driver_gone', lambda r, m: r.update(driver_alive=False), 10),
        ('child_gone', lambda r, m: r.update(child06_alive=False), 10),
        ('child_exit_0', lambda r, m: r.update(child06_exit={'exit_code': 0}), 40),
        ('stale', lambda r, m: r.update(step_age_s=6000), 30),
        ('wrong_request', lambda r, m: m.update(request_sha256='0' * 64), 20),
        ('waiting_for_card', lambda r, m: r.update(child06_launch_present=False, child06_alive=None, last_step=None, step_age_s=None), 60),
        ('waiting_driver_gone', lambda r, m: r.update(child06_launch_present=False, child06_alive=None, driver_alive=False), 10),
        ('waiting_serial_exit', lambda r, m: r.update(child06_launch_present=False, child06_alive=None, serial_exit={'error': 'x'}), 10),
    ]
    ok = [case(base, scratch, n, e, w, script) for n, e, w in cases]
    print('RESULT %s %d/%d' % ('PASS' if all(ok) else 'FAIL', sum(ok), len(ok)))


if __name__ == '__main__':
    main()
