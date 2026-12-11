# CL1008 (dispatch 47fb7702...), side B: 142 waiter for the Wayformer WOMD seed-08 hand-over on GPU1.
# r2 (coordinator science-6, 12-11, after review of c8e55324): only W1 changed.  Supersedes s08_waiter.py (8842c805...).
# W1 run the seed-06 read-only P1 script until its output holds P1_TERMINAL_CKPT_VERIFIED (WAIT_FINAL_RECEIPT = keep
#    waiting; exit 0 without either marker = stop at once).  A nonzero exit is rerun after P1_POLL s (30 s); three
#    nonzero exits in a row stop the chain, the stop record holding the three exit codes; an exit 0 ends the run.
# W2 after W1, GPU1 without compute process; then up to MTR_WINDOW s for side A's launch_a1 directory; if it is (or
#    already was) there, wait for launch_a1/t_release_unix and GPU1 without compute process.
# W3 the 08 read-check script, original bytes: exit 0 and READCHECK_CONTENT_PASS in its output, else stop.
# W4 the 08 launch script, original bytes: nonzero = stop (the manifest test is its own assertion).
# W6 STATUS_DELAY s after W4, the 08 status script once, output logged; exit.
# W5 every stop writes STOP.json (step, exit code, time); no retry, no delete, no script change.
# W7 one instance (run directory created exclusively); detached by the arm command; after the deadline no W3:
#    abandon record, exit.  Before every call the script's sha256 is compared with the manifest; mismatch = stop.
# Signals: none; children are waited for.  GPU state: nvidia-smi query, or a stand-in file (rehearsal only).
# usage: python3 -I -S -B s08_waiter.py --run-dir DIR --manifest JSON [rehearsal overrides, all recorded]
import argparse, datetime, hashlib, json, os, subprocess, sys, time

DEADLINE_DEFAULT = datetime.datetime(2026, 12, 12, 16, 0, 0, tzinfo=datetime.timezone.utc).timestamp()  # 12-13 00:00 +0800
MTR_L_DEFAULT = '/tmp3/thsxw_mtr_formal/throughput06_20261206/launch_a1'

ap = argparse.ArgumentParser()
ap.add_argument('--run-dir', required=True)
ap.add_argument('--manifest', required=True, help='JSON {"p1":{path,sha256},"readcheck":..,"launch":..,"status":..}')
ap.add_argument('--mtr-launch-dir', default=MTR_L_DEFAULT)
ap.add_argument('--deadline-unix', type=float, default=DEADLINE_DEFAULT)
ap.add_argument('--p1-poll', type=float, default=30.0)
ap.add_argument('--gpu-poll', type=float, default=10.0)
ap.add_argument('--mtr-window', type=float, default=180.0)
ap.add_argument('--status-delay', type=float, default=600.0)
ap.add_argument('--gpu-file', default=None, help='rehearsal only: file whose nonblank lines stand for GPU1 compute PIDs')
a = ap.parse_args()

os.mkdir(a.run_dir)  # exclusive: a second instance with the same run directory stops here (W7/M5)
EV = os.path.join(a.run_dir, 'events.jsonl')


def now():
    return time.time()


def stamp(t=None):
    return datetime.datetime.fromtimestamp(now() if t is None else t, datetime.timezone.utc).astimezone().isoformat(timespec='seconds')


def event(kind, **kw):
    kw.update(kind=kind, unix=round(now(), 3), time=stamp())
    with open(EV, 'a') as f:
        f.write(json.dumps(kw, sort_keys=True) + '\n')
        f.flush(); os.fsync(f.fileno())


def stop(step, rc, why):
    rec = {'step': step, 'rc': rc, 'why': why, 'unix': round(now(), 3), 'time': stamp()}
    with open(os.path.join(a.run_dir, 'STOP.json'), 'x') as f:
        json.dump(rec, f, sort_keys=True); f.write('\n')
    event('stop', **rec)
    sys.exit(0)


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


man = json.load(open(a.manifest))
event('start', pid=os.getpid(), argv=sys.argv, params={k: getattr(a, k) for k in vars(a)},
      deadline=stamp(a.deadline_unix), manifest=man, rehearsal=a.gpu_file is not None)


def run(name, step, tag):
    """Run manifest script NAME with bash after its digest check; return (rc, output text)."""
    p, want = man[name]['path'], man[name]['sha256']
    got = sha(p)
    if got != want:
        stop(step, None, 'digest of %s is %s, manifest %s' % (p, got, want))
    out = os.path.join(a.run_dir, '%s.out' % tag)
    event('call', step=step, script=p, sha256=got, out=out)
    with open(out, 'wb') as f:
        rc = subprocess.call(['bash', p], stdout=f, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
    text = open(out, 'rb').read().decode('utf-8', 'replace')
    event('return', step=step, rc=rc, out=out, tail=text[-300:])
    return rc, text


def gpu1_pids():
    """Compute PIDs on GPU1; a failed query counts as busy."""
    if a.gpu_file is not None:
        try:
            return [l.strip() for l in open(a.gpu_file) if l.strip()]
        except OSError as e:
            return ['query-failed: %s' % e]
    try:
        r = subprocess.run(['nvidia-smi', '-i', '1', '--query-compute-apps=pid', '--format=csv,noheader,nounits'],
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
    except OSError as e:
        return ['query-failed: %s' % e]
    text = r.stdout.decode('utf-8', 'replace')
    if r.returncode != 0:
        return ['query-failed rc %d: %s' % (r.returncode, text.strip()[:200])]
    return [l.strip() for l in text.splitlines() if l.strip()]


def check_deadline(step):
    if now() >= a.deadline_unix:
        rec = {'step': step, 'deadline': stamp(a.deadline_unix), 'unix': round(now(), 3), 'time': stamp()}
        with open(os.path.join(a.run_dir, 'ABANDONED.json'), 'x') as f:
            json.dump(rec, f, sort_keys=True); f.write('\n')
        event('abandon', **rec)
        sys.exit(0)


# W1
P1_NONZERO_LIMIT = 3  # coordinator science-6, 12-11: three nonzero exits in a row stop the chain
n = 0
fails = []
while True:
    check_deadline('W1')
    n += 1
    rc, text = run('p1', 'W1', 'W1_p1_last')
    if rc != 0:
        fails.append(rc)
        os.rename(os.path.join(a.run_dir, 'W1_p1_last.out'), os.path.join(a.run_dir, 'W1_p1_nonzero_%d.out' % n))
        event('w1_nonzero', call=n, rc=rc, in_a_row=len(fails))
        if len(fails) >= P1_NONZERO_LIMIT:
            stop('W1', fails, 'P1 script exit nonzero %d times in a row' % len(fails))
        time.sleep(a.p1_poll)  # retry gap after a nonzero exit
        continue
    fails = []  # an exit 0 ends the run of nonzero exits
    if 'P1_TERMINAL_CKPT_VERIFIED' in text:
        os.rename(os.path.join(a.run_dir, 'W1_p1_last.out'), os.path.join(a.run_dir, 'W1_p1_verified.out'))
        event('w1_pass', calls=n)
        break
    if 'WAIT_FINAL_RECEIPT' not in text:
        stop('W1', rc, 'P1 output holds neither P1_TERMINAL_CKPT_VERIFIED nor WAIT_FINAL_RECEIPT')
    time.sleep(a.p1_poll)

# W2
last = None
while True:
    check_deadline('W2')
    pids = gpu1_pids()
    if os.path.isdir(a.mtr_launch_dir):
        event('w2_mtr_present_before_window', gpu1=pids)
        break
    if not pids:
        break
    if pids != last:
        event('w2_wait_gpu1', gpu1=pids); last = pids
    time.sleep(a.gpu_poll)
t0 = now()
present = os.path.isdir(a.mtr_launch_dir)
while not present and now() - t0 < a.mtr_window:
    time.sleep(min(5.0, a.mtr_window))
    present = os.path.isdir(a.mtr_launch_dir)
event('w2_window_end', mtr_launch_dir_present=present, waited_s=round(now() - t0, 1))
if present:
    rel = os.path.join(a.mtr_launch_dir, 't_release_unix')
    last = None
    while True:
        check_deadline('W2')
        pids = gpu1_pids()
        r = os.path.exists(rel)
        if r and not pids:
            break
        if (r, pids) != last:
            event('w2_wait_mtr_release', t_release_present=r, gpu1=pids); last = (r, pids)
        time.sleep(a.gpu_poll)
    event('w2_mtr_released', t_release=open(rel).read().strip())
else:
    pids = gpu1_pids()
    if pids:  # GPU1 taken in the meantime by someone else: wait until free (W2: no W3 with a compute process)
        last = None
        while pids:
            check_deadline('W2')
            if pids != last:
                event('w2_wait_gpu1_after_window', gpu1=pids); last = pids
            time.sleep(a.gpu_poll)
            pids = gpu1_pids()
event('w2_pass', gpu1=gpu1_pids())

# W3
check_deadline('W3')
rc, text = run('readcheck', 'W3', 'W3_readcheck')
if rc != 0:
    stop('W3', rc, 'read-check script exit nonzero')
if 'READCHECK_CONTENT_PASS' not in text:
    stop('W3', rc, 'read-check output lacks READCHECK_CONTENT_PASS')
event('w3_pass')

# W4
rc, text = run('launch', 'W4', 'W4_launch')
if rc != 0:
    stop('W4', rc, 'launch script exit nonzero')
event('w4_pass')

# W6
time.sleep(a.status_delay)
rc, text = run('status', 'W6', 'W6_status')
event('done', status_rc=rc)
