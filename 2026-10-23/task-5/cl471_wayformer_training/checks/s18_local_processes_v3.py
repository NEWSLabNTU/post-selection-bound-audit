"""CL555 ruling 2: local process check v3 for watcher v5.3 and alarm v3 (both python.exe) plus the transfer loop.  NOT approved.
usage: python checks/s18_local_processes_v3.py WATCHER_PID_FILE ALARM_PID_FILE
The watcher is judged by the epoch of the newest complete ROUND line in the log named by the LOG line of its pid file (fresh when at most
ROUND_AGE_MAX seconds old; sealed item D1, CL548 section 1 last item), never by the log's modification time, and tasklist must show its
recorded pid as a python.exe.  The alarm is judged by tasklist only.  tasklist gives image names and pids, no command lines: a reused
pid is not told apart.  Rows of a second writer (a seq not above every earlier one) are counted, not attributed.
The transfer loop stays an inference, through s07_local_processes_v1.py run unchanged."""
import csv
import io
import json
import pathlib
import re
import subprocess
import sys
import time

H = pathlib.Path(__file__).resolve().parent.parent
S07 = H / 'checks/s07_local_processes_v1.py'
ROUND_AGE_MAX = 900  # seconds (sealed D1); copied by checks/s18_make_watch_v5_3.py from records/s18_deadlines_1.txt


def tasklist_pids():
    """(tasklist rc, pids of the python.exe processes now): image names and pids only."""
    t = subprocess.run(['tasklist', '/FI', 'IMAGENAME eq python.exe', '/FO', 'CSV', '/NH'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=90)
    return t.returncode, {int(r[1]) for r in csv.reader(io.StringIO(t.stdout.decode('oem', 'replace'))) if len(r) >= 2 and r[0].lower() == 'python.exe'}


def newest_round(log):
    """(newest complete ROUND row or None, rows whose seq is not above every earlier seq, unreadable ROUND lines).  Never the mtime."""
    if log is None or not log.is_file():
        return None, 0, 0
    text = log.read_text(encoding='utf-8', errors='replace')
    newest, top, lower, bad = None, None, 0, 0
    for line in text[:text.rfind('\n') + 1].splitlines():
        if not line.startswith('ROUND '):
            continue
        try:
            row = json.loads(line[6:])
            seq, epoch = int(row['seq']), float(row['epoch'])
        except (ValueError, KeyError, TypeError):
            bad += 1
            continue
        if top is not None and seq <= top:
            lower += 1
        top = seq if top is None else max(top, seq)
        newest = dict(row, seq=seq, epoch=epoch)
    return newest, lower, bad


def main(argv):
    p = subprocess.run([sys.executable, str(S07)], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=200)
    if p.returncode:
        print('S07_ERROR rc=%d' % p.returncode)
        return 4
    for line in p.stdout.decode('utf-8', 'replace').splitlines():
        if line.startswith(('NOW', 'LOG pipeline', 'PIPELINE')):
            print(line)
    rc, pids = tasklist_pids()
    if rc:
        print('TASKLIST_ERROR rc=%d' % rc)
        return 4
    alive, log = {}, None
    for tag, rel in (('WATCHER_V53', argv[0]), ('ALARM_V3', argv[1])):
        text = (H / rel).read_text(encoding='utf-8')
        m = re.search(r'^WINPID (\d+)\s*$', text, re.M)
        alive[tag] = bool(m) and int(m.group(1)) in pids
        print('%s recorded_pid=%s is_python_now=%s' % (tag, m and m.group(1), alive[tag]))
        if tag == 'WATCHER_V53':
            named = re.search(r'^LOG (.+?)\s*$', text, re.M)
            log = H / named.group(1) if named else None
    row, lower, bad = newest_round(log)
    age = time.time() - row['epoch'] if row else None
    fresh = age is not None and age <= ROUND_AGE_MAX
    print('WATCHER_V53_ROUND log=%s newest_seq=%s newest_at=%s age_s=%s fresh=%s lower_or_repeated_seq=%d unreadable_round_lines=%d'
          % (log, row and row['seq'], row and row.get('at'), 'none' if age is None else '%.0f' % age, fresh, lower, bad))
    print('WATCHER_V53 alive=%s (a python.exe at its recorded pid and its newest round at most %d s old)'
          % (alive['WATCHER_V53'] and fresh, ROUND_AGE_MAX))
    print('ALARM_V3 alive=%s (tasklist only)' % alive['ALARM_V3'])
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1:]))
