set -eu
nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
free -g
date '+%FT%T%z'
base=/mnt/disk1/thsxw/unitraj_av2_v1
code="$base/code/task_B_dev_manifest_2026-10-23_v3"
run="$base/runtime/task_B_dev_manifest_2026-10-23_v3/run_v1"
boot="$base/cl968_rehearsal"
for path in "$code/task_B_config.json" "$run/task_B_config.json"; do
    if test -f "$path"; then
        nice -n 19 sha256sum "$path"
        nice -n 19 sed -E 's/[0-9]{4}(\.[0-9]{2}){5}_veh-[0-9]+/<REC>/g' "$path"
    fi
done
test -d "$boot/dbroot"
test -d "$boot/out_h0_a/scenarios"
