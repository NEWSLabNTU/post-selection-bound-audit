"""Judge one saved poll of a later seed (07, then 08) in the same serial driver, r4 (2026-12-11 20:2x).

r4 = r3 plus 'attempt=<id>' at the start of the summary, so that poll_loop_r4.sh can see an attempt change (12-11
16:21 a0002 stopped and the extra watcher resumed a0003; r3 judged every poll 0 and the change went unnoticed).
Codes and thresholds unchanged.

Derived from judge_poll_r2.py for poll scripts that report seed-neutral keys (child_launch_present, child_exit,
child_alive, child_launch_age_s, step_logs; poll_s07_a0001.sh). Adds code 61 for a child that is alive, has no exit
record and has not written its first step yet, within STARTING_S of its launch record.

usage: python -I -S -B judge_poll_r3.py SSH_LOG_DIR_OR_EMPTY POLL_SCRIPT
exit codes:
  0  training: driver and child alive, no exit record, step log fresh
  10 stopped (child exit record not 0, serial exit record, or driver/child gone) -> resume procedure
  20 no usable poll output (connection failure, wrapper refusal, wrong request digest)
  30 alive but the step log is older than STALE_S, or no first step STARTING_S after launch (reading only)
  40 the polled seed finished with exit code 0 (the next seed follows in the same driver) -> switch the poll
  60 driver alive, no exit record, the polled seed's child not launched yet (the driver is checking the previous seed's
     chain and NAS receipts, or waiting for GPU memory) -> keep polling
  61 child alive, no exit record, no step log yet, launched at most STARTING_S ago -> keep polling
"""
import hashlib
import json
import sys
from pathlib import Path

STALE_S = 5400     # as r1/r2: longer than one full epoch of seed 06 (50 to 94 min observed) plus margin
STARTING_S = 1800  # a0016 wrote its first step within 4 min of launch; 30 min is a judgement, not a derivation


def main():
    d, script = sys.argv[1], Path(sys.argv[2])
    want = hashlib.sha256(script.read_bytes()).hexdigest()
    if not d or not Path(d).is_dir():
        print('JUDGE 20 no ssh_log folder')
        return 20
    meta = json.loads((Path(d) / 'meta.json').read_text(encoding='utf-8'))
    if meta.get('request_sha256') != want:
        print('JUDGE 20 request digest differs: %s' % meta.get('request_sha256'))
        return 20
    text = (Path(d) / 'stdout.txt').read_bytes().decode('utf-8', 'replace')
    lines = [l for l in text.splitlines() if l.startswith('CL829_POLL ')]
    if len(lines) != 1 or 'CL829_POLL_END' not in text:
        print('JUDGE 20 no poll line (rc=%s, #%s)' % (meta.get('rc'), meta.get('n')))
        return 20
    r = json.loads(lines[0].split(' ', 1)[1])
    gpu = [l for l in text.splitlines() if l.startswith(('0,', '1,'))]
    summary = ('attempt=%s ' % r.get('attempt')) + ('n=%s %s seed=%s last_step=%s age=%ss driver=%s child=%s child_exit=%s serial_exit=%s prev_complete=%s '
               'next_launched=%s launch_age=%s driver_last=%s gpu=%s') % (
        meta.get('n'), r.get('observed_utc'), r.get('seed'), json.dumps(r.get('last_step')), r.get('step_age_s'),
        r.get('driver_alive'), r.get('child_alive'), json.dumps(r.get('child_exit')), json.dumps(r.get('serial_exit')),
        r.get('prev_seed_complete'), r.get('next_seed_launched'), r.get('child_launch_age_s'),
        json.dumps(r.get('driver_last_line'), ensure_ascii=False), ' | '.join(gpu))
    child_exit = r.get('child_exit')
    if isinstance(child_exit, dict) and child_exit.get('exit_code') == 0:
        print('JUDGE 40 seed finished;', summary)
        return 40
    if child_exit is None and r.get('serial_exit') is None and r.get('driver_alive') is True \
            and r.get('child_launch_present') is False:
        print('JUDGE 60 child not launched yet (driver checking or waiting);', summary)
        return 60
    if child_exit is not None or r.get('serial_exit') is not None or r.get('driver_alive') is not True \
            or r.get('child_alive') is not True:
        print('JUDGE 10 stopped;', summary)
        return 10
    if r.get('step_logs') == 0 and isinstance(r.get('child_launch_age_s'), int) and r['child_launch_age_s'] <= STARTING_S:
        print('JUDGE 61 child starting, no step yet;', summary)
        return 61
    if not isinstance(r.get('step_age_s'), int) or r['step_age_s'] > STALE_S:
        print('JUDGE 30 step log stale or absent;', summary)
        return 30
    print('JUDGE 0 training;', summary)
    return 0


if __name__ == '__main__':
    sys.exit(main())
