"""CL417 watcher v3 (supplement 07, 2026-11-21): v2 pointed at the restart roots (mx_r2 / my_r2, all data on evo), plus the supplement-08 liveness rule: if M_X's job process is gone
without an end record, write ALERT_mx_job_gone_without_terminal, hold M_Y, exit.
CL417 watcher v2 (supplement 06, 2026-11-20 23:33): M_Y only, GPU1 only, after M_X ends.  v1 (watch_241.py 6eaea9a7...) was stopped
at ~23:38 while M_Y waited for a launch card.  v2 waits for M_X's job end record, then for GPU1 to meet the unchanged seed-2 rule, runs
M_Y's start check on GPU1 (b2, retry b3 on a card stop), then launches M_Y on GPU1.  GPU0 is never used by v2.
v1 description follows.


Both cards are watched.  A card qualifies under the seed-2 (CL128 co-run) start rule, unchanged: memory.total - memory.used >= 16384 MiB,
no MPS on the card, and no process of this account on it (the job's own_process end state).  CL308 runs under this account, so a card
with CL308 on it never qualifies; skillformer is never touched.

M_X first: wait for a qualifying card -> start check there (the arm's own config in a disposable smoke root, run through the generated,
SHA-bound start script) -> once >= 50 optimizer steps are logged, record the step times and the observed GPU peak, then SIGTERM that
smoke run's own processes (only processes of this account whose command line names the smoke deploy dir) -> peak must be <= 16384 MiB
-> launch M_X with the start script bound to a card that qualifies at that moment.  M_Y the same way on a qualifying card other than
the one M_X was launched on (until M_X's job has an end record); it does not wait for M_X to end.  A smoke that ends before 50 steps for a card reason (stopped_card or
never_started) is retried under the next smoke name (b1, b2, b3); any other smoke failure, a peak above the threshold, or an arm job
that ends before training, holds that arm (no retry: an arm identity is used once).  Everything is logged to watch.log / state.json.

  python3 -B -I watch_241.py WATCHDIR [--dry]      (--dry: print the card states and the decision once, act on nothing)"""
import hashlib, json, os, re, signal, subprocess, sys, time

W = sys.argv[1]
DRY = '--dry' in sys.argv
UID = os.getuid()
MIN_FREE = 16384
MPS_NAME = 'nvidia-cuda-mps-server'
CARDS = {'00000000:04:00.0': 1}  # supplement 06: GPU1 only
SCRIPTS = '/home/thsxw/cl417_exposure/ctl/watch3'  # v3: the restart start scripts (out_r2)
ARM_DIR = {'my': 'my_r2'}
H = '/home/thsxw/cl417_exposure'
POLL_CARD_S, POLL_SMOKE_S = 300, 30
SMOKE_STEPS, SMOKE_TIMEOUT_S = 50, 4 * 3600
TAGS = ('b2', 'b3')  # b1 used on GPU0 at 22:14-23:21
SHAS = json.load(open(os.path.join(SCRIPTS, 'SCRIPT_SHA256.json')))


def log(**kw):
    kw['t'] = time.strftime('%Y-%m-%dT%H:%M:%S%z')
    with open(os.path.join(W, 'watch.log'), 'a') as f:
        f.write(json.dumps(kw, sort_keys=True) + '\n')


STATE = {'my': {'phase': 'waiting_mx_end'}}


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
    table = smi([])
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
            uid = os.stat('/proc/%d' % pid).st_uid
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


def run_start(bus, run_id):
    path, rel = script(bus, run_id)
    out = subprocess.run(['bash', '--noprofile', '--norc', path], capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=1800)
    with open(os.path.join(W, 'start_%s.out' % run_id), 'w') as f:
        f.write(out.stdout + '\n--- stderr\n' + out.stderr)
    pid = next((l.split('=', 1)[1] for l in out.stdout.splitlines() if l.startswith('job_pid=')), None)
    stops = [l for l in out.stdout.splitlines() if l.startswith('STOP')]
    log(event='start_script', run_id=run_id, bus=bus, rc=out.returncode, job_pid=pid, stops=stops, script=rel)
    return pid, stops


def terminal(ddir):
    p = os.path.join(ddir, 'job', 'terminal.json')
    return json.load(open(p)) if os.path.exists(p) else None


def step_rows(wd):
    for d, _, fs in os.walk(wd):
        if 'step_log_rank0.jsonl' in fs:
            return sum(1 for _ in open(os.path.join(d, 'step_log_rank0.jsonl')))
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
                r = json.loads(line)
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


def stop_smoke(ddir):
    """SIGTERM the smoke run's own processes: entry first, then the job; only processes of this account naming the smoke deploy dir."""
    for p, cmd in own_pids_naming(ddir):
        if 'train_entry' in cmd or 'entry_launcher' in cmd:
            os.kill(p, signal.SIGTERM)
            log(event='smoke_term', pid=p, what='entry')
    for _ in range(24):
        time.sleep(5)
        if not any('train_entry' in c or 'entry_launcher' in c for _, c in own_pids_naming(ddir)):
            break
    for p, cmd in own_pids_naming(ddir):
        if 'job_formal_local' in cmd:
            os.kill(p, signal.SIGTERM)
            log(event='smoke_term', pid=p, what='job')
    for _ in range(24):
        time.sleep(5)
        if not own_pids_naming(ddir):
            break
    left = own_pids_naming(ddir)
    log(event='smoke_stopped', left=[p for p, _ in left])
    return not left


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


def do_arm(arm, exclude):
    st = STATE[arm]
    for tag in TAGS:
        st.update(phase='waiting_card', smoke_tag=tag); save()
        bus = wait_card(exclude)
        run_id = 'cl417-%s-smoke%s-s20261007-v1' % (arm, tag)
        sdir = '%s/smoke/%s_%s' % (H, ARM_DIR[arm], tag)
        st.update(phase='smoke', smoke_bus=bus, smoke_run=run_id, smoke_start=time.strftime('%Y-%m-%dT%H:%M:%S%z')); save()
        pid, stops = run_start(bus, run_id)
        if stops or not pid:
            st.update(phase='held', why='smoke start script stopped: %s' % stops); save()
            return None
        t0, rows = time.time(), 0
        while True:
            time.sleep(POLL_SMOKE_S)
            rows = step_rows(sdir + '/runtime')
            term = terminal(sdir + '/code')
            st['smoke_steps'] = rows; save()
            if rows >= SMOKE_STEPS or term or time.time() - t0 > SMOKE_TIMEOUT_S:
                break
        if rows >= SMOKE_STEPS and not term:
            peak, med, n = peak_and_steps(sdir + '/code', sdir + '/runtime')
            clean = stop_smoke(sdir + '/code')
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
            stop_smoke(sdir + '/code')
        st.update(phase='held', why='smoke ended before %d steps: %s' % (SMOKE_STEPS, (term or {}).get('state', 'timeout'))); save()
        return None
    else:
        st.update(phase='held', why='three smoke attempts stopped on the card'); save()
        return None
    st.update(phase='waiting_card_for_launch'); save()
    bus = wait_card(exclude)
    run_id = 'cl417-%s-s20261007-v1' % arm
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
        print('dry v3: %d scripts verified; M_Y (my_r2) on GPU1 only, after M_X (mx_r2) ends' % len(SHAS))
        return
    log(event='watch_start', pid=os.getpid(), version='v3')
    save()
    mx_pid = int(open('%s/mx_r2/code/job/job.pid' % H).read().strip())
    while not terminal('%s/mx_r2/code' % H):  # supplement 06: M_Y starts after M_X has ended
        STATE['my']['mx_checked'] = time.strftime('%Y-%m-%dT%H:%M:%S%z'); save()
        time.sleep(POLL_CARD_S)
        try:  # supplement 08: the M_X job must still be alive while it has no end record
            alive = 'job_formal_local.py' in open('/proc/%d/cmdline' % mx_pid, 'rb').read().decode(errors='replace')
        except OSError:
            alive = False
        if not alive and not terminal('%s/mx_r2/code' % H):
            open(os.path.join(W, 'ALERT_mx_job_gone_without_terminal'), 'w').write(time.strftime('%Y-%m-%dT%H:%M:%S%z') + chr(10))
            STATE['my'].update(phase='held', why='M_X job %d gone without an end record' % mx_pid); save()
            log(event='mx_job_gone_without_terminal', pid=mx_pid)
            return
    STATE['my']['mx_terminal'] = terminal('%s/mx_r2/code' % H); save()
    log(event='mx_ended', state=STATE['my']['mx_terminal'].get('state'))
    do_arm('my', exclude=lambda: set())
    log(event='watch_end', my=STATE['my'].get('phase'))
    save()


if __name__ == '__main__':
    main()
