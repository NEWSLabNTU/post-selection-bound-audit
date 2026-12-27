nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
# Read-only, writes nothing: which data files the Wayformer WOMD seed-08 training holds open, their sizes, how much of each is in memory (fincore reads no content).
date -Is
FILES=$(for p in 778564 $(pgrep -P 778564); do ls -l /proc/$p/fd 2>/dev/null | awk '{print $NF}' | grep -E '\.(h5|hdf5|pkl|npy|npz|bin)$'; done | sort -u)
echo "$FILES" | grep -c .
test -n "$FILES" && fincore --bytes --noheadings --output SIZE,RES,FILE $FILES | awk '{s+=$1; r+=$2; printf "%.1f GB, in memory %.1f GB (%.0f %%) %s\n", $1/1e9, $2/1e9, 100*$2/($1+1), $3} END {printf "ALL %.1f GB, in memory %.1f GB (%.0f %%)\n", s/1e9, r/1e9, 100*r/(s+1)}'
free -g | head -2
df -h /tmp3 | tail -1; lsblk -d -o NAME,ROTA,SIZE,MODEL | head
tail -n 1 /tmp3/thsxw_wf/womd_v1/train/womd-s20261008-v1/runs/*/timing_rank0.jsonl | cut -c1-200
date -Is
echo READ_DONE
