nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# CL1180 on 243, read only: where the zero N1 job is. Prints counts and readings of gate R, no predictions.
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; P=${P:-N1}; echo "NOW $(date -Is)"; df -B1 --output=avail /mnt/disk1 | tail -1; ls $J/YIELD 2>/dev/null
for s in 20261006 20261007 20261008; do echo "SEED $s done $(ls $J/done 2>/dev/null | grep -c ${P}_$s) of 48"; done; cat $J/RATES_$P.json 2>/dev/null; echo
grep " GATE_R_HIT \| RATE \| SEED_DONE \| CARD_MEMORY\| JOB_" $J/job_$P.log | tail -12 | cut -c1-400; tail -4 $J/job_$P.log | cut -c1-400; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader; tmux ls
