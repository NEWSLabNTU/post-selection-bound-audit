"""CL528 package: local, read-only alarm over watcher v5.1's log (supersedes s09_log_alarm_v1.py once v3.2 runs).  NOT approved, NOT started.

usage: python -B -u checks/s13_watch_alarm_v2_1.py --log raw/watch_v5.log --pid-file records/<new name> [--after SEQ] [--poll 5] [--stale 1320]

Every round from the first is replayed, so a re-arm loses nothing: it exits 10 at the first round after SEQ that has an event and prints
"EVENT seq=N names"; re-arm with --after N.  Exit 11: no new round for --stale seconds (two intervals plus two reading timeouts:
2 x (600 + 60) = 1320).  Exit 12: an unreadable round line.  Exit 0 only with --until-idle (drills).

The four gaps of CL522 R3:  (1) loop errors are counted over the whole daemon log;  (2) a stale log and repeated failed readings wake;
(3) replay from --after;  (4) the hold and the repack daemon are watched.
CL508 section 3 item 3:  every interruption or restart;  a second run version of a seed;  daemon gone told apart from three finished seeds.
Kept from v4.1 and the CL522 alarm:  alerts, /home zero / recovered / low at 19 batches, /tmp3 under its line, both first seeds past 1,000 steps.
Not seen: a hung training (no new steps), a non-finite loss between two status lines (10 epochs), anything between two rounds that leaves no trace."""
import argparse
import datetime
import json
import os
import pathlib
import re
import time

HOME_LINE = 82000000000
TMP3_BASE, TMP3_PER_BATCH = 278849018880, 73000000000
FIRST = ('20261006', '20261007')
SEEDS = FIRST + ('20261008',)


def batches(products):
    found = [re.search(r'batch-(\d{4})', p) for p in products]
    return [m.group(1) for m in found if m]


def finished_all(d):
    done = set()
    for rid, state in d['runs'].items():
        m = re.match(r'^formal-s(\d+)-v\d+$', rid)
        if m and state == 'finished':
            done.add(m.group(1))
    return d['exit_line'] and done == set(SEEDS) and not d['daemon']


def standing(d):
    """Conditions that wake once when they turn true."""
    ok = len(d['ok'])
    out = set()
    if finished_all(d):
        out.add('all_three_finished')
    elif not d['daemon']:
        out.add('daemon_gone')
    if len(d['daemon']) > 1 or d['other_daemons']:
        out.add('other_or_second_daemon')
    if not d['state_readable']:
        out.add('state_unreadable')
    if d['blocked']:
        out.add('blocked')
    if d['home_avail'] == 0:
        out.add('home_zero')
    if ok >= 19 and d['home_avail'] < HOME_LINE:
        out.add('ok19_while_home_low')
    if d['tmp3_avail'] < TMP3_BASE + max(20 - ok, 0) * TMP3_PER_BATCH:
        out.add('tmp3_low')
    if d['failed']:
        out.add('repack_failed')
    if d['repack'] != 1 and not d['sums']:
        out.add('repack_daemon_not_one')
    for key in ('ok', 'verified'):
        b = batches(d[key])
        if len(b) != len(set(b)):
            out.add('duplicate_batch')
    if len(set(batches(d['ok']))) == 20:
        out.add('twenty_batches_repacked')
    if len({m.group(1) for m in (re.match(r'^formal-s(\d+)-v', r) for r in d['first1000']) if m} & set(FIRST)) == 2:
        out.add('both_first_seeds_1000_steps')
    return out


def changes(prev, d):
    """Events that wake each time.  prev is the last good reading, or None for the first."""
    out = set()
    grew = lambda key: bool(set(d[key]) - set(prev[key] if prev else ()))
    if grew('alerts') or d['alert_lines'] > (prev['alert_lines'] if prev else 0):
        out.add('alert')
    if grew('interrupted'):
        out.add('interruption')
    new = set(d['runs']) - set(prev['runs'] if prev else ())
    if new:
        out.add('run_started')
    if any(not r.endswith('-v1') for r in new):
        out.add('second_run_version')
    if d['status_lines'] > (prev['status_lines'] if prev else 0):
        out.add('status_line')
    if d['nonfinite'] > (prev['nonfinite'] if prev else 0):
        out.add('loss_not_finite')
    if d['sums'] and not (prev and prev['sums']):
        out.add('sums_written')
    if d['prepared'] and not (prev and prev['prepared']):
        out.add('frozen')
    if not d['hold'] and not d['sums'] and (prev is None or prev['hold']):
        out.add('hold_absent')
    if prev:
        if d['identity'] != prev['identity']:
            out.add('tmp3_identity_changed')
        if prev['home_avail'] < HOME_LINE <= d['home_avail']:
            out.add('home_recovered')
        if d['loop_errors'] < prev['loop_errors'] or (prev['log_present'] and not d['log_present']):
            out.add('daemon_log_shrank')
    return out


def replay(rows):
    """[(seq, sorted events)] for every round.  Pure: the same rows always give the same events."""
    prev, held, erroring, failures = None, set(), False, 0
    out = []
    for row in rows:
        events = set()
        d = row.get('data')
        if d is None:
            failures += 1
            if failures == 2:
                events.add('unreadable_twice')
        else:
            failures = 0
            events |= changes(prev, d)
            now = standing(d)
            events |= now - held
            held = now
            more = d['loop_errors'] > (prev['loop_errors'] if prev else 0)
            if more and not erroring:
                events.add('loop_error')
            erroring = more
            prev = d
        out.append((row['seq'], sorted(events)))
    return out


def load(path):
    p = pathlib.Path(path)
    if not p.exists():
        return []
    text = p.read_text(encoding='utf-8')
    rows = []
    for line in text[:text.rfind('\n') + 1].splitlines():
        if line.startswith('ROUND '):
            row = json.loads(line[6:])
            row['seq'], row['epoch']
            rows.append(row)
    return rows


def stamp():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--log', required=True)
    ap.add_argument('--pid-file', required=True)
    ap.add_argument('--after', type=int, default=0)
    ap.add_argument('--poll', type=float, default=5.0)
    ap.add_argument('--stale', type=float, default=1320.0)
    ap.add_argument('--until-idle', action='store_true')
    a = ap.parse_args(argv)
    with open(a.pid_file, 'x', encoding='utf-8') as f:
        f.write('STARTED %s\nWINPID %d\nLOG %s\nAFTER %d\n' % (stamp(), os.getpid(), a.log, a.after))
    print('%s ARMED pid=%d after=%d' % (stamp(), os.getpid(), a.after), flush=True)
    armed = time.time()
    while True:
        try:
            rows = load(a.log)
            result = replay(rows)
        except (ValueError, KeyError, TypeError) as exc:
            print('%s EVENT seq=%d bad_round %r' % (stamp(), a.after, exc), flush=True)
            return 12
        for seq, events in result:
            if seq > a.after and events:
                print('%s EVENT seq=%d %s' % (stamp(), seq, ','.join(events)), flush=True)
                return 10
        if a.until_idle:
            print('%s NO_EVENT rounds=%d' % (stamp(), len(rows)), flush=True)
            return 0
        newest = max(rows[-1]['epoch'] if rows else 0, armed)
        if time.time() - newest >= a.stale:
            print('%s EVENT seq=%d stale_log' % (stamp(), rows[-1]['seq'] if rows else 0), flush=True)
            return 11
        time.sleep(a.poll)


if __name__ == '__main__':
    raise SystemExit(main())
