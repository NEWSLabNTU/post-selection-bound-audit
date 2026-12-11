set -eu
cd /home/thsxw/cl812_s06_rehearsal_01/candidate_01
export PYTHONPATH="$PWD:/home/thsxw/cl131/cl149_gate:/home/thsxw/cl131/formal_s20261007/code"
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'PY'
import importlib, hashlib
from pathlib import Path
for n in ('cl131','cl131.common','cl131.ledger','cl131.model_adapter','cl131.native_rows','cl131.scoring','cl131.semantics'):
    m=importlib.import_module(n)
    p=Path(m.__file__).resolve()
    print(n,p,hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
PY
