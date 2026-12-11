#!/bin/sh
set -eu

CODE=/mnt/disk1/thsxw/unitraj_av2_v1/code/task_A_eligibility_v1_0_1/code
OUTPUT=/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_A_eligibility_v1_0_2_full
CONTROL=/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_A_eligibility_v1_0_2_control
OLD_OUTPUT=/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_A_eligibility_v1_0_1_full
PYTHON=/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python

umask 077
mkdir "$CONTROL"
{
    printf 'schema=task-a-nohup-launch-v1.0.2\n'
    printf 'launched_utc=%s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)"
    printf 'output=%s\n' "$OUTPUT"
    printf 'old_output=%s\n' "$OLD_OUTPUT"
    printf 'launcher_script_sha256='
    sha256sum "$CODE/launch_full_resume_v1_0_2.sh" | awk '{print $1}'
    printf 'scanner_sha256='
    sha256sum "$CODE/scan_training_candidates_v1_0_2.py" | awk '{print $1}'
} > "$CONTROL/launch_metadata.txt"

cd "$CODE"
nohup setsid sh -c '
    rc=0
    env CUDA_VISIBLE_DEVICES="" OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONPATH=/mnt/disk1/thsxw/unitraj_av2_v1/repos/MetaDrive:/mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet \
      /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python scan_training_candidates_v1_0_2.py \
      --mode full \
      --dbroot /mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2 \
      --allowlist /mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2_manifest/runs/20261021T205755+0800_44b62882/inputs/split_registration_v2/splits/train_development_full_db_extraction_allowlist.csv \
      --train-recordings /mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2_manifest/runs/20261021T205755+0800_44b62882/inputs/split_registration_v2/splits/train_pool_v2_recordings.csv \
      --pilot-manifest /mnt/disk1/thsxw/unitraj_av2_v1/code/gate_s_pilot_v0_1/cache_conversion_pilot_manifest.csv \
      --member-results /mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2_manifest/runs/20261021T205755+0800_44b62882/member_results.json \
      --config /mnt/disk1/thsxw/unitraj_av2_v1/code/task_A_eligibility_v1_0_1/config/eligibility_config_v1_0_1.json \
      --unitraj-root /mnt/disk1/thsxw/unitraj_av2_v1/repos/UniTraj \
      --metadrive-root /mnt/disk1/thsxw/unitraj_av2_v1/repos/MetaDrive \
      --scenarionet-root /mnt/disk1/thsxw/unitraj_av2_v1/repos/ScenarioNet \
      --output /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_A_eligibility_v1_0_2_full \
      --import-v1-output /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_A_eligibility_v1_0_1_full || rc=$?
    tmp=/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_A_eligibility_v1_0_2_control/.exit_code.tmp.$$
    printf "%s\n" "$rc" > "$tmp"
    mv "$tmp" /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_A_eligibility_v1_0_2_control/exit_code.txt
    exit "$rc"
' </dev/null > "$CONTROL/full.log" 2>&1 &
launcher_pid=$!
tmp="$CONTROL/.launcher_pid.tmp.$$"
printf '%s\n' "$launcher_pid" > "$tmp"
mv "$tmp" "$CONTROL/launcher.pid"

worker_pid=
i=0
while [ "$i" -lt 50 ]; do
    worker_pid=$(pgrep -P "$launcher_pid" -f 'scan_training_candidates_v1_0_2.py.*task_A_eligibility_v1_0_2_full' || true)
    [ -n "$worker_pid" ] && break
    i=$((i + 1))
    sleep 0.1
done
[ -n "$worker_pid" ]
tmp="$CONTROL/.worker_pid.tmp.$$"
printf '%s\n' "$worker_pid" > "$tmp"
mv "$tmp" "$CONTROL/worker.pid"
printf 'launcher_pid=%s worker_pid=%s\n' "$launcher_pid" "$worker_pid"
