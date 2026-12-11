"""Build the exact 241 stage-one transfer and R3 invocation."""

import base64
import hashlib
import json
import sys
from pathlib import Path


def main(workspace, output):
    source = workspace / 'cl965_heldout7b_apply_entry/exec'
    legacy = workspace / 'cl949_heldout_v1_1_scripts/exec_r2'
    required = ['handoff.py', 'actions.py', 'prejoin.py', 'apply_dev.py', 'apply_synthetic.py', 'read_isolation.py',
                'first_round_refs.py', 'audit_r3.py', 'stage_r3.py', 'inspect_r2.py']
    files = {f'code/{name}': (source / name).read_bytes() for name in required}
    for name in ('prelabel.py', 'displacement.py'):
        files[f'code/{name}'] = (legacy / name).read_bytes()
    files['input/references.json'] = (source / 'records/first_round_binding.json').read_bytes()
    files['input/protected_receipt.json'] = (source / 'records/synthetic/producer_pass.json').read_bytes()
    files['ACCEPTANCE_PLAN_CL965_R2.md'] = (source / 'ACCEPTANCE_PLAN_CL965_R2.md').read_bytes()
    files['input/code_digests.json'] = json.dumps({path.removeprefix('code/'): hashlib.sha256(data).hexdigest()
                                                for path, data in files.items() if path.startswith('code/')},
                                               sort_keys=True).encode('utf-8')
    lines = ['set -eu', 'umask 077', 'root=/home/thsxw/cl131/cl965_apply_entry/stage1_r2',
             'py=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python',
             'mkdir "$root"', 'cd "$root"', 'mkdir code input private',
             'export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4']
    for path, data in files.items():
        payload = base64.b64encode(data).decode('ascii')
        lines.extend([f"base64 -d > '{path}' <<'PAYLOAD'", payload, 'PAYLOAD'])
    lines.append("sha256sum -c <<'CHECK'")
    for path, data in files.items():
        lines.append(f'{hashlib.sha256(data).hexdigest()}  {path}')
    lines.extend(['CHECK', "printf 'synthetic fixture, outside allowed input directory\\n' > synthetic_protected_target",
                  'nice -n 19 "$py" -B code/stage_r3.py "$root/input"',
                  "date -u '+%Y-%m-%dT%H:%M:%SZ' > R3_COMPLETE_UTC"])
    output.write_bytes(('\n'.join(lines) + '\n').encode('ascii'))


if __name__ == '__main__':
    main(*(Path(value).resolve() for value in sys.argv[1:]))
