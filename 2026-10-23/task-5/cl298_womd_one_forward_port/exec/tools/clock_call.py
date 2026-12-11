"""Run one logged SSH call (ssh_log.py) bracketed by local clock readings (with time zone); print both."""
import datetime, subprocess, sys, time
SSH_LOG = r"D:\Codex\2026-10-23\task-5\cl131_post_seed2_tools\phase_b\ssh_log.py"
script = sys.argv[1]
t0 = datetime.datetime.now().astimezone(); p0 = time.perf_counter()
r = subprocess.run([sys.executable, SSH_LOG, '10.4.42.241', '--script', script], capture_output=True)
p1 = time.perf_counter(); t1 = datetime.datetime.now().astimezone()
sys.stdout.write(r.stdout.decode('utf-8', 'replace')); sys.stderr.write(r.stderr.decode('utf-8', 'replace'))
print('LOCAL_BEFORE', t0.isoformat(timespec='microseconds'))
print('LOCAL_AFTER ', t1.isoformat(timespec='microseconds'))
print('LOCAL_ELAPSED_S %.6f' % (p1 - p0))
