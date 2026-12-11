set -eu
nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader
free -g
date '+%FT%T%z'
base=/mnt/disk1/thsxw/unitraj_av2_v1
source="$base/code"
run="$base/runtime/task_B_dev_manifest_2026-10-23_v3"
printf '%s\n' 'Known development producer and artifact names'
nice -n 19 find "$source" -maxdepth 4 -type f \( -iname '*anchor*.py' -o -iname '*dev_manifest*.py' -o -iname '*cbound*.py' \) -printf '%P\n' | LC_ALL=C sort
for dir in "$run" "$run/run_v1"; do
    if test -d "$dir"; then
        nice -n 19 find "$dir" -maxdepth 1 -type f \( -name '*config*.json' -o -name '*receipt*.json' -o -name '*.sh' -o -name '*.py' -o -name 'dev_anchors.csv' \) -printf '%f\n' | LC_ALL=C sort
    fi
done
