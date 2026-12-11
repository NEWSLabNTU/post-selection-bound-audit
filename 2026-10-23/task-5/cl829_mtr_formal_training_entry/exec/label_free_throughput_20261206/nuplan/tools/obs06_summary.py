"""Summarise two saved a0002 observe.sh outputs (OBS lines): progress of the newer one, terminal facts, and a linear
finish estimate from the optimizer-step rate between them (publications inside the interval are included in the rate).

usage: python -B tools/obs06_summary.py OLDER_OUTPUT NEWER_OUTPUT
The end step is 40 x the global step at the first completed epoch (the run's own epoch length).
"""
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path


def obs(path):
    text = Path(path).read_text(encoding='utf-8', errors='replace')
    return json.loads(next(line[4:] for line in text.splitlines() if line.startswith('OBS ')))


def main(old_path, new_path):
    a, b = obs(old_path), obs(new_path)
    ta, tb = (datetime.fromisoformat(x['time']) for x in (a, b))
    sa, sb = a['last_step']['global_step'], b['last_step']['global_step']
    per_epoch = b['completed'][0]['global_step']
    end = 40 * per_epoch
    rate = (tb - ta).total_seconds() / (sb - sa) if sb > sa else None
    print('NEWER time=%s epoch=%s batch_idx=%s global_step=%s completed=%d last_completed_epoch=%s' % (
        b['time'], b['last_step']['epoch'], b['last_step']['batch_idx'], sb, len(b['completed']),
        b['completed'][-1]['epoch'] if b['completed'] else None))
    print('TERMINAL terminal_json=%s runner_live=%s training_live=%s end_record=%s' % (
        b.get('terminal'), b.get('runner_live'), b.get('training_live'), 'end_record' in b))
    print('REPLICAS all_with_two_equal_receipts=%s' % all(
        c['replica_exists'] and len(c['receipts']) == 2 and c['receipts'][0]['sha256'] == c['receipts'][1]['sha256']
        for c in b['completed']))
    if rate:
        eta = tb + timedelta(seconds=rate * (end - sb))
        print('RATE interval_s=%d steps=%d s_per_step=%.3f end_step=%d remaining_steps=%d' % (
            (tb - ta).total_seconds(), sb - sa, rate, end, end - sb))
        print('ETA_LINEAR utc=%s taipei=%s' % (eta.astimezone(timezone.utc).isoformat(timespec='minutes'),
                                               eta.astimezone(timezone(timedelta(hours=8))).isoformat(timespec='minutes')))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
