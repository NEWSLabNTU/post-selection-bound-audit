nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader
# CL1148 on 118, read only: wait_full.sh in check mode (its own text: prints conditions, starts nothing, writes nothing), digests of the trial's files, COUNT_03.json per-root range, rows in the weights' folder untouched.
J=/home/thsxw/cl1148_ctrain; O=/mnt/renegade/thsxw/cl1148_ctrain; echo "NOW $(date -Is)"; bash $J/code/wait_full.sh check; ls -la $J; du -sb $O/* ; sha256sum $J/COUNT_03.json $J/count_03.log $J/trial_03.log $O/trial_03/*/*/*/*.npz $O/trial_03/common/*.npz; find $O/trial_03 -type f ! -perm 400 | head; nproc; free -b | head -2; tail -3 /home/thsxw/cl1147_118_abd/job.log
sed -n '1,400p' $J/COUNT_03.json | grep '"ego"' | tr -dc '0-9\n' | sort -n | sed -n '1p;$p'
