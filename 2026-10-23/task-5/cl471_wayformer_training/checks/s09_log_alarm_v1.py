"""CL471 ruling CL522 item C: local, read-only alarm over the watcher's log.  No network, nothing but the pid file is written.

usage: python -B -u checks/s09_log_alarm_v1.py --log LOG --pid-file NEW_FILE [--seen a,b] [--poll 5] [--max-seconds N]

It reads the newest complete watcher round at start, then every new round, and exits 10 when one of exactly four conditions turns true
(the exit of this background process is what wakes the session):
  loop_error       the round's last= (newest daemon log line) holds 'loop error'
  home_zero        home_avail=0
  recovered        home_avail >= the line printed in the same round (82 GB)
  ok19_while_low   ok >= 19 and home_avail below that line
--seen names conditions already reported when it is re-armed: they fire again only after having turned false in between.
Exit 0 only when --max-seconds (for drills) elapsed without an event.  Any other exit is an error and also wakes the session.
Limits: at most one round (10 min) late; blind while the watcher skips rounds; ends with the session."""
import argparse
import datetime
import os
import pathlib
import re
import time

NAMES = ('loop_error', 'home_zero', 'recovered', 'ok19_while_low')
ROUND = re.compile(r'^(\S+) \[(?:launch|alerts)\] .*? ok=(\d+) .*?home_avail=(\d+) .*?last=(.*) \| lines home=(\d+) ')


def rounds(text):
    body = text[:text.rfind('\n') + 1]  # only complete lines
    return [m for m in (ROUND.match(l) for l in body.splitlines()) if m]


def conditions(m):
    ok, have, last, line = int(m.group(2)), int(m.group(3)), m.group(4), int(m.group(5))
    return {'loop_error': 'loop error' in last,
            'home_zero': have == 0,
            'recovered': have >= line,
            'ok19_while_low': ok >= 19 and have < line}


def stamp():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--log', required=True)
    ap.add_argument('--pid-file', required=True)
    ap.add_argument('--seen', default='')
    ap.add_argument('--poll', type=float, default=5.0)
    ap.add_argument('--max-seconds', type=float)
    a = ap.parse_args()
    active = {x for x in a.seen.split(',') if x}
    if active - set(NAMES):
        ap.error('unknown --seen name')
    log = pathlib.Path(a.log)
    with open(a.pid_file, 'x', encoding='utf-8') as f:
        f.write('STARTED %s\nWINPID %d\nLOG %s\nSEEN %s\n' % (stamp(), os.getpid(), a.log, a.seen))
    found = rounds(log.read_text(encoding='utf-8', errors='replace'))
    done = max(len(found) - 1, 0)
    print('%s ARMED pid=%d rounds=%d seen=%s' % (stamp(), os.getpid(), len(found), a.seen), flush=True)
    t0 = time.monotonic()
    while True:
        for m in found[done:]:
            c = conditions(m)
            new = [n for n in NAMES if c[n] and n not in active]
            active = {n for n in NAMES if c[n]}
            if new:
                print('%s EVENT %s | %s' % (stamp(), ','.join(new), m.string), flush=True)
                return 10
        done = len(found)
        if a.max_seconds is not None and time.monotonic() - t0 >= a.max_seconds:
            print('%s NO_EVENT rounds=%d' % (stamp(), done), flush=True)
            return 0
        time.sleep(a.poll)
        found = rounds(log.read_text(encoding='utf-8', errors='replace'))


if __name__ == '__main__':
    raise SystemExit(main())
