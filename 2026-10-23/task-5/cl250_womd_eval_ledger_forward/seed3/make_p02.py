"""Build ssh/p02_bind_dryrun.sh: read-only, CPU-only dry run of run_b_cl250_s3.bind_config() on 241 (writes nothing)."""
import base64
import hashlib
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE.parent / 'run_b_cl250_s3.py'
data = SRC.read_bytes()
digest = hashlib.sha256(data).hexdigest()
script = """nvidia-smi || exit 30
# CL250 supplement 04: read-only dry run of the seed-20261008 config bind (user ruling 2026-11-20). Writes nothing on 241.
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES='' PYTHONHASHSEED=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cd /mnt/evo/thsxw/womd_eval/formal_v1
nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'PY'
import base64, hashlib, json, shutil, time, types
from pathlib import Path
src = base64.b64decode('__B64__', validate=True)
assert hashlib.sha256(src).hexdigest() == '__SHA__'
mod = types.ModuleType('run_b_s3_dryrun')
exec(compile(src, 'run_b_cl250_s3.py', 'exec'), mod.__dict__)
started = time.monotonic()
out = dict(phase_b_s3_exists=mod.ROOT.exists(), phase_b_r3_done=(mod.DATA/'phase_b_r3/DONE_phase_b_r3').is_file(),
           r3_identities_sha256=mod.sha(mod.DATA/'phase_b_r3/ledger_20261006/ACTION_IDENTITIES.jsonl'),
           available_bytes=shutil.disk_usage('/mnt/evo').free)
try:
    out['bind'] = mod.bind_config()
    out['bind_ok'] = True
except BaseException as exc:
    out['bind_ok'] = False
    out['bind_error'] = '%s: %s' % (type(exc).__name__, exc)
out['seconds'] = round(time.monotonic() - started, 3)
print('CL250_S3_BIND_DRYRUN ' + json.dumps(out, sort_keys=True, ensure_ascii=True))
PY
echo "=== end"
""".replace('__B64__', base64.b64encode(data).decode()).replace('__SHA__', digest)
(HERE / 'ssh' / 'p02_bind_dryrun.sh').write_bytes(script.encode())
print(digest, hashlib.sha256(script.encode()).hexdigest())
