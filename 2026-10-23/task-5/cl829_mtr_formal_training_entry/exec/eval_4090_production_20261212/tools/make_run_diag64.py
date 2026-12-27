"""Write remote/run_diag64.sh: the float64 separation test for K6b, K5, K6a on the empty 118 GPU1.  usage: python -B make_run_diag64.py"""
import hashlib
from pathlib import Path
H = Path(__file__).resolve().parent.parent
out = H / 'remote/run_diag64.sh'
if out.exists():
    raise SystemExit('exists')
L = ['nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader', 'set -eu', 'E=/home/thsxw/mtr_eval_118_20261212', 'P=$E/prod_r1', 'CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8', 'date -Is',
     'APPS=$(nvidia-smi -i $CARD --query-compute-apps=pid --format=csv,noheader)', 'echo "GPU1_APPS [$APPS]"', 'test -z "$APPS"', 'grep -q DIAG_ALL_END $P/diag_03/RUN_DIAG.log', 'mkdir $P/diag_64', 'cd $P/diag_64',
     'cp $P/diag_03/diag_map_selection_r2.py $P/diag_03/PROFILE_K6b.json $P/diag_03/PROFILE_K5.json $P/diag_03/PROFILE_K6a.json .']
for i, n in enumerate(('diag_float64.py', 'judge_float64.py')):
    b = (H / 'tools' / n).read_bytes()
    L += ["cat > %s <<'EOF_%d'" % (n, i), b.decode('utf-8').rstrip('\n'), 'EOF_%d' % i, "echo '%s  %s' | sha256sum -c" % (hashlib.sha256(b).hexdigest(), n)]
L += ["cat > run.sh <<'RUN'", 'E=/home/thsxw/mtr_eval_118_20261212', 'P=$E/prod_r1', 'PY=/home/thsxw/cl820/cl823/venv/bin/python', 'CARD=GPU-911e7491-9515-5b40-860a-2a3e24c60be8', 'J=$P/jobs/checks_gpu1',
      "sha() { awk -v n=\"$1\" '$1==n{print $2}' $J/ORDER.txt; }", 'for X in "K6b gpu1_cert_off_s06 40" "K5 gpu1_formal_perm_s06 10" "K6a gpu1_formal_batch64_s06 10"; do', '  set -- $X', '  date -Is',
      '  env CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261006 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True HOME=$E/home TMPDIR=$E/tmp XDG_CACHE_HOME=$E/cache MPLCONFIGDIR=$E/cache TORCH_HOME=$E/cache OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 WANDB_MODE=disabled PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=$CARD \\',
      '    $PY -B -u diag_float64.py $J/gpu1_formal_off_s06.json $(sha gpu1_formal_off_s06) PROFILE_$1.json $(sha256sum PROFILE_$1.json | cut -d" " -f1) $J/$2.json $(sha $2) DIAG64_$1.json $3 2>&1 | tail -n 14',
      '  echo "JUDGE $1"', '  $PY -B judge_float64.py DIAG64_$1.json --selftest', '  sleep 5', 'done', 'date -Is', 'echo DIAG64_ALL_END', 'RUN', 'setsid nohup bash run.sh > RUN.log 2>&1 < /dev/null &', 'echo "PID $!"', 'sleep 45', 'cat RUN.log', 'echo START_DONE']
out.write_bytes(('\n'.join(L) + '\n').encode('utf-8'))
print(hashlib.sha256(out.read_bytes()).hexdigest(), out.name)
