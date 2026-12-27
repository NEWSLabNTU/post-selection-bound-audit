"""NDPNet T1 outer record on 241 (research 11, 2026-12-23), as S5 code/outer5.py (exit241.json of K6 a03).
usage: python -I -B <root>/t1/t1_outer.py <root> <session json> <session sha256>
Starts <root>/t1/t1_run.py once with the same interpreter and the S5 lane environment, no retry, waits, and writes
<root>/admin/exit.json exclusively: exit code, start/end wall clock, elapsed ns, peak resident KiB, user and system CPU
seconds.  Reads no result."""
import json, os, subprocess, sys, time
from pathlib import Path

root, session, digest = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
assert sys.flags.isolated and sys.dont_write_bytecode and os.environ.get('CUDA_VISIBLE_DEVICES') == ''
assert root.parent == Path('/home/thsxw') and root.name.startswith('cl1330_ndp_t1_')
assert Path(__file__).resolve() == root / 't1/t1_outer.py' and Path(session).parent == root / 'launch'
exit_file = root / 'admin' / 'exit.json'
fd = os.open(exit_file, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
env = {k: v for k, v in os.environ.items() if k in ('PATH', 'LANG', 'LC_ALL', 'HOME', 'USER')}
env.update(CUDA_VISIBLE_DEVICES='', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1',
           NUMEXPR_NUM_THREADS='1', VECLIB_MAXIMUM_THREADS='1')
child_out = open(root / 'admin' / 'child.txt', 'xb')
start_ns, t0 = time.time_ns(), time.monotonic_ns()
p = subprocess.Popen([sys.executable, '-I', '-B', str(root / 't1/t1_run.py'), session, digest],
                     cwd=str(root), env=env, stdin=subprocess.DEVNULL, stdout=child_out, stderr=subprocess.STDOUT)
_, status, ru = os.wait4(p.pid, 0)
rec = dict(pid=p.pid, rc=os.waitstatus_to_exitcode(status), start_ns=start_ns, end_ns=time.time_ns(),
           elapsed_ns=time.monotonic_ns() - t0, maxrss_kib=ru.ru_maxrss, user_s=ru.ru_utime, system_s=ru.ru_stime)
p.returncode = rec['rc']
child_out.close()
os.write(fd, (json.dumps(rec, sort_keys=True) + '\n').encode())
os.fsync(fd)
os.close(fd)
