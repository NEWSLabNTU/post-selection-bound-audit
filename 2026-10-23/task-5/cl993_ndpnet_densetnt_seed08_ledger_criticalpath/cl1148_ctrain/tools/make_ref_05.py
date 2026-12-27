"""scripts/ref118_05.sh: makes trial_05 on 118's CPU (the 66 records, the same arrays program as the full run) and holds the card's rows of 12:14 against it with start_check.py as approved. New files only under trial_05 and diag/code_07."""
import base64, hashlib
from pathlib import Path
C = Path(__file__).resolve().parents[1]; b = (C / 'code_07/cpu_reference.py').read_bytes()
t = f'''nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# CL1148 on 118, CPU: the NDPNet reference of the start check with the card's neighbour rule (trial_05). Uses no card, starts nothing, deletes nothing.
set -u
J=/home/thsxw/cl1148_ctrain; B=/mnt/renegade/thsxw/cl1148_ctrain; N=/home/thsxw/ndpnet_womd_prep_20261202; PY=/home/thsxw/cl820/cl823/venv/bin/python; T=$J/tmp_diag; echo "START $(date -Is)"
if test -e "$B/trial_05" || test -e "$J/diag/code_07"; then echo "REFUSED: trial_05 or code_07 is there"; exit 1; fi
mkdir -p "$J/diag/code_07"; echo {base64.b64encode(b).decode()} | base64 -d > "$J/diag/code_07/cpu_reference.py"; echo "{hashlib.sha256(b).hexdigest()}  $J/diag/code_07/cpu_reference.py" | sha256sum -c || exit 1
export PYTHONPATH=$N/deps PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= TMPDIR=$T XDG_CACHE_HOME=$T XDG_CONFIG_HOME=$T MPLCONFIGDIR=$T TORCH_HOME=$T
cd "$T"; export CL1148_SET=trial_05
nice -n 19 $PY -B $J/code/ego_arrays.py arrays training-00008 66 | tail -2; echo "ARRAYS rc=${{PIPESTATUS[0]}}"
cmp "$B/trial_05/common/training-00008.npz" "$B/trial_03/common/training-00008.npz" && echo "ARRAYS_SAME as trial_03"
timeout 800 nice -n 19 $PY -B $J/diag/code_07/cpu_reference.py training-00008 2>&1; echo "REFERENCE rc=$?"
export CL1148_SET=start_01
echo "== the card's rows of 12:14 against the new reference"; $PY -B $J/code/start_check.py ndpnet trial_05; echo "rc=$?"
echo "== must fail: against the old reference"; $PY -B $J/code/start_check.py ndpnet trial_03; echo "rc=$?"
echo "== must fail: against another seed of the new reference"; $PY -B $J/code/start_check.py ndpnet trial_05 --other-seed; echo "rc=$?"
sha256sum $B/trial_05/common/*.npz $B/trial_05/pred/ndpnet/*/*.npz $B/start_01/pred/ndpnet/*/*.npz; tail -2 $J/full.log; echo "END $(date -Is)"
'''
(C / 'scripts/ref118_05.sh').write_bytes(t.encode()); print('ref118_05.sh', hashlib.sha256(t.encode()).hexdigest())
