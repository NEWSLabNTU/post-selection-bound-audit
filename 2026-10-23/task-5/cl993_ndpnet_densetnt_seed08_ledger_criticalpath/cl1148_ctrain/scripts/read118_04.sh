nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148 on 118, read only.
J=/home/thsxw/cl1148_ctrain; echo "NOW $(date -Is)"; df -B1 --output=avail,target / /mnt/renegade; for f in $J/count_04.log $J/count_04.err $J/count_04.ENDED $J/trial_04.log; do echo "== $f"; cat "$f" 2>/dev/null; done; tmux ls; cat /proc/loadavg
