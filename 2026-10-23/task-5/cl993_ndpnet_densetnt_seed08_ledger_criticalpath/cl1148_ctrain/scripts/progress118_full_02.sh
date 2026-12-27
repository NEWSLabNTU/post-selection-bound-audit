nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148 on 118, read only.
J=/home/thsxw/cl1148_ctrain; O=/mnt/renegade/thsxw/cl1148_ctrain/full_v1; echo "NOW $(date -Is)"; df -B1 --output=avail,target / /mnt/renegade; tail -30 $J/full.log
for m in densetnt ndpnet; do for s in 20261006 20261007 20261008; do echo "$m $s roots $(ls $O/pred/$m/$s/*.npz 2>/dev/null | wc -l) of 100"; done; done
for f in $J/logs_full/*.log; do echo "== $f"; tail -2 $f; done; for f in $J/logs_full/*.err; do test -s $f && { echo "== $f"; tail -5 $f; }; done; cat $J/NOT_STARTED_FULL 2>/dev/null; tmux ls
