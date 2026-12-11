"""CL528 package: local process check for watcher v5 and alarm v2 (both python.exe) plus the transfer loop.
usage: python checks/s11_local_processes_v2.py WATCHER_PID_FILE ALARM_PID_FILE
Only `tasklist` (image names and pids).  The transfer loop stays an inference, through s07_local_processes_v1.py run unchanged."""
import csv
import io
import pathlib
import re
import subprocess
import sys

H = pathlib.Path(__file__).resolve().parent.parent
p = subprocess.run([sys.executable, str(H / 'checks/s07_local_processes_v1.py')], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=200)
if p.returncode:
    print('S07_ERROR rc=%d' % p.returncode)
    raise SystemExit(4)
for line in p.stdout.decode('utf-8', 'replace').splitlines():
    if line.startswith(('NOW', 'LOG pipeline', 'PIPELINE')):
        print(line)
t = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq python.exe', '/FO', 'CSV', '/NH'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=90)
if t.returncode:
    print('TASKLIST_ERROR rc=%d' % t.returncode)
    raise SystemExit(4)
pids = {int(r[1]) for r in csv.reader(io.StringIO(t.stdout.decode('oem', 'replace'))) if len(r) >= 2 and r[0].lower() == 'python.exe'}
for tag, rel in (('WATCHER_V5', sys.argv[1]), ('ALARM_V2', sys.argv[2])):
    m = re.search(r'^WINPID (\d+)\s*$', (H / rel).read_text(encoding='utf-8'), re.M)
    print('%s recorded_pid=%s is_python_now=%s' % (tag, m and m.group(1), bool(m) and int(m.group(1)) in pids))
