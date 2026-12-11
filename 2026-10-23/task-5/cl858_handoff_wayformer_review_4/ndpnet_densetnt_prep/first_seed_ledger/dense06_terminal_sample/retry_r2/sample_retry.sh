(
  set -eu
  W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
  export PYTHONPATH="$W/runtime/dense06_np1264${PYTHONPATH:+:$PYTHONPATH}"
  export CUDA_VISIBLE_DEVICES=GPU-d009f623-6933-aef3-659f-46d609b322b8
  export TMPDIR="$W/runtime" XDG_CACHE_HOME="$W/runtime" XDG_CONFIG_HOME="$W/runtime"
  export MPLCONFIGDIR="$W/runtime" TORCH_HOME="$W/runtime" CUDA_CACHE_PATH="$W/runtime"
  export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
  cd "$W/entry"
  "$W/venv/bin/python" -B predict_ledger_133.py --rehearsal --model densetnt --seed 20261006 --device cuda:0 --checkpoint "$W/checkpoints/densetnt/20261006/last.pt" --inputs "$W/native_v1" --output "$W/sample_densetnt_20261006_terminal_r2"
)
