#!/usr/bin/env bash
set -euo pipefail
umask 077
root=/mnt/evo/thsxw/womd_eval/formal_v1
cd "$root"
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export TF_NUM_INTRAOP_THREADS=1 TF_NUM_INTEROP_THREADS=1
export MPLCONFIGDIR="$root/mplconfig" XDG_CACHE_HOME="$root/xdg_cache" TMPDIR="$root/tmp"
nvidia-smi
shopt -s nullglob
stops=(STOP_*)
(( ${#stops[@]} == 0 ))
sha256sum --check --strict DONE_windows
sha256sum --check --strict INPUT_SCRIPTS.sha256
stage=inputs
trap 'rc=$?; if ((rc)); then (set -o noclobber; printf "exit=%s time=%s\n" "$rc" "$(date -Is)" > "STOP_${stage}"); printf "\n%s STOP %s rc=%s\n" "$(date -Is)" "$stage" "$rc" >> RUN_STATE.md; fi' EXIT
native_python=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
conversion_python=/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/bin/python
nice -n 19 "$native_python" -B prepare_inputs_cl250.py
stage=annotation_coverage
nvidia-smi
nice -n 19 "$conversion_python" -B count_annotation_coverage.py
stage=storage
nvidia-smi
python3 -B summarize_a6_a7.py
