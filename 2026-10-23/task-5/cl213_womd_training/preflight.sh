nvidia-smi
set -eu
df -B1 /home/thsxw /mnt/evo
python3 - <<'PY'
import pathlib,json,hashlib
p=pathlib.Path('/home/thsxw/unitraj_formal/code/task_CL129_formal_s20261008/configs/formal-s20261008-v1.json')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='27b0ff96ce106289c77d9bd3433bc6f5c7142ae6538a5293e74cecc1c73d8791'
print('FORMAL_CONFIG '+p.read_text().replace('\n',' '))
l=pathlib.Path('/mnt/evo/thsxw/womd_train/cl211_logs/full_sample_identity_manifest.jsonl')
assert hashlib.sha256(l.read_bytes()).hexdigest()=='9ca2b31fb50cef415458f31f64dadc41100e7bc60faa5fb2fe25585d7232415c'
print('IDENTITY_BOUND',l.stat().st_size)
PY
