nvidia-smi --query-gpu=uuid,memory.total,memory.free,memory.used,utilization.gpu --format=csv,noheader
# Read-only preflight on 133 for the DenseTNT 20261007 ledger (dense07 concurrency trial).
# Prints digests of the bound entry files, the input list, the 07 checkpoint and receipt if present,
# whether the 07 output and runtime directories exist, the environment targets, and the volume's free bytes.
# Writes nothing on 133; sends no signal; leaves no process.
python3 -B - <<'PY'
import datetime, hashlib, json, os
from pathlib import Path

W = Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203')


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(8 << 20), b''):
            h.update(b)
    return h.hexdigest()


def info(p):
    p = Path(p)
    if not p.exists():
        return None
    return dict(bytes=p.stat().st_size, sha256=sha(p))


out = dict(script='preflight133.sh', time=datetime.datetime.now().astimezone().isoformat())
out['entry'] = {name: info(W / 'entry' / name) for name in (
    'predict_ledger_133.py', 'run_ledger_133.sh', 'shared_actions.py', 'registered_pool.py',
    'scenario_descriptor_set.pb', 'womd_roster.py', 'import_branch.py', 'predict_ledger_r4.py')}
out['windows_jsonl'] = info(W / 'native_v1/windows.jsonl')
ck = W / 'checkpoints/densetnt/20261007'
out['checkpoint_07_dir_exists'] = ck.exists()
out['checkpoint_07'] = info(ck / 'last.pt')
out['receipt_07'] = info(ck / 'formal_20261007.complete.json')
out['receipt_07_json'] = json.loads((ck / 'formal_20261007.complete.json').read_text()) \
    if (ck / 'formal_20261007.complete.json').exists() else None
out['checkpoint_06'] = info(W / 'checkpoints/densetnt/20261006/last.pt')
out['output_07_exists'] = (W / 'ledger_densetnt_20261007').exists()
out['runtime_07_exists'] = (W / 'runtime/full_densetnt_20261007').exists()
out['trial_07_exists'] = (W / 'runtime/trial_20261007').exists()
out['waiter_07_exists'] = (W / 'runtime/waiter_20261007').exists()
out['venv_python'] = os.path.realpath(W / 'venv/bin/python')
out['venv_python_exists'] = (W / 'venv/bin/python').exists()
npv = W / 'runtime/dense06_np1264/numpy/version.py'
out['numpy_target_version_line'] = [x for x in npv.read_text().splitlines() if x.startswith(('version', 'short_version'))] \
    if npv.exists() else None
v = os.statvfs(str(W))
out['available_bytes'] = v.f_bavail * v.f_frsize
out['total_bytes'] = v.f_blocks * v.f_frsize
print(json.dumps(out))
PY
