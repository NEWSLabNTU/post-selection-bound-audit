"""CL417 watcher v5 r2 (CL612; supersedes watch_241_v5.py, which never left this PC): the review (records/review_01, packages F1-F3, F7,
F8, F9d/e) changed these, nothing else:
  - an exception while a start check runs stops that start check (stop_smoke) before the hold, so it never trains on unwatched; the start
    check is stopped first and its job.out and timing rows are read after it has ended;
  - step_rows counts only complete (newline-ended) rows; peak_and_steps skips a timing row that is incomplete or does not parse;
  - an empty release file, or one that is a strict start of the expected line, is waited on, not held (a write still in progress); any
    other content still holds;
  - a terminal record that does not parse is waited on while its job is alive (a write still in progress); once the job is gone it is
    read once more and holds if it still does not parse;
  - while the gate waits on a finished job, the pids and command lines of this account's processes naming its deploy folder are kept in
    state.json (gate_blockers) and logged when they change;
  - the first log line is inside the try, and nothing after both arms launched can write an alert.
The release line must be written in one step on 241, for example printf '%s\n' "LINE" > release/.mx.tmp && mv release/.mx.tmp release/mx
(never tar, scp -p or rsync -t, which can keep an older time).  v5 description follows.

CL417 watcher v5 (CL612; SUPPLEMENT_01): v4 with the CL612 chain.  GPU1 only, one arm at a time, in the order the lead fixed: v3 first,
then M_Y (its start checks b2/b3 on the unrevised entry, then its formal run on the revision).  Nothing is started:
  - while M_X v2's job is alive: v3 waits until v2's terminal record shows completed_finished AND v2's job process is gone AND no process
    of this account names v2's deploy folder (a v2 that ends any other way holds everything, as v4 held M_Y);
  - without the lead's release: before an arm starts, W/release/<arm> must hold exactly the line `expected_release(arm)` (the arm's run
    identities and the SHA-256 of their start scripts, from SCRIPT_SHA256.json), written after this watcher started, a regular file of
    this account; absent -> wait; anything else -> hold;
  - M_Y waits for v3 in the same way as v3 waits for v2 (completed_finished, job gone, no process naming v3's deploy folder).
A failure anywhere holds with an alert file and starts nothing more; nothing is ever restarted or resumed (CL612 S3: a failed arm starts
again only as a fresh run under a new identity, from a new package and a new release).  An exception anywhere is a hold too.
The start checks stop at 64 complete step rows (v4: 50), so M_Y's formal first 64 rows can be compared with them (SUPPLEMENT_01 item 6).
Functions kept byte-identical from v4: log, save, smi, cards, script, run_start, terminal, no_duplicate_keys, no_constant, step_rows,
peak_and_steps, own_pids_naming, stop_smoke, wait_card.  Changed: the constants, the gate (job_record/job_alive/gate, generalized from
mx_record/mx_job_alive), hold, the release check, do_arm (no start check for v3; v3 run identities), main.
v4 description follows (its M_X/M_Y wording describes v4).

CL417 watcher v4 (supplement 09 section 2; CL526): v3 with one change of behaviour: M_Y is started only when M_X's terminal record shows
successful completion, state 'completed_finished' (job_formal_local.py:1005, from :770 and :930; train_entry.py:878).  Any other state, an
unreadable or malformed record, or the M_X job gone without a record: write ALERT_mx_not_successful, hold M_Y, exit; nothing is launched.

  python3 -B -I watch_241_v5.py WATCHDIR [--dry]      (--dry: print the card states, verify the scripts and print the release lines; act on nothing)"""
import hashlib, json, os, re, runpy, signal, stat, subprocess, sys, time

W = os.path.abspath(sys.argv[1])
H = os.path.dirname(os.path.dirname(W))
ATTEMPT = os.path.basename(H)
if (W != os.path.join(H, 'control', 'watcher')
        or os.path.realpath(H) != H
        or os.path.dirname(H) != '/home/thsxw/cl417_exposure/ab_shadow'
        or ATTEMPT != os.environ.get('CL417_SHADOW_ATTEMPT')
        or not re.fullmatch(r'cl417-ab-rehearsal-[a-z0-9-]+', ATTEMPT)):
    raise SystemExit('STOP: unbound shadow watcher root')
DRY = '--dry' in sys.argv
UID = os.getuid()
MIN_FREE = 16384
MPS_NAME = 'nvidia-cuda-mps-server'
CARDS = {'00000000:04:00.0': 1}  # supplement 06: GPU1 only
SCRIPTS = W  # v5: the four CL612 start scripts
ARM_DIR = {'mx': 'mx_shadow'}  # v5: v3 and the new M_Y
GATE_DIR = {'mx': 'shadow_predecessor'}  # v5: the job that must have finished, and be gone, before the arm starts
POLL_CARD_S, POLL_SMOKE_S = 300, 30
SMOKE_STEPS, SMOKE_TIMEOUT_S = 64, 4 * 3600  # v5: 64 rows (SUPPLEMENT_01 item 6)
TAGS = {'mx': ()}  # v5: start checks for M_Y only
VERSION = 'v3'
BUS = '00000000:04:00.0'
SHAS = json.load(open(os.path.join(SCRIPTS, 'SCRIPT_SHA256.json')))
STARTED = time.time()


def log(**kw):
    kw['t'] = time.strftime('%Y-%m-%dT%H:%M:%S%z')
    with open(os.path.join(W, 'watch.log'), 'a') as f:
        f.write(json.dumps(kw, sort_keys=True) + '\n')


STATE = {'mx': {'phase': 'waiting_gate'}}


def save():
    with open(os.path.join(W, 'state.json.tmp'), 'w') as f:
        json.dump(STATE, f, indent=1, sort_keys=True)
    os.replace(os.path.join(W, 'state.json.tmp'), os.path.join(W, 'state.json'))


def smi(args):
    return subprocess.run(['nvidia-smi'] + args, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=60).stdout


def cards():
    out = {}
    for line in smi(['--query-gpu=index,pci.bus_id,memory.used,memory.total', '--format=csv,noheader,nounits']).splitlines():
        p = [x.strip() for x in line.split(',')]
        if len(p) == 4 and p[1] in CARDS:
            out[p[1]] = {'index': int(p[0]), 'used': int(p[2]), 'total': int(p[3]), 'own': [], 'others': [], 'mps': 0}
    table, pairs = BRIDGE.bracket(lambda: smi([]), lambda raw: SHADOW['table_pids'](raw, CARDS.values()))
    rows = table[table.find('Processes:'):].splitlines() if 'Processes:' in table else []
    idx2bus = {v['index']: b for b, v in out.items()}
    for r in rows:
        m = re.match(r'^\|\s+(\d+)\s+\S+\s+\S+\s+(\d+)\s+(\S+)\s+(\S+)', r)
        if not m:
            continue
        bus = idx2bus.get(int(m.group(1)))
        if bus is None:
            continue
        pid, typ, name = int(m.group(2)), m.group(3), m.group(4)
        if 'M' in typ or MPS_NAME in name:
            out[bus]['mps'] += 1
        try:
            uid = BRIDGE.owner(pairs.get(pid, (None, None)), pid, watcher=True)
        except OSError:
            uid = None
        if typ in ('G',) and name.endswith('Xorg'):
            continue
        (out[bus]['own'] if uid == UID else out[bus]['others']).append(pid)
    for b, v in out.items():
        v['free'] = v['total'] - v['used']
        v['qualifies'] = v['free'] >= MIN_FREE and v['mps'] == 0 and not v['own']
    return out


def script(bus, run_id):
    rel = '%s/%s/start_241.sh' % (bus.replace(':', '_'), run_id)
    path = os.path.join(SCRIPTS, 'scripts', rel)
    data = open(path, 'rb').read()
    if hashlib.sha256(data).hexdigest() != SHAS[rel]:
        raise RuntimeError('script SHA differs: ' + rel)
    return path, rel


def run_start(bus, run_id, attempt=None):
    path, rel = script(bus, run_id)
    env = None if attempt is None else dict(os.environ, CL417_SMOKE_ATTEMPT=attempt)
    out = subprocess.run(['bash', '--noprofile', '--norc', path], capture_output=True, text=True,
                         stdin=subprocess.DEVNULL, timeout=1800, env=env)
    with open(os.path.join(W, 'start_%s.out' % run_id), 'w') as f:
        f.write(out.stdout + '\n--- stderr\n' + out.stderr)
    pid = next((l.split('=', 1)[1] for l in out.stdout.splitlines() if l.startswith('job_pid=')), None)
    stops = [l for l in out.stdout.splitlines() if l.startswith('STOP')]
    log(event='start_script', run_id=run_id, bus=bus, rc=out.returncode, job_pid=pid, stops=stops, script=rel)
    return pid, stops


def terminal(ddir):
    p = os.path.join(ddir, 'job', 'terminal.json')
    return json.load(open(p)) if os.path.exists(p) else None


SUCCESS = 'completed_finished'  # job_formal_local.py:1005 'completed_' + terminal_state; :770 and :930 rc 0 -> 'finished'


def no_duplicate_keys(pairs):
    out = dict(pairs)
    if len(out) != len(pairs):
        raise ValueError('duplicate key')
    return out


def no_constant(name):
    raise ValueError('not JSON: %s' % name)


def job_record(dir_name):
    """v5, from v4's mx_record: (kind, why, record) for <H>/<dir_name>/code/job/terminal.json; kind is absent, success or hold."""
    p = '%s/%s/code/job/terminal.json' % (H, dir_name)
    try:
        info = os.lstat(p)
    except FileNotFoundError:
        return 'absent', None, None
    except OSError as exc:
        return 'hold', 'terminal record unreadable: %r' % (exc,), None
    if not stat.S_ISREG(info.st_mode):
        return 'hold', 'terminal record is not a regular file', None
    try:
        with open(p, 'rb') as f:
            rec = json.loads(f.read().decode('utf-8'), object_pairs_hook=no_duplicate_keys, parse_constant=no_constant)
    except Exception as exc:  # r2: maybe a write in progress; the gate decides by whether the job is alive
        return 'malformed', 'terminal record unreadable or malformed: %s' % repr(exc)[:200], None
    if not isinstance(rec, dict) or not isinstance(rec.get('state'), str):
        return 'hold', 'terminal record malformed: no state', None
    if rec['state'] != SUCCESS:
        return 'hold', '%s ended %r, not %r' % (dir_name, rec['state'][:80], SUCCESS), rec
    result = rec.get('result')
    if not isinstance(result, dict) or result.get('terminal_state') != 'finished':
        return 'hold', 'terminal record malformed: %s without result.terminal_state finished' % SUCCESS, rec
    return 'success', None, rec


def job_alive(pid, dir_name):
    """v5, from v4's mx_job_alive: this account's process whose argv holds that deploy folder's job script path (a reused PID does not count)."""
    try:
        if os.stat('/proc/%d' % pid).st_uid != UID:
            return False
        argv = open('/proc/%d/cmdline' % pid, 'rb').read().split(b'\0')
    except OSError:
        return False
    return ('%s/%s/code/job_formal_local.py' % (H, dir_name)).encode() in argv


def hold(arm, why, rec=None):
    """v5, from v4's hold_mx: alert file, the arm held, nothing more is started.  Nothing here launches or signals, also when a write fails."""
    STATE[arm].update(phase='held', why=why, gate_terminal=rec)
    try:
        with open(os.path.join(W, 'ALERT_%s_held' % arm), 'x') as f:
            f.write(time.strftime('%Y-%m-%dT%H:%M:%S%z') + ' ' + why + chr(10))
    except Exception as exc:
        print('alert not written: %r; %s' % (exc, why), file=sys.stderr, flush=True)
    for write in (save, lambda: log(event='held', arm=arm, why=why)):
        try:
            write()
        except Exception as exc:
            print('record not written: %r; %s' % (exc, why), file=sys.stderr, flush=True)


def step_rows(wd):
    for d, _, fs in os.walk(wd):
        if 'step_log_rank0.jsonl' in fs:
            return sum(1 for line in open(os.path.join(d, 'step_log_rank0.jsonl')) if line.endswith('\n'))  # r2: complete rows only
    return 0


def peak_and_steps(ddir, wd):
    peak = None
    for line in open(os.path.join(ddir, 'job', 'job.out'), errors='replace'):
        try:
            r = json.loads(line)
        except ValueError:
            continue
        if r.get('section') == 'gpu_sample' and r.get('state') == 'read' and isinstance(r.get('used_mib'), int):
            peak = r['used_mib'] if peak is None else max(peak, r['used_mib'])
    st = []
    for d, _, fs in os.walk(wd):
        if 'timing_rank0.jsonl' in fs:
            for line in open(os.path.join(d, 'timing_rank0.jsonl')):
                try:  # r2: an incomplete or unparsable row is skipped
                    r = json.loads(line) if line.endswith('\n') else None
                except ValueError:
                    r = None
                if isinstance(r, dict):
                    st.append(r.get('before_batch_s', 0) + r.get('batch_s', 0))
    st.sort()
    return peak, (st[len(st) // 2] if st else None), len(st)


def own_pids_naming(ddir):
    pids = []
    for p in os.listdir('/proc'):
        if not p.isdigit():
            continue
        try:
            if os.stat('/proc/' + p).st_uid != UID:
                continue
            cmd = open('/proc/%s/cmdline' % p, 'rb').read().replace(b'\0', b' ').decode(errors='replace')
        except OSError:
            continue
        if ddir in cmd and int(p) != os.getpid():
            pids.append((int(p), cmd))
    return pids


def stop_smoke(ddir, attempt):
    """Hold a pidfd across identification and signalling. A failed log cannot interrupt cleanup."""
    marker = ('CL417_SMOKE_ATTEMPT=' + attempt).encode()
    role_paths = {os.fsencode(os.path.join(ddir, name)): role for name, role in
                  [('train_entry.py', 'entry'), ('entry_launcher.py', 'entry'), ('job_formal_local.py', 'job')]}
    log_ok = True

    def record(**event):
        nonlocal log_ok
        try:
            log(**event)
        except OSError:
            log_ok = False

    def visit(role=None, terminate=False):
        live = []
        for pid, _ in own_pids_naming(ddir):
            try:
                fd = os.pidfd_open(pid)
                try:
                    proc = '/proc/%d' % pid
                    if os.stat(proc).st_uid != UID:
                        continue
                    with open(proc + '/cmdline', 'rb') as f:
                        argv = f.read().split(b'\0')
                    with open(proc + '/environ', 'rb') as f:
                        tagged = marker in f.read().split(b'\0')
                    if not tagged:
                        continue
                    if role is not None and not any(role_paths.get(arg) == role for arg in argv):
                        continue
                    live.append(pid)
                    if terminate:
                        signal.pidfd_send_signal(fd, signal.SIGTERM)
                        record(event='smoke_term', pid=pid, what=role)
                finally:
                    os.close(fd)
            except (FileNotFoundError, ProcessLookupError):
                continue
        return live

    for role in ('entry', 'job'):
        visit(role, terminate=True)
        for _ in range(24):
            time.sleep(5)
            if not visit(role if role == 'entry' else None):
                break
    left = visit()
    record(event='smoke_stopped', left=left)
    return not left and log_ok


def wait_card(exclude):
    while True:
        cs = cards()
        STATE['cards'] = {b: {k: v[k] for k in ('free', 'own', 'others', 'mps', 'qualifies')} for b, v in cs.items()}
        STATE['cards_t'] = time.strftime('%Y-%m-%dT%H:%M:%S%z')
        save()
        for b in CARDS:  # v2: GPU1 only
            if b in cs and cs[b]['qualifies'] and b not in exclude():
                return b
        time.sleep(POLL_CARD_S)


def run_ids(arm):
    """v5: the arm's run identities in start order (start checks first)."""
    return [ATTEMPT]


def expected_release(arm):
    """v5: the one line the lead's release for this arm must be, built from the pinned start-script SHA-256s."""
    parts = ['RELEASE', arm]
    for rid in run_ids(arm):
        parts += [rid, SHAS['%s/%s/start_241.sh' % (BUS.replace(':', '_'), rid)]]
    return ' '.join(parts) + '\n'


def wait_release(arm):
    """v5: True once W/release/<arm> is the expected line, written after this watcher started, a regular file of this account; False after a hold."""
    p = os.path.join(W, 'release', arm)
    while True:
        try:
            info = os.lstat(p)
        except FileNotFoundError:
            STATE[arm].update(phase='waiting_release', release_expected=expected_release(arm).strip())
            save()
            time.sleep(POLL_CARD_S)
            continue
        problems = []
        if not stat.S_ISREG(info.st_mode):
            problems.append('not a regular file')
        if info.st_uid != UID:
            problems.append('not this account\'s file')
        if info.st_mtime < STARTED:
            problems.append('written before this watcher started')
        text = open(p, 'rb').read(4096).decode('utf-8', 'replace') if not problems else ''
        if not problems and text != expected_release(arm) and expected_release(arm).startswith(text):  # r2: empty or partial: a write in progress
            STATE[arm].update(phase='waiting_release', release_partial_bytes=len(text))
            save()
            time.sleep(POLL_CARD_S)
            continue
        if not problems and text != expected_release(arm):
            problems.append('content is not the expected line')
        if problems:
            hold(arm, 'release token refused: %s' % '; '.join(problems))
            return False
        STATE[arm].update(phase='released', release=text.strip(), release_t=time.strftime('%Y-%m-%dT%H:%M:%S%z'))
        save()
        log(event='released', arm=arm, line=text.strip())
        return True


def gate(arm):
    """v5: the record of the job before this arm once it shows success and its job and every process naming its deploy folder are gone;
    None after a hold.  While the record is absent the job must stay alive (supplement 08)."""
    dir_name = GATE_DIR[arm]
    pid_path = '%s/%s/code/job/job.pid' % (H, dir_name)
    pid = int(open(pid_path).read().strip())
    last_blockers = None
    while True:
        kind, why, rec = job_record(dir_name)
        if kind == 'hold':
            hold(arm, why, rec)
            return None
        alive = job_alive(pid, dir_name)
        if kind == 'absent' and not alive:
            if job_record(dir_name)[0] == 'absent':
                hold(arm, '%s job %d gone without an end record' % (dir_name, pid))
                return None
            continue
        if kind == 'malformed' and not alive:  # r2: the job is gone, so the record is final: read once more
            again = job_record(dir_name)
            if again[0] == 'malformed':
                hold(arm, again[1])
                return None
            continue
        blockers = own_pids_naming('%s/%s/code' % (H, dir_name)) if kind == 'success' and not alive else []
        if kind == 'success' and not alive and not blockers:
            STATE[arm].update(gate_ok=time.strftime('%Y-%m-%dT%H:%M:%S%z'), gate_blockers=[])
            save()
            log(event='gate_ok', arm=arm, gate=dir_name, state=rec['state'])
            return rec
        shown = [[p, cmd[:200]] for p, cmd in blockers[:5]]  # r2: why a finished gate still waits
        if shown != last_blockers:
            if shown:
                log(event='gate_blocked', arm=arm, gate=dir_name, blockers=shown)
            last_blockers = shown
        STATE[arm].update(phase='waiting_gate', gate=dir_name, gate_record=kind, gate_job_alive=alive, gate_blockers=shown,
                          gate_checked=time.strftime('%Y-%m-%dT%H:%M:%S%z'))
        save()
        time.sleep(POLL_CARD_S)


def do_arm(arm, exclude):
    st = STATE[arm]
    for tag in TAGS[arm]:
        st.update(phase='waiting_card', smoke_tag=tag); save()
        bus = wait_card(exclude)
        run_id = 'cl417-%s-smoke%s-s20261007-%s' % (arm, tag, VERSION)
        sdir = '%s/smoke/%s_%s' % (H, ARM_DIR[arm], tag)
        st.update(phase='smoke', smoke_bus=bus, smoke_run=run_id, smoke_start=time.strftime('%Y-%m-%dT%H:%M:%S%z')); save()
        # Check the kernel and interpreter before starting a job that may need cleanup.
        fd = os.pidfd_open(os.getpid())
        try:
            signal.pidfd_send_signal(fd, 0)
        finally:
            os.close(fd)
        attempt = os.urandom(16).hex()
        try:
            pid, stops = run_start(bus, run_id, attempt)
            if stops or not pid:
                raise RuntimeError('smoke start script stopped: %s' % stops)
            t0, rows = time.time(), 0
            while True:
                time.sleep(POLL_SMOKE_S)
                rows = step_rows(sdir + '/runtime')
                term = terminal(sdir + '/code')
                st['smoke_steps'] = rows; save()
                if rows >= SMOKE_STEPS or term or time.time() - t0 > SMOKE_TIMEOUT_S:
                    break
            if rows >= SMOKE_STEPS and not term:
                clean = stop_smoke(sdir + '/code', attempt)
                peak, med, n = peak_and_steps(sdir + '/code', sdir + '/runtime')
                st.update(smoke_peak_used_mib=peak, smoke_step_median_s=med, smoke_timing_rows=n, smoke_minutes=round((time.time() - t0) / 60, 1),
                          smoke_stopped_clean=clean); save()
                log(event='smoke_passed', arm=arm, bus=bus, steps=rows, peak_used_mib=peak, step_median_s=med)
                if not clean or peak is None or peak > MIN_FREE:
                    st.update(phase='held', why='smoke processes left or peak %r above %d' % (peak, MIN_FREE)); save()
                    return None
                break
            if term and term.get('state') in ('stopped_card', 'never_started') and rows == 0:
                log(event='smoke_card_stop', arm=arm, tag=tag, state=term.get('state'), reason=term.get('reason'))
                continue
            if not term:
                stop_smoke(sdir + '/code', attempt)
            st.update(phase='held', why='smoke ended before %d steps: %s' % (SMOKE_STEPS, (term or {}).get('state', 'timeout'))); save()
            return None
        except Exception:
            try:
                clean = stop_smoke(sdir + '/code', attempt)
            except Exception as again:
                print('smoke cleanup could not be verified: %r' % (again,), file=sys.stderr, flush=True)
            else:
                try:
                    log(event='smoke_stopped_after_exception', arm=arm, tag=tag, clean=clean)
                except OSError as again:
                    print('smoke cleanup receipt unavailable: %r' % (again,), file=sys.stderr, flush=True)
            raise
    else:
        if TAGS[arm]:  # v5: an arm without start checks goes straight on
            st.update(phase='held', why='every start check stopped on the card'); save()
            return None
    st.update(phase='waiting_card_for_launch'); save()
    bus = wait_card(exclude)
    run_id = run_ids(arm)[0]
    st.update(phase='launching', bus=bus, run_id=run_id); save()
    pid, stops = run_start(bus, run_id)
    if stops or not pid:
        st.update(phase='held', why='arm start script stopped: %s' % stops); save()
        return None
    time.sleep(120)
    term = terminal('%s/%s/code' % (H, ARM_DIR[arm]))
    if term:
        st.update(phase='held', why='arm job ended at start: %s' % term.get('state'), terminal=term); save()
        return None
    st.update(phase='launched', job_pid=pid, launched_at=time.strftime('%Y-%m-%dT%H:%M:%S%z')); save()
    log(event='arm_launched', arm=arm, bus=bus, job_pid=pid)
    return bus


def main():
    if DRY:
        print(json.dumps(cards(), indent=1, sort_keys=True))
        for rel in sorted(SHAS):
            script(rel.split('/')[0].replace('_', ':', 2), rel.split('/')[1])
        for arm in ('mx',):
            print('release line for %s: %s' % (arm, expected_release(arm).strip()))
        print('shadow W5 dry: mx only; synthetic predecessor and shadow release')
        return
    arm = 'mx'
    try:
        log(event='watch_start', pid=os.getpid(), version='v5r3')
        save()
        for arm in ('mx',):
            if gate(arm) is None or not wait_release(arm):
                return
            if do_arm(arm, exclude=lambda: set()) is None:
                hold(arm, 'the arm did not launch: %s' % STATE[arm].get('why'))
                return
    except Exception as exc:
        hold(arm, 'exception: %s' % repr(exc)[:300])
        return
    try:  # r2: both arms launched; a failure to write the end line is not an alert
        log(event='watch_end', mx=STATE['mx'].get('phase'))
        save()
    except Exception as exc:
        print('watch_end not written: %r' % (exc,), file=sys.stderr, flush=True)


if __name__ == '__main__':
    SHADOW = runpy.run_path(os.path.join(H, 'control', 'shadow_proc.py'))
    BRIDGE = SHADOW['Bridge'](H)
    main()
