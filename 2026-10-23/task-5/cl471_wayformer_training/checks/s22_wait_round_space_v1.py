"""Local, read-only waiter (reason, written before it is run: REPORT_CL471_CL591_LAUNCH_01_20261123.md section 4 promises to read the free
space of / in the next rounds; alarm v3.1 does not watch / at all, so without this nothing would wake the session for that).
Exits 0 when raw/watch_v5_4.log has a ROUND with seq >= --seq, printing seq, time, root/home/tmp3 free bytes and trainer counts of every
good round.  Exits 2 after --limit seconds.  Reads only the local log; sends nothing; writes nothing.

usage: python -B -u checks/s22_wait_round_space_v1.py --log raw/watch_v5_4.log --seq N [--poll 30] [--limit 3600]"""
import argparse
import datetime
import json
import pathlib
import sys
import time


def rows(path):
    p = pathlib.Path(path)
    if not p.exists():
        return []
    text = p.read_text(encoding='utf-8')
    return [json.loads(line[6:]) for line in text[:text.rfind('\n') + 1].splitlines() if line.startswith('ROUND ')]


def stamp():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--log', required=True)
    ap.add_argument('--seq', type=int, required=True)
    ap.add_argument('--poll', type=float, default=30.0)
    ap.add_argument('--limit', type=float, default=3600.0)
    a = ap.parse_args()
    start = time.time()
    print('%s WAITING for seq >= %d' % (stamp(), a.seq), flush=True)
    while True:
        rs = rows(a.log)
        if rs and rs[-1]['seq'] >= a.seq or time.time() - start >= a.limit:
            for r in rs:
                d = r.get('data')
                if isinstance(d, dict):
                    print('SPACE seq=%d at=%s root=%d home=%d tmp3=%d trainers=%s trainer_processes=%s' % (
                        r['seq'], r['at'], d['root_avail'], d['home_avail'], d['tmp3_avail'], d.get('trainers'), d.get('trainer_processes')))
                else:
                    print('SPACE seq=%d at=%s error' % (r['seq'], r['at']))
            done = bool(rs) and rs[-1]['seq'] >= a.seq
            print('%s %s' % (stamp(), 'REACHED' if done else 'LIMIT'), flush=True)
            return 0 if done else 2
        time.sleep(a.poll)


if __name__ == '__main__':
    sys.exit(main())
