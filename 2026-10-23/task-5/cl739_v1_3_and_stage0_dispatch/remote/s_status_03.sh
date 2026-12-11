nvidia-smi --query-gpu=index,memory.used,memory.free --format=csv,noheader
# CL739 read-only: pair counts of the rehearsal stage 0 (synthetic IDs) and the driver progress tail.
R=/home/thsxw/cl131/planted_signal_cl739
date -Iseconds
grep -A3 '"N_r"' $R/runs/chain/stage0/stage0.json
grep '"N_joint_per_draw"\|"n_pairs_with_derived_tables"\|"n_adjacent_pairs_all"' $R/runs/chain/stage0/stage0.json
cat $R/logs/run.status
tail -12 $R/runs/chain/driver/progress.log
date -Iseconds
echo === end
