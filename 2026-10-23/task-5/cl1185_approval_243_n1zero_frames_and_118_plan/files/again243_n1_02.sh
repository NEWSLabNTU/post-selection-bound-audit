nvidia-smi --query-gpu=index,memory.used,memory.free,utilization.gpu --format=csv,noheader
# CL1180 on 243: starts the same approved job again after it ended (YIELD or a stop that was looked into). Shards in done/ are skipped. The YIELD file is renamed, not deleted.
set -eu
J=/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243; (cd $J; sha256sum -c --quiet SUMS) || { echo "REFUSED: a program differs"; exit 1; }
echo "17e7cb3053b2e4925d9e23a62ebf91b623411d780c5392416ff40a55860ec457  $J/code/config_N1_02.json" | sha256sum -c --quiet || { echo "REFUSED: config_N1_02.json is not the approved one"; exit 1; }
if tmux has-session -t "=cl1180_n1" 2>/dev/null; then echo "REFUSED: session exists"; exit 1; fi; tail -1 $J/job_N1.log | grep -q ' JOB_END rc=' || { echo "REFUSED: no end line of the last session"; exit 1; }
test -e $J/YIELD && mv -n $J/YIELD $J/YIELD_ended_$(date +%Y%m%dT%H%M%S)
tmux new-session -d -s cl1180_n1 "/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python -B $J/code/runner.py $J/code/config_N1_02.json >> $J/job_N1.log 2>&1"; sleep 15; tmux ls; tail -5 $J/job_N1.log | cut -c1-400
