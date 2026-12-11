#!/usr/bin/env bash
set -eu

project=/mnt/disk1/thsxw/unitraj_av2_v1
code="$project/code/gate_s_pilot_v0_1"
writer="$project/data/cache/gate_s_pilot_v0_1"
runtime="$project/runtime/gate_s_pilot"
python_bin="$project/env/miniforge3/envs/convert_nuplan/bin/python"

export PYTHONDONTWRITEBYTECODE=1
export CUDA_VISIBLE_DEVICES=
export TMPDIR="$runtime/tmp"
export XDG_CACHE_HOME="$runtime/cache"
export HYDRA_FULL_ERROR=1
mkdir -p "$TMPDIR" "$XDG_CACHE_HOME"

{
  date -u +started_utc=%Y-%m-%dT%H:%M:%SZ
  printf 'own_pid=%s\n' "$$"
  printf 'cuda_visible_devices=%s\n' "${CUDA_VISIBLE_DEVICES}"
  hostname
  id
  ps -p $$ -o user=,pid=,ppid=,ni=,comm=
  nvidia-smi --query-gpu=index,utilization.gpu,memory.used,memory.total --format=csv,noheader,nounits
  nvidia-smi --query-compute-apps=pid,process_name,used_memory --format=csv,noheader,nounits
  free -b
  vmstat 1 2
  df -B1 "$project"
} >"$runtime/start_snapshot.log" 2>&1

cd "$code"
exec ionice -c3 nice -n 19 "$python_bin" -B gate_s_production_launcher.py \
  --project-root "$project" \
  --pilot-json "$code/cache_conversion_pilot_manifest.json" \
  --pilot-csv "$code/cache_conversion_pilot_manifest.csv" \
  --allowlist-csv "$code/pilot_allowlist_134.csv.gz" \
  --extracted-root "$project/data/extracted/nuplan_v1.1_split_v2" \
  --maps-root "$project/data/raw/nuplan/maps/extracted/nuplan-maps-v1.0" \
  --writer-root "$writer" \
  --memory-limit-bytes 17179869184 \
  --nonwriter-limit-bytes 4294967296 \
  --config "$code/GATE_S_CONFIG_LOGICAL_OBSERVED_CANDIDATE.json" \
  --approved-config-sha256 f4de960d58a8e46a73a1032161e726e28603040da7b9a8e54efe443454cf6743 \
  --approved-plan-sha256 2807c00f55c2f4ee83fbff6969453a4cea66c845827d5ca9b48fe52b9f27ccf2 \
  --execute
