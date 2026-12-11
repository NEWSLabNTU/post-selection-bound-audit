# CL992-S3 phase B throttle readers (acceptance 7ff9cd05 ruling S1).  Standard library only; runs on 142 with
# /usr/bin/python3 -I -S -B, and on the PC against stand-ins (every path is an argument).
#
# mtr      MTR nuPlan seed 20261006.  Reads timing_rank0.jsonl (bound inode checked when --expect-ino is given),
#          RUN_LINEAGE.jsonl, tests run_end_record.json, reads /proc/<pid>/cmdline.  Opens nothing else.
#          Measure: median step interval over a trailing window, interval = end_s(b+1) - end_s(b) for consecutive
#          batch_idx within one epoch (epoch crossings left out); it includes the data-supply wait.  Also printed:
#          medians of batch_s, before_batch_s and their sum.  active = process alive and no run_end_record.json.
# cl807    (r3 text; r4 replaces this reader, see the r4 notes below) CL807 seed 07 (and seed 08).  Lists the top level of the CL807 directory (name filter below) and reports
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
#
# r4 (copy of s3_throttle_r3.py 9f7f515c...; reviewer records 8ec47730 (prep 02 review) and 854bb367 (prep 03 review)):
# cl807    replaced by cl807_state.  F1: a seed folder counts as producing only when one of its share folders under
#          <seed folder>/data_production holds a committed window pair (<id>.json with <id>.npz, by name).  F2: a seed's
#          production has ended when an exit record (default exit.txt, manifest/EXECUTION_COMPLETED.json) exists under
#          its attempt directory and is not older than that seed's latest commit (a later commit, e.g. a resumed
#          attempt, makes the seed producing again); only modification times are read.  F5: the rate of the current
#          share (latest commit among producing seeds) is (k - 1) / (last - first) * 3600 over its k commits in the
#          trailing hour, i.e. its pace over the part of the hour in which it has been committing, the form of the
#          seed-06 baseline; fewer than min_commits commits -> rate None (not compared).  The attempt of a seed comes
#          from its baseline file (<baseline dir>/<seed folder>.json) or from --attempt SEED=DIR.
# cl807-s06  adds windows per hour per share kind, pooled over the non-resumed shares: sum(k - 1) / sum(span) * 3600.
# cl807-s06-spacing  seed-06 commit spacing, for the choice of min_commits (plan r4 row F5): per kind, the fraction of
#          k-commit windows whose rate is below 0.90 of the kind's pooled pace; the rate a reading would see tau s after
#          a share's first commit; and trailing-hour readings every 600 s along each share.  Names and times only.
# gate_window  4.2 (prep 03 review section 4.2): from the first gate scan that finds a CL807 CPU-gate shard to hold_s
#          after the first scan that finds none, a reading records the MTR comparison and does not act on it.
# decide_r4  decide() (unchanged) applied to the row with the MTR median removed when the row is exempt.
#
# r4a (copy of s3_throttle_r4.py 6c276580..., which stays as delivered; reviewer record 033e4d7f (prep 04 review 02)
# on the owner's ruling of 2026-12-06 (records\OWNER_MESSAGE_2026-12-06_CL807_RATE_RECORD_ONLY.txt, 466e9caa...)):
# record_cl807_only  during phase B the CL807 commit rate is recorded and does not act: decide() sees the row without
#          its CL807 object, so neither HOLD_CL807_BASELINE nor a REDUCE below 0.90 can come from it.  The row itself
#          keeps the CL807 object as cl807_row builds it (F1, F2, F5, X4, X5 unchanged), and the caller logs it.
# decide_r4a  decide() (unchanged) on the row after apply_exemption (4.2, as r4) and record_cl807_only.
#          CLI: decide --r4a.  Every other function is r4's, byte for byte.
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


EXIT_RECORDS = ('exit.txt', 'manifest/EXECUTION_COMPLETED.json')


def share_kind(name):
    """Share kind (method, version) from a CL807 share name <method>_a<index>_<version>."""
    return '%s|%s' % (name.split('_a')[0], name.rsplit('_', 1)[1])


def share_rate(ts, now, hours=1.0, min_commits=2):
    """F5: the share's pace over the part of the trailing window in which it has been committing.  The k commits with
    now - hours*3600 < t <= now; rate = (k - 1) / (last - first) * 3600 windows per hour, the form of the seed-06
    baseline.  Fewer than max(min_commits, 2) commits, or no time between first and last -> rate None (not compared)."""
    w = sorted(t for t in ts if now - hours * 3600.0 < t <= now)
    out = dict(commits_in_window=len(w), min_commits=min_commits, rate=None,
               first_in_window=stamp(w[0]) if w else None, last_in_window=stamp(w[-1]) if w else None,
               committing_s=(w[-1] - w[0]) if w else None)
    if len(w) >= max(min_commits, 2) and w[-1] > w[0]:
        out['rate'] = (len(w) - 1) / (w[-1] - w[0]) * 3600.0
    return out


def load_baselines(bdir):
    """CL807 production baselines, one file per seed folder: <bdir>/<seed folder>.json with seed_folder (equal to the
    stem), windows_per_hour {kind: value} and optionally attempt.  A file whose seed_folder differs is an error."""
    out = {}
    if bdir and os.path.isdir(bdir):
        for n in sorted(os.listdir(bdir)):
            if n.endswith('.json'):
                b = json.load(open(os.path.join(bdir, n), encoding='utf-8'))
                if b.get('seed_folder') != n[:-5]:
                    raise ValueError('baseline file %s names seed folder %r' % (n, b.get('seed_folder')))
                out[n[:-5]] = b
    return out


def cl807_state(base, seed_pattern=PRODUCTION_PATTERN, baselines=None, attempts=None, now=None, hours=1.0,
                folder_case='sensitive', exit_records=EXIT_RECORDS, min_commits=2):
    """F1, F2 and F5 for the CL807 production seeds (see the r4 header).  baselines: {seed folder: baseline dict};
    attempts: {seed folder: attempt dir}, used when the seed's baseline names no attempt."""
    baddir = baddir_re(folder_case)
    now = time.time() if now is None else now
    ents, hidden = list_dir(base, baddir)
    seeds = sorted(e.name for e in ents if e.is_dir(follow_symlinks=False) and re.search(seed_pattern, e.name))
    res = dict(kind='cl807', observed_at=stamp(now), base=base, folders=[e.name for e in ents], hidden=hidden,
               seed_folders=seeds, seeds={}, active=False, active_seeds=[], current=None)
    times = {}
    for sf in seeds:
        data = os.path.join(base, sf, 'data_production')
        sd = dict(data=data, shares={}, committed=0, last_commit_t=None, share_folders_hidden=None)
        if os.path.isdir(data):
            ents2, hidden2 = list_dir(data, baddir)
            sd['share_folders_hidden'] = hidden2
            for e in ents2:
                if e.is_dir(follow_symlinks=False):
                    ts = sorted(window_pairs(e.path).values())
                    times[(sf, e.name)] = ts
                    sd['shares'][e.name] = dict(windows=len(ts), first_commit=stamp(ts[0]) if ts else None,
                                                last_commit=stamp(ts[-1]) if ts else None, last_commit_t=ts[-1] if ts else None)
            sd['committed'] = sum(v['windows'] for v in sd['shares'].values())
            lc = [v['last_commit_t'] for v in sd['shares'].values() if v['last_commit_t'] is not None]
            sd['last_commit_t'] = max(lc) if lc else None
        att = ((baselines or {}).get(sf) or {}).get('attempt') or (attempts or {}).get(sf)
        found = []
        if att:
            for rel in exit_records:
                p = os.path.join(att, rel)
                if os.path.isfile(p):
                    found.append(dict(record=rel, mtime=stamp(os.stat(p).st_mtime), mtime_t=os.stat(p).st_mtime))
        sd['attempt'] = att
        sd['exit_records_found'] = found
        newest_exit = max((f['mtime_t'] for f in found), default=None)
        sd['ended'] = newest_exit is not None and (sd['last_commit_t'] is None or newest_exit >= sd['last_commit_t'])
        sd['producing'] = sd['committed'] > 0 and not sd['ended']
        res['seeds'][sf] = sd
    res['active_seeds'] = [sf for sf in seeds if res['seeds'][sf]['producing']]
    res['active'] = bool(res['active_seeds'])
    cands = [(v['last_commit_t'], sf, n) for sf in res['active_seeds'] for n, v in res['seeds'][sf]['shares'].items()
             if v['last_commit_t'] is not None]
    if cands:
        _, sf, n = max(cands)
        res['current'] = dict(seed_folder=sf, share=n, kind=share_kind(n), **share_rate(times[(sf, n)], now, hours, min_commits))
    return res


def cl807_row(res, baselines):
    """The CL807 object of one resource row: active as cl807_state says; baseline = the current share kind's value in
    the baseline of the current share's seed, and None (a hold) while any producing seed has no baseline file."""
    row = dict(active=res['active'], active_seeds=res['active_seeds'], baseline=None, rate=None)
    cur = res.get('current')
    if res['active'] and cur:
        row.update(seed_folder=cur['seed_folder'], share=cur['share'], kind=cur['kind'], rate=cur['rate'],
                   commits_in_window=cur['commits_in_window'], committing_s=cur['committing_s'])
        if all(sf in (baselines or {}) for sf in res['active_seeds']):
            row['baseline'] = baselines[cur['seed_folder']].get('windows_per_hour', {}).get(cur['kind'])
    row['ended_seeds'] = [sf for sf, v in res['seeds'].items() if v['ended']]
    return row


def cmd_cl807(a):
    bl = load_baselines(a.baseline_dir)
    att = dict(x.split('=', 1) for x in a.attempt)
    res = cl807_state(a.base, a.seed_pattern, bl, att, a.now, a.hours, a.folder_case, tuple(a.exit_record), a.min_commits)
    res['row'] = cl807_row(res, bl)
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
    resumed = sorted({e['share'] for e in events if e.get('resumed_windows', 0)})
    pooled = {}
    if a.data and os.path.isdir(a.data):
        ents, hidden = list_dir(a.data, baddir)
        for e in ents:
            if e.is_dir(follow_symlinks=False):
                ts = sorted(window_pairs(e.path).values())
                span = ts[-1] - ts[0] if len(ts) > 1 else 0.0
                windows[e.name] = dict(windows=len(ts), span_s=span, windows_per_hour=(len(ts) - 1) / span * 3600.0 if span else None)
                if span and e.name not in resumed:  # r4: pooled pace per kind over the non-resumed shares
                    q = pooled.setdefault(share_kind(e.name), dict(intervals=0, span_s=0.0, shares=[]))
                    q['intervals'] += len(ts) - 1; q['span_s'] += span; q['shares'].append(e.name)
    for q in pooled.values():
        q['windows_per_hour'] = q['intervals'] / q['span_s'] * 3600.0
    res = dict(kind='cl807_s06', observed_at=stamp(time.time()), share_kinds=kinds, share_windows=windows, share_folders_hidden=hidden,
               events=len(events), resumed_shares=resumed, kind_windows_per_hour=pooled)
    print('S3_THROTTLE', json.dumps(res, sort_keys=True))
    return 0


def cmd_cl807_s06_spacing(a):
    """Seed-06 commit spacing for plan r4 row F5 (names and modification times only).  Shares named with resumed
    windows in the given stdout files are left out.  Per kind (method, version), against the kind's pooled pace W:
    k-commit windows (consecutive commits) whose rate (k - 1) / span * 3600 is below ratio * W; the share_rate a reading
    would see tau seconds after a share's first commit; trailing-hour share_rate readings every step s along each share
    from first commit + 1 h to its last commit."""
    baddir = baddir_re(a.folder_case)
    events = []
    for p in a.stdout:
        events += share_events(p)
    resumed = sorted({e['share'] for e in events if e.get('resumed_windows', 0)})
    ents, hidden = list_dir(a.data, baddir)
    shares, left_out = {}, []
    for e in ents:
        if e.is_dir(follow_symlinks=False):
            ts = sorted(window_pairs(e.path).values())
            if e.name in resumed or len(ts) < 2 or ts[-1] <= ts[0]:
                left_out.append(e.name)
            else:
                shares[e.name] = ts
    kinds = {}
    for n, ts in shares.items():
        q = kinds.setdefault(share_kind(n), dict(intervals=0, span_s=0.0, shares=[]))
        q['intervals'] += len(ts) - 1; q['span_s'] += ts[-1] - ts[0]; q['shares'].append(n)
    for kd, q in kinds.items():
        W = q['intervals'] / q['span_s'] * 3600.0
        q['windows_per_hour'] = W
        sp = [b - x for n in q['shares'] for x, b in zip(shares[n], shares[n][1:])]
        q['spacing_s'] = dict(median=statistics.median(sp), max=max(sp), p99=sorted(sp)[int(0.99 * (len(sp) - 1))])
        q['commits_per_1800s_at_pace'] = W / 2.0
        kw = {}
        for k in a.ks:
            ratios = []
            for n in q['shares']:
                ts = shares[n]
                for i in range(len(ts) - k + 1):
                    d = ts[i + k - 1] - ts[i]
                    if d > 0:
                        ratios.append((k - 1) / d * 3600.0 / W)
            ratios.sort()
            kw[str(k)] = dict(windows=len(ratios), below=sum(1 for r in ratios if r < a.ratio),
                              fraction_below=(sum(1 for r in ratios if r < a.ratio) / len(ratios)) if ratios else None,
                              min_ratio=ratios[0] if ratios else None, p01_ratio=ratios[int(0.01 * (len(ratios) - 1))] if ratios else None)
        q['k_windows'] = kw
        starts = {}
        for n in q['shares']:
            ts = shares[n]
            starts[n] = [dict(tau_s=t, **{x: v for x, v in share_rate(ts, ts[0] + t, a.hours, 2).items() if x in ('commits_in_window', 'rate')})
                         for t in a.taus]
            for s in starts[n]:
                s['ratio'] = s['rate'] / W if s['rate'] else None
        q['share_starts'] = starts
        reads = []
        for n in q['shares']:
            ts = shares[n]
            t = ts[0] + a.hours * 3600.0
            while t <= ts[-1]:
                r = share_rate(ts, t, a.hours, 2)['rate']
                reads.append(r / W if r else None)
                t += a.step
        ok = sorted(x for x in reads if x is not None)
        q['trailing_hour_readings'] = dict(readings=len(reads), none=len(reads) - len(ok), below=sum(1 for x in ok if x < a.ratio),
                                           min_ratio=ok[0] if ok else None, median_ratio=statistics.median(ok) if ok else None)
    res = dict(kind='cl807_s06_spacing', observed_at=stamp(time.time()), data=a.data, share_folders_hidden=hidden, events=len(events),
               resumed_shares=resumed, left_out=left_out, ratio=a.ratio, ks=a.ks, taus=a.taus, step_s=a.step, kinds=kinds)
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
    act = decide_r4a(row, lines) if a.r4a else decide_r4(row, lines) if a.r4 else decide(row, lines)
    print('S3_DECIDE', act, json.dumps(row, sort_keys=True))
    return 0


def gate_window(scans, t, hold_s=3600.0):
    """4.2 window for a reading at time t (epoch s): from the first scan that finds a CL807 CPU-gate shard to hold_s
    after the first scan that finds none.  scans: gate_scans.jsonl rows in file order, {epoch, running}, or a seed row
    {epoch, seed_clear: true} = the first clear scan of a gate that this log did not see.  Scans after t are ignored."""
    seen, first_clear, last = False, None, False
    for s in scans:
        if s['epoch'] > t:
            continue
        if s.get('seed_clear'):
            seen, first_clear, last = True, s['epoch'], False
        elif s['running']:
            seen, first_clear, last = True, None, True
        else:
            last = False
            if seen and first_clear is None:
                first_clear = s['epoch']
    exempt = last or (first_clear is not None and t - first_clear < hold_s)
    return exempt, dict(gate_running_at_last_scan=last, first_clear_scan=first_clear, hold_s=hold_s,
                        since_first_clear_s=(t - first_clear) if first_clear is not None else None)


def apply_exemption(row):
    """4.2: an exempt row keeps its MTR comparison in mtr_compare; decide() sees the row without the MTR median, so the
    MTR slowdown rule does not act.  The disk, memory, MTR-baseline and CL807 rules act as before."""
    if not row.get('mtr_exempt'):
        return row
    m = dict(row.get('mtr') or {})
    m['median'] = None
    return dict(row, mtr=m)


def decide_r4(row, lines):
    return decide(apply_exemption(row), lines)


def record_cl807_only(row):
    """r4a (review 033e4d7f, owner 2026-12-06): the CL807 term is recorded and does not act.  decide() sees a copy of
    the row without its CL807 object; the row passed in is not changed, so the logged row keeps the object."""
    return {k: v for k, v in row.items() if k != 'cl807'}


def decide_r4a(row, lines):
    return decide(record_cl807_only(apply_exemption(row)), lines)


def mtr_compare(m):
    """The MTR comparison a row records, exempt or not."""
    med, base = m.get('median'), m.get('baseline')
    if med is None or not base:
        return dict(median=med, baseline=base, ratio=None, breach=None)
    return dict(median=med, baseline=base, ratio=med / base, breach=med > 1.10 * base)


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
    q.add_argument('--baseline-dir'); q.add_argument('--attempt', nargs='*', default=[], help='SEED_FOLDER=ATTEMPT_DIR')
    q.add_argument('--now', type=float); q.add_argument('--hours', type=float, default=1.0)
    q.add_argument('--exit-record', nargs='+', default=list(EXIT_RECORDS)); q.add_argument('--min-commits', type=int, default=2)
    q.add_argument('--folder-case', choices=['insensitive', 'sensitive'], default='sensitive')
    q = s.add_parser('cl807-s06')
    q.add_argument('--stdout', nargs='+', required=True); q.add_argument('--data')
    q.add_argument('--folder-case', choices=['insensitive', 'sensitive'], default='sensitive')
    q = s.add_parser('cl807-s06-spacing')
    q.add_argument('--stdout', nargs='*', default=[]); q.add_argument('--data', required=True)
    q.add_argument('--ks', type=int, nargs='+', default=[3, 5, 8, 10, 15, 20, 30, 40, 60])
    q.add_argument('--taus', type=float, nargs='+', default=[600.0, 1200.0, 1800.0, 2700.0, 3600.0])
    q.add_argument('--step', type=float, default=600.0); q.add_argument('--ratio', type=float, default=0.90)
    q.add_argument('--hours', type=float, default=1.0)
    q.add_argument('--folder-case', choices=['insensitive', 'sensitive'], default='sensitive')
    q = s.add_parser('decide')
    q.add_argument('--row', required=True); q.add_argument('--lines', required=True); q.add_argument('--r4', action='store_true')
    q.add_argument('--r4a', action='store_true')
    q = s.add_parser('gate')
    q.add_argument('--proc', default='/proc'); q.add_argument('--marker', nargs='+', default=['cpu-shard'])
    q = s.add_parser('mtr-clean-hour')
    q.add_argument('--timing', required=True); q.add_argument('--expect-ino', type=int)
    q.add_argument('--busy', nargs='*', default=[], help='START/END per CL807 CPU-gate shard, server wall clock (epoch or ISO with offset); END may be running')
    q.add_argument('--s07-gate-end', help='end of the last seed-07 gate shard, server wall clock')
    q.add_argument('--now-wall'); q.add_argument('--now-mono', type=float); q.add_argument('--prior', type=int, default=6)
    a = ap.parse_args()
    return {'mtr': cmd_mtr, 'cl807': cmd_cl807, 'cl807-s06': cmd_cl807_s06, 'cl807-s06-spacing': cmd_cl807_s06_spacing,
            'decide': cmd_decide, 'gate': cmd_gate, 'mtr-clean-hour': cmd_mtr_clean_hour}[a.cmd](a)


if __name__ == '__main__':
    sys.exit(main())
