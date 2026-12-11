"""CL555 ruling 2: local watcher v5.3 for the v3.2 layout (supersedes watch_v5_2.py; sends probe v5.2).  NOT approved, NOT started.

usage (from the task directory):
  python -B -u remote/watch_v5_3.py --log raw/watch_v5.log --pid-file records/<new name> [--interval 600] [--once]

It only records: every interval one line "ROUND {json}" (seq, local time, then the remote probe's reading or an error).  It never exits on
what it reads, so there is no re-arm gap; checks/s18_watch_alarm_v3.py turns rounds into wake-ups.  Read-only on 142.
Differences from v4.1:
  - every remote reading has a whole-command timeout and keep-alives; a failed reading is itself a recorded round;
  - 142 is read even when 241 is unreachable (they are behind different VPNs; reconnecting stays with pipeline_local.sh only);
  - the whole daemon log is read for loop errors, not its last line; runs, interruptions, the hold, the repack daemon and the identity of
    our directory on /tmp3 are read too.
v5.3 differs from v5.2 only in the probe it sends: remote/watch_probe_v5_2.py (the counts of v5.1 plus read-only fields).
A second watcher on the same log is NOT refused: the pid file only records one start (correcting v5.2's header, as
REPORT_CL471_PACKAGE_DEFECTS_STOP_20261123.md section 6 item 4 says); alarm v3 raises duplicate_seq when two instances write one log.
Use one pid file name per start."""
import argparse
import datetime
import json
import os
import pathlib
import re
import subprocess
import tempfile
import time

HERE = pathlib.Path(__file__).resolve().parent
TIMEOUT = 60
COMMAND = ['ssh', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'UserKnownHostsFile=' + str(HERE / 'known_hosts_142'),
           '-o', 'PasswordAuthentication=no', '-o', 'ConnectTimeout=15', '-o', 'ServerAliveInterval=10', '-o', 'ServerAliveCountMax=3',
           'thsxw@10.2.15.142', '/usr/bin/python3 -I -S -']


def stamp():
    return datetime.datetime.now().astimezone()


def reading(probe):
    try:
        with tempfile.TemporaryFile() as f:  # not input=: a blocked stdin write is outside the timeout on Windows
            f.write(probe)
            f.seek(0)
            p = subprocess.run(COMMAND, stdin=f, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=TIMEOUT)
    except subprocess.TimeoutExpired:
        return {'error': 'timeout after %d s' % TIMEOUT}
    except OSError as exc:
        return {'error': repr(exc)}
    lines = [x for x in p.stdout.decode('utf-8', 'replace').splitlines() if x.startswith('PROBE ')]
    if p.returncode != 0 or len(lines) != 1:
        tail = p.stderr.decode('utf-8', 'replace').strip().splitlines()[-1:]
        return {'error': 'rc %d, %d probe lines, %s' % (p.returncode, len(lines), tail[0][:200] if tail else '')}
    try:
        return {'data': json.loads(lines[0][6:])}
    except ValueError as exc:
        return {'error': 'unreadable probe: %r' % exc}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--log', required=True)
    ap.add_argument('--pid-file', required=True)
    ap.add_argument('--interval', type=float, default=600.0)
    ap.add_argument('--once', action='store_true')
    a = ap.parse_args(argv)
    probe = (HERE / 'watch_probe_v5_2.py').read_bytes().replace(b'\r\n', b'\n')
    with open(a.pid_file, 'x', encoding='utf-8') as f:
        f.write('STARTED %s\nWINPID %d\nLOG %s\n' % (stamp().isoformat(timespec='seconds'), os.getpid(), a.log))
    seq = 0
    log = pathlib.Path(a.log)
    if log.exists():
        seen = re.findall(r'^ROUND \{"seq": (\d+),', log.read_text(encoding='utf-8'), re.M)
        seq = int(seen[-1]) if seen else 0
    while True:
        seq += 1
        row = {'seq': seq}
        row.update(reading(probe))
        now = stamp()
        row.update(at=now.isoformat(timespec='seconds'), epoch=now.timestamp())
        with open(log, 'a', encoding='utf-8', newline='\n') as f:
            f.write('ROUND %s\n' % json.dumps(row))
        if a.once:
            return 0 if 'data' in row else 1
        time.sleep(a.interval)


if __name__ == '__main__':
    raise SystemExit(main())
