set -eu
R=/home/thsxw/ndpnet_womd_prep_20261202
cd "$R"
export TMPDIR="$R/tmp" XDG_CACHE_HOME="$R/cache" TORCH_HOME="$R/cache/torch" MPLCONFIGDIR="$R/cache/mpl" PYTHONPATH="$R/deps" PYTHONDONTWRITEBYTECODE=1
GPU=GPU-24d17003-cd42-7adc-fa80-2da689e6f151
nvidia-smi --query-gpu=index,uuid,name,memory.free --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_gpu_memory --format=csv,noheader
export CUDA_VISIBLE_DEVICES="$GPU"
PY=/home/thsxw/cl820/cl823/venv/bin/python
D="$R/densetnt/executor/records"
"$PY" "$R/ndpnet/formal/measure_member.py" "$D/matched_training_scenario.pb" "$D/scenario_descriptor_set.pb" "$D/matched_training_member.json" --device cuda

