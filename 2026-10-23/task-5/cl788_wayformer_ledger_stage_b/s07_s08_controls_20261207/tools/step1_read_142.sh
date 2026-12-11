#!/usr/bin/env bash
set -eu
echo "STEP1_AT $(date --iso-8601=seconds)"
nvidia-smi -L
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader,nounits
ps -o pid,ppid,etimes,lstart,args -p 988286,632320 | cut -c1-400 || true
df -B1 /tmp3
grep -E 'MemTotal|MemAvailable' /proc/meminfo
ls -l --time-style=full-iso /tmp3/thsxw_wf/train/formal-s20261007-v1/checkpoints /tmp3/thsxw_wf/train/formal-s20261008-v1/checkpoints
ls -la --time-style=full-iso /tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007
for d in controls_s07_20261207_01 controls_s08_20261207_01 cl137wf_s07_20261207_01; do
  if [ -e "/tmp3/thsxw_wf/cl788/$d" ]; then echo "STEP1_TARGET_EXISTS $d"; else echo "STEP1_TARGET_ABSENT $d"; fi
done
nice -n 15 ionice -c 2 -n 7 /usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
from hashlib import sha256
from datetime import datetime
import ctypes, json, os
EXPECTED = {'checkpoint_07': {'epoch': 150, 'path': '/tmp3/thsxw_wf/train/formal-s20261007-v1/checkpoints/epoch=150-b0f892601a67d454b.ckpt', 'sha256': '1ed3f76a4214269f7747a1ed8fc7f471424283b3fe13979ca42d585a2f3cd98f'}, 'checkpoint_08': {'epoch': 150, 'path': '/tmp3/thsxw_wf/train/formal-s20261008-v1/checkpoints/epoch=150-b38af0583069d4375.ckpt', 'sha256': '112099a1fc6f7e1a8368616cf1ea99ed418860bde45c550aedfb959f941f33d5'}, 'checkpoint_08_in_bindings_07': None, 'model_check_07': {'path': '/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/model_check.json', 'sha256': '97f64e1c81d4a51324d79cbf19beb81ced8a31ca886a6f85e55d3db6fa314dd2'}, 'model_check_08': {'path': '/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/model_check.json', 'sha256': '836128f6a8beec21a451f7bc329723404a18e780ab8def389f992a68b9a65a41'}, 'final_checkpoint_07': {'path': '/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/final_checkpoint.json', 'sha256': '4646ee7e858e437c130b164d7b1d47dbd6a0258c1e104452a1ef4cd8c09600ea'}, 'formal_header_07': {'path': '/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/formal/HEADER.json', 'sha256': 'cb7754bba1cf8f3278c03325d96041d6cd7d06951864b46f24a773e73dee75f2'}, 'formal_index_07': {'path': '/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007/formal/INDEX.json', 'sha256': 'e1ff1f4510f132a03680f6be09d0fa871a5b8409fe65965e43e478497bf14a59'}, 'delivery_07_local_sha256': 'cd018fd14de36df110050d3cab096634a37b366cf8da608b7fda668f7c005d84', 'delivery_08': {'path': '/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261008/DELIVERY.json', 'sha256': 'c3e934b67efe7770ce98ce75d740edd2a9d354abded27f3e43a2df8633764fe4'}, 'cache_index': {'path': '/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive/INDEX.json', 'sha256': '7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'}, 'preflight': {'path': '/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/input_check/INPUT_PREFLIGHT.json', 'sha256': 'da21e253076a4d6e6415bf75ed3000514ae3adf9ef559cc9bf0e9484b27f16f9'}, 'speed': {'path': '/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/input_check/SPEED_WINDOWS.json', 'sha256': '3a290e5b9b2dbb20413ebce8f95c442515db4c54fdc43f1be7e614c8e2f0b30e'}}
def now(): return datetime.now().astimezone().isoformat(timespec='seconds')
def fsha(p):
    h = sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 24), b''): h.update(chunk)
    return h.hexdigest()
def emit(tag, value): print(tag, json.dumps(value, sort_keys=True, ensure_ascii=False), flush=True)
MIG = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
lib = ctypes.CDLL('libnvidia-ml.so.1')
def call(name, args, types):
    f = getattr(lib, name); f.argtypes = types; f.restype = ctypes.c_int
    rc = f(*args)
    if rc: raise RuntimeError((name, rc))
call('nvmlInit_v2', [], [])
try:
    h = ctypes.c_void_p()
    call('nvmlDeviceGetHandleByUUID', [MIG.encode(), ctypes.byref(h)], [ctypes.c_char_p, ctypes.POINTER(ctypes.c_void_p)])
    class M(ctypes.Structure): _fields_ = [('total', ctypes.c_ulonglong), ('free', ctypes.c_ulonglong), ('used', ctypes.c_ulonglong)]
    m = M(); call('nvmlDeviceGetMemoryInfo', [h, ctypes.byref(m)], [ctypes.c_void_p, ctypes.POINTER(M)])
    emit('STEP1_MIG_MEMORY', dict(at=now(), uuid=MIG, total=m.total, free=m.free, used=m.used))
finally:
    call('nvmlShutdown', [], [])
files = {}
for label in ('checkpoint_07', 'checkpoint_08', 'model_check_07', 'model_check_08', 'final_checkpoint_07',
              'formal_header_07', 'formal_index_07', 'delivery_08', 'cache_index', 'preflight', 'speed'):
    row = EXPECTED[label]; p = Path(row['path'])
    obs = fsha(p) if p.is_file() else None
    files[label] = dict(path=str(p), exists=p.is_file(), bytes=p.stat().st_size if p.is_file() else None,
                        mtime=datetime.fromtimestamp(p.stat().st_mtime).astimezone().isoformat(timespec='seconds') if p.is_file() else None,
                        expected=row['sha256'], observed=obs, match=obs == row['sha256'])
emit('STEP1_FILES', files)
seed07 = Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261007')
deliveries = []
for p in sorted(seed07.glob('*DELIVERY*.json')):
    s = fsha(p); deliveries.append(dict(path=str(p), sha256=s, matches_local_s07_delivery=s == EXPECTED['delivery_07_local_sha256']))
emit('STEP1_SEED07_DELIVERY_FILES', deliveries)
for label in ('model_check_07', 'model_check_08'):
    p = Path(EXPECTED[label]['path'])
    if p.is_file():
        v = json.loads(p.read_bytes())
        emit('STEP1_' + label.upper(), dict(keys=sorted(v), model=v.get('model')))
for label in ('final_checkpoint_07', 'formal_header_07'):
    p = Path(EXPECTED[label]['path'])
    if p.is_file(): emit('STEP1_' + label.upper(), json.loads(p.read_bytes()))
root = Path('/tmp3/thsxw_wf/cl788/controls_s06_20261205_01')
inv = []
for p in sorted(root.rglob('*')):
    if p.is_file():
        st = p.stat()
        inv.append(dict(path=str(p), bytes=st.st_size, sha256=fsha(p), mtime=datetime.fromtimestamp(st.st_mtime).astimezone().isoformat(timespec='seconds')))
emit('STEP1_S06_CONTROL_ROOT', dict(root=str(root), files=len(inv), newest_mtime=max(x['mtime'] for x in inv) if inv else None, inventory=inv))
speed = json.loads(Path(EXPECTED['speed']['path']).read_bytes())
cache = json.loads(Path(EXPECTED['cache_index']['path']).read_bytes())
cache_by = {f"{r['key']['recording_id']}|{r['key']['anchor_us']}|{r['key']['center_id']}": r for r in cache['windows']}
ip = Path(EXPECTED['formal_index_07']['path'])
avail = int([l.split()[1] for l in open('/proc/meminfo') if l.startswith('MemAvailable:')][0]) * 1024
size = ip.stat().st_size
emit('STEP1_LEDGER_INDEX_SIZE', dict(path=str(ip), bytes=size, mem_available=avail))
if avail < 6 * size:
    emit('STEP1_REPLACEMENT_COUNT_SKIPPED', dict(reason='MemAvailable below 6x index size'))
else:
    idx = json.loads(ip.read_bytes())
    led_by = {f"{r['key']['recording_id']}|{r['key']['anchor_us']}|{r['key']['center_id']}": r for r in idx['windows']}
    rows = []
    for sr in speed:
        sid = sr['id']; c = cache_by[sid]; l = led_by.get(sid)
        occ = sum(x is not None for x in c['slot_ids']) - 1
        kinds = [a['kind'] for a in l['actions']] if l else []
        rows.append(dict(id=sid, window_id=c['window_id'], in_ledger=l is not None, occupancy=occ, L_w=len(c['candidate_ids']),
                         ledger_L_w=len(l['candidate_ids']) if l else None,
                         identities_equal=bool(l) and l['slot_ids'] == c['slot_ids'] and l['candidate_ids'] == c['candidate_ids'] and l['window_id'] == c['window_id'],
                         S0=kinds.count('S0'), D=kinds.count('D'), R=kinds.count('R'), expected_R=31 * len(c['candidate_ids']),
                         batches=len(l['batches']) if l else None))
    emit('STEP1_SPEED_REPLACEMENTS', dict(speed_windows=len(speed), ledger_windows=len(idx['windows']),
         total_R=sum(r['R'] for r in rows), total_expected_R=sum(r['expected_R'] for r in rows),
         all_in_ledger=all(r['in_ledger'] for r in rows), all_identities_equal=all(r['identities_equal'] for r in rows),
         all_full=all(r['occupancy'] == 31 for r in rows), all_R_equal_31L=all(r['R'] == r['expected_R'] for r in rows),
         min_L_w=min(r['L_w'] for r in rows), max_L_w=max(r['L_w'] for r in rows), rows=rows))
emit('STEP1_DONE', dict(at=now()))
PY
