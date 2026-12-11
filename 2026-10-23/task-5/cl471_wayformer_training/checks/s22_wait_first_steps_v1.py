"""CL591 section 3 item 10: local, read-only waiter.  Alarm v3.1 has no event for a run's first timing line (only first_step_overdue),
so this process wakes the session when the newest good ROUND of raw/watch_v5_4.log shows a timing file (mtime not null, the alarm's own
has_step test, checks/s19_watch_alarm_v3_1.py:146-148) for BOTH first seeds.  Reads only the local log; sends nothing; writes nothing.

usage: python -B -u checks/s22_wait_first_steps_v1.py --log raw/watch_v5_4.log [--poll 30] [--limit 10800]
exit 0: both runs have a step (prints the round);  exit 2: --limit seconds passed without it (prints the newest round's timing)."""
import argparse
import datetime
import json
import pathlib
import sys
import time

RUNS = ('formal-s20261006-v1', 'formal-s20261007-v1')


def newest_good(path):
    p = pathlib.Path(path)
    if not p.exists():
        return None
    text = p.read_text(encoding='utf-8')
    good = None
    for line in text[:text.rfind('\n') + 1].splitlines():
        if line.startswith('ROUND '):
            row = json.loads(line[6:])
            if isinstance(row.get('data'), dict):
                good = row
    return good


def stamp():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--log', required=True)
    ap.add_argument('--poll', type=float, default=30.0)
    ap.add_argument('--limit', type=float, default=10800.0)
    a = ap.parse_args()
    start = time.time()
    print('%s WAITING for first steps of %s' % (stamp(), ', '.join(RUNS)), flush=True)
    while True:
        row = newest_good(a.log)
        timing = row['data'].get('timing', {}) if row else {}
        has = {r: isinstance(timing.get(r), dict) and timing[r].get('mtime') is not None for r in RUNS}
        if all(has.values()):
            print('%s BOTH_FIRST_STEPS seq=%d at=%s timing=%s' % (stamp(), row['seq'], row['at'], json.dumps({r: timing[r] for r in RUNS})), flush=True)
            return 0
        if time.time() - start >= a.limit:
            print('%s LIMIT seq=%s has=%s timing=%s' % (stamp(), row['seq'] if row else None, has, json.dumps(timing)), flush=True)
            return 2
        time.sleep(a.poll)


if __name__ == '__main__':
    sys.exit(main())
