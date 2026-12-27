# CL1076 step 6 on 118, CPU only: checks P, T, U, K, D of entry r4 on real scenes (the four stand-in windows of the 133 job
# r4, the largest with 7,472 actions). Same steps and arms as standin_job_r4.sh plus S0:0. Usage: bash checks_job.sh <job dir>
set +e
J="$1"; C="$J/code"; K="$J/checks"
PY="nice -n 19 /home/thsxw/cl820/cl823/venv/bin/python -B"
N=/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
mkdir "$K" "$K/tmp" || exit 1
export TMPDIR="$K/tmp" XDG_CACHE_HOME="$K/tmp" XDG_CONFIG_HOME="$K/tmp" MPLCONFIGDIR="$K/tmp" TORCH_HOME="$K/tmp"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CUDA_VISIBLE_DEVICES=
export N0_MAIN_ENTRY="$J/entry" N0_SOURCES="$J/sources"
WIN="$C/standin_windows.txt"
ARMS="S0:0,main:0,N1:0,N1:0.1,N1:0.3,N1:1,N1:3,N1b:0,N1b:0.1,N1b:0.3,N1b:1,N1b:3,N2:0,N2:0.01,N2:0.1"
step() {
  name=$1; shift
  echo "STEP_START $name $(date -Is)"; "$@"; rc=$?
  echo "STEP_END $name rc=$rc $(date -Is)"; echo "$name $rc $(date -Is)" >> "$K/steps.txt"
}
cd "$K"
step ptu $PY "$C/n0_checks_r5.py" --model densetnt --inputs "$N" --windows "$WIN" --scratch "$K/scratch_ptu" --out "$K/ptu.json"
step marker_run $PY "$C/n0_ledger_r4.py" --model densetnt --seed 20261006 --inputs "$N" --output "$K/marker" --arms "$ARMS" --windows "$WIN" --rotate --predictor marker
step k_read $PY "$C/n0_marker_readback_r2.py" --run "$K/marker" --inputs "$N" --windows "$WIN" --out "$K/k.json"
step landed $PY "$C/n0_landed_check_r3.py" --model densetnt --inputs "$N" --windows "$WIN" --run "$K/marker" --scratch "$K/scratch_d" --out "$K/d.json"
date -Is > "$K/DONE"
