nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
python3 -B - <<'PY'
import hashlib,json,pathlib,sys
p=pathlib.Path('/mnt/evo/thsxw/womd_train/raw/training/SHA256SUMS_RAW_TRAIN.txt')
expected='a330ef4eef148e5a536045d3fe17a72ae3027e9579833372a34d4c370ec0a46c'
actual=hashlib.sha256(p.read_bytes()).hexdigest()
print(json.dumps(dict(binding=str(p),expected_sha256=expected,actual_sha256=actual,match=actual==expected)),flush=True)
if actual!=expected:
    print('STOP: raw manifest SHA binding mismatch; no raw shards read or processed.',flush=True)
    sys.exit(20)
p=pathlib.Path('/home/thsxw/unitraj_formal/code/task_CL129_formal_s20261008/configs/formal-s20261008-v1.json')
expected='27b0ff96ce106289c77d9bd3433bc6f5c7142ae6538a5293e74cecc1c73d8791'
actual=hashlib.sha256(p.read_bytes()).hexdigest()
print(json.dumps(dict(binding=str(p),expected_sha256=expected,actual_sha256=actual,match=actual==expected)),flush=True)
if actual!=expected: sys.exit(21)
print(p.read_text())
p=p.parent.parent
print('DEPLOYMENT_FILES',json.dumps(sorted(x.name for x in p.iterdir())))
print('ENTRY_SHA256',hashlib.sha256((p/'train_entry.py').read_bytes()).hexdigest())
PY
df -B1 /mnt/evo
