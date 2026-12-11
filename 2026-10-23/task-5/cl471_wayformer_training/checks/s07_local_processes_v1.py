"""CL471: read-only check of this PC's transfer loop and watcher, as authorized by GATE_CL471_S06_AND_RULINGS section 3 item 1.
usage: python checks/s07_local_processes_v1.py [WINPID_FILE]

Only the system's `tasklist` is called.  It lists image names and pids but NO command lines, so it cannot say which script a bash.exe runs:
  watcher:       identified only if WINPID_FILE (written when it was started: a line "WINPID <n>") names a pid that is a bash.exe now;
  transfer loop: started before any pid was recorded, so it is NOT identified; what is shown is bash.exe's presence and the age of the
                 loop's own log (a tick at least every 10 minutes when idle), labelled as an inference.
"""
import csv
import datetime
import io
import pathlib
import re
import subprocess
import sys

H = pathlib.Path(__file__).resolve().parent.parent
now = datetime.datetime.now().astimezone()
print('NOW', now.isoformat(timespec='seconds'))


def tasks(image):
    p = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq %s' % image, '/FO', 'CSV', '/NH'], capture_output=True, timeout=90)
    out = p.stdout.decode('oem', 'replace')
    rows = [r for r in csv.reader(io.StringIO(out)) if len(r) >= 2 and r[0].lower() == image]
    print('TASKLIST %s rc=%d count=%d pids=%s' % (image, p.returncode, len(rows), ','.join(sorted((r[1] for r in rows), key=int))))
    if p.returncode:
        print('TASKLIST_ERROR', p.stderr.decode('oem', 'replace').strip()[:300])
        sys.exit(4)
    return {int(r[1]) for r in rows}


bash = tasks('bash.exe')
tasks('ssh.exe')


def log_age(name, rel):
    p = H / rel
    if not p.is_file():
        print('LOG %s absent' % name)
        return None
    mtime = datetime.datetime.fromtimestamp(p.stat().st_mtime).astimezone()
    lines = [l for l in p.read_text(encoding='utf-8', errors='replace').splitlines() if l.strip()]
    age = (now - mtime).total_seconds() / 60
    print('LOG %s last_write=%s age_min=%.1f last_line=%s' % (name, mtime.isoformat(timespec='seconds'), age, lines[-1][:170] if lines else ''))
    return age


age = log_age('pipeline', 'raw/pipeline_local.log')
if bash and age is not None and age <= 15:
    print('PIPELINE alive (inference: bash.exe present and its log is fresh; process not identified by tasklist)')
else:
    print('PIPELINE NOT_CONFIRMED')

if len(sys.argv) > 1:
    m = re.search(r'^WINPID (\d+)\s*$', pathlib.Path(H / sys.argv[1]).read_text(encoding='utf-8', errors='replace'), re.M)
    print('WATCHER recorded_pid=%s is_bash_now=%s' % (m and m.group(1), bool(m) and int(m.group(1)) in bash))
    log_age('watcher', 'raw/watch_launch_v4_1.log')
else:
    print('WATCHER no recorded pid given')
