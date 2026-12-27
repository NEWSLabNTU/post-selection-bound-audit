# CL1014-01 first call, 142, read-only: layout of this line's training cache under womd_v1 (names, sizes, no file
# contents). Writes nothing.
set -u
export LC_ALL=C
echo "CLOCK $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used --format=csv
W=/tmp3/thsxw_wf/womd_v1
ls -1 $W
echo "== cache_raw"
ls -1 $W/cache_raw | wc -l
ls -1 $W/cache_raw | head -3
ls -l $W/cache_raw/training-00008
echo "== other first-level dirs, two levels"
for d in $W/*/; do case "$d" in *cache_raw*|*converted*|*logs*|*code*) continue;; esac; echo "-- $d"; ls -1 "$d" | head -6; done
echo "CLOCK_END $(date '+%F %T %z')"
