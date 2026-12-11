"""Package the diagnosed r3 correction without rewriting uploaded trial files."""
import json
from pathlib import Path

from prepare_trial_upload import sha


HERE = Path(__file__).resolve().parent
FILES = ('trial_guard_r3.py', 'finalize_trial_bindings_r3.py', 'trial_run_r3.py', 'trial_segment_r3.sh')
METADATA_SHA = '37d0b2e26f5e3ff163a5a9eb59c88e99388757c9c1718580144b4379a0d07556'


def main():
    contents = {name: (HERE / name).read_bytes() for name in FILES}
    packed = {name: (sha(content), content.hex()) for name, content in contents.items()}
    script = f'''nvidia-smi -L
set -eu
umask 077
cd /tmp3/thsxw_cl722_mtr_trial_20261128
timeout 90s /home/thsxw/cl464/venv310/bin/python -I -S -B - <<'CL722_R3_UPLOAD'
import hashlib, json
from pathlib import Path
root = Path('/tmp3/thsxw_cl722_mtr_trial_20261128')
payload = json.loads({json.dumps(packed, sort_keys=True)!r})
if Path.cwd() != root or root.resolve(strict=True) != root:
    raise ValueError('task root changed')
if (root / 'trial_input_plan.json').exists():
    raise ValueError('a prior finalizer unexpectedly created an input plan')
for name, (expected, raw) in payload.items():
    target = root / name
    if target.parent != root or target.exists() or target.is_symlink() or hashlib.sha256(bytes.fromhex(raw)).hexdigest() != expected:
        raise ValueError(f'unsafe or inconsistent r3 destination: {{name}}')
for name, (expected, raw) in payload.items():
    target = root / name
    with target.open('xb') as output:
        output.write(bytes.fromhex(raw))
    actual = hashlib.sha256(target.read_bytes()).hexdigest()
    if actual != expected:
        raise ValueError(f'uploaded r3 file hash changed: {{name}}')
    print('UPLOADED_R3', name, actual)
CL722_R3_UPLOAD
CUDA_VISIBLE_DEVICES='' timeout 90s /home/thsxw/cl464/venv310/bin/python -B finalize_trial_bindings_r3.py {METADATA_SHA}
'''.encode()
    target = HERE / 'upload_142_trial_bindings_r3_20261128.sh'
    with target.open('xb') as output:
        output.write(script)
    print(f'{target.name} {sha(script)}')
    print(json.dumps({name: digest for name, (digest, _) in packed.items()}, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
