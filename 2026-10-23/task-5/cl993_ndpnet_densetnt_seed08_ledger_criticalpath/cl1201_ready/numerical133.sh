set -eu
J=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/n0_ndp08_133
A=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
cd "$J"
trap 'echo "JOB_END rc=$? $(date -Is)"' EXIT
date -Is
mkdir tmp
export TMPDIR="$J/tmp" XDG_CACHE_HOME="$J/tmp" XDG_CONFIG_HOME="$J/tmp" MPLCONFIGDIR="$J/tmp" TORCH_HOME="$J/tmp" CUDA_CACHE_PATH="$J/tmp" HOME="$J/tmp"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 N0_MAIN_ENTRY="$A/entry" N0_SOURCES="$A/sources"
PY=$A/venv/bin/python
GPU=GPU-d009f623-6933-aef3-659f-46d609b322b8
for t in two p1 p2; do
  nvidia-smi -i "$GPU" --query-gpu=memory.free --format=csv
  echo "$(date -Is) START $t"
  set -- --arms S0:0
  if [ "$t" = two ]; then set -- --arms S0:0,N1:0,N2:0 --windows "$J/card_two.txt"; fi
  CUDA_VISIBLE_DEVICES="$GPU" "$PY" -B "$J/n0_ledger_r5.py" --model ndpnet --seed 20261008 --checkpoint "$J/epoch32.ckpt" --inputs "$A/native_v1" --device cuda:0 --keep-tail --output "$J/$t" "$@"
  CUDA_VISIBLE_DEVICES= "$PY" -B "$J/read1201.py" "$t"
  echo "$(date -Is) DONE $t"
done
