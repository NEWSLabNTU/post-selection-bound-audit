"""Must-fail checks of judge_poll_r3.py on copies of one real poll_s07_a0001.sh poll (writes only under SCRATCH).

r3 (2026-12-07 19:5x). The base is a real poll taken while seed 06 still trains, so 07's child is not launched (60).
usage: python -I -S -B selftest_judge_r3.py REAL_SSH_LOG_DIR POLL_SCRIPT SCRATCH
Each case changes the copied poll line and expects one exit code.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP = {'epoch': 1, 'batch_idx': 10, 'global_step': 2}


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
    rc = subprocess.run([sys.executable, '-I', '-S', '-B', str(HERE / 'judge_poll_r3.py'), str(d), script]).returncode
    print('CASE %s want %s got %s %s' % (name, want, rc, 'PASS' if rc == want else 'FAIL'))
    return rc == want


def launched(r, age=120, logs=0, step=None, step_age=None):
    r.update(child_launch_present=True, child_alive=True, child_launch_age_s=age, step_logs=logs)
    if step is not None:
        r.update(last_step=step, step_age_s=step_age)


def main():
    base, script, scratch = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])
    scratch.mkdir(parents=True, exist_ok=False)
    cases = [
        ('unchanged_waiting', lambda r, m: None, 60),
        ('waiting_driver_gone', lambda r, m: r.update(driver_alive=False), 10),
        ('waiting_serial_exit', lambda r, m: r.update(serial_exit={'exit_code': 1, 'error': 'x'}), 10),
        ('starting', lambda r, m: launched(r), 61),
        ('starting_too_long', lambda r, m: launched(r, age=4000), 30),
        ('training', lambda r, m: launched(r, logs=1, step=STEP, step_age=5), 0),
        ('stale', lambda r, m: launched(r, logs=1, step=STEP, step_age=6000), 30),
        ('child_exit_1', lambda r, m: (launched(r, logs=1, step=STEP, step_age=5), r.update(child_exit={'exit_code': 1})), 10),
        ('child_exit_0', lambda r, m: (launched(r, logs=1, step=STEP, step_age=5), r.update(child_exit={'exit_code': 0})), 40),
        ('child_gone', lambda r, m: (launched(r, logs=1, step=STEP, step_age=5), r.update(child_alive=False)), 10),
        ('wrong_request', lambda r, m: m.update(request_sha256='0' * 64), 20),
    ]
    ok = [case(base, scratch, n, e, w, script) for n, e, w in cases]
    print('RESULT %s %d/%d' % ('PASS' if all(ok) else 'FAIL', sum(ok), len(ok)))


if __name__ == '__main__':
    main()
