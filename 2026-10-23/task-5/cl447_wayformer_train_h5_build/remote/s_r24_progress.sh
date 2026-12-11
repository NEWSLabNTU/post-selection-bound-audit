# CL447 read-only: are 0011 attempt 3 and 0012 XCHECK progressing (files, 30 s IO sample, sampler tail)
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
S=/mnt/disk1/thsxw/cl447_wayformer_h5
date -Iseconds; uptime; head -1 /proc/pressure/io; head -1 /proc/pressure/memory
echo "=== 0011 attempt 3 product"
ls -la --time-style=+%T $S/h5/train-s02-batch-0011-wayformer-full-a3 | cut -c1-160
echo "=== xcheck dir 0012"
ls -la --time-style=+%T $S/runtime/train-s02-batch-0012/attempt-1/xcheck
P=$(pgrep -f "run_full_wayformer|corrected_target_gate|wf_xcheck|expected_set.py" | tr '\n' ' ')
snap() { for p in $P; do [ -r /proc/$p/io ] && echo "$p $(awk '/^rchar|^read_bytes|^write_bytes/{printf "%s ",$2}' /proc/$p/io) $(awk '{print $14+$15,$3}' /proc/$p/stat) $(tr '\0' ' ' < /proc/$p/cmdline | grep -oE '(run_full_wayformer|corrected_target_gate|wf_xcheck[_v0-9]*|expected_set)[^ ]*' | head -1)"; done; }
echo "=== io t0"; snap; sleep 30; echo "=== io t30"; snap
echo "=== highest memory pressure samples today (some avg10)"
awk '/^=== /{t=$2} /^some avg10=/{split($2,a,"="); print a[2], t}' $S/runtime/memwatch/memwatch-$(date +%F).log | sort -rn | head -5
tail -20 $S/runtime/memwatch/memwatch-$(date +%F).log | grep -E "^some|^scope|Swap"
