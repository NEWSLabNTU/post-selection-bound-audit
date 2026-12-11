"""Bind ready-to-run SSH requests to the validated repack receipt and local scripts."""

import argparse
import hashlib
import json
import re
import shlex
from pathlib import Path


HERE = Path(__file__).resolve().parent
RESULTS = HERE / 'records/supp04_20261129'
ROOT = {'142': '/tmp3/thsxw_cl722_mtr_trial_20261128', '241': '/home/thsxw/cl722_supp04_20261129'}
PYTHON = {'142': '/home/thsxw/cl464/venv310/bin/python',
          '241': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'}
BOUND = {'trial_data.py': '3d6af5d10f212456a44d0daf58eb6ee7c7d8b57883e2dc4b8c21f0ffffa3a393',
         'trial_stats.py': '5556404617f00d9b655f6f4a36ff34365fcb286ad180212c6df83fd37e29ba40',
         'trial_import_route_r4.py': '8310fde5bb6c16aa2c96d73a9ae395bee7a1d769b0537e9fa0b08328160ef0b8',
         'trial_train_r5.py': '4f844dc4d0bbeea09893cea77dd27deb0a92f53e777a5742bab086be12994b7a'}


def install(files):
    lines = []
    for name in files:
        path = HERE / name
        raw = path.read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        if name in BOUND and digest != BOUND[name]:
            raise ValueError(f'Released helper differs for {name}')
        tag = 'SUPP04_STAGE_' + name.removesuffix('.py').upper()
        if not raw.endswith(b'\n') or tag.encode('ascii') in raw or b'\r' in raw:
            raise ValueError(f'Invalid heredoc source for {name}')
        lines.extend((f"cat > {name} <<'{tag}'\n", raw.decode('utf-8'), tag + '\n',
                      f"printf '%s  %s\\n' {digest} {name} | sha256sum -c -\n"))
    return ''.join(lines)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('target', choices=('decode', 'stage241', 'train768', 'train256'))
    args = parser.parse_args()
    host = '142' if args.target == 'decode' else '241'
    head = (f'set -euo pipefail\nset -C\numask 077\nnvidia-smi -L\ndate -Ins\ncd {ROOT[host]}\n'
            "export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1\n"
            'export TMPDIR="$PWD/tmp" XDG_CACHE_HOME="$PWD/cache" XDG_CONFIG_HOME="$PWD/cache" MPLCONFIGDIR="$PWD/cache"\n')
    if host == '241':
        head += ('export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True CUDA_CACHE_DISABLE=1\n'
                 'export PYTHONPATH=/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet\n')
    if args.target == 'stage241':
        body = install((*BOUND, 'supp04_train_241.py', 'supp04_gpu_guard_241.py'))
        body += f'''{PYTHON[host]} -B - <<'PY'
import json
from pathlib import Path
from supp04_gpu_guard_241 import applications
from trial_import_route_r4 import install_route_packages
install_route_packages(Path.cwd() / 'src')
from unitraj.models.mtr.MTR import MotionTransformer
from trial_data import ExistingTrainingCache
from trial_train_r5 import train
print('SUPP04_241_NATIVE_IMPORT_PASS', json.dumps(applications(), sort_keys=True))
PY
sha256sum src/unitraj/configs/config.yaml src/unitraj/configs/method/MTR.yaml mtr_read_config.json
'''
    else:
        raw = (HERE.parent / 'cl131_post_seed2_tools/phase_b/ssh_log/3160_10.4.42.243/stdout.txt').read_bytes()
        match = re.search(rb'^SUPP04_REPACK_RESULT (\{[^\r\n]+\})\r?$', raw, re.M)
        if not match:
            raise ValueError('Verified 243 repack receipt does not exist')
        info = json.loads(match[1])['files']['sample1024']
        bound = shlex.quote(json.dumps(info, sort_keys=True, separators=(',', ':')))
        if args.target == 'decode':
            body = install(('supp04_decode_142.py',))
            body += f'timeout -k 10s 250s nice -n 15 ionice -c 2 -n 7 {PYTHON[host]} -B supp04_decode_142.py {bound}\n'
        else:
            mode = args.target.removeprefix('train')
            body = f'timeout -k 15s 1200s {PYTHON[host]} -B supp04_gpu_guard_241.py {mode} {bound}\n'
    content = (head + body + 'date -Ins\n').encode('utf-8')
    path = RESULTS / f'{args.target}_request.sh'
    with path.open('xb') as stream:
        stream.write(content)
    print(hashlib.sha256(content).hexdigest(), path)


if __name__ == '__main__':
    main()
