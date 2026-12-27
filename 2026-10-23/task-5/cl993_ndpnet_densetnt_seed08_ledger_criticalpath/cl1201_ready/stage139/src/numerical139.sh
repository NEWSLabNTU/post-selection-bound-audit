set -eu
J=/mnt/wd/thsxw/n0_ndp08_139/job
A=/mnt/wd/thsxw/n0_ndp08_139
cd "$J"
trap 'echo "JOB_END rc=$? $(date -Is)"' EXIT
date -Is
mkdir tmp
export TMPDIR="$J/tmp" XDG_CACHE_HOME="$J/tmp" XDG_CONFIG_HOME="$J/tmp" MPLCONFIGDIR="$J/tmp" TORCH_HOME="$J/tmp" CUDA_CACHE_PATH="$J/tmp" HOME="$J/tmp"
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 N0_MAIN_ENTRY="$A/entry" N0_SOURCES="$A/sources"
PY=/mnt/wd/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
export PYTHONNOUSERSITE=1 PYTHONPATH="$A/site"
export LD_LIBRARY_PATH="$A/site/nvidia/cudnn/lib:$A/site/nvidia/nccl/lib"
GPU=0
for t in two p1 p2; do
  nvidia-smi -i "$GPU" --query-gpu=memory.free --format=csv
  echo "$(date -Is) START $t"
  set -- --arms S0:0
  if [ "$t" = two ]; then set -- --arms S0:0,N1:0,N2:0 --windows "$J/card_two.txt"; fi
  CUDA_VISIBLE_DEVICES="$GPU" "$PY" -B "$J/n0_ledger_r5.py" --model ndpnet --seed 20261008 --checkpoint "$J/epoch32.ckpt" --inputs "$A/native_v1" --device cuda:0 --keep-tail --output "$J/$t" "$@"
  CUDA_VISIBLE_DEVICES= "$PY" -B "$J/read139.py" "$t"
  echo "$(date -Is) DONE $t"
done
