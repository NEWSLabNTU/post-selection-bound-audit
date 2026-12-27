#!/usr/bin/env bash
set -eu
nvidia-smi
date -Is
base=/home/thsxw/cl788
for p in "$base/wayformer_nuplan_policy31_formal_20261211_a01" "$base/wayformer_nuplan_policy31_convert_cl1015_a01" "$base/wayformer_nuplan_policy31_runtime_cl1015"; do
  if test -e "$p" || test -L "$p"; then printf 'EXPECTED_ABSENT PRESENT %s\n' "$p"; exit 41; fi
  printf 'EXPECTED_ABSENT ABSENT %s\n' "$p"
done
df -B1 --output=avail /home
max=0
for spec in '20261006 /home/thsxw/cl812_s06_production_01/real_score_06_01/primary/formal' '20261007 /home/thsxw/cl812_s07_rehearsal_01/real_score_07_01/primary/formal' '20261008 /home/thsxw/cl812_s08_rehearsal_01/real_score_08_01/primary/formal'; do
  read -r seed d <<< "$spec"
  a=$(stat --printf=%s "$d/ACTIONS.jsonl")
  w=$(stat --printf=%s "$d/WINDOWS.jsonl")
  n=$((a+w))
  printf 'SCORE_STAT %s ACTIONS=%s WINDOWS=%s SUM=%s\n' "$seed" "$a" "$w" "$n"
  if test "$n" -gt "$max"; then max=$n; fi
done
mem=$(awk '$1=="MemAvailable:" {printf "%.0f",$2*1024}' /proc/meminfo)
need=$((12*max))
printf 'MEMORY_GATE available_bytes=%s requested_bytes=%s\n' "$mem" "$need"
test "$need" -le "$mem"
echo CL1015_READ_ONLY_PREFLIGHT_PASS
