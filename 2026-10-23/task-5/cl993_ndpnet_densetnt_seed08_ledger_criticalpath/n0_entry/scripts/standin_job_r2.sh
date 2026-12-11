# N0 CPU stand-in job on 133, r2 (supersedes standin_job.sh: runs n0_checks_r2.py), run detached by standin_launch133_r2.sh.
# Usage: bash standin_job_r2.sh <job dir>. CPU only (CUDA hidden), nice 19, one thread; reads inputs, writes under <job dir>.
set +e
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
J="$1"
C="$W/n0_20261207/code"
mkdir -p "$J/tmp"
export TMPDIR="$J/tmp" XDG_CACHE_HOME="$J/tmp" XDG_CONFIG_HOME="$J/tmp" MPLCONFIGDIR="$J/tmp" TORCH_HOME="$J/tmp"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
PY="nice -n 19 $W/venv/bin/python -B"
NPD="$W/runtime/dense06_np1264"
WIN="$C/standin_windows.txt"
ARMS="main:0,N1:0,N1b:0,N2:0,N1:0.1,N1b:0.1,N2:0.01"
step() {
  name=$1; shift
  echo "STEP_START $name $(date -Is)"
  "$@"
  rc=$?
  echo "STEP_END $name rc=$rc $(date -Is)"
  echo "$name $rc $(date -Is)" >> "$J/steps.txt"
}
cd "$J"
step dense_checks env PYTHONPATH="$NPD" $PY "$C/n0_checks_r2.py" --model densetnt --inputs "$W/native_v1" --windows "$WIN" --scratch "$J/scratch_dense" --out "$J/checks_dense.json"
step dense_k env PYTHONPATH="$NPD" $PY "$C/n0_ledger.py" --model densetnt --seed 20261006 --inputs "$W/native_v1" --output "$J/k_dense" --arms "$ARMS" --windows "$WIN" --rotate --predictor marker
step dense_k_read $PY "$C/n0_marker_readback.py" --run "$J/k_dense" --inputs "$W/native_v1" --windows "$WIN" --out "$J/k_dense.json"
step ndp_checks $PY "$C/n0_checks_r2.py" --model ndpnet --inputs "$W/native_v1" --windows "$WIN" --scratch "$J/scratch_ndp" --out "$J/checks_ndp.json"
step ndp_k $PY "$C/n0_ledger.py" --model ndpnet --seed 20261006 --inputs "$W/native_v1" --output "$J/k_ndp" --arms "$ARMS" --windows "$WIN" --rotate --predictor marker
step ndp_k_read $PY "$C/n0_marker_readback.py" --run "$J/k_ndp" --inputs "$W/native_v1" --windows "$WIN" --out "$J/k_ndp.json"
date -Is > "$J/DONE"
