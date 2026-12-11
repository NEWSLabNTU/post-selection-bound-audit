"""CL565 section 1 C + CL570 X1: build probe v5.3, watcher v5.4 and alarm v3.1 by asserted replacements.  Nothing is run or sent.
Reason first: checks/s19_watch_v5_4.reason.txt.  Deadlines: records/s19_deadlines_2.txt (checks/s19_derive_deadlines_v2.py).
Predecessors: remote/watch_probe_v5_2.py, remote/watch_v5_3.py, checks/s18_watch_alarm_v3.py.  The local process check is NOT regenerated
(checks/s18_local_processes_v3.py stays; why: the reason file).  Every old fragment must occur exactly once; outputs are exclusive creates;
each output gets a unified diff against its predecessor in records/s19_v54_<name>.diff, and its SHA-256 is printed.
usage (from the task directory): python -B checks/s19_make_watch_v5_4.py"""
import ast
import difflib
import hashlib
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent


def digest(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def derive(src, dst, pairs):
    old = (H / src).read_bytes().decode('utf-8')
    assert '\r' not in old, src
    new = old
    for a, b in pairs:
        assert new.count(a) == 1, (src, a[:90], new.count(a))
        new = new.replace(a, b)
    assert '\r' not in new and not re.search(r'@[A-Z0-9_]+@', new), dst
    ast.parse(new)
    with open(H / dst, 'xb') as f:
        f.write(new.encode('utf-8'))
    with open(H / ('records/s19_v54_%s.diff' % pathlib.PurePosixPath(dst).name), 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(difflib.unified_diff(old.splitlines(), new.splitlines(), src, dst, lineterm='')) + '\n')
    print('GENERATED %s %s (from %s %s)' % (digest(new), dst, digest(old), src))
    return new


deadlines = (H / 'records/s19_deadlines_2.txt').read_bytes().decode('utf-8')
C = {k: int(v) for k, v in re.findall(r'^CONST ([A-Z_]+) (\d+)$', deadlines, re.M)}
assert sorted(C) == sorted(['D_SUMS', 'D_FREEZE', 'D_LAUNCH', 'D_FIRST_STEP', 'D_STALL', 'D_STATE', 'STALE_DEFAULT', 'ROUND_AGE_MAX',
                            'AGAIN_EVERY', 'MISMATCH_READINGS', 'D_RESTART', 'D_THIRD']), C
alarm_v3 = (H / 'checks/s18_watch_alarm_v3.py').read_text(encoding='utf-8')
for k in ('D_SUMS', 'D_FREEZE', 'D_LAUNCH', 'D_FIRST_STEP', 'D_STALL', 'D_STATE', 'AGAIN_EVERY', 'MISMATCH_READINGS'):
    assert re.search(r'^%s = %d  #' % (k, C[k]), alarm_v3, re.M), k  # the ten old values stay (W5)
print('DEADLINES %s records/s19_deadlines_2.txt %s' % (digest(deadlines), ' '.join('%s=%d' % kv for kv in sorted(C.items()))))

# ---- 1. probe v5.3 (sealed W1): only fields v5.2 added change, four fields are added; every v5.1 line stays
probe = derive('remote/watch_probe_v5_2.py', 'remote/watch_probe_v5_3.py', [
    (r'''"""CL555 ruling 2: the remote half of watcher v5.3 (probe v5.2): one read-only reading of 142 for the v3.2 layout.  NOT approved, NOT sent.
''',
     r'''"""CL565 section 1 C: the remote half of watcher v5.4 (probe v5.3): one read-only reading of 142 for the v3.2 layout.  NOT approved, NOT sent.
'''),
    (r'''  finished (runs whose state is finished)."""
''',
     r'''  finished (runs whose state is finished).
v5.3 (CL565 sealed item W1) keeps every v5.1 line byte for byte and changes only fields that v5.2 added, plus four new ones:
  log_last_epoch is the stamp of the last line that has one (a multi-line entry ends in unstamped lines); ecc_gpu0 and ecc_gpu1 come
  from ONE nvidia-smi query for both GPUs made after every v5.1 reading, timeout min(20, 50 - seconds used), skipped under 1 s, and on a
  timeout the child is killed and not waited for; restart_pending, third_started and alerted are read from the state file only."""
'''),
    (r'''ECC_FIELDS = 'index,ecc.errors.uncorrected.volatile.total,ecc.errors.corrected.volatile.total,ecc.mode.current'  # to be confirmed on 142 (A3)
''',
     r'''ECC_FIELDS = 'index,ecc.errors.uncorrected.volatile.total,ecc.errors.corrected.volatile.total,ecc.mode.current'  # answered: records/s18_ecc_query_142_1.txt
ECC_TIMEOUT, PROBE_BUDGET = 20, 50  # v5.3 (W1): seconds
'''),
    (r'''def ecc0():
    """v5.2: GPU 0's volatile ECC totals.  Any failure is returned as a string and never fails the reading (sealed item A1)."""
    try:
        p = subprocess.run(['nvidia-smi', '-i', '0', '--query-gpu=' + ECC_FIELDS, '--format=csv,noheader,nounits'],
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20)
        text = p.stdout.decode('utf-8', 'replace').strip()
        parts = [x.strip() for x in text.split(',')]
        if p.returncode != 0 or len(parts) != 4 or parts[0] != '0':
            return 'unexpected answer: rc %d, %r, %r' % (p.returncode, text[:160], p.stderr.decode('utf-8', 'replace').strip()[:160])
        return {'uncorrected': int(parts[1]), 'corrected': int(parts[2]), 'mode': parts[3]}
    except Exception as exc:
        return 'query failed: %r' % (exc,)
''',
     r'''def ecc_card(line, index):
    """v5.3: one answer line of the ECC query as GPU <index>'s totals, or a string saying why not."""
    parts = [x.strip() for x in line.split(',')]
    if len(parts) != 4 or parts[0] != index:
        return 'unexpected answer for GPU %s: %r' % (index, line[:160])
    try:
        return {'uncorrected': int(parts[1]), 'corrected': int(parts[2]), 'mode': parts[3]}
    except ValueError:
        return 'unexpected answer for GPU %s: %r' % (index, line[:160])


def ecc_both(used):
    """v5.3 (sealed W1): GPU 0's and GPU 1's volatile ECC totals from ONE query, made after every v5.1 reading.  Timeout
    min(ECC_TIMEOUT, PROBE_BUDGET - used) s, used = seconds the reading has taken; under 1 s left it is skipped.  On a timeout the child
    is killed and NOT waited for, so a query stuck in the driver cannot hold the probe.  (gpu0, gpu1); a failure is a string, never raised."""
    left = min(ECC_TIMEOUT, PROBE_BUDGET - used)
    if left < 1:
        why = 'skipped: %.1f s of %d s used' % (used, PROBE_BUDGET)
        return why, why
    try:
        p = subprocess.Popen(['nvidia-smi', '--query-gpu=' + ECC_FIELDS, '--format=csv,noheader,nounits'], stdin=subprocess.DEVNULL,
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        try:
            out, err = p.communicate(timeout=left)
        except subprocess.TimeoutExpired:
            p.kill()
            why = 'query failed: no answer in %.1f s; killed, not waited for' % left
            return why, why
        text = out.decode('utf-8', 'replace').strip()
        answer = text.splitlines()
        if p.returncode != 0 or len(answer) != 2:
            why = 'unexpected answer: rc %s, %r, %r' % (p.returncode, text[:160], err.decode('utf-8', 'replace').strip()[:160])
            return why, why
        return ecc_card(answer[0], '0'), ecc_card(answer[1], '1')
    except Exception as exc:
        why = 'query failed: %r' % (exc,)
        return why, why


def last_epoch(lines):
    """v5.3 (sealed W1): the stamp of the last line that has one; continuation lines of a multi-line entry have none.  None if no line has."""
    for line in reversed(lines):
        stamp = line_epoch(line)
        if stamp is not None:
            return stamp
    return None


def flags(state):
    """v5.3 (sealed W1), from the state file only (formal_daemon_v3_2.py:352-360, 373): runs with restart_pending, third_started, runs
    with alert."""
    runs = state.get('runs') or {}
    return (sorted(r for r, i in runs.items() if i.get('restart_pending')), bool(state.get('third_started')),
            sorted(r for r, i in runs.items() if i.get('alert')))
'''),
    (r'''def main():
    server_epoch = time.time()
    listed = subprocess.run(['nvidia-smi', '-L'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30, check=True)
    d = {'server_epoch': server_epoch, 'gpu_list': listed.stdout.decode('utf-8', 'replace').splitlines(), 'ecc_gpu0': ecc0()}
''',
     r'''def main():
    server_epoch = time.time()
    started = time.monotonic()
    listed = subprocess.run(['nvidia-smi', '-L'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30, check=True)
    d = {'server_epoch': server_epoch, 'gpu_list': listed.stdout.decode('utf-8', 'replace').splitlines()}
'''),
    (r'''    d['log_last_epoch'] = line_epoch(lines[-1]) if lines else None
''',
     r'''    d['log_last_epoch'] = last_epoch(lines)
'''),
    (r'''    d['blocked'] = (state.get('blocked') or {}).get('where')
''',
     r'''    d['blocked'] = (state.get('blocked') or {}).get('where')
    d['restart_pending'], d['third_started'], d['alerted'] = flags(state)
'''),
    (r'''    d['identity'] = {'task_dir': ident(T), 'new_root': ident(R)}
''',
     r'''    d['identity'] = {'task_dir': ident(T), 'new_root': ident(R)}
    d['ecc_gpu0'], d['ecc_gpu1'] = ecc_both(time.monotonic() - started)
'''),
])
assert probe.isascii() and probe.endswith('\n\nmain()\n')
PROBE_SHA = digest(probe)

# ---- 2. watcher v5.4 (W2 as replaced by CL570 X1)
derive('remote/watch_v5_3.py', 'remote/watch_v5_4.py', [
    (r'''"""CL555 ruling 2: local watcher v5.3 for the v3.2 layout (supersedes watch_v5_2.py; sends probe v5.2).  NOT approved, NOT started.
''',
     r'''"""CL565 section 1 C + CL570 X1: local watcher v5.4 for the v3.2 layout (supersedes watch_v5_3.py; sends probe v5.3).  NOT approved, NOT started.
'''),
    (r'''  python -B -u remote/watch_v5_3.py --log raw/watch_v5.log --pid-file records/<new name> [--interval 600] [--once]
''',
     r'''  python -B -u remote/watch_v5_4.py --log raw/watch_v5_4.log --pid-file records/<new name> --probe-sha256 <approved sha256> [--interval 600] [--once]
'''),
    ('checks/s18_watch_alarm_v3.py turns rounds into wake-ups.', 'checks/s19_watch_alarm_v3_1.py turns rounds into wake-ups.'),
    (r'''Use one pid file name per start."""
''',
     r'''Use one pid file name per start.
v5.4 (CL565 W2 as replaced by CL570 X1; review PROBE_WATCHER-6, ALARM_V3-12): sends remote/watch_probe_v5_3.py.  --probe-sha256 is
required.  At start and before EVERY send it hashes the probe file's bytes; it sends exactly the bytes it hashed, and only if their
SHA-256 equals --probe-sha256.  Otherwise it sends nothing, appends one line "PROBE_MISMATCH ..." to the log, prints it, and exits:
3 at start (no pid file), 4 before a later round (that round is not sent).  Exit 2: a missing or malformed option (argparse).
The pid file records the absolute log path and the probe's path and digest; every ROUND row records probe_sha256_16, the first 16 hex
of the digest of the bytes sent in that round."""
'''),
    (r'''import datetime
import json
''',
     r'''import datetime
import hashlib
import json
'''),
    (r'''TIMEOUT = 60
''',
     r'''PROBE_NAME = 'watch_probe_v5_3.py'  # v5.4: read next to this file, at start and before every send
TIMEOUT = 60
'''),
    (r'''def main(argv=None):
''',
     r'''def sha256_hex(text):
    """argparse type of --probe-sha256: 64 lowercase hex digits."""
    if not re.match(r'^[0-9a-f]{64}$', text):
        raise argparse.ArgumentTypeError('expected 64 lowercase hex digits')
    return text


def probe_now():
    """v5.4 (CL570 X1): (path, the bytes as they would be sent or None, their sha256 or why they cannot be read).  Read at every call."""
    path = HERE / PROBE_NAME
    try:
        data = path.read_bytes()
    except OSError as exc:
        return path, None, 'unreadable (%r)' % (exc,)
    return path, data, hashlib.sha256(data).hexdigest()


def mismatch(log, where, path, got, want):
    """v5.4 (CL570 X1): one line in the log and on stdout saying why nothing is sent; the caller exits."""
    line = 'PROBE_MISMATCH %s %s: %s has sha256 %s, not --probe-sha256 %s; nothing sent' % (
        stamp().isoformat(timespec='seconds'), where, path, got, want)
    with open(log, 'a', encoding='utf-8', newline='\n') as f:
        f.write(line + '\n')
    print(line, flush=True)


def main(argv=None):
'''),
    (r'''    ap.add_argument('--once', action='store_true')
    a = ap.parse_args(argv)
    probe = (HERE / 'watch_probe_v5_2.py').read_bytes().replace(b'\r\n', b'\n')
    with open(a.pid_file, 'x', encoding='utf-8') as f:
        f.write('STARTED %s\nWINPID %d\nLOG %s\n' % (stamp().isoformat(timespec='seconds'), os.getpid(), a.log))
    seq = 0
    log = pathlib.Path(a.log)
''',
     r'''    ap.add_argument('--once', action='store_true')
    ap.add_argument('--probe-sha256', required=True, type=sha256_hex)
    a = ap.parse_args(argv)
    log = pathlib.Path(a.log)
    path, probe, sent = probe_now()
    if sent != a.probe_sha256:  # v5.4 (CL570 X1): nothing is sent unless the bytes are the approved ones
        mismatch(log, 'at start', path, sent, a.probe_sha256)
        return 3
    with open(a.pid_file, 'x', encoding='utf-8') as f:
        f.write('STARTED %s\nWINPID %d\nLOG %s\nPROBE %s %s\n' % (stamp().isoformat(timespec='seconds'), os.getpid(), log.resolve(), path, sent))
    seq = 0
'''),
    (r'''        seq += 1
        row = {'seq': seq}
        row.update(reading(probe))
''',
     r'''        seq += 1
        path, probe, sent = probe_now()
        if sent != a.probe_sha256:  # v5.4 (CL570 X1): checked again before every send
            mismatch(log, 'before round %d' % seq, path, sent, a.probe_sha256)
            return 4
        row = {'seq': seq, 'probe_sha256_16': sent[:16]}
        row.update(reading(probe))
'''),
])

# ---- 3. alarm v3.1 (sealed W3; review ALARM_V3-1..6, -10, -11)
CONSTS = r'''THIRD_RUN = re.compile(r'^formal-s20261008-v\d+$')  # B5
# v3.1 deadlines (seconds), copied by checks/s19_make_watch_v5_4.py from records/s19_deadlines_2.txt
D_RESTART = @D_RESTART@  # W3: a run waiting for its restart -> its next version in the state
D_THIRD = @D_THIRD@  # W3: first round showing a finished first seed -> third_started
'''.replace('@D_RESTART@', str(C['D_RESTART'])).replace('@D_THIRD@', str(C['D_THIRD']))
derive('checks/s18_watch_alarm_v3.py', 'checks/s19_watch_alarm_v3_1.py', [
    (r'''"""CL555 ruling 2: local, read-only alarm v3 over watcher v5.3's log (supersedes checks/s13_watch_alarm_v2_1.py).  NOT approved, NOT started.
''',
     r'''"""CL565 section 1 C: local, read-only alarm v3.1 over watcher v5.4's log (supersedes checks/s18_watch_alarm_v3.py).  NOT approved, NOT started.
'''),
    ('usage: python -B -u checks/s18_watch_alarm_v3.py --log raw/watch_v5.log', 'usage: python -B -u checks/s19_watch_alarm_v3_1.py --log raw/watch_v5_4.log'),
    ('"EVENT seq=N names"; re-arm with --after N.',
     '"EVENT seq=N names own_seq=S"; re-arm with --after N (v3.1: N and SEQ count ROUND rows in log order; with one\n'
     'writer the row number equals the seq; S is the round\'s own seq).'),
    ('beyond the newest seq of a\nnon-empty log', 'beyond the number of rows of a\nnon-empty log'),
    ('duplicate_seq (B7; the seq given is then the\nlargest seq so far)', 'duplicate_seq (B7; v3.1: at its own\nrow)'),
    ('Not seen: a non-finite loss',
     r'''v3.1 (CL565 section 1 C, sealed W3 of records/s19_own_judgment_before_agents.md; review ids in checks/s19_watch_v5_4.reason.txt), on rounds
of probe v5.3 (server_epoch, ecc_gpu1, restart_pending, third_started, alerted):  restart_overdue (a run waiting for its restart, by
restart_pending or as the newest version of its seed ended interrupted_unused without an alert, longer than D_RESTART; once per run);
third_seed_overdue (third_started still false D_THIRD after the first round showing a finished first seed; once);  no_run_left
(standing: daemon present, prepared, a run in the state, none running, none restart_pending, not all three seeds finished, and the third
seed started or no first seed finished, outside the restart and third-seed windows);  old_probe (the first good round after the rows
present when this process armed lacks server_epoch; judged once per arming);  ecc_uncorrected_grew on either GPU;  state_stale not judged
inside a launch window (freeze, first launch, a restart, the third seed), each window closing at its deadline (D_FREEZE, D_LAUNCH,
D_RESTART, D_THIRD);  freeze_overdue and launch_overdue ask whether prepared or a run was ever seen.  D_RESTART, D_THIRD:
records/s19_deadlines_2.txt.
Not seen: a non-finite loss'''),
    (r'''THIRD_RUN = re.compile(r'^formal-s20261008-v\d+$')  # B5
''', CONSTS),
    (r'''def watch3(prev, d, t):
''',
     r'''def seed_of(rid):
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
'''),
    (r'''    for rid in d['runs']:
        t['seen'].setdefault(rid, now)
''',
     r'''    for rid in d['runs']:
        t['seen'].setdefault(rid, now)
    if t['first_done'] is None and any(seed_of(r)[0] in FIRST for r in d['finished']):
        t['first_done'] = now
    for rid in awaiting(d):
        t['await'].setdefault(rid, now)
'''),
    ("not d['prepared'] and now - t['sums'] > D_FREEZE", "t['prepared'] is None and now - t['sums'] > D_FREEZE"),
    ("and not d['runs'] and now - t['prepared'] > D_LAUNCH", "and not t['seen'] and now - t['prepared'] > D_LAUNCH"),
    (r'''    t['fired'].update(out)
''',
     r'''    if (t['first_done'] is not None and d['state_readable'] and not d['third_started'] and now - t['first_done'] > D_THIRD
            and 'third_seed_overdue' not in t['fired']):
        out.add('third_seed_overdue')
    t['fired'].update(out)
    for rid in sorted(awaiting(d)):
        if now - t['await'][rid] > D_RESTART and rid not in t['late_restarts']:
            t['late_restarts'].update([rid])
            out.add('restart_overdue')
'''),
    (r'''    ecc = d['ecc_gpu0']
    if isinstance(ecc, dict):
        if t['ecc'] is not None and ecc['uncorrected'] > t['ecc']:
            out.add('ecc_uncorrected_grew')
        t['ecc'] = ecc['uncorrected']
''',
     r'''    for card in ('ecc_gpu0', 'ecc_gpu1'):  # v3.1 (W3, ALARM_V3-11): either GPU
        ecc = d[card]
        if isinstance(ecc, dict):
            if t['ecc'].get(card) is not None and ecc['uncorrected'] > t['ecc'][card]:
                out.add('ecc_uncorrected_grew')
            t['ecc'][card] = ecc['uncorrected']
'''),
    (r'''    window = (d['sums'] and not d['prepared']) or (d['prepared'] and not d['runs'])
    if d['daemon'] and d['state_mtime'] is not None and not window and now - d['state_mtime'] > D_STATE:
        cond.add('state_stale')
''',
     r'''    open_windows = windows(d, t, now)
    if d['daemon'] and d['state_mtime'] is not None and not open_windows and now - d['state_mtime'] > D_STATE:
        cond.add('state_stale')
    done = {seed_of(r)[0] for r in d['finished']}
    if (d['daemon'] and d['prepared'] and d['runs'] and not running(d) and not d['restart_pending'] and done != set(SEEDS)
            and (d['third_started'] or not done & set(FIRST)) and not open_windows):  # v3.1 (W3, ALARM_V3-1): no run can start again
        cond.add('no_run_left')
'''),
    (r'''def replay(rows):
    """[(seq, sorted events)] for every round.  Pure: the same rows always give the same events.
    v3: the seq given is the largest seq so far, so a repeated or lower seq (a second watcher on the log) comes after what was already
    acknowledged and raises duplicate_seq (B7); the v3 events are judged only on rounds that carry server_epoch (probe v5.2)."""
''',
     r'''def replay(rows, armed=None):
    """[(row number, sorted events)] for every round, rows numbered from 1 in log order.  Pure: the same rows always give the same events.
    v3.1 (W3, ALARM_V3-2): a repeated or lower seq (a second writer) raises duplicate_seq at its own row, after every acknowledged row, so
    nothing is lost; with one writer the row number equals the seq.  The v3 events are judged only on rounds that carry server_epoch.
    armed: rows already in the log when the process armed; the first good round after them raises old_probe if it lacks server_epoch
    (W3, ALARM_V3-3).  None (drills) never judges it."""
'''),
    (r'''         'ecc': None, 'gpus': None, 'mismatch': 0, 'v52': False}
''',
     r'''         'ecc': {}, 'gpus': None, 'mismatch': 0, 'v52': False, 'first_done': None, 'await': {}, 'late_restarts': set()}
'''),
    (r'''    top = None
    out = []
    for row in rows:
''',
     r'''    top, judged = None, armed is None
    out = []
    for n, row in enumerate(rows, 1):
'''),
    (r'''            failures = 0
            events |= changes(prev, d)
''',
     r'''            failures = 0
            events |= changes(prev, d)
            if not judged and n > armed:  # v3.1 (W3, ALARM_V3-3): the first good round after this process armed
                judged = True
                if 'server_epoch' not in d:
                    events.add('old_probe')
'''),
    (r'''        out.append((top, sorted(events)))
''',
     r'''        out.append((n, sorted(events)))
'''),
    (r'''    with open(a.pid_file, 'x', encoding='utf-8') as f:
        f.write('STARTED %s\nWINPID %d\nLOG %s\nAFTER %d\n' % (stamp(), os.getpid(), a.log, a.after))
    print('%s ARMED pid=%d after=%d' % (stamp(), os.getpid(), a.after), flush=True)
''',
     r'''    try:  # v3.1 (W3): the rows already in the log when this process arms; old_probe judges the first good round after them
        base = len(load(a.log))
    except (ValueError, KeyError, TypeError):
        base = 0  # the loop below reports the bad round
    with open(a.pid_file, 'x', encoding='utf-8') as f:
        f.write('STARTED %s\nWINPID %d\nLOG %s\nAFTER %d\nROWS_AT_ARMING %d\n' % (stamp(), os.getpid(), a.log, a.after, base))
    print('%s ARMED pid=%d after=%d rows=%d' % (stamp(), os.getpid(), a.after, base), flush=True)
'''),
    (r'''            result = replay(rows)
''',
     r'''            result = replay(rows, base)
'''),
    (r'''                print('%s EVENT seq=%d %s' % (stamp(), seq, ','.join(events)), flush=True)
''',
     r'''                print('%s EVENT seq=%d %s own_seq=%d' % (stamp(), seq, ','.join(events), rows[seq - 1]['seq']), flush=True)
'''),
    (r'''            print('%s EVENT seq=%d stale_log' % (stamp(), rows[-1]['seq'] if rows else 0), flush=True)
''',
     r'''            print('%s EVENT seq=%d stale_log own_seq=%s' % (stamp(), len(rows), rows[-1]['seq'] if rows else 'none'), flush=True)
'''),
])
pc = (H / 'checks/s18_local_processes_v3.py').read_bytes()
print('UNCHANGED %s checks/s18_local_processes_v3.py (process check: not regenerated, see the reason file)' % hashlib.sha256(pc).hexdigest())
print('PROBE_SHA256 %s remote/watch_probe_v5_3.py (the value to give watcher v5.4 as --probe-sha256 once the reviewer approves it)' % PROBE_SHA)
