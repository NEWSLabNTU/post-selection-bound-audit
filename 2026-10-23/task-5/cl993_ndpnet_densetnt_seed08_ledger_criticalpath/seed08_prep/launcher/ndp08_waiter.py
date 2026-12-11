"""Start NDPNet seed 20261008 on 118 GPU1 once DenseTNT 20261007 has a valid completion receipt and GPU1 is free.

Run detached by deploy_ndp08.sh: python3 -I -B ndp08_waiter.py <config json>. Standard library only.
Order: refuse unless the config binds GPU1, the guards hold and the input identity holds -> record resources -> wait
(no time limit; bounded by the
life of the DenseTNT supervisor) for formal_20261007.complete.json -> check it -> wait while GPU1 has a compute process
-> optional bounded pre-step named in the config -> check input identity -> guards again -> record resources ->
mkdir the output root, write identity.log, start run_seed08.sh in its own session -> record its identity -> exit.
Every state change goes to state/waiter.log with the time. Nothing is written under formal_06_07 or
serial_20261006_20261007; no process is signalled.
Exit codes: 0 started; 2 refused before waiting (card, guard or input identity); 3 receipt failed its check; 4 DenseTNT supervisor ended without a
receipt; 5 input identity or guard failed at start; 6 pre-step digest mismatch; 1 uncaught error (CRASH event).
"""
import datetime
import hashlib
import json
import os
import subprocess
import sys
import time
import traceback
from pathlib import Path

GPU1 = 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8'
R = Path('/home/thsxw/ndpnet_womd_prep_20261202')
C = Path('/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final')
S = Path('/mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store')
D = Path('/home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007')
HERE = Path(__file__).resolve().parent
STATE = HERE / 'state'
OUT = R / 'formal_08'
SEED = 20261008
RECEIPT = D / 'formal_20261007.complete.json'
WEIGHT = D / 'formal_20261007' / 'last.pt'
SUPERVISOR = D / 'formal_supervisor.launch.json'
EXPECTED_RUN = dict(seed=20261007, order_sha256='2aaba10e6c563ce7fbffa5faf46c7e20958ba2384c03d7ce9c3c77813dafc611',
                    members=387903, batch_size=16, updates_per_epoch=24244)

cfg_path = Path(sys.argv[1])
cfg_raw = cfg_path.read_bytes()
cfg = json.loads(cfg_raw)
POLL = float(cfg['poll_seconds'])
STATE.mkdir(exist_ok=True)
log = (STATE / 'waiter.log').open('a', encoding='utf-8', buffering=1)


def now():
    return datetime.datetime.now().astimezone().isoformat()


def say(event, **fields):
    log.write(json.dumps(dict(time=now(), event=event, **fields), sort_keys=True) + '\n')


def crash(kind, value, tb):  # any uncaught error: recorded in waiter.log, then the default exit status 1
    say('CRASH', error=''.join(traceback.format_exception(kind, value, tb))[-3000:])
    say('EXIT', code=1)
    sys.__excepthook__(kind, value, tb)


sys.excepthook = crash


def boot():
    return Path('/proc/sys/kernel/random/boot_id').read_text().strip()


def start_ticks(pid):
    st = Path(f'/proc/{pid}/stat').read_text()
    return st[st.rindex(')') + 2:].split()[19]


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(8 << 20), b''):
            h.update(b)
    return h.hexdigest()


def smi(*args):
    argv = ['nvidia-smi', *args, '--format=csv,noheader']
    try:
        return subprocess.run(argv, capture_output=True, text=True, timeout=60)
    except subprocess.TimeoutExpired:  # treated as "card state unknown": busy while waiting, refusal at the checks
        return subprocess.CompletedProcess(argv, -9, '', 'nvidia-smi timed out after 60 s')


def gpu_index(uuid):
    r = smi('--query-gpu=index,uuid')
    for line in r.stdout.splitlines():
        idx, u = [x.strip() for x in line.split(',')]
        if u == uuid:
            return idx
    return None


def gpu1_apps():
    r = smi('--query-compute-apps=gpu_uuid,pid,used_memory')
    if r.returncode != 0:
        return ['nvidia-smi rc %d' % r.returncode]
    return sorted(x.strip() for x in r.stdout.splitlines() if x.strip().startswith(GPU1))


def resources(stage):
    vols = {}
    for v in ('/', '/home', '/mnt/renegade'):
        s = os.statvfs(v)
        vols[v] = s.f_bavail * s.f_frsize
    mem = {l.split(':')[0]: l.split()[1] for l in Path('/proc/meminfo').read_text().splitlines()
           if l.split(':')[0] in ('MemTotal', 'MemAvailable', 'SwapFree')}
    gpu = smi('--query-gpu=index,uuid,memory.used,memory.total,utilization.gpu').stdout.strip().splitlines()
    say('RESOURCES', stage=stage, available_bytes=vols, meminfo_kB=mem, cpu_count=os.cpu_count(), gpu=gpu)


def seed08_processes():
    found = []
    for pid in os.listdir('/proc'):
        if not pid.isdigit() or int(pid) == os.getpid():
            continue
        try:
            argv = Path(f'/proc/{pid}/cmdline').read_bytes().split(b'\0')
        except OSError:
            continue
        if any(a.endswith(b'train_seed.py') or a.endswith(b'run_seed08.sh') for a in argv) and b'20261008' in argv:
            found.append(int(pid))
    return found


def guards():
    problems = []
    if OUT.exists():
        problems.append(f'output root exists: {OUT}')
    if seed08_processes():
        problems.append(f'seed 20261008 process running: {seed08_processes()}')
    return problems


def refuse(code, event, **fields):
    say(event, **fields)
    say('EXIT', code=code)
    raise SystemExit(code)


def supervisor_alive(info):
    try:
        return start_ticks(info['pid']) == info['start_ticks'] and boot() == info['boot']
    except (FileNotFoundError, ProcessLookupError):
        return False


def check_receipt():
    problems = []
    for attempt in range(12):  # the supervisor writes the receipt with json.dump; a read may catch it half written
        try:
            rec = json.loads(RECEIPT.read_text())
            break
        except ValueError:
            time.sleep(5)
    else:
        return None, ['receipt is not valid JSON after 12 reads 5 s apart']
    want = dict(epoch=30, run=EXPECTED_RUN, adam_max_step=30 * EXPECTED_RUN['updates_per_epoch'], exit_code=0)
    for k, v in want.items():
        if rec.get(k) != v:
            problems.append(f'{k}: {rec.get(k)!r} != {v!r}')
    if not WEIGHT.exists():
        problems.append(f'weight absent: {WEIGHT}')
    else:
        if rec.get('bytes') != WEIGHT.stat().st_size:
            problems.append(f'bytes: {rec.get("bytes")} != {WEIGHT.stat().st_size}')
        d = sha(WEIGHT)
        if rec.get('checkpoint_sha256') != d:
            problems.append(f'checkpoint_sha256: {rec.get("checkpoint_sha256")} != {d}')
    return rec, problems


def input_identity():
    t0 = time.monotonic()
    problems, read = [], 0
    for p, d in cfg['sha256'].items():
        got = sha(p)
        read += Path(p).stat().st_size
        if got != d:
            problems.append(f'digest {p}: {got} != {d}')
    receipt = json.loads((R / 'full_build_receipt.json').read_text())
    lines = (R / 'formal_06_07/identity.log').read_text(errors='replace').splitlines()
    hashed_from = datetime.datetime.fromisoformat(lines[0].strip()).timestamp()
    hashed = {l.split()[1]: l.split()[2] for l in lines if l.startswith('STORE_SHA ')}
    if len(receipt['shards']) != 100 or 'STORES_VERIFIED 100 %d' % sum(r['bytes'] for r in receipt['shards']) not in lines:
        problems.append('store inventory differs from the 06/07 launch record')
    for row in receipt['shards']:
        st = (S / (row['root_id'] + '.sqlite')).stat()
        if st.st_size != row['bytes'] or hashed.get(row['root_id']) != row['sha256'] or st.st_ctime >= hashed_from:
            problems.append(f'store {row["root_id"]}: size {st.st_size}/{row["bytes"]}, hashed '
                            f'{hashed.get(row["root_id"], "")[:12]}/{row["sha256"][:12]}, ctime {st.st_ctime} vs {hashed_from}')
    return problems, dict(seconds=round(time.monotonic() - t0, 3), bytes_hashed=read, stores=len(receipt['shards']),
                          store_rule='size = build receipt, sha in formal_06_07/identity.log = build receipt, '
                                     'ctime before the hashing began (identity.log line 1)')


say('WAITER_START', pid=os.getpid(), start_ticks=start_ticks(os.getpid()), boot=boot(), config=str(cfg_path),
    config_sha256=hashlib.sha256(cfg_raw).hexdigest(), waiter_sha256=sha(__file__), poll_seconds=POLL)
(STATE / 'waiter.json').write_text(json.dumps(dict(pid=os.getpid(), start_ticks=start_ticks(os.getpid()), boot=boot(),
                                                   time=now())))
if cfg['gpu'] != GPU1:
    refuse(2, 'REFUSED_GPU_NOT_GPU1', gpu=cfg['gpu'])
if gpu_index(cfg['gpu']) != '1':
    refuse(2, 'REFUSED_GPU_INDEX', gpu=cfg['gpu'], index=gpu_index(cfg['gpu']))
g = guards()
if g:
    refuse(2, 'REFUSED_GUARD', problems=g)
problems, info = input_identity()
if problems:
    refuse(2, 'REFUSED_IDENTITY_AT_DEPLOY', problems=problems, identity=info)
say('IDENTITY_AT_DEPLOY_OK', **info)
resources('deploy')
sup = json.loads(SUPERVISOR.read_text())
say('WAITING_RECEIPT', supervisor=sup, receipt=str(RECEIPT))
while not RECEIPT.exists():
    if not supervisor_alive(sup):
        if RECEIPT.exists():
            break
        refuse(4, 'SUPERVISOR_ENDED_WITHOUT_RECEIPT', supervisor=sup)
    time.sleep(POLL)
rec, problems = check_receipt()
if problems:
    refuse(3, 'RECEIPT_FAIL', problems=problems, receipt=rec)
say('RECEIPT_OK', receipt=rec)
last = None
while True:
    apps = gpu1_apps()
    if not apps:
        break
    if apps != last:
        say('GPU1_BUSY', apps=apps)
        last = apps
    time.sleep(POLL)
say('GPU1_FREE')
pre = cfg.get('pre_step')
if pre:
    try:
        pre_digest = sha(pre['path'])
    except OSError as e:
        pre_digest = f'unreadable: {e}'
    if pre_digest != pre['sha256']:
        refuse(6, 'PRE_STEP_DIGEST_MISMATCH', pre_step=pre, found=pre_digest)
    say('PRE_STEP_START', pre_step=pre)
    try:
        r = subprocess.run(['bash', pre['path']], cwd=str(STATE), capture_output=True, timeout=pre['timeout_seconds'])
        say('PRE_STEP_END', rc=r.returncode, stdout_tail=r.stdout.decode('utf-8', 'replace')[-2000:],
            stderr_tail=r.stderr.decode('utf-8', 'replace')[-2000:])
    except subprocess.TimeoutExpired:
        say('PRE_STEP_TIMEOUT', timeout_seconds=pre['timeout_seconds'])
    while gpu1_apps():
        time.sleep(POLL)
problems, info = input_identity()
problems += guards()
if gpu1_apps():
    problems.append(f'GPU1 busy at start: {gpu1_apps()}')
if problems:
    refuse(5, 'IDENTITY_OR_GUARD_FAIL', problems=problems, identity=info)
say('IDENTITY_OK', **info)
resources('start')
OUT.mkdir()
with (OUT / 'identity.log').open('x') as f:
    f.write(json.dumps(dict(time=now(), seed=SEED, gpu=GPU1, runner=str(HERE / 'run_seed08.sh'), sha256=cfg['sha256'],
                            identity=info, receipt07=rec), sort_keys=True) + '\n')
with (OUT / 'supervisor.log').open('x') as out:
    child = subprocess.Popen(['bash', str(HERE / 'run_seed08.sh'), str(OUT), str(C), str(SEED)], stdin=subprocess.DEVNULL,
                             stdout=out, stderr=subprocess.STDOUT, cwd=str(R), start_new_session=True, close_fds=True)
ident = dict(pid=child.pid, start_ticks=start_ticks(child.pid), boot=boot(), time=now())
(OUT / 'supervisor.pid').write_text(str(child.pid) + '\n')
(STATE / 'started.json').write_text(json.dumps(ident))
say('STARTED', supervisor=ident)
say('EXIT', code=0)
