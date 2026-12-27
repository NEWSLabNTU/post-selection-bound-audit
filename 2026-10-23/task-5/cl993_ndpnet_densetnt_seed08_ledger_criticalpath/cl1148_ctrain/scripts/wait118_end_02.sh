nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read only: waits at most 9 minutes for the end line of the second start
F=/home/thsxw/cl1148_ctrain/full.log; for i in $(seq 108); do tail -1 $F | grep -q ' ALL_END ' && break; sleep 5; done
date -Is; tail -5 $F; O=/mnt/renegade/thsxw/cl1148_ctrain/full_v1/pred; for s in 20261006 20261007 20261008; do echo "densetnt $s roots $(ls $O/densetnt/$s/*.npz | wc -l)"; done; tmux ls
