"""Judge one saved poll (night watch), r2 (2026-12-07 13:5x): adds code 60 for a driver that is alive and still waiting
for GPU memory before launching the seed-06 child (the r1 judge reported that state as stopped). Otherwise equal to judge_poll.py.

usage: python -I -S -B judge_poll.py SSH_LOG_DIR_OR_EMPTY POLL_SCRIPT
  SSH_LOG_DIR_OR_EMPTY: the N_10.4.42.241 folder named by the wrapper's [ssh_log] #N line ('' if none)
exit codes:
  0  seed 06 training: driver and child alive, no exit record, step log fresh
  10 seed 06 stopped (child exit record, serial exit record, or driver/child gone) -> resume procedure
  20 no usable poll output (connection failure, wrapper refusal, wrong request digest)
  30 alive but the step log is older than STALE_S (possible hang; reading only)
  40 seed 06 finished with exit code 0 (07 follows in the same driver) -> stop polling
  60 driver alive, no exit record, seed-06 child not launched yet (waiting for GPU memory) -> keep polling
"""
import hashlib
import json
import sys
from pathlib import Path

STALE_S = 5400   # longer than one full epoch (about 50 to 53 min per epoch in a0012 so far) plus margin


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
    summary = 'n=%s %s last_step=%s age=%ss driver=%s child=%s child_exit=%s serial_exit=%s s07=%s gpu=%s' % (
        meta.get('n'), r.get('observed_utc'), json.dumps(r.get('last_step')), r.get('step_age_s'), r.get('driver_alive'),
        r.get('child06_alive'), json.dumps(r.get('child06_exit')), json.dumps(r.get('serial_exit')), r.get('s07_launched'),
        ' | '.join(gpu))
    child_exit = r.get('child06_exit')
    if isinstance(child_exit, dict) and child_exit.get('exit_code') == 0:
        print('JUDGE 40 seed 06 finished;', summary)
        return 40
    if child_exit is None and r.get('serial_exit') is None and r.get('driver_alive') is True \
            and r.get('child06_launch_present') is False:
        print('JUDGE 60 waiting for GPU memory;', summary)
        return 60
    if child_exit is not None or r.get('serial_exit') is not None or r.get('driver_alive') is not True \
            or r.get('child06_alive') is not True:
        print('JUDGE 10 seed 06 stopped;', summary)
        return 10
    if not isinstance(r.get('step_age_s'), int) or r['step_age_s'] > STALE_S:
        print('JUDGE 30 step log stale;', summary)
        return 30
    print('JUDGE 0 training;', summary)
    return 0


if __name__ == '__main__':
    sys.exit(main())
