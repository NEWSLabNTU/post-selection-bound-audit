nvidia-smi --query-gpu=index --format=csv,noheader
set -euo pipefail
umask 077
export CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
date -Is
root=/home/thsxw/womd_recv_v1
f=$root/densetnt/LANDED_CL1156.json
test -f "$f" && test "$(realpath -e "$f")" = "$f" || exit 2
nice -n 19 sha256sum -c <<< "10abe84c8837c1d7c967e6b63e3839b195174c85f1b4372cd567b8af2ea38006  $f"
nice -n 19 ionice -c3 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -u - "$f" <<'LAYOUT'
import json,sys,hashlib
from pathlib import Path
f=Path(sys.argv[1])
marker=json.loads(f.read_bytes())
for seed in ('20261006','20261007','20261008'):
    for kind in ('manifest.json','verify.json','source_receipt.json','windows.jsonl'):
        path=f.parent/f'densetnt_{seed}_{kind}'
        assert path.resolve(strict=True)==path
        b=path.read_bytes()
        observed={'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
        expected=marker['lists'][seed][path.name]
        print(path.name,observed,expected)
        assert observed==expected
        if kind=='windows.jsonl':
            if seed=='20261006':print(json.loads(b.splitlines()[0]))
        elif seed=='20261006' or kind=='source_receipt.json':
            print(b.decode())
        else:
            print(json.loads(b).keys())
LAYOUT
