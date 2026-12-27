"""NDPNet S5 E9, research 11 candidate 2026-12-22 (241 side; not executed on the PC).
Outer record of one lane, as exit241.json of K6 a03:  python -I -B code/outer5.py <root> <grant5 sha> <package sha> <lane>
Starts code/entry5.py once with the same interpreter, no retry, waits, and writes admin/<lane>.exit.json exclusively:
exit code, start/end wall clock, elapsed ns, peak resident KiB, user and system CPU seconds.  Reads no result."""
import json, os, subprocess, sys, time
from pathlib import Path

root, grant, package, lane = Path(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
assert sys.flags.isolated and sys.dont_write_bytecode and os.environ.get('CUDA_VISIBLE_DEVICES') == ''
assert root.parent == Path('/home/thsxw') and lane in ('A', 'B', 'C', 'S')
exit_file = root / 'admin' / (lane + '.exit.json')
fd = os.open(exit_file, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
env = {k: v for k, v in os.environ.items() if k in ('PATH', 'LANG', 'LC_ALL', 'HOME', 'USER')}
env.update(CUDA_VISIBLE_DEVICES='', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1',
           NUMEXPR_NUM_THREADS='1', VECLIB_MAXIMUM_THREADS='1')
child_out = open(root / 'admin' / (lane + '.child.txt'), 'xb')
start_ns, t0 = time.time_ns(), time.monotonic_ns()
p = subprocess.Popen([sys.executable, '-I', '-B', str(root / 'code/entry5.py'), str(root), grant, package, lane],
                     cwd=str(root), env=env, stdin=subprocess.DEVNULL, stdout=child_out, stderr=subprocess.STDOUT)
_, status, ru = os.wait4(p.pid, 0)
rec = dict(lane=lane, pid=p.pid, rc=os.waitstatus_to_exitcode(status), start_ns=start_ns, end_ns=time.time_ns(),
           elapsed_ns=time.monotonic_ns() - t0, maxrss_kib=ru.ru_maxrss, user_s=ru.ru_utime, system_s=ru.ru_stime)
p.returncode = rec['rc']
child_out.close()
os.write(fd, (json.dumps(rec, sort_keys=True) + '\n').encode())
os.fsync(fd)
os.close(fd)
