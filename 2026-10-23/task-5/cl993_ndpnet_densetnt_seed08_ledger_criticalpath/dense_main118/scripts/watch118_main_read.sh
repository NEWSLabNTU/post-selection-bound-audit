nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
J=/home/thsxw/dense_main118_20261214; C=/home/thsxw/cl1148_ctrain/full.log
echo "DONE $(ls $J/done | grep -c _s)"; echo "FREE $(df -B1 --output=avail / | tail -1) $(df -B1 --output=avail /mnt/renegade | tail -1)"; echo "TAIL $(tail -1 $J/job.log | cut -c1-200)"
echo "END $(awk '/ JOB_START /{s=""} / JOB_END /{s=$0} END{print s}' $J/job.log | cut -c1-300)"; echo "BAD $(awk '/ JOB_START /{s=""} / SHARD_CHECK / && !/ rc=0 / && !/ dry_/{s=$0} END{print s}' $J/job.log | cut -c1-300)"
echo "LANE1 $(awk '/ WAIT_START resume /{s=0} / LANE_END gpu1 /{s=1} END{print s+0}' $C)"; echo "CARD1 $(ls $J/done | grep -c card_gpu1)"
