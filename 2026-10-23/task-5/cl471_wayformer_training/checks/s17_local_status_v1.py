"""CL548 section 1, last item: local status that judges the new watcher by its own newest round (line ending "acked=,,"), never by the log's mtime.
Supersedes checks/s09_local_processes_v1.py for status replies.  Read-only: `tasklist` (image names and pids, no command lines) and named files.
usage: python -B checks/s17_local_status_v1.py
A recorded pid counts only if a process of the expected image has it now; the 15-minute bound is the one of checks/s07_local_processes_v1.py."""
import csv
import datetime
import io
import pathlib
import re
import subprocess
import sys

H = pathlib.Path(__file__).resolve().parent.parent
now = datetime.datetime.now().astimezone()
print('NOW %s' % now.isoformat(timespec='seconds'))


def tasks(image):
    p = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq %s' % image, '/FO', 'CSV', '/NH'], capture_output=True, timeout=90)
    rows = [r for r in csv.reader(io.StringIO(p.stdout.decode('oem', 'replace'))) if len(r) >= 2 and r[0].lower() == image]
    print('TASKLIST %s rc=%d count=%d' % (image, p.returncode, len(rows)))
    if p.returncode:
        print('STATUS_UNKNOWN tasklist failed')
        sys.exit(4)
    return {int(r[1]) for r in rows}


live = {'bash.exe': tasks('bash.exe'), 'python.exe': tasks('python.exe')}
for name, rel, image in (('new_watcher', 'records/s15_watcher_winpid.txt', 'bash.exe'),
                         ('old_watcher_left_by_CL548', 'records/s08_watcher_winpid.txt', 'bash.exe'),
                         ('log_alarm_v1', 'records/s15_log_alarm_winpid_3.txt', 'python.exe'),
                         ('round_age_alarm_v1', 'records/s16_round_age_alarm_winpid_1.txt', 'python.exe')):
    f = H / rel
    if not f.is_file():
        print('PROCESS %s no_pid_file' % name)
        continue
    m = re.search(r'^WINPID (\d+)', f.read_text(encoding='utf-8', errors='replace'), re.M)
    print('PROCESS %s winpid=%s present=%s' % (name, m and m.group(1), bool(m) and int(m.group(1)) in live[image]))

round_line = re.compile(r'^(\S+) \[launch\] first1000=.* ok=(\d+) sums=(\w+) home_avail=(\d*) .* acked=(\S+)$')
last = {}
for line in (H / 'raw/watch_launch_v4_1.log').read_text(encoding='utf-8', errors='replace').splitlines():
    m = round_line.match(line)
    if m:
        last[m.group(5)] = m
for acked, who in ((',,', 'new_watcher'), (',home,', 'old_watcher')):
    m = last.get(acked)
    if not m:
        print('ROUND %s none' % who)
        continue
    age = (now - datetime.datetime.fromisoformat(m.group(1))).total_seconds() / 60
    print('ROUND %s newest=%s age_min=%.1f within_15_min=%s ok=%s sums=%s home_avail=%s'
          % (who, m.group(1), age, age <= 15, m.group(2), m.group(3), m.group(4)))

p = H / 'raw/pipeline_local.log'
age = (now - datetime.datetime.fromtimestamp(p.stat().st_mtime).astimezone()).total_seconds() / 60
tail = [x for x in p.read_text(encoding='utf-8', errors='replace').splitlines() if x.strip()][-1]
print('PIPELINE log_age_min=%.1f within_15_min=%s (inference only: process not identified) last=%s' % (age, age <= 15, tail[:120]))
print('END_LOCAL_STATUS')
