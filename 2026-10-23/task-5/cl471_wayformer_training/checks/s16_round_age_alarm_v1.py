"""CANDIDATE (CL543 R2 question, "what wakes the alarm if a round hangs"): NOT approved, NOT started.
A second local, read-only alarm beside checks/s09_log_alarm_v1.py.  It changes neither that alarm nor the watcher; no network.

usage: python -B -u checks/s16_round_age_alarm_v1.py --log LOG --pid-file NEW_FILE [--acked ,,] [--stale 1320] [--poll 5] [--max-seconds N]

It counts only complete rounds of ONE watcher instance, told apart by the round's own ending "acked=...", so that another instance writing
to the same log cannot keep it fresh.
  exit 11  no such round for --stale seconds, counted from the newest one or from the start of this alarm, whichever is later
           (1320 = two 600 s intervals plus 2 x 60 s, the figure of the package's alarm v2.1).  Skipped polls are not rounds: they wake it.
  exit 12  the log cannot be read
  exit 0   only when --max-seconds (drills) elapsed"""
import argparse
import datetime
import os
import re
import sys
import time


def stamp():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def newest(log, acked):
    pattern = re.compile(r'^(\S+) \[(?:launch|alerts)\] first1000=.* acked=%s$' % re.escape(acked))
    with open(log, encoding='utf-8', errors='replace') as f:
        text = f.read()
    last = 0.0
    for line in text[:text.rfind('\n') + 1].splitlines():
        m = pattern.match(line)
        if m:
            last = datetime.datetime.fromisoformat(m.group(1)).timestamp()
    return last


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--log', required=True)
    ap.add_argument('--pid-file', required=True)
    ap.add_argument('--acked', default=',,')
    ap.add_argument('--stale', type=float, default=1320.0)
    ap.add_argument('--poll', type=float, default=5.0)
    ap.add_argument('--max-seconds', type=float)
    a = ap.parse_args()
    with open(a.pid_file, 'x', encoding='utf-8') as f:
        f.write('STARTED %s\nWINPID %d\nACKED %s\n' % (stamp(), os.getpid(), a.acked))
    armed = time.time()
    print('%s ARMED pid=%d' % (stamp(), os.getpid()), flush=True)
    while True:
        try:
            last = newest(a.log, a.acked)
        except (OSError, ValueError) as e:
            print('%s EVENT log_unreadable %r' % (stamp(), e), flush=True)
            return 12
        now = time.time()
        if now - max(last, armed) >= a.stale:
            print('%s EVENT stale_round newest=%d' % (stamp(), last), flush=True)
            return 11
        if a.max_seconds is not None and now - armed >= a.max_seconds:
            print('%s NO_EVENT' % stamp(), flush=True)
            return 0
        time.sleep(a.poll)


if __name__ == '__main__':
    sys.exit(main())
