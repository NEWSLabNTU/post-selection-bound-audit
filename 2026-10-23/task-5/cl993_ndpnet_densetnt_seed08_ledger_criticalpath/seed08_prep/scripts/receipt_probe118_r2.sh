nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
echo "PROBE_TIME $(date --iso-8601=seconds) boot $(cat /proc/sys/kernel/random/boot_id)"
echo "=== compute apps"; nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
echo "=== ps supervisor 2493035 and worker 2011644"; ps -o pid,lstart,etime,args -p 2493035,2011644 | cut -c1-300
D=/home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007
echo "=== receipt"; ls -l --time-style=full-iso "$D/formal_20261007.complete.json" "$D/formal_20261007/last.pt"; cat "$D/formal_20261007.complete.json"; echo
echo "=== supervisor log tail"; tail -n 8 "$D/formal_supervisor.log"
python3 -I -B - <<'PY'
import datetime, hashlib, json, os, subprocess, time
from pathlib import Path
GPU1 = 'GPU-911e7491-9515-5b40-860a-2a3e24c60be8'
R = Path('/home/thsxw/ndpnet_womd_prep_20261202')
D = Path('/home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007')
RECEIPT = D / 'formal_20261007.complete.json'
WEIGHT = D / 'formal_20261007' / 'last.pt'
SUPERVISOR = D / 'formal_supervisor.launch.json'
EXPECTED_RUN = dict(seed=20261007, order_sha256='2aaba10e6c563ce7fbffa5faf46c7e20958ba2384c03d7ce9c3c77813dafc611',
                    members=387903, batch_size=16, updates_per_epoch=24244)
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
rec, problems = check_receipt()
print('CHECK_RECEIPT', json.dumps(dict(problems=problems, receipt=rec)))
sup = json.loads(SUPERVISOR.read_text())
print('SUPERVISOR', json.dumps(dict(launch=sup, alive=supervisor_alive(sup))))
print('GPU1_INDEX', gpu_index(GPU1))
print('GPU1_APPS', json.dumps(gpu1_apps()))
print('PROBE_END', datetime.datetime.now().astimezone().isoformat())
PY
