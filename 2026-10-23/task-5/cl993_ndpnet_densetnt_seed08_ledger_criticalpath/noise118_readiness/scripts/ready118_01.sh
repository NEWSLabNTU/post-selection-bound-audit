nvidia-smi --query-gpu=index,name,uuid,memory.used,memory.total,utilization.gpu --format=csv,noheader
# Read-only readiness read for DenseTNT noise on 118 (request relayed 2026-12-13 11:13). Writes nothing, starts and
# signals nothing. Reads: GPU and process state, the 12-11 package folder, the three DenseTNT weights and receipts, the
# native_v1 inputs (every payload is decompressed and hashed against windows.jsonl), versions, free space, NAS listing.
set -u
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
J=/home/thsxw/dense_x118_20261211
B=/home/thsxw/ndpnet_densetnt_dense_linux_20261202
L=/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203
PY=/home/thsxw/cl820/cl823/venv/bin/python
echo "NOW $(date -Is) HOST $(hostname) USER $(id -un) UID $(id -u)"
echo "== compute apps"
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv,noheader
echo "== my python, tmux"
ps -u "$(id -u)" -o pid=,ppid=,etime=,pcpu=,rss=,args= | grep -E "python|tmux" | grep -v grep | cut -c1-230
tmux ls 2>&1 | cut -c1-160
echo "== host"
echo "CPUS $(nproc --all)"; cat /proc/loadavg; free -b | head -2
ps -eo user=,pcpu=,rss=,comm= --sort=-pcpu | head -8
echo "== disk"
df -B1 --output=source,size,used,avail,pcent,target / /home /mnt/renegade /var/tmp "$L"
echo "== package folder $J"
find "$J" -maxdepth 3 -type f -printf '%TY-%Tm-%Td %TH:%TM %s %P\n' | sort -k4
du -sb "$J"
echo "== package digests"
( cd "$J" && sha256sum code/* entry/* sources/densetnt/formal/*.* sources/densetnt/formal/native/*.* sources/densetnt/formal/native/modeling/*.* )
echo "== other noise entries in my named folders"
for d in "$J" /home/thsxw/ndp_hours118_20261211; do find "$d" -maxdepth 4 -name 'n0_*' -printf '%p %s\n'; done
echo "== weights and receipts"
for p in serial_20261006_20261007/formal_20261006 serial_20261006_20261007/formal_20261007 formal_20261008_gpu0; do
  echo "-- $B/$p"; ls -la --time-style=long-iso "$B/$p" | cut -c1-150
done
"$PY" -B - <<'PY'
import gzip, hashlib, importlib, json, time
from pathlib import Path
B = Path('/home/thsxw/ndpnet_densetnt_dense_linux_20261202')
where = {20261006: 'serial_20261006_20261007/formal_20261006', 20261007: 'serial_20261006_20261007/formal_20261007',
         20261008: 'formal_20261008_gpu0'}
for seed, d in where.items():
    hits = sorted(p for p in (B / d).rglob('last.pt')) if (B / d).exists() else []
    print('WEIGHT', seed, 'FOUND', len(hits))
    for p in hits:
        print('WEIGHT', seed, hashlib.sha256(p.read_bytes()).hexdigest(), p.stat().st_size, p)
    rec = sorted(set((B / d).rglob(f'*{seed}*.complete.json')) | set((B / d).parent.glob(f'*{seed}*.complete.json')))
    for p in rec:
        r = json.loads(p.read_text())
        print('RECEIPT', seed, p, json.dumps({k: r.get(k) for k in ('epoch', 'exit_code', 'bytes', 'checkpoint_sha256', 'run')}))
N = Path('/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1')
raw = (N / 'windows.jsonl').read_bytes()
rows = [json.loads(x) for x in raw.decode().splitlines()]
print('WINDOWS_JSONL', hashlib.sha256(raw).hexdigest(), 'rows', len(rows), 'keys', sorted(rows[0]))
t = time.time(); ok = missing = bad = packed = unpacked = 0
for r in rows:
    p = N / r['payload']
    if not p.exists():
        missing += 1; continue
    z = p.read_bytes(); x = gzip.decompress(z); packed += len(z); unpacked += len(x)
    if hashlib.sha256(x).hexdigest() == r['payload_sha256']:
        ok += 1
    else:
        bad += 1
print('PAYLOADS ok', ok, 'missing', missing, 'bad', bad, 'of', len(rows), 'packed_B', packed, 'unpacked_B', unpacked,
      'seconds', round(time.time() - t, 1))
for m in ('numpy', 'torch', 'google.protobuf', 'yaml'):
    try:
        mod = importlib.import_module(m); print('PKG', m, mod.__version__, mod.__file__)
    except Exception as e:
        print('PKG', m, 'MISSING', type(e).__name__, e)
PY
echo "PY_EXIT $?"
echo "== NAS listing (top two levels)"
find "$L" -maxdepth 2 -printf '%y %TY-%Tm-%Td %TH:%TM %s %P\n' 2>&1 | sort -k5 | head -80
echo "END $(date -Is)"
