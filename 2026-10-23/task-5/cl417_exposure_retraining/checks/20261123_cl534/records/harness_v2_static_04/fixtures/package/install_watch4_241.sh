#!/usr/bin/env bash
# CL417 step 4: install and start watcher v4 (M_Y on GPU1, only after M_X v2 finished successfully).  One-shot; plain text.
# NOT TO BE SENT before the reviewer approves its SHA-256.
# Writes only under /home/thsxw/cl417_exposure/ctl/watch4.  The watcher inherits priority 0, as M_X v2 has: v3's installer started it with nice -n 10, and M_Y would have inherited that.
nvidia-smi --query-gpu=index,pci.bus_id,memory.used,memory.total --format=csv,noheader || { echo "STOP: nvidia-smi"; echo "=== end"; exit 3; }
set -u
set -C
export LC_ALL=C
date -Is
H=/home/thsxw/cl417_exposure
W=/home/thsxw/cl417_exposure/ctl/watch4
V3=/home/thsxw/cl417_exposure/ctl/watch3
stop() { echo "STOP: $*"; echo "=== end"; exit 3; }
[ "$(nice)" = 0 ] || stop "priority is not 0"
[ ! -e "$W" ] || stop "$W exists"
if pgrep -u "$(id -un)" -f watch_241 > /dev/null; then stop "a watcher is running"; fi
for p in my_r2/code my_r2/runtime my_r2/prestart smoke/my_r2_b2 smoke/my_r2_b3; do [ ! -e "$H/$p" ] || stop "$p exists"; done
V3_WANT=$(cat <<'V3_SHA_EOF'
7ece89f9e6b8370370a99364816fd0e8241cf5a361d61454051a81c56f94302c  /home/thsxw/cl417_exposure/ctl/watch3/scripts/00000000_04_00.0/cl417-my-s20261007-v1/start_241.sh
68b5b75248b2c90504f38a7c4ea7b64c8ced3ca44f0cdc7f262da96644bb65e4  /home/thsxw/cl417_exposure/ctl/watch3/scripts/00000000_04_00.0/cl417-my-smokeb2-s20261007-v1/start_241.sh
7f7dc4f901621da1a1ccff2ad44bb83d8d1206403f3374f87ae737a020f8b418  /home/thsxw/cl417_exposure/ctl/watch3/scripts/00000000_04_00.0/cl417-my-smokeb3-s20261007-v1/start_241.sh
V3_SHA_EOF
)
printf '%s\n' "$V3_WANT" | sha256sum -c --quiet - || stop "v3's installed scripts differ"
mkdir "$W" "$W/scripts" "$W/scripts/00000000_04_00.0" "$W/scripts/00000000_04_00.0/cl417-my-s20261007-v1" "$W/scripts/00000000_04_00.0/cl417-my-smokeb2-s20261007-v1" "$W/scripts/00000000_04_00.0/cl417-my-smokeb3-s20261007-v1" || stop "mkdir"
cp "$V3/scripts/00000000_04_00.0/cl417-my-smokeb2-s20261007-v1/start_241.sh" "$W/scripts/00000000_04_00.0/cl417-my-smokeb2-s20261007-v1/start_241.sh" < /dev/null || stop "copy cl417-my-smokeb2-s20261007-v1"
cp "$V3/scripts/00000000_04_00.0/cl417-my-smokeb3-s20261007-v1/start_241.sh" "$W/scripts/00000000_04_00.0/cl417-my-smokeb3-s20261007-v1/start_241.sh" < /dev/null || stop "copy cl417-my-smokeb3-s20261007-v1"
cat > "$W/watch_241_v4.py" <<'WATCH_V4_EOF'
"""CL417 watcher v4 (supplement 09 section 2; CL526): v3 with one change of behaviour: M_Y is started only when M_X's terminal record shows
successful completion, state 'completed_finished' (job_formal_local.py:1005, from :770 and :930; train_entry.py:878).  Any other state, an
unreadable or malformed record, or the M_X job gone without a record: write ALERT_mx_not_successful, hold M_Y, exit; nothing is launched.
SCRIPTS is watch4 because the M_Y arm's start script now carries CL526's two records; the two start-check scripts are v3's, same SHAs.
v3 description follows.
CL417 watcher v3 (supplement 07, 2026-11-21): v2 pointed at the restart roots (mx_r2 / my_r2, all data on evo), plus the supplement-08 liveness rule: if M_X's job process is gone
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
import hashlib, json, os, re, signal, stat, subprocess, sys, time

W = sys.argv[1]
DRY = '--dry' in sys.argv
UID = os.getuid()
MIN_FREE = 16384
MPS_NAME = 'nvidia-cuda-mps-server'
CARDS = {'00000000:04:00.0': 1}  # supplement 06: GPU1 only
SCRIPTS = '/home/thsxw/cl417_exposure/ctl/watch4'  # v4: the two start-check scripts as v3; the arm script with CL526's records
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


MX_SUCCESS = 'completed_finished'  # job_formal_local.py:1005 'completed_' + terminal_state; :770 and :930 rc 0 -> 'finished'


def no_duplicate_keys(pairs):
    out = dict(pairs)
    if len(out) != len(pairs):
        raise ValueError('duplicate key')
    return out


def no_constant(name):
    raise ValueError('not JSON: %s' % name)


def mx_record():
    """(kind, why, record); kind is absent, success or hold.  v4: only a whole, well-formed successful record is success."""
    p = '%s/mx_r2/code/job/terminal.json' % H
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
    except Exception as exc:
        return 'hold', 'terminal record unreadable or malformed: %s' % repr(exc)[:200], None
    if not isinstance(rec, dict) or not isinstance(rec.get('state'), str):
        return 'hold', 'terminal record malformed: no state', None
    if rec['state'] != MX_SUCCESS:
        return 'hold', 'M_X ended %r, not %r' % (rec['state'][:80], MX_SUCCESS), rec
    result = rec.get('result')
    if not isinstance(result, dict) or result.get('terminal_state') != 'finished':
        return 'hold', 'terminal record malformed: %s without result.terminal_state finished' % MX_SUCCESS, rec
    return 'success', None, rec


def mx_job_alive(pid):
    """v4: this account's process whose argv holds M_X's own job script path (a reused PID does not count)."""
    try:
        if os.stat('/proc/%d' % pid).st_uid != UID:
            return False
        argv = open('/proc/%d/cmdline' % pid, 'rb').read().split(b'\0')
    except OSError:
        return False
    return ('%s/mx_r2/code/job_formal_local.py' % H).encode() in argv


def hold_mx(why, rec=None):
    """Alert file, M_Y held.  Nothing here launches or signals, also when one of the writes fails."""
    STATE['my'].update(phase='held', why=why, mx_terminal=rec)
    try:
        with open(os.path.join(W, 'ALERT_mx_not_successful'), 'x') as f:
            f.write(time.strftime('%Y-%m-%dT%H:%M:%S%z') + ' ' + why + chr(10))
    except Exception as exc:
        print('alert not written: %r; %s' % (exc, why), file=sys.stderr, flush=True)
    for write in (save, lambda: log(event='mx_not_successful', why=why)):
        try:
            write()
        except Exception as exc:
            print('record not written: %r; %s' % (exc, why), file=sys.stderr, flush=True)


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
        print('dry v4: %d scripts verified; M_Y (my_r2) on GPU1 only, only after M_X (mx_r2) finished successfully' % len(SHAS))
        return
    log(event='watch_start', pid=os.getpid(), version='v4')
    try:  # v4: M_Y only after M_X finished successfully; everything else holds
        save()
        mx_pid = int(open('%s/mx_r2/code/job/job.pid' % H).read().strip())
        while True:
            kind, why, rec = mx_record()
            if kind == 'success':
                break
            if kind == 'hold':
                hold_mx(why, rec)
                return
            STATE['my']['mx_checked'] = time.strftime('%Y-%m-%dT%H:%M:%S%z'); save()
            time.sleep(POLL_CARD_S)
            if not mx_job_alive(mx_pid) and mx_record()[0] == 'absent':  # supplement 08: the job must live while it has no end record
                hold_mx('M_X job %d gone without an end record' % mx_pid)
                return
    except Exception as exc:
        hold_mx('the gate failed: %s' % repr(exc)[:200])
        return
    STATE['my']['mx_terminal'] = rec; save()
    log(event='mx_ended', state=rec['state'])
    do_arm('my', exclude=lambda: set())
    log(event='watch_end', my=STATE['my'].get('phase'))
    save()


if __name__ == '__main__':
    main()
WATCH_V4_EOF
cat > "$W/cpu_probe.py" <<'CPU_PROBE_EOF'
"""CL526 (a): the two CPU dispatch variables and the capability torch reports, in the interpreter that will run the entry.  Prints one line."""
import os
import sys

import torch

state = ['%s=%s' % (k, 'set:%r' % os.environ[k] if k in os.environ else 'unset') for k in ('ATEN_CPU_CAPABILITY', 'MKL_CBWR')]
print(' '.join(state + ['cpu_capability=%s' % torch.backends.cpu.get_cpu_capability(), 'torch=%s' % torch.__version__, 'interpreter=%s' % os.path.realpath(sys.executable)]))
CPU_PROBE_EOF
cat > "$W/SCRIPT_SHA256.json" <<'PINS_EOF'
{
 "00000000_04_00.0/cl417-my-s20261007-v1/start_241.sh": "fd95500e61211271b5fca61d307656300a1d72bf92863b0ef5ab682b3e6b4119",
 "00000000_04_00.0/cl417-my-smokeb2-s20261007-v1/start_241.sh": "68b5b75248b2c90504f38a7c4ea7b64c8ced3ca44f0cdc7f262da96644bb65e4",
 "00000000_04_00.0/cl417-my-smokeb3-s20261007-v1/start_241.sh": "7f7dc4f901621da1a1ccff2ad44bb83d8d1206403f3374f87ae737a020f8b418"
}
PINS_EOF
{
head -n 130 "$V3/scripts/00000000_04_00.0/cl417-my-s20261007-v1/start_241.sh"
cat <<'INSERT_6B_EOF'
echo "=== 6b CL526: CPU record and M_Y rebuild, before the entry (first write: my_r2/prestart)"
CTL=/home/thsxw/cl417_exposure/ctl/watch4
RB=/home/thsxw/cl417_exposure/rebuild_cl526_01
PRE=/home/thsxw/cl417_exposure/my_r2/prestart
PRE_WANT=$(cat <<'PRE_EOF'
76178c94bd47d60ef4dd0a0ed381128a0b7295c3243a15ab56b9fcd0321fe930  /home/thsxw/cl417_exposure/rebuild_cl526_01/bin/diag_init.py
7127b59b35c60d44af221d14d8f43ce7e69fcec339743a439a1c75fedeea6d81  /home/thsxw/cl417_exposure/rebuild_cl526_01/inputs/my.json
3454b2a147f80ef95103e78af9ea32d957f1bfaf9486a665eb28208a263e168d  /home/thsxw/cl417_exposure/ctl/watch4/cpu_probe.py
98c38758bfe7d89b1011e315d9ae58feb5eb9b10c823a6e8048a72b4bac19219  /home/thsxw/cl417_exposure/rebuild_cl526_01/src/entry_budget.py
c9ab6d4a26f023afb3ddd7f59bc6f078eb9613efb12c69ed9aea8e1036bfe400  /home/thsxw/cl417_exposure/rebuild_cl526_01/src/entry_checkpoint.py
b76d053c8725f068c0e6c4022af6288f42412d81a385d31d651454abce8a5d6d  /home/thsxw/cl417_exposure/rebuild_cl526_01/src/entry_config.py
62a54dc1960694a686407b3afe1a95d06b3d95ddeaae0b56e3bd4389ddb0ca5e  /home/thsxw/cl417_exposure/rebuild_cl526_01/src/entry_determinism.py
9f2eff168408ab4be7d8c76fc34fa4ae418d4111f2946de1a64ff5c5f686c5e9  /home/thsxw/cl417_exposure/rebuild_cl526_01/src/entry_env.py
efbefcc96cc3aa4ac6a0834f7d5eca55dd4a7da724d95f37bcd3b7636a403884  /home/thsxw/cl417_exposure/rebuild_cl526_01/src/entry_launcher.py
5a3d366c0061167f4e9a29d427cdbc7a1b45238f720b5b658a28ea7a6f518a7c  /home/thsxw/cl417_exposure/rebuild_cl526_01/src/entry_ledger.py
eff4a9e86df9388795025dac05560312797f2cf0de7dfcf99b7d625f79c61ba0  /home/thsxw/cl417_exposure/rebuild_cl526_01/src/entry_lr_adapter.py
3b6f8a8be796f92ccdb57363304297701caf8f6413ec1d8394a13daf80a788cd  /home/thsxw/cl417_exposure/rebuild_cl526_01/src/entry_samples.py
6dece0b72b716d36dfab7578ee7e75ed32adfe1fff16b031f84888f02fe303c9  /home/thsxw/cl417_exposure/rebuild_cl526_01/src/entry_stop.py
69327cf2c473ca2aba8fdcc0f1451dc16e9e2c71a16e7a735abe55c7ab3bc3be  /home/thsxw/cl417_exposure/rebuild_cl526_01/src/entry_verification.py
71fa2a11b4aea0ebe4d93bf04659a76e2380672a7b9d0ca53589172d3b390f66  /home/thsxw/cl417_exposure/rebuild_cl526_01/src/lineage_check.py
a93c60108867f9b2309cca907f1f9205826f9a92f055a42a175f978b16f71592  /home/thsxw/cl417_exposure/rebuild_cl526_01/src/train_entry.py
PRE_EOF
)
if ! printf '%s\n' "$PRE_WANT" | sha256sum -c --quiet - > /dev/null 2>&1; then echo "STOP: a pre-start program or input differs"; echo "=== end"; exit 3; fi
if [ -e "$PRE" ] || ! mkdir "$PRE" < /dev/null; then echo "STOP: prestart directory exists or cannot be made"; echo "=== end"; exit 3; fi
state_of() { if [ -n "${!1+x}" ]; then printf 'set:%q' "${!1}"; else printf 'unset'; fi; }
CPU=$(timeout 300 env -u ATEN_CPU_CAPABILITY -u MKL_CBWR CUDA_VISIBLE_DEVICES= "$PY" -B -I "$CTL/cpu_probe.py" < /dev/null 2> "$PRE/cpu_probe.err"); rc=$?
CPU_REC="cl526_cpu inherited_ATEN_CPU_CAPABILITY=$(state_of ATEN_CPU_CAPABILITY) inherited_MKL_CBWR=$(state_of MKL_CBWR) at_entry: $CPU"
echo "$CPU_REC"; printf '%s\n' "$CPU_REC" > "$PRE/cpu_probe.txt"
if [ "$rc" -ne 0 ]; then echo "STOP: CPU probe rc $rc"; echo "=== end"; exit 3; fi
case "$CPU" in "ATEN_CPU_CAPABILITY=unset MKL_CBWR=unset cpu_capability=AVX2 torch=2.11.0+cu128 "*) ;; *) echo "STOP: CPU state differs from the 11-22 rebuild"; echo "=== end"; exit 3;; esac
( cd "$RB" && timeout 600 env -u PYTHONPATH -u ATEN_CPU_CAPABILITY -u MKL_CBWR CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261007 PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet CUDA_VISIBLE_DEVICES= nice -n 19 "$PY" -B "$RB/bin/diag_init.py" "$RB/src" "$RB/inputs/my.json" 7127b59b35c60d44af221d14d8f43ce7e69fcec339743a439a1c75fedeea6d81 "$PRE/rebuild" nocuda < /dev/null > "$PRE/rebuild.out" 2> "$PRE/rebuild.err" ); rc=$?
if [ "$rc" -ne 0 ]; then echo "STOP: rebuild rc $rc"; echo "=== end"; exit 3; fi
field() { grep '^DIAG ' "$PRE/rebuild.out" | grep -o "\"$1\": \"\{0,1\}[^\",}]*" | sed "s/^\"$1\": \"\{0,1\}//"; }
PT=$(sha256sum < "$PRE/rebuild/nocuda/initial_model_state.pt" | cut -c1-64)
RB_GOT="param_bytes_sha256=$(field param_bytes_sha256) initial_model_state_sha256=$(field initial_model_state_sha256) file_sha256=$PT seeded_torch_state_sha256=$(field torch_state_sha256) cpu_capability=$(field cpu_capability) torch=$(field torch) num_threads=$(field num_threads)"
RB_WANT="param_bytes_sha256=b8b01e0d7ce9d9a52f36a9d26d915be77ddb3bd0b0f13e132b301bf4a904679e initial_model_state_sha256=24bee7861a57784ddb01181387191a03aef1c721896f4a65705756a7d99f54e7 file_sha256=24bee7861a57784ddb01181387191a03aef1c721896f4a65705756a7d99f54e7 seeded_torch_state_sha256=38f702ea38370770e84faa1415fb8182ded3aa978afc4c9266a375fc91c93b72 cpu_capability=AVX2 torch=2.11.0+cu128 num_threads=24"
RB_REC="cl526_rebuild $RB_GOT"
echo "$RB_REC"
if [ "$RB_GOT" != "$RB_WANT" ]; then echo "STOP: the M_Y rebuild differs from 11-22"; echo "=== end"; exit 3; fi
INSERT_6B_EOF
sed -n '131,7660p' "$V3/scripts/00000000_04_00.0/cl417-my-s20261007-v1/start_241.sh"
cat <<'RECORD_LINE_EOF'
printf '%s\n' "$SNAP" "$CPU_REC" "$RB_REC" > "$DDIR/job/start_gpu.txt" < /dev/null
RECORD_LINE_EOF
tail -n +7662 "$V3/scripts/00000000_04_00.0/cl417-my-s20261007-v1/start_241.sh"
} > "$W/scripts/00000000_04_00.0/cl417-my-s20261007-v1/start_241.sh"
WANT=$(cat <<'INSTALLED_SHA_EOF'
ce7cacdd8eadd7ac42b0068a1307ba52259c49751dac111862dff81515b87fb4  watch_241_v4.py
3454b2a147f80ef95103e78af9ea32d957f1bfaf9486a665eb28208a263e168d  cpu_probe.py
ee8c0720a65ed23693b5c65d418eb8bc30975dec03530a840dd2ac3e016f8e64  SCRIPT_SHA256.json
fd95500e61211271b5fca61d307656300a1d72bf92863b0ef5ab682b3e6b4119  scripts/00000000_04_00.0/cl417-my-s20261007-v1/start_241.sh
68b5b75248b2c90504f38a7c4ea7b64c8ced3ca44f0cdc7f262da96644bb65e4  scripts/00000000_04_00.0/cl417-my-smokeb2-s20261007-v1/start_241.sh
7f7dc4f901621da1a1ccff2ad44bb83d8d1206403f3374f87ae737a020f8b418  scripts/00000000_04_00.0/cl417-my-smokeb3-s20261007-v1/start_241.sh
INSTALLED_SHA_EOF
)
( cd "$W" && printf '%s\n' "$WANT" | sha256sum -c --quiet - ) || stop "installed bytes differ"
echo "installed 6 files as bound"
chmod -R a-w "$W/scripts" "$W/watch_241_v4.py" "$W/cpu_probe.py" "$W/SCRIPT_SHA256.json" || stop "chmod"
python3 -B -I "$W/watch_241_v4.py" "$W" --dry 2>&1 | tail -3
[ "${PIPESTATUS[0]}" = 0 ] || stop "dry run"
cd "$W" || stop "cd"
nohup setsid python3 -B -I "$W/watch_241_v4.py" "$W" > "$W/watch.out" 2> "$W/watch.err" < /dev/null &
WP=$!
echo "$WP" > "$W/watch.pid"
echo "watch_pid=$WP"
sleep 15
echo "watch_priority=$(ps -o ni= -p "$WP" | tr -d ' ')"
cat "$W/state.json"
echo
cat "$W/watch.log"
tail -c 600 "$W/watch.err"
echo "=== end"
