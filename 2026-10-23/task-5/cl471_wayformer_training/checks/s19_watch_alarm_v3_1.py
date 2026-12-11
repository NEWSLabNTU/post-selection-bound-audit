"""CL565 section 1 C: local, read-only alarm v3.1 over watcher v5.4's log (supersedes checks/s18_watch_alarm_v3.py).  NOT approved, NOT started.

usage: python -B -u checks/s19_watch_alarm_v3_1.py --log raw/watch_v5_4.log --pid-file records/<new name> [--after SEQ] [--poll 5] [--stale 1320]

Every round from the first is replayed, so a re-arm loses nothing: it exits 10 at the first round after SEQ that has an event and prints
"EVENT seq=N names own_seq=S"; re-arm with --after N (v3.1: N and SEQ count ROUND rows in log order; with one
writer the row number equals the seq; S is the round's own seq).  Exit 11: no new round for --stale seconds (two intervals plus two reading timeouts:
2 x (600 + 60) = 1320).  Exit 12: an unreadable round line, or (v3, B8) --after beyond the number of rows of a
non-empty log.  Exit 0 only with --until-idle (drills).

The four gaps of CL522 R3:  (1) loop errors are counted over the whole daemon log;  (2) a stale log and repeated failed readings wake;
(3) replay from --after;  (4) the hold and the repack daemon are watched.
CL508 section 3 item 3:  every interruption or restart;  a second run version of a seed;  daemon gone told apart from three finished seeds.
Kept from v4.1 and the CL522 alarm:  alerts, /home zero / recovered / low at 19 batches, /tmp3 under its line, both first seeds past 1,000 steps.
v3 (CL555 ruling 2; sealed items B1-B11 of records/s18_own_judgment_before_agents.md), judged only on rounds of probe v5.2 (they carry
server_epoch): sums_overdue, freeze_overdue, launch_overdue, first_step_overdue (B1, each once; per run for the first step),
training_stalled (B2), trainers_mismatch on two good readings in a row (B3), seed_finished (B4), third_seed_1000_steps (B5),
daemon_pid_changed (B6), state_stale outside the freeze and launch windows (B10), ecc_uncorrected_grew and gpu_list_changed (B11);
probe_fields_missing when a round without server_epoch follows one with it.  On every round: duplicate_seq (B7; v3.1: at its own
row) and unreadable_again every AGAIN_EVERY failed readings after the second (B9).  D_*: records/s18_deadlines_1.txt.
v3.1 (CL565 section 1 C, sealed W3 of records/s19_own_judgment_before_agents.md; review ids in checks/s19_watch_v5_4.reason.txt), on rounds
of probe v5.3 (server_epoch, ecc_gpu1, restart_pending, third_started, alerted):  restart_overdue (a run waiting for its restart, by
restart_pending or as the newest version of its seed ended interrupted_unused without an alert, longer than D_RESTART; once per run);
third_seed_overdue (third_started still false D_THIRD after the first round showing a finished first seed; once);  no_run_left
(standing: daemon present, prepared, a run in the state, none running, none restart_pending, not all three seeds finished, and the third
seed started or no first seed finished, outside the restart and third-seed windows);  old_probe (the first good round after the rows
present when this process armed lacks server_epoch; judged once per arming);  ecc_uncorrected_grew on either GPU;  state_stale not judged
inside a launch window (freeze, first launch, a restart, the third seed), each window closing at its deadline (D_FREEZE, D_LAUNCH,
D_RESTART, D_THIRD);  freeze_overdue and launch_overdue ask whether prepared or a run was ever seen.  D_RESTART, D_THIRD:
records/s19_deadlines_2.txt.
Not seen: a non-finite loss between two status lines (10 epochs), anything between two rounds that leaves no trace, a different loop
error inside a streak, a stalled transfer or repack before the release, a failing ECC query (recorded, never a wake)."""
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
# v3 deadlines (seconds) and counts, copied by checks/s18_make_watch_v5_3.py from records/s18_deadlines_1.txt
D_SUMS = 3600  # B1: hold gone -> SHA256SUMS_LZF present
D_FREEZE = 3600  # B1: sums -> prepared
D_LAUNCH = 4200  # B1: prepared -> a run in the state
D_FIRST_STEP = 4800  # B1: a run first seen -> its timing_rank0.jsonl exists
D_STALL = 1200  # B2: a running run's timing file unchanged for longer
D_STATE = 1440  # B10: daemon present and its state file unchanged for longer
AGAIN_EVERY = 6  # B9: failed readings after the second
MISMATCH_READINGS = 2  # B3: good readings in a row
THIRD_RUN = re.compile(r'^formal-s20261008-v\d+$')  # B5
# v3.1 deadlines (seconds), copied by checks/s19_make_watch_v5_4.py from records/s19_deadlines_2.txt
D_RESTART = 4200  # W3: a run waiting for its restart -> its next version in the state
D_THIRD = 4800  # W3: first round showing a finished first seed -> third_started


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


def running(d):
    return sorted(r for r, s in d['runs'].items() if s == 'running')


def has_step(d, rid):
    t = d['timing'].get(rid)
    return isinstance(t, dict) and t['mtime'] is not None


def seed_of(rid):
    """(seed, version) of formal-s<seed>-v<version>, or (None, 0)."""
    m = re.match(r'^formal-s(\d+)-v(\d+)$', rid)
    return (m.group(1), int(m.group(2))) if m else (None, 0)


def awaiting(d):
    """v3.1 (W3, ALARM_V3-1): runs waiting for their restart: restart_pending in the state, or the newest version of a seed that ended
    interrupted_unused without an alert (the daemon clears restart_pending before launch(), and a failed INTERRUPTED write leaves none)."""
    newest = {}
    for rid in d['runs']:
        seed, version = seed_of(rid)
        if seed is not None and version > newest.get(seed, (None, 0))[1]:
            newest[seed] = (rid, version)
    found = set(d['restart_pending'])
    for rid, _ in newest.values():
        if d['runs'][rid] == 'interrupted_unused' and rid not in d['alerted']:
            found.update([rid])
    return found


def windows(d, t, now):
    """v3.1 (W3, ALARM_V3-4/-5): open launch windows, in which the daemon may rightly leave its state unsaved for a while (make_frozen,
    a checker, make_config).  Each closes at its own deadline; after that state_stale and no_run_left are judged again."""
    found = []
    if t['sums'] is not None and t['prepared'] is None and now - t['sums'] <= D_FREEZE:
        found.append('freeze')
    if t['prepared'] is not None and not t['seen'] and now - t['prepared'] <= D_LAUNCH:
        found.append('launch')
    for rid in sorted(awaiting(d)):
        if now - t['await'][rid] <= D_RESTART:
            found.append('restart ' + rid)
    if t['first_done'] is not None and not any(THIRD_RUN.match(r) for r in d['runs']) and now - t['first_done'] <= D_THIRD:
        found.append('third')
    return found


def watch3(prev, d, t):
    """v3 (sealed B1-B6, B10, B11) on one good round of probe v5.2: (events that wake each time, standing conditions).
    t carries what earlier rounds showed; a deadline starts at the server_epoch of the first round that showed the stage before it."""
    now, out, cond = d['server_epoch'], set(), set()
    if not d['hold'] and t['hold_gone'] is None:
        t['hold_gone'] = now
    if d['sums'] and t['sums'] is None:
        t['sums'] = now
    if d['prepared'] and t['prepared'] is None:
        t['prepared'] = now
    for rid in d['runs']:
        t['seen'].setdefault(rid, now)
    if t['first_done'] is None and any(seed_of(r)[0] in FIRST for r in d['finished']):
        t['first_done'] = now
    for rid in awaiting(d):
        t['await'].setdefault(rid, now)
    if t['hold_gone'] is not None and not d['sums'] and now - t['hold_gone'] > D_SUMS and 'sums_overdue' not in t['fired']:
        out.add('sums_overdue')
    if t['sums'] is not None and t['prepared'] is None and now - t['sums'] > D_FREEZE and 'freeze_overdue' not in t['fired']:
        out.add('freeze_overdue')
    if t['prepared'] is not None and not t['seen'] and now - t['prepared'] > D_LAUNCH and 'launch_overdue' not in t['fired']:
        out.add('launch_overdue')
    if (t['first_done'] is not None and d['state_readable'] and not d['third_started'] and now - t['first_done'] > D_THIRD
            and 'third_seed_overdue' not in t['fired']):
        out.add('third_seed_overdue')
    t['fired'].update(out)
    for rid in sorted(awaiting(d)):
        if now - t['await'][rid] > D_RESTART and rid not in t['late_restarts']:
            t['late_restarts'].update([rid])
            out.add('restart_overdue')
    for rid in running(d):
        if not has_step(d, rid) and now - t['seen'][rid] > D_FIRST_STEP and rid not in t['late_runs']:
            t['late_runs'].update([rid])
            out.add('first_step_overdue')
    stalled = {rid for rid in running(d) if has_step(d, rid) and now - d['timing'][rid]['mtime'] > D_STALL}
    if stalled - t['stalled']:
        out.add('training_stalled')
    t['stalled'] = stalled
    if set(d['finished']) - {r for r, s in (prev['runs'] if prev else {}).items() if s == 'finished'}:
        out.add('seed_finished')
    if prev and prev['daemon'] and d['daemon'] and sorted(prev['daemon']) != sorted(d['daemon']):
        out.add('daemon_pid_changed')
    for card in ('ecc_gpu0', 'ecc_gpu1'):  # v3.1 (W3, ALARM_V3-11): either GPU
        ecc = d[card]
        if isinstance(ecc, dict):
            if t['ecc'].get(card) is not None and ecc['uncorrected'] > t['ecc'][card]:
                out.add('ecc_uncorrected_grew')
            t['ecc'][card] = ecc['uncorrected']
    if t['gpus'] is not None and d['gpu_list'] != t['gpus']:
        out.add('gpu_list_changed')
    t['gpus'] = d['gpu_list']
    t['mismatch'] = t['mismatch'] + 1 if len(running(d)) != d['trainers'] else 0
    if t['mismatch'] >= MISMATCH_READINGS:
        cond.add('trainers_mismatch')
    if any(THIRD_RUN.match(r) for r in d['first1000']):
        cond.add('third_seed_1000_steps')
    open_windows = windows(d, t, now)
    if d['daemon'] and d['state_mtime'] is not None and not open_windows and now - d['state_mtime'] > D_STATE:
        cond.add('state_stale')
    done = {seed_of(r)[0] for r in d['finished']}
    if (d['daemon'] and d['prepared'] and d['runs'] and not running(d) and not d['restart_pending'] and done != set(SEEDS)
            and (d['third_started'] or not done & set(FIRST)) and not open_windows):  # v3.1 (W3, ALARM_V3-1): no run can start again
        cond.add('no_run_left')
    return out, cond


def replay(rows, armed=None):
    """[(row number, sorted events)] for every round, rows numbered from 1 in log order.  Pure: the same rows always give the same events.
    v3.1 (W3, ALARM_V3-2): a repeated or lower seq (a second writer) raises duplicate_seq at its own row, after every acknowledged row, so
    nothing is lost; with one writer the row number equals the seq.  The v3 events are judged only on rounds that carry server_epoch.
    armed: rows already in the log when the process armed; the first good round after them raises old_probe if it lacks server_epoch
    (W3, ALARM_V3-3).  None (drills) never judges it."""
    prev, held, erroring, failures = None, set(), False, 0
    t = {'hold_gone': None, 'sums': None, 'prepared': None, 'seen': {}, 'fired': set(), 'late_runs': set(), 'stalled': set(),
         'ecc': {}, 'gpus': None, 'mismatch': 0, 'v52': False, 'first_done': None, 'await': {}, 'late_restarts': set()}
    top, judged = None, armed is None
    out = []
    for n, row in enumerate(rows, 1):
        events = set()
        if top is not None and row['seq'] <= top:
            events.add('duplicate_seq')
        top = row['seq'] if top is None else max(top, row['seq'])
        d = row.get('data')
        if d is None:
            failures += 1
            if failures == 2:
                events.add('unreadable_twice')
            elif failures > 2 and (failures - 2) % AGAIN_EVERY == 0:
                events.add('unreadable_again')
        else:
            failures = 0
            events |= changes(prev, d)
            if not judged and n > armed:  # v3.1 (W3, ALARM_V3-3): the first good round after this process armed
                judged = True
                if 'server_epoch' not in d:
                    events.add('old_probe')
            now = standing(d)
            if 'server_epoch' in d:
                t['v52'] = True
                woke, cond = watch3(prev, d, t)
                events |= woke
                now |= cond
            elif t['v52']:
                now.add('probe_fields_missing')
            events |= now - held
            held = now
            more = d['loop_errors'] > (prev['loop_errors'] if prev else 0)
            if more and not erroring:
                events.add('loop_error')
            erroring = more
            prev = d
        out.append((n, sorted(events)))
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
    try:  # v3.1 (W3): the rows already in the log when this process arms; old_probe judges the first good round after them
        base = len(load(a.log))
    except (ValueError, KeyError, TypeError):
        base = 0  # the loop below reports the bad round
    with open(a.pid_file, 'x', encoding='utf-8') as f:
        f.write('STARTED %s\nWINPID %d\nLOG %s\nAFTER %d\nROWS_AT_ARMING %d\n' % (stamp(), os.getpid(), a.log, a.after, base))
    print('%s ARMED pid=%d after=%d rows=%d' % (stamp(), os.getpid(), a.after, base), flush=True)
    armed = time.time()
    while True:
        try:
            rows = load(a.log)
            result = replay(rows, base)
        except (ValueError, KeyError, TypeError) as exc:
            print('%s EVENT seq=%d bad_round %r' % (stamp(), a.after, exc), flush=True)
            return 12
        if rows and a.after > result[-1][0]:  # v3, B8: never accept an --after that silently skips everything
            print('%s EVENT seq=%d after_beyond_log newest=%d' % (stamp(), a.after, result[-1][0]), flush=True)
            return 12
        for seq, events in result:
            if seq > a.after and events:
                print('%s EVENT seq=%d %s own_seq=%d' % (stamp(), seq, ','.join(events), rows[seq - 1]['seq']), flush=True)
                return 10
        if a.until_idle:
            print('%s NO_EVENT rounds=%d' % (stamp(), len(rows)), flush=True)
            return 0
        newest = max(rows[-1]['epoch'] if rows else 0, armed)
        if time.time() - newest >= a.stale:
            print('%s EVENT seq=%d stale_log own_seq=%s' % (stamp(), len(rows), rows[-1]['seq'] if rows else 'none'), flush=True)
            return 11
        time.sleep(a.poll)


if __name__ == '__main__':
    raise SystemExit(main())
