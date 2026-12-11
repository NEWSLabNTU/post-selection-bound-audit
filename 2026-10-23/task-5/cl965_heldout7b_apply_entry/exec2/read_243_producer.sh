set -eu
nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
free -g
date '+%FT%T%z'
base=/mnt/disk1/thsxw/unitraj_av2_v1
code="$base/code/task_B_dev_manifest_2026-10-23_v3"
run="$base/runtime/task_B_dev_manifest_2026-10-23_v3/run_v1"
nice -n 19 sha256sum "$code/enumerate_dev_anchors.py"
nice -n 19 sed -E 's/[0-9]{4}(\.[0-9]{2}){5}_veh-[0-9]+/<REC>/g' "$code/enumerate_dev_anchors.py"
printf '%s\n' 'Producer and execution filenames'
nice -n 19 find "$code" "$run" -maxdepth 1 -type f -printf '%f\n' | LC_ALL=C sort -u
