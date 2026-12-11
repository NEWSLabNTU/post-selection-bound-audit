# CL992-S3 phase B throttle readers (acceptance 7ff9cd05 ruling S1).  Standard library only; runs on 142 with
# /usr/bin/python3 -I -S -B, and on the PC against stand-ins (every path is an argument).
#
# mtr      MTR nuPlan seed 20261006.  Reads timing_rank0.jsonl (bound inode checked when --expect-ino is given),
#          RUN_LINEAGE.jsonl, tests run_end_record.json, reads /proc/<pid>/cmdline.  Opens nothing else.
#          Measure: median step interval over a trailing window, interval = end_s(b+1) - end_s(b) for consecutive
#          batch_idx within one epoch (epoch crossings left out); it includes the data-supply wait.  Also printed:
#          medians of batch_s, before_batch_s and their sum.  active = process alive and no run_end_record.json.
# cl807    CL807 seed 07 (and seed 08).  Lists the top level of the CL807 directory (name filter below) and reports
#          folders whose name names seed 07/08; with --attempt it reads that attempt's launch.json and the CL807_SHARE
#          lines of its stdout.txt, and counts window pairs (<id>.json with <id>.npz, HEADER/INDEX excluded) per share
#          folder by name and modification time, without opening a window file.
# cl807-s06  seed 06 pace per share kind (method, version) from the CL807_SHARE lines of the two seed-06 stdout files
#          (resumed shares left out) and window-pair modification times under production_s20261006_r1/data_production.
# decide   the action the rules require for one resource reading (same function as s3checks_r2.py decide).
#
# r3 (copy of s3_throttle.py d5f23585...; supplement 02 3b9f17f6 and the owner's ruling of 2026-12-06 19:40):
# gate     CL807 CPU-gate shard processes of seed 07/08 on this host (supplement 02 section 1): /proc/<pid>/cmdline of
#          every process; a process counts when its interpreter is python and one argument equals a marker (default
#          cpu-shard, the operation the CL807 07/08 dispatch section 3 names) or ends with '=' + marker.  The single-
#          process fallback gate (operation cpu) does not count (supplement 02 section 1 item 3).
# mtr-clean-hour  the MTR baseline of supplement 02 section 2: the latest complete hour before now in which no CL807
#          CPU-gate shard ran, from the shard start/end times read off the CL807 receipts (server wall clock); the
#          timing file's end_s is the host's monotonic clock, so wall times are mapped by now_wall - now_mono read in
#          this process.  Flags use_b0 when that hour does not lie after the end of the seed-07 gate (then B0 as the
#          CL807 07 launch receipt records it); refuses while a shard runs.  Prints the six complete hours before it.
# cl807 seed folders: the default pattern names the production roots production_s20261007_r1 / production_s20261008_r1
#          only, so the gate, shard-test and prep roots (s07_gates_r1, s07_shard_test_r1, s07_production_prep_r1, ...)
#          do not make CL807 production active.
#
# Name rule: names containing truth/sealed/confirmation/judgement (or 真值/封存) are never opened or printed; folders
# ending in lower-case _s or with a digit followed by lower-case s are not entered.  Owner, 2026-12-06 19:40: the rule
# covers lower-case _s only; CL807 share folders ending in _R or _S on 142 are listed by name and modification time,
# and their .json/.npz window files are not opened (acceptance S1).  --folder-case sensitive is the default in r3.
import argparse, json, os, re, statistics, sys, time
from datetime import datetime

BAD = re.compile(r'(?i)(truth|sealed|confirmation|judgement)|真值|封存')


def baddir_re(case):
    return re.compile(r'(_s$|\ds)') if case == 'sensitive' else re.compile(r'(?i)(_s$|\ds)')


def stamp(t):
    return datetime.fromtimestamp(t).astimezone().isoformat(timespec='seconds')


def jsonl(path):
    rows, bad = [], 0
    with open(path, encoding='utf-8', errors='replace') as f:
        for s in f:
            try:
                rows.append(json.loads(s))
            except json.JSONDecodeError:
                bad += 1
    return rows, bad


def mtr_window(rows, hours, end_offset_s=0.0):
    """Trailing window [hi - hours*3600, hi], hi = last end_s - end_offset_s.  Returns the measurement dict."""
    iv = []
    for a, b in zip(rows, rows[1:]):
        if a['epoch'] == b['epoch'] and b['batch_idx'] == a['batch_idx'] + 1:
            iv.append((b['end_s'], b['end_s'] - a['end_s'], b['batch_s'], b.get('before_batch_s', 0.0)))
    hi = rows[-1]['end_s'] - end_offset_s
    lo = hi - hours * 3600.0
    w = [x for x in iv if lo < x[0] <= hi]
    out = dict(lo_end_s=lo, hi_end_s=hi, hours=hours, intervals=len(w))
    if w:
        out.update(median_interval_s=statistics.median(x[1] for x in w), median_batch_s=statistics.median(x[2] for x in w),
                   median_before_batch_s=statistics.median(x[3] for x in w),
                   median_batch_plus_before_s=statistics.median(x[2] + x[3] for x in w),
                   complete=(rows[0]['end_s'] <= lo))
    return out


def mtr_reading(timing, end_record, lineage=None, pid=None, cmd_contains=(), alive_override=None, expect_ino=None,
                expect_dev=None, hours=1.0, end_offset_s=0.0):
    st = os.stat(timing)
    res = dict(kind='mtr', observed_at=stamp(time.time()), timing=timing, dev=st.st_dev, ino=st.st_ino, size=st.st_size,
               timing_mtime=stamp(st.st_mtime), timing_age_s=round(time.time() - st.st_mtime, 1))
    if expect_ino is not None and (st.st_ino != expect_ino or (expect_dev is not None and st.st_dev != expect_dev)):
        res.update(status='STOP', reason='bound timing inode differs: %s/%s' % (st.st_dev, st.st_ino))
        return res
    rows, bad = jsonl(timing)
    res.update(rows=len(rows), partial_rows=bad, last_row=rows[-1] if rows else None)
    res['run_end_record_exists'] = os.path.isfile(end_record)
    alive = None
    if pid:
        try:
            cmd = [v.decode() for v in open('/proc/%d/cmdline' % pid, 'rb').read().split(b'\0') if v]
            alive = bool(cmd_contains) and all(any(c in x for x in cmd) for c in cmd_contains)
            res['process_cmdline'] = cmd
        except FileNotFoundError:
            alive = False
    elif alive_override is not None:
        alive = alive_override == 'yes'
    res['process_alive'] = alive
    res['active'] = bool(alive) and not res['run_end_record_exists']
    if lineage and os.path.isfile(lineage):
        lin, _ = jsonl(lineage)
        res['lineage_checkpoint_complete'] = sum(1 for r in lin if r.get('kind') == 'checkpoint_complete')
        res['lineage_kinds'] = sorted({str(r.get('kind')) for r in lin})
    res['window'] = mtr_window(rows, hours, end_offset_s) if rows else None
    res['status'] = 'OK'
    return res


def cmd_mtr(a):
    res = mtr_reading(a.timing, a.end_record, a.lineage, a.pid, a.cmd_contains, a.alive_override, a.expect_ino, a.expect_dev,
                      a.hours, a.end_offset_s)
    print('S3_THROTTLE', json.dumps(res, sort_keys=True))
    return 3 if res['status'] == 'STOP' else 0


def list_dir(d, baddir):
    out, hidden = [], 0
    for e in sorted(os.scandir(d), key=lambda e: e.name):
        isdir = e.is_dir(follow_symlinks=False)
        if BAD.search(e.name) or (isdir and baddir.search(e.name)):
            hidden += 1
            continue
        out.append(e)
    return out, hidden


def window_pairs(share_dir):
    """Window pairs <id>.json + <id>.npz, by name; returns {id: mtime of the .json}; nothing is opened."""
    names = set(os.listdir(share_dir))
    pairs = {}
    for n in names:
        if n.endswith('.json') and n not in ('HEADER.json', 'INDEX.json') and not BAD.search(n):
            stem = n[:-5]
            if stem + '.npz' in names:
                pairs[stem] = os.stat(os.path.join(share_dir, n)).st_mtime
    return pairs


def share_events(path):
    out = []
    if not os.path.isfile(path):
        return out
    with open(path, encoding='utf-8', errors='replace') as f:
        for s in f:
            if s.startswith('CL807_SHARE '):
                try:
                    out.append(json.loads(s.split(' ', 1)[1]))
                except json.JSONDecodeError:
                    pass
    return out


def per_hour(mtimes, now, hours=1.0):
    """Commits in the trailing window ending at now."""
    lo = now - hours * 3600.0
    return sum(1 for t in mtimes if lo < t <= now)


PRODUCTION_PATTERN = r'^production_s2026100[78]_r\d+$'


def cl807_gate_reading(proc='/proc', markers=('cpu-shard',)):
    """Supplement 02 section 1: CL807 CPU-gate shard processes on this host.  Reads /proc/<pid>/cmdline only."""
    found = []
    for e in os.scandir(proc):
        if not e.name.isdigit():
            continue
        try:
            with open(os.path.join(e.path, 'cmdline'), 'rb') as f:
                raw = f.read()
        except OSError:  # the process ended during the scan, or its cmdline is not readable
            continue
        argv = [v.decode('utf-8', 'replace') for v in raw.split(b'\0') if v]
        if not argv or not os.path.basename(argv[0]).startswith('python'):
            continue
        if any(a == m or a.endswith('=' + m) for a in argv[1:] for m in markers):
            found.append(dict(pid=int(e.name), argv=[a[:200] for a in argv[:16]]))
    found.sort(key=lambda x: x['pid'])
    return dict(kind='cl807_gate', observed_at=stamp(time.time()), markers=list(markers), shards=found, running=bool(found))


def cmd_gate(a):
    res = cl807_gate_reading(a.proc, tuple(a.marker))
    print('S3_THROTTLE', json.dumps(res, sort_keys=True))
    return 0


def wall_s(x):
    """Server wall-clock time: epoch seconds, or ISO 8601 with an explicit offset (a time without offset is refused)."""
    try:
        return float(x)
    except ValueError:
        d = datetime.fromisoformat(x)
        if d.tzinfo is None:
            raise ValueError('time without offset: %r' % x)
        return d.timestamp()


def mtr_clean_hour(rows, busy, s07_end, now_wall, now_mono, prior=6):
    """Supplement 02 section 2.  busy: [(start_wall, end_wall or None)] of CL807 CPU-gate shard processes.  The latest
    complete hour (hi - 3600, hi] with hi <= the last end_s that overlaps no busy interval; candidates for hi are the
    last end_s and each busy start.  use_b0: that hour does not lie after the end of the seed-07 gate (s07_end)."""
    off = now_wall - now_mono
    last, first = rows[-1]['end_s'], rows[0]['end_s']
    res = dict(now_wall=stamp(now_wall), now_mono=now_mono, wall_minus_mono=off, last_end_s=last,
               busy=[dict(start=stamp(s), end=stamp(e) if e is not None else None) for s, e in busy])
    if any(e is None for _, e in busy):
        res.update(status='GATE_RUNNING')
        return res
    bm = [(s - off, e - off) for s, e in busy]
    cands = sorted({last} | {s for s, _ in bm if s <= last}, reverse=True)
    hi = next((h for h in cands if h - 3600.0 >= first and not any(s < h and e > h - 3600.0 for s, e in bm)), None)
    if hi is None:
        res.update(status='NO_CLEAN_HOUR')
        return res
    res.update(status='OK', hour_end_s=hi, hour_start_wall=stamp(hi - 3600.0 + off), hour_end_wall=stamp(hi + off),
               window=mtr_window(rows, 1.0, last - hi),
               prior_hours=[mtr_window(rows, 1.0, last - hi + 3600.0 * k) for k in range(1, prior + 1)],
               s07_gate_end=stamp(s07_end) if s07_end is not None else None,
               use_b0=bool(s07_end is not None and hi - 3600.0 + off < s07_end))
    return res


def cmd_mtr_clean_hour(a):
    st = os.stat(a.timing)
    if a.expect_ino is not None and st.st_ino != a.expect_ino:
        print('S3_THROTTLE', json.dumps(dict(status='STOP', reason='bound timing inode differs: %s' % st.st_ino)))
        return 3
    rows, bad = jsonl(a.timing)
    busy = []
    for b in a.busy:
        s, e = b.split('/')
        busy.append((wall_s(s), None if e == 'running' else wall_s(e)))
    now_wall = time.time() if a.now_wall is None else wall_s(a.now_wall)
    now_mono = time.monotonic() if a.now_mono is None else a.now_mono
    res = mtr_clean_hour(rows, busy, wall_s(a.s07_gate_end) if a.s07_gate_end else None, now_wall, now_mono, a.prior)
    res.update(timing=a.timing, ino=st.st_ino, rows=len(rows), partial_rows=bad)
    print('S3_THROTTLE', json.dumps(res, sort_keys=True))
    return 0 if res['status'] == 'OK' else 3


def cl807_reading(base, seed_pattern=PRODUCTION_PATTERN, attempt=None, data=None, now=None, hours=1.0, alive_override=None, folder_case='sensitive'):
    baddir = baddir_re(folder_case)
    ents, hidden = list_dir(base, baddir)
    seeds = [e.name for e in ents if e.is_dir(follow_symlinks=False) and re.search(seed_pattern, e.name)]
    res = dict(kind='cl807', observed_at=stamp(time.time()), base=base, folders=[e.name for e in ents], hidden=hidden,
               seed_folders=seeds, active=False)
    if attempt:
        launch = os.path.join(attempt, 'launch.json')
        res['launch'] = json.load(open(launch, encoding='utf-8')) if os.path.isfile(launch) else None
        res['share_events'] = share_events(os.path.join(attempt, 'stdout.txt'))
        shares = {}
        if data and os.path.isdir(data):
            ents2, hidden2 = list_dir(data, baddir)
            res['share_folders_hidden'] = hidden2
            now = now if now is not None else time.time()
            for e in ents2:
                if e.is_dir(follow_symlinks=False):
                    p = window_pairs(e.path)
                    shares[e.name] = dict(windows=len(p), last_commit=stamp(max(p.values())) if p else None,
                                          last_commit_t=max(p.values()) if p else None, trailing_hour=per_hour(p.values(), now, hours))
        res['shares'] = shares
        res['active'] = bool(alive_override == 'yes') if alive_override else bool(res['launch'])
    return res


def cmd_cl807(a):
    res = cl807_reading(a.base, a.seed_pattern, a.attempt, a.data, a.now, a.hours, a.alive_override, a.folder_case)
    print('S3_THROTTLE', json.dumps(res, sort_keys=True, default=str))
    return 0


def cmd_cl807_s06(a):
    """Seed-06 pace per share kind (method, version): rows/s from non-resumed CL807_SHARE lines, and windows/hour
    within each share from window-pair modification times (first to last commit)."""
    baddir = baddir_re(a.folder_case)
    events = []
    for p in a.stdout:
        events += share_events(p)
    kinds = {}
    for e in events:
        if e.get('seconds', 0) <= 0 or e.get('resumed_windows', 0):
            continue
        name = e['share']
        key = '%s|%s' % (name.split('_a')[0], name.rsplit('_', 1)[1])
        q = kinds.setdefault(key, dict(rows=0, seconds=0.0, shares=[]))
        q['rows'] += e['rows']; q['seconds'] += e['seconds']; q['shares'].append(name)
    for q in kinds.values():
        q['rows_per_s'] = q['rows'] / q['seconds'] if q['seconds'] else None
    windows = {}
    hidden = None
    if a.data and os.path.isdir(a.data):
        ents, hidden = list_dir(a.data, baddir)
        for e in ents:
            if e.is_dir(follow_symlinks=False):
                ts = sorted(window_pairs(e.path).values())
                span = ts[-1] - ts[0] if len(ts) > 1 else 0.0
                windows[e.name] = dict(windows=len(ts), span_s=span, windows_per_hour=(len(ts) - 1) / span * 3600.0 if span else None)
    res = dict(kind='cl807_s06', observed_at=stamp(time.time()), share_kinds=kinds, share_windows=windows, share_folders_hidden=hidden,
               events=len(events))
    print('S3_THROTTLE', json.dumps(res, sort_keys=True))
    return 0


def decide(row, lines):
    """Action the rules require for one resource reading (acceptance S1, LINES_RESERVE line 37, dispatch section 4).
    Order: disk line or memory reserve -> PAUSE; an active object without a baseline -> STOP_NO_BASELINE (MTR) or
    HOLD_CL807_BASELINE (CL807: start nothing new, let running roots finish, measure); a median interval above 1.10 x
    baseline or a commit rate below 0.90 x baseline -> REDUCE; otherwise CONTINUE."""
    if row['tmp3_avail'] < lines['tmp3_line'] or row['mem_avail'] < lines['mem_reserve']:
        return 'PAUSE'
    m, c = row.get('mtr') or {}, row.get('cl807') or {}
    if m.get('active') and not m.get('baseline'):
        return 'STOP_NO_BASELINE'
    if c.get('active') and not c.get('baseline'):
        return 'HOLD_CL807_BASELINE'
    if m.get('active') and m.get('median') is not None and m['median'] > 1.10 * m['baseline']:
        return 'REDUCE'
    if c.get('active') and c.get('rate') is not None and c['rate'] < 0.90 * c['baseline']:
        return 'REDUCE'
    return 'CONTINUE'


def cmd_decide(a):
    row = json.loads(a.row)
    lines = json.load(open(a.lines, encoding='utf-8'))
    act = decide(row, lines)
    print('S3_DECIDE', act, json.dumps(row, sort_keys=True))
    return 0


def main():
    ap = argparse.ArgumentParser()
    s = ap.add_subparsers(dest='cmd', required=True)
    q = s.add_parser('mtr')
    q.add_argument('--timing', required=True); q.add_argument('--lineage'); q.add_argument('--end-record', required=True)
    q.add_argument('--pid', type=int); q.add_argument('--cmd-contains', nargs='*', default=[]); q.add_argument('--alive-override', choices=['yes', 'no'])
    q.add_argument('--expect-ino', type=int); q.add_argument('--expect-dev', type=int)
    q.add_argument('--hours', type=float, default=1.0); q.add_argument('--end-offset-s', type=float, default=0.0)
    q = s.add_parser('cl807')
    q.add_argument('--base', required=True); q.add_argument('--seed-pattern', default=PRODUCTION_PATTERN)
    q.add_argument('--attempt'); q.add_argument('--data'); q.add_argument('--now', type=float); q.add_argument('--hours', type=float, default=1.0)
    q.add_argument('--alive-override', choices=['yes', 'no']); q.add_argument('--folder-case', choices=['insensitive', 'sensitive'], default='sensitive')
    q = s.add_parser('cl807-s06')
    q.add_argument('--stdout', nargs='+', required=True); q.add_argument('--data')
    q.add_argument('--folder-case', choices=['insensitive', 'sensitive'], default='sensitive')
    q = s.add_parser('decide')
    q.add_argument('--row', required=True); q.add_argument('--lines', required=True)
    q = s.add_parser('gate')
    q.add_argument('--proc', default='/proc'); q.add_argument('--marker', nargs='+', default=['cpu-shard'])
    q = s.add_parser('mtr-clean-hour')
    q.add_argument('--timing', required=True); q.add_argument('--expect-ino', type=int)
    q.add_argument('--busy', nargs='*', default=[], help='START/END per CL807 CPU-gate shard, server wall clock (epoch or ISO with offset); END may be running')
    q.add_argument('--s07-gate-end', help='end of the last seed-07 gate shard, server wall clock')
    q.add_argument('--now-wall'); q.add_argument('--now-mono', type=float); q.add_argument('--prior', type=int, default=6)
    a = ap.parse_args()
    return {'mtr': cmd_mtr, 'cl807': cmd_cl807, 'cl807-s06': cmd_cl807_s06, 'decide': cmd_decide, 'gate': cmd_gate,
            'mtr-clean-hour': cmd_mtr_clean_hour}[a.cmd](a)


if __name__ == '__main__':
    sys.exit(main())
