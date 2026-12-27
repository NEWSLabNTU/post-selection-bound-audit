nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader
# read only: switch, zero N2 and zero N1 of 243; counts and readings, no predictions
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; echo "NOW $(date -Is)"; df -B1 --output=avail /mnt/disk1 | tail -1; ls $J/YIELD 2>/dev/null; tail -8 $J/switch_n2_06.log | cut -c1-400
for k in N2_20261006 N1_20261006 N1_20261007 N1_20261008; do echo "$k done $(ls $J/done | grep -c $k) of 48"; done; for f in job_N2_06 job_N1; do echo "== $f"; grep " GATE_R_HIT \| RATE \| SEED_DONE \| CARD_MEMORY\| JOB_" $J/$f.log 2>/dev/null | tail -8 | cut -c1-400; tail -2 $J/$f.log 2>/dev/null | cut -c1-300; done; nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader; tmux ls
