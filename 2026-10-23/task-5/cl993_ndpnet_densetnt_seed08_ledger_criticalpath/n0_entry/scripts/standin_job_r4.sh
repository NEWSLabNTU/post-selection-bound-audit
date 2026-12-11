# N0 CPU stand-in job r4 on 133 (entry r3 = r2 with 64 KB SQLite pages), run detached by standin_launch133_r4.sh.
# r4 supersedes standin_job_r3.sh (58aede76): entry r3, checks r4, check D r2; steps, arms and windows unchanged.
# Usage: bash standin_job_r3.sh <job dir>. CPU only (CUDA hidden), nice 19, one thread; reads inputs, writes under <job dir>.
# Steps per model: P/T/U on entry r3 (n0_checks_r4.py), marker run of entry r3 over every registered amplitude,
# K readback (n0_marker_readback.py, unchanged), check D (n0_landed_check_r2.py).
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
ARMS="main:0,N1:0,N1:0.1,N1:0.3,N1:1,N1:3,N1b:0,N1b:0.1,N1b:0.3,N1b:1,N1b:3,N2:0,N2:0.01,N2:0.1"
step() {
  name=$1; shift
  echo "STEP_START $name $(date -Is)"
  "$@"
  rc=$?
  echo "STEP_END $name rc=$rc $(date -Is)"
  echo "$name $rc $(date -Is)" >> "$J/steps.txt"
}
cd "$J"
step dense_checks env PYTHONPATH="$NPD" $PY "$C/n0_checks_r4.py" --model densetnt --inputs "$W/native_v1" --windows "$WIN" --scratch "$J/scratch_dense" --out "$J/checks_dense.json"
step dense_run env PYTHONPATH="$NPD" $PY "$C/n0_ledger_r3.py" --model densetnt --seed 20261006 --inputs "$W/native_v1" --output "$J/r2_dense" --arms "$ARMS" --windows "$WIN" --rotate --predictor marker
step dense_k_read $PY "$C/n0_marker_readback.py" --run "$J/r2_dense" --inputs "$W/native_v1" --windows "$WIN" --out "$J/k_dense.json"
step dense_landed env PYTHONPATH="$NPD" $PY "$C/n0_landed_check_r2.py" --model densetnt --inputs "$W/native_v1" --windows "$WIN" --run "$J/r2_dense" --scratch "$J/scratch_dense_d" --out "$J/d_dense.json"
step ndp_checks $PY "$C/n0_checks_r4.py" --model ndpnet --inputs "$W/native_v1" --windows "$WIN" --scratch "$J/scratch_ndp" --out "$J/checks_ndp.json"
step ndp_run $PY "$C/n0_ledger_r3.py" --model ndpnet --seed 20261006 --inputs "$W/native_v1" --output "$J/r2_ndp" --arms "$ARMS" --windows "$WIN" --rotate --predictor marker
step ndp_k_read $PY "$C/n0_marker_readback.py" --run "$J/r2_ndp" --inputs "$W/native_v1" --windows "$WIN" --out "$J/k_ndp.json"
step ndp_landed $PY "$C/n0_landed_check_r2.py" --model ndpnet --inputs "$W/native_v1" --windows "$WIN" --run "$J/r2_ndp" --scratch "$J/scratch_ndp_d" --out "$J/d_ndp.json"
date -Is > "$J/DONE"
