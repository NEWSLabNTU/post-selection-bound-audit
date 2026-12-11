"""Materialize a read-only host check and synthetic rehearsal request."""

import hashlib
from pathlib import Path


HERE = Path(__file__).resolve().parent
REC = HERE / 'records/supp06_20261129'
CANDIDATE = REC / 'womd_eval_history_candidate_241.sh'
SHA = 'b55d0073b7e533866e384fe28ecf4d984a3c54fa6f81fcd06dad1dea1fabd47a'


def main():
    candidate = CANDIDATE.read_bytes()
    assert hashlib.sha256(candidate).hexdigest() == SHA
    body = b'''set -euo pipefail
nvidia-smi -L
date -Ins
umask 077
cd /home/thsxw/cl722_supp06_20261129
test ! -e eval_runtime && test ! -e eval_history_map && test ! -e supp06_womd_eval_history_241.py
test "$(id -u)" = 1000090
df -B1 --output=source,avail,target .
printf '%s  %s\\n' 9c12bbdbb28e006afd42755215b92f2ec3dc4f346a4a6ad904674fef1f24a90f build_bindings.json \\
  88bea1269e51b378a5b682eee1ac7d8e31f49080ec1523d693baa826356f86f6 mtr_build.py \\
  34a330c11b44fe0aa6279fa4d50a17c66808534b6aeca6d582731eb573724475 supp06_pack_training.py | sha256sum -c -
set -C
mkdir -m 700 eval_rehearsal_00
'''
    files = {'candidate.txt': candidate, 'rehearsal.py': (HERE / 'supp06_eval_rehearsal_241.py').read_bytes()}
    for name, data in files.items():
        marker = 'SUPP06_FIXTURE_' + name.replace('.', '_')
        assert marker.encode() not in data and data.endswith(b'\n') and b'\r' not in data
        digest = hashlib.sha256(data).hexdigest()
        body += f"cat > eval_rehearsal_00/{name} <<'{marker}'\n".encode() + data + f'{marker}\n'.encode()
        body += f"printf '%s  %s\\n' {digest} eval_rehearsal_00/{name} | sha256sum -c -\n".encode()
    body += b'''export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export PYTHONPATH="$PWD"
timeout 65s nice -n 19 ionice -c3 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B 
  eval_rehearsal_00/rehearsal.py eval_rehearsal_00/candidate.txt eval_rehearsal_00
date -Ins
'''.replace(b'-B \n  eval_rehearsal', b'-B \\\n  eval_rehearsal')
    path = REC / 'womd_eval_preflight_rehearsal_241.sh'
    with path.open('xb') as stream:
        stream.write(body)
    print(hashlib.sha256(body).hexdigest(), path)


if __name__ == '__main__':
    main()
