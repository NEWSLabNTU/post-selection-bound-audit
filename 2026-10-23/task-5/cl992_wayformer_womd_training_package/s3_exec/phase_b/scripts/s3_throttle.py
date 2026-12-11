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
# Name rule (owner, task message): names containing truth/sealed/confirmation/judgement (or 真值/封存) are never opened
# or printed; folders ending in _s or with a digit followed by s are not entered.  The folder rule is applied without
# regard to case (so a share folder such as N2_a1_S is not entered) until the owner says otherwise; --folder-case
# sensitive applies it to lower-case s alone.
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


def cl807_reading(base, seed_pattern, attempt=None, data=None, now=None, hours=1.0, alive_override=None, folder_case='insensitive'):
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
    q.add_argument('--base', required=True); q.add_argument('--seed-pattern', default=r'(s0?7|20261007|s0?8|20261008)')
    q.add_argument('--attempt'); q.add_argument('--data'); q.add_argument('--now', type=float); q.add_argument('--hours', type=float, default=1.0)
    q.add_argument('--alive-override', choices=['yes', 'no']); q.add_argument('--folder-case', choices=['insensitive', 'sensitive'], default='insensitive')
    q = s.add_parser('cl807-s06')
    q.add_argument('--stdout', nargs='+', required=True); q.add_argument('--data')
    q.add_argument('--folder-case', choices=['insensitive', 'sensitive'], default='insensitive')
    q = s.add_parser('decide')
    q.add_argument('--row', required=True); q.add_argument('--lines', required=True)
    a = ap.parse_args()
    return {'mtr': cmd_mtr, 'cl807': cmd_cl807, 'cl807-s06': cmd_cl807_s06, 'decide': cmd_decide}[a.cmd](a)


if __name__ == '__main__':
    sys.exit(main())
