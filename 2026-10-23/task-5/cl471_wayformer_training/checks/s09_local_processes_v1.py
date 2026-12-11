"""CL471: the local process check plus the CL522 log alarm.  Read-only; only `tasklist` is called.
usage: python checks/s09_local_processes_v1.py WATCHER_PID_FILE ALARM_PID_FILE
Runs checks/s07_local_processes_v1.py unchanged, then identifies the alarm by the pid it recorded itself (it must be a python.exe now).
A separate file because the s07 script only knows bash.exe processes."""
import csv
import io
import pathlib
import re
import subprocess
import sys

H = pathlib.Path(__file__).resolve().parent.parent
p = subprocess.run([sys.executable, str(H / 'checks/s07_local_processes_v1.py'), sys.argv[1]], capture_output=True, timeout=200)
print(p.stdout.decode('utf-8', 'replace').replace('\r', '').rstrip())
if p.returncode:
    print('S07_ERROR rc=%d %s' % (p.returncode, p.stderr.decode('utf-8', 'replace')[:300]))
    raise SystemExit(4)
t = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq python.exe', '/FO', 'CSV', '/NH'], capture_output=True, timeout=90)
if t.returncode:
    print('TASKLIST_ERROR rc=%d' % t.returncode)
    raise SystemExit(4)
pids = {int(r[1]) for r in csv.reader(io.StringIO(t.stdout.decode('oem', 'replace'))) if len(r) >= 2 and r[0].lower() == 'python.exe'}
m = re.search(r'^WINPID (\d+)\s*$', (H / sys.argv[2]).read_text(encoding='utf-8'), re.M)
print('TASKLIST python.exe rc=0 count=%d' % len(pids))
print('LOG_ALARM recorded_pid=%s is_python_now=%s' % (m and m.group(1), bool(m) and int(m.group(1)) in pids))
