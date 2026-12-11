"""Package the selected-module correction and one CPU-only import validation."""
import ast
import json
from pathlib import Path

from prepare_trial_upload import sha


HERE = Path(__file__).resolve().parent
FILES = ('trial_import_route_r4.py', 'trial_run_r4.py', 'trial_segment_r4.sh', 'check_142_trial_imports_r4.py')
PLAN_SHA = 'b4d7746b16f46fa8a164b593b9c5ed7d8b87d816f68464e2f0376625a0cd9acc'


def main():
    files = {name: (HERE / name).read_bytes() for name in FILES}
    for name, raw in files.items():
        if name.endswith('.py'):
            ast.parse(raw, filename=name)
    payload = {name: (sha(content), content.hex()) for name, content in files.items()}
    script = f'''nvidia-smi -L
set -eu
umask 077
cd /tmp3/thsxw_cl722_mtr_trial_20261128
printf '%s  trial_input_plan.json\\n' {PLAN_SHA} | sha256sum -c -
timeout 90s /home/thsxw/cl464/venv310/bin/python -I -S -B - <<'CL722_R4_UPLOAD'
import hashlib, json
from pathlib import Path
root = Path('/tmp3/thsxw_cl722_mtr_trial_20261128')
payload = json.loads({json.dumps(payload, sort_keys=True)!r})
if Path.cwd() != root or root.resolve(strict=True) != root:
    raise ValueError('task root changed')
for name, (expected, raw) in payload.items():
    target = root / name
    if target.parent != root or target.exists() or target.is_symlink() or hashlib.sha256(bytes.fromhex(raw)).hexdigest() != expected:
        raise ValueError(f'unsafe or inconsistent r4 destination: {{name}}')
for name, (expected, raw) in payload.items():
    target = root / name
    with target.open('xb') as output:
        output.write(bytes.fromhex(raw))
    actual = hashlib.sha256(target.read_bytes()).hexdigest()
    if actual != expected:
        raise ValueError(f'uploaded r4 file hash changed: {{name}}')
    print('UPLOADED_R4', name, actual)
CL722_R4_UPLOAD
export TMPDIR="$PWD/tmp" XDG_CACHE_HOME="$PWD/cache" XDG_CONFIG_HOME="$PWD/cache" MPLCONFIGDIR="$PWD/cache"
export TORCH_EXTENSIONS_DIR="$PWD/cache" CUDA_CACHE_DISABLE=1 PYTHONDONTWRITEBYTECODE=1 WANDB_MODE=disabled
CUDA_VISIBLE_DEVICES='' timeout 100s /home/thsxw/cl464/venv310/bin/python -B check_142_trial_imports_r4.py
'''.encode()
    target = HERE / 'upload_142_trial_import_r4_20261128.sh'
    with target.open('xb') as output:
        output.write(script)
    print(f'{target.name} {sha(script)}')
    print(json.dumps({name: digest for name, (digest, _) in payload.items()}, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
