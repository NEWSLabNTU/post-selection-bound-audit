nvidia-smi --query-gpu=index,uuid,memory.used,memory.total,utilization.gpu --format=csv,noheader
# Read-only readings of 118 for the seed 20261008 launcher (dispatch 200c9c2e, "Read-only readings of 118 (step 1)").
# Reads only inside the dispatch's READ paths, plus df/free/nproc/ps/nvidia-smi. Writes nothing, signals nothing.
echo "=== compute apps"; nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
echo "=== time $(date --iso-8601=seconds) boot $(cat /proc/sys/kernel/random/boot_id)"
echo "=== host"; uname -r; nproc; free -b; python3 --version; /home/thsxw/cl820/cl823/venv/bin/python --version
echo "=== df"; df -B1 / /home /mnt/renegade
echo "=== ps"; ps -u thsxw -o pid,ppid,lstart,etime,pcpu,args | grep -E 'PID|train_seed|seed_worker|seed_control|run_serial|run_seed08|waiter' | grep -v grep | cut -c1-400
python3 -B - <<'PY'
import datetime, hashlib, json, os, re
from pathlib import Path
R = Path('/home/thsxw/ndpnet_womd_prep_20261202')
C = Path('/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final')
D = Path('/home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007')
S = Path('/mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store')
def iso(t):
    return datetime.datetime.fromtimestamp(t).astimezone().isoformat()
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(8 << 20), b''):
            h.update(b)
    return h.hexdigest()
out = {}
files = [R / 'two_seed_launcher/train_seed.py', R / 'two_seed_launcher/run_serial.sh', R / 'ndpnet/formal/train_womd.py',
         R / 'ndpnet/formal/womd_data.py', R / 'full_build_receipt.json', C / 'order_20261006.jsonl',
         C / 'order_20261007.jsonl', C / 'order_20261008.jsonl']
out['sha256'] = {str(p): [sha(p), p.stat().st_size, iso(p.stat().st_mtime), iso(p.stat().st_ctime)] for p in files}
out['R_listing'] = sorted(x.name for x in R.iterdir())
out['formal_listing'] = sorted(x.name for x in (R / 'ndpnet/formal').iterdir())
out['deps_listing'] = sorted(x.name for x in (R / 'deps').iterdir()) if (R / 'deps').is_dir() else 'ABSENT'
out['launcher_listing'] = sorted(x.name for x in (R / 'two_seed_launcher').iterdir())
out['formal_08_exists'] = (R / 'formal_08').exists()
out['seed08_launcher_exists'] = (R / 'seed08_launcher').exists()
out['tmp_cache'] = {n: (R / n).exists() for n in ('tmp', 'cache')}
idl = (R / 'formal_06_07/identity.log').read_text(errors='replace').splitlines()
out['identity_log'] = {'mtime': iso((R / 'formal_06_07/identity.log').stat().st_mtime), 'first': idl[:6], 'last': idl[-6:],
                       'store_sha': {l.split()[1]: l.split()[2] for l in idl if l.startswith('STORE_SHA ')}}
rec = json.loads((R / 'full_build_receipt.json').read_text())
out['receipt_keys'] = sorted(rec.keys())
stores = []
for row in rec['shards']:
    p = S / (row['root_id'] + '.sqlite')
    st = p.stat()
    stores.append([row['root_id'], row['bytes'], row['sha256'], st.st_size, iso(st.st_mtime), iso(st.st_ctime)])
out['stores'] = stores
out['supervisor_06_07'] = (R / 'formal_06_07/supervisor.log').read_text(errors='replace')[-3000:]
g = R / 'formal_06_07/20261007/gpu_memory.jsonl'
out['ndp07_last_memory'] = g.read_text().splitlines()[-1] if g.exists() else 'ABSENT'
lg = R / 'formal_06_07/20261007.log'
with lg.open('rb') as f:
    f.seek(max(0, lg.stat().st_size - 65536)); t = f.read().decode('utf-8', 'replace')
out['ndp07_last_update'] = (re.findall(r'ADAMW_UPDATED ([^\r\n]+)', t)[-1:], iso(lg.stat().st_mtime))
out['dense_supervisor_tail'] = (D / 'formal_supervisor.log').read_text(errors='replace')[-1500:]
out['dense_supervisor_launch'] = (D / 'formal_supervisor.launch.json').read_text()
out['dense07_epochs'] = sum(1 for l in (D / 'formal_20261007.log').read_text(errors='replace').splitlines()
                            if l.startswith('{') and '"seconds"' in l)
out['dense06_receipt'] = (D / 'formal_20261006.complete.json').read_text()
r7 = D / 'formal_20261007.complete.json'
out['dense07_receipt'] = r7.read_text() if r7.exists() else 'ABSENT'
print('READ118 ' + json.dumps(out))
PY
